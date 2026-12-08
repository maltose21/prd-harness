"""Guarded local artifact batches. No network or knowledge-store writes.

Preflight and stage every output before replacement; restore originals on handled
commit failures. This is not a crash-safe database transaction across files.
"""
import hashlib
import os
from pathlib import Path
import stat
import tempfile


def _same(left, right):
    if left.resolve() == right.resolve():
        return True
    return left.exists() and right.exists() and os.path.samefile(left, right)


def _snapshot(path):
    if not path.exists():
        return None
    if not path.is_file():
        raise ValueError('路径不是普通文件: ' + str(path))
    info = path.stat()
    return (info.st_dev, info.st_ino, info.st_mtime_ns, info.st_size,
            hashlib.sha256(path.read_bytes()).hexdigest())


def capture_inputs(paths):
    """Capture before the caller reads/parses artifacts, including intended updates."""
    return {Path(path).absolute(): _snapshot(Path(path).absolute()) for path in paths if path is not None}


def assert_unchanged(expected):
    for path, previous in expected.items():
        if _snapshot(Path(path)) != previous:
            raise ValueError('读取后文件已变化，请重新读取后执行: ' + str(path))


def _stage(path, payload, mode=None):
    handle, name = tempfile.mkstemp(prefix='.' + path.name + '.', suffix='.artifact-tmp', dir=str(path.parent))
    staged = Path(name)
    try:
        with os.fdopen(handle, 'wb') as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        if mode is not None:
            staged.chmod(mode)
    except BaseException:
        staged.unlink(missing_ok=True)
        raise
    return staged


def write_outputs(outputs, inputs=(), protected_roots=(), expected_inputs=None):
    """Write (path, str|bytes) pairs together; reject aliases and source damage.

    Callers should pass pairs, since a dict loses duplicate output names before
    this function can detect them. Inputs and protected roots are read-only.
    """
    expected_inputs = expected_inputs or {}
    assert_unchanged(expected_inputs)
    pairs = list(outputs.items() if hasattr(outputs, 'items') else outputs)
    pairs = [(Path(path).absolute(), value.encode('utf-8') if isinstance(value, str) else value)
             for path, value in pairs]
    sources = [Path(path).absolute() for path in inputs if path is not None]
    roots = [Path(path).resolve() for path in protected_roots]
    states = {}
    for index, (path, payload) in enumerate(pairs):
        if not isinstance(payload, bytes):
            raise ValueError('输出必须是文本或字节: ' + str(path))
        if path.is_symlink() or (path.exists() and not path.is_file()):
            raise ValueError('输出不是普通文件或是符号链接: ' + str(path))
        for source in sources:
            if _same(path, source):
                raise ValueError('输出不能覆盖输入/来源: ' + str(path))
        resolved = path.resolve()
        for root in roots:
            if resolved == root or root in resolved.parents:
                raise ValueError('输出位于只读来源目录: ' + str(path))
        for other, _ in pairs[:index]:
            if _same(path, other) or resolved in other.resolve().parents or other.resolve() in resolved.parents:
                raise ValueError('输出路径互相冲突: %s / %s' % (path, other))
        for parent in path.parents:
            if parent.exists() and not parent.is_dir():
                raise ValueError('输出父路径不是目录: ' + str(parent))
        states[path] = _snapshot(path)
    source_states = {source: _snapshot(source) for source in sources}
    staged, backups, committed = {}, {}, []
    payloads = dict(pairs)
    rollback_failed = False
    try:
        for path, payload in pairs:
            path.parent.mkdir(parents=True, exist_ok=True)
            mode = stat.S_IMODE(path.stat().st_mode) if path.exists() else None
            staged[path] = _stage(path, payload, mode)
            if path.exists():
                backups[path] = _stage(path, path.read_bytes(), mode)
        for path, previous in {**source_states, **states}.items():
            if path.is_symlink() and path in states or _snapshot(path) != previous:
                raise ValueError('暂存期间文件已变化，请重新读取后执行: ' + str(path))
        assert_unchanged(expected_inputs)
        for path, _ in pairs:
            os.replace(str(staged[path]), str(path))
            committed.append(path)
    except BaseException as failure:
        recovery = []
        for path in reversed(committed):
            try:
                if path.is_symlink() or not path.is_file() or path.read_bytes() != payloads[path]:
                    raise OSError('提交后文件有新的外部修改，不能用还原覆盖')
                if path in backups:
                    os.replace(str(backups[path]), str(path))
                else:
                    path.unlink()
            except OSError:
                rollback_failed = True
                recovery.append('%s <- %s' % (path, backups.get(path, '本次新建文件，需核对后删除')))
        if recovery:
            raise OSError('输出失败且部分还原失败，保留恢复副本: ' + '; '.join(recovery)) from failure
        raise
    finally:
        for path in staged.values():
            path.unlink(missing_ok=True)
        if not rollback_failed:
            for path in backups.values():
                path.unlink(missing_ok=True)
