#!/usr/bin/env python3
"""只读导出 One agent_session_message 中指定会话，或列出可用会话。

export_one.py <o2_agent.db> --list-sessions
export_one.py <o2_agent.db> --session-id <ID> --output <new.jsonl>
只复制数据库及WAL到临时目录读取，不改原库。数据库写入时间不冒充消息生成时间。
"""
import argparse
from contextlib import closing
import json
from pathlib import Path
import shutil
import sqlite3
import sys
import tempfile


def read_session(database, session_id=None):
    database = database.expanduser().resolve()
    if not database.is_file():
        raise ValueError('One 数据库不存在')
    with tempfile.TemporaryDirectory(prefix='one session export ') as td:
        destination = Path(td) / 'snapshot.db'
        paths = [database, database.with_name(database.name + '-wal')]
        before = {str(p): (p.stat().st_size, p.stat().st_mtime_ns) for p in paths if p.exists()}
        for p in paths:
            if p.exists():
                shutil.copyfile(p, destination if p == database else destination.with_name('snapshot.db-wal'))
        after = {str(p): (p.stat().st_size, p.stat().st_mtime_ns) for p in paths if p.exists()}
        if before != after:
            raise ValueError('One 数据库正在写入，请暂停会话或退出One后重新导出，避免不完整快照')
        with closing(sqlite3.connect(str(destination))) as connection:
            required = {'session_id', 'round_no', 'round_id', 'role', 'content', 'result_meta', 'created_at'}
            columns = {row[1] for row in connection.execute('PRAGMA table_info(agent_session_message)')}
            if not required <= columns:
                raise ValueError('One 数据库表结构不匹配；请使用官方导出或提供脱敏样例')
            if session_id is None:
                return [{'session_id': row[0], 'message_rows': row[1]} for row in connection.execute(
                    'SELECT session_id,count(*) FROM agent_session_message GROUP BY session_id')]
            rows = list(connection.execute(
                'SELECT round_no,round_id,role,content,result_meta,created_at FROM agent_session_message '
                'WHERE session_id=? ORDER BY round_no, CASE role WHEN \'user\' THEN 0 ELSE 1 END', (session_id,)))
    if not rows:
        raise ValueError('指定会话没有消息；本地索引为空或会话ID不匹配，不能作为零互动')
    exported = []
    for round_no, round_id, role, content, meta, stored_at in rows:
        try:
            parsed = json.loads(content)
            content = parsed if isinstance(parsed, list) else content
        except (ValueError, TypeError):
            pass
        try:
            meta = json.loads(meta) if meta else None
        except ValueError:
            meta = None
        exported.append({'client': 'one', 'role': role, 'content': content,
                         'result_meta': meta if isinstance(meta, dict) else None,
                         'stored_at': stored_at, 'timestamp_kind': 'database_write_time',
                         '_origin': {'database': str(database), 'table': 'agent_session_message',
                                     'session_id': session_id, 'round_no': round_no, 'round_id': round_id, 'role': role}})
    return exported


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('database', type=Path)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--list-sessions', action='store_true')
    group.add_argument('--session-id')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args(argv)
    if args.session_id and not args.output:
        parser.error('--session-id 需要 --output')
    try:
        if args.output and (args.output.exists() or args.output.resolve() == args.database.resolve()):
            raise ValueError('输出已存在或指向原数据库，拒绝覆盖')
        rows = read_session(args.database, args.session_id)
        if args.list_sessions:
            print(json.dumps(rows, ensure_ascii=False, indent=2))
        else:
            from artifact_io import write_outputs
            write_outputs([(args.output, ''.join(json.dumps(row, ensure_ascii=False) + '\n' for row in rows))],
                          inputs=[args.database, str(args.database) + '-wal', str(args.database) + '-shm'])
            print('已导出 %d 条；原始定位保留在 _origin，stored_at 不能作为生成耗时' % len(rows))
    except (OSError, ValueError, sqlite3.Error) as exc:
        print('One 导出失败: %s' % exc, file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    from runtime_io import configure_io
    configure_io()
    sys.exit(main())
