#!/usr/bin/env python3
"""
京ME SSO 登录态提取脚本（优化版 v2）

从京ME桌面客户端提取 me_token → 换取 sso.jd.com → 查询 ERP 用户信息。
输出 4 字段 JSON 并缓存到 ~/.joyclaw/workspace/jd-sso-token.json。

核心优化：
  ✓ Windows 锁库时复用 JoyME 已打开的文件句柄创建只读快照，无需退出客户端
  ✓ WSL 下自动发现 Cookie 路径（修复 WS L 环境找不到 Cookie 的问题）
  ✓ SSO 流程自动重试（最多 2 次）
  ✓ --debug 模式输出详细调试信息
  ✓ JoyME 失败时静默读取本机 Chrome/Edge 里现成的 sso.jd.com（ERP 校验后写入缓存）
  ✓ 代码精简约 40%，去冗余注释，统一风格

用法：
  python extract_jdme_cookies.py
  python extract_jdme_cookies.py --cookie-path /path/to/Cookies
  python extract_jdme_cookies.py --url https://to.jd.com/
  python extract_jdme_cookies.py --debug --no-cache
"""

import argparse
import atexit
import base64
import hashlib
import json
import os
import platform
import re
import shutil
import sqlite3
import ssl
import subprocess
import sys
import tempfile
import time as _time
import uuid
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# ── 常量 ──────────────────────────────────────────────
CHROMIUM_COOKIE_PREFIXES = (b"v10", b"v11")
KEY_COOKIE_NAMES = {"me_token", "focus-token", "sso.jd.com", "ssa.global.ticket"}
MAX_SSO_RETRIES = 1
# 平台 OS 标识
_OS_MAP = {
    "Darwin":  ("Macintosh; Intel Mac OS X 10_15_7", "mac", "Mac.local"),
    "Windows": ("Windows NT 10.0; Win64; x64",        "windows", "Win.local"),
}
_LINUX_OS = ("X11; Linux x86_64", "linux", "Linux.local")

_KNOWN_APP_DIRS = ["JoyME", "ME", "ME Meeting", "com.jd.me", "JDME", "jdme", "京ME"]
_COOKIE_SUB_PATHS = ["Cookies", "Network/Cookies", "Default/Cookies", "Default/Network/Cookies"]
_HTTP_LOGIN_HOSTS = {"jdread-admin.jd.com", "jdread-cms.jd.com"}
_JOYME_LOCAL_PORTS = (18988, 18990, 18992, 18994)
_JOYME_LOCAL_PATH = "/me-desktop"
_JOYME_LOCAL_RESPONSE_LIMIT = 1024 * 1024
_WINDOWS_COOKIE_SNAPSHOT_LIMIT = 256 * 1024 * 1024

_CDB_CACHED = {}  # SQLite 连接缓存（减少重复打开）
_TMP_COPIES = []  # Windows 锁定回退时的临时副本目录，退出时清理
_LOCKED_COOKIE_PATHS = set()  # 同一进程内避免对已确认独占锁定的库重复等待


class CookieDatabaseLockedError(RuntimeError):
    """Windows 上活动 Chromium Cookie 库被客户端独占锁定。"""


class JoyMELocalServiceError(RuntimeError):
    """Windows JoyME 本地登录服务不可用或返回了无效数据。"""


class WindowsCookieSnapshotError(RuntimeError):
    """无法通过 JoyME 已打开的只读文件句柄生成 Cookie 快照。"""


def _windows_sharing_violation(error: BaseException) -> bool:
    """识别 Win32 sharing/lock violation；非 Windows 异常始终返回 False。"""
    return platform.system() == "Windows" and (
        isinstance(error, PermissionError) or getattr(error, "winerror", None) in (32, 33)
    )


def _normalize_windows_handle_path(raw_path: str) -> str:
    """把 GetFinalPathNameByHandleW 路径转换为可与 pathlib 路径比较的形式。"""
    if raw_path.startswith("\\\\?\\UNC\\"):
        raw_path = "\\\\" + raw_path[8:]
    elif raw_path.startswith("\\\\?\\"):
        raw_path = raw_path[4:]
    return os.path.normcase(os.path.abspath(raw_path))


def _windows_joyme_process_ids() -> List[int]:
    """只枚举 JoyME.exe 进程；实现位于 Windows 分支，macOS 不加载 Win32 API。"""
    if platform.system() != "Windows":
        return []

    import ctypes
    import ctypes.wintypes as wt

    TH32CS_SNAPPROCESS = 0x00000002
    INVALID_HANDLE_VALUE = ctypes.c_void_p(-1).value

    class PROCESSENTRY32W(ctypes.Structure):
        _fields_ = [
            ("dwSize", wt.DWORD),
            ("cntUsage", wt.DWORD),
            ("th32ProcessID", wt.DWORD),
            ("th32DefaultHeapID", ctypes.c_size_t),
            ("th32ModuleID", wt.DWORD),
            ("cntThreads", wt.DWORD),
            ("th32ParentProcessID", wt.DWORD),
            ("pcPriClassBase", wt.LONG),
            ("dwFlags", wt.DWORD),
            ("szExeFile", wt.WCHAR * 260),
        ]

    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel32.CreateToolhelp32Snapshot.argtypes = [wt.DWORD, wt.DWORD]
    kernel32.CreateToolhelp32Snapshot.restype = wt.HANDLE
    kernel32.Process32FirstW.argtypes = [wt.HANDLE, ctypes.POINTER(PROCESSENTRY32W)]
    kernel32.Process32FirstW.restype = wt.BOOL
    kernel32.Process32NextW.argtypes = [wt.HANDLE, ctypes.POINTER(PROCESSENTRY32W)]
    kernel32.Process32NextW.restype = wt.BOOL
    kernel32.CloseHandle.argtypes = [wt.HANDLE]
    kernel32.CloseHandle.restype = wt.BOOL

    snapshot = kernel32.CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0)
    if not snapshot or ctypes.cast(snapshot, ctypes.c_void_p).value == INVALID_HANDLE_VALUE:
        raise WindowsCookieSnapshotError("无法枚举 JoyME 进程")
    try:
        entry = PROCESSENTRY32W()
        entry.dwSize = ctypes.sizeof(entry)
        pids = []
        ok = kernel32.Process32FirstW(snapshot, ctypes.byref(entry))
        while ok:
            if entry.szExeFile.lower() == "joyme.exe":
                pids.append(int(entry.th32ProcessID))
            ok = kernel32.Process32NextW(snapshot, ctypes.byref(entry))
        return pids
    finally:
        kernel32.CloseHandle(snapshot)


def _windows_read_files_from_joyme_handles(paths: List[Path]) -> Dict[str, bytes]:
    """复制 JoyME 已打开文件句柄的只读映射，不移动共享文件指针。

    新版 JoyME 在 Windows 上以不允许再次打开的共享模式持有 Cookies。
    DuplicateHandle 复用客户端已经打开的文件对象，再用 PAGE_READONLY 映射
    生成快照；整个过程不关闭、不暂停、不注入 JoyME，也不会改变其文件偏移。
    """
    if platform.system() != "Windows":
        raise WindowsCookieSnapshotError("运行中 Cookie 快照仅支持 Windows")
    if not paths:
        return {}

    import ctypes
    import ctypes.wintypes as wt

    STATUS_INFO_LENGTH_MISMATCH = ctypes.c_long(0xC0000004).value
    SYSTEM_EXTENDED_HANDLE_INFORMATION = 64
    PROCESS_DUP_HANDLE = 0x0040
    PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
    DUPLICATE_SAME_ACCESS = 0x00000002
    FILE_TYPE_DISK = 0x0001
    PAGE_READONLY = 0x02
    FILE_MAP_READ = 0x0004

    class SYSTEM_HANDLE_TABLE_ENTRY_INFO_EX(ctypes.Structure):
        _fields_ = [
            ("Object", ctypes.c_void_p),
            ("UniqueProcessId", ctypes.c_size_t),
            ("HandleValue", ctypes.c_size_t),
            ("GrantedAccess", wt.ULONG),
            ("CreatorBackTraceIndex", wt.USHORT),
            ("ObjectTypeIndex", wt.USHORT),
            ("HandleAttributes", wt.ULONG),
            ("Reserved", wt.ULONG),
        ]

    ntdll = ctypes.WinDLL("ntdll", use_last_error=True)
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    ntdll.NtQuerySystemInformation.argtypes = [
        wt.ULONG, wt.LPVOID, wt.ULONG, ctypes.POINTER(wt.ULONG)
    ]
    ntdll.NtQuerySystemInformation.restype = ctypes.c_long
    kernel32.OpenProcess.argtypes = [wt.DWORD, wt.BOOL, wt.DWORD]
    kernel32.OpenProcess.restype = wt.HANDLE
    kernel32.DuplicateHandle.argtypes = [
        wt.HANDLE, wt.HANDLE, wt.HANDLE, ctypes.POINTER(wt.HANDLE),
        wt.DWORD, wt.BOOL, wt.DWORD,
    ]
    kernel32.DuplicateHandle.restype = wt.BOOL
    kernel32.GetCurrentProcess.restype = wt.HANDLE
    kernel32.GetFileType.argtypes = [wt.HANDLE]
    kernel32.GetFileType.restype = wt.DWORD
    kernel32.GetFinalPathNameByHandleW.argtypes = [
        wt.HANDLE, wt.LPWSTR, wt.DWORD, wt.DWORD
    ]
    kernel32.GetFinalPathNameByHandleW.restype = wt.DWORD
    kernel32.GetFileSizeEx.argtypes = [wt.HANDLE, ctypes.POINTER(ctypes.c_longlong)]
    kernel32.GetFileSizeEx.restype = wt.BOOL
    kernel32.CreateFileMappingW.argtypes = [
        wt.HANDLE, wt.LPVOID, wt.DWORD, wt.DWORD, wt.DWORD, wt.LPCWSTR
    ]
    kernel32.CreateFileMappingW.restype = wt.HANDLE
    kernel32.MapViewOfFile.argtypes = [
        wt.HANDLE, wt.DWORD, wt.DWORD, wt.DWORD, ctypes.c_size_t
    ]
    kernel32.MapViewOfFile.restype = wt.LPVOID
    kernel32.UnmapViewOfFile.argtypes = [ctypes.c_void_p]
    kernel32.UnmapViewOfFile.restype = wt.BOOL
    kernel32.CloseHandle.argtypes = [wt.HANDLE]
    kernel32.CloseHandle.restype = wt.BOOL

    size = 1 << 20
    while True:
        buffer = ctypes.create_string_buffer(size)
        needed = wt.ULONG()
        status = ntdll.NtQuerySystemInformation(
            SYSTEM_EXTENDED_HANDLE_INFORMATION, buffer, size, ctypes.byref(needed)
        )
        if status == 0:
            break
        if status != STATUS_INFO_LENGTH_MISMATCH or size >= 64 * 1024 * 1024:
            raise WindowsCookieSnapshotError("无法读取 Windows 文件句柄表")
        size = min(64 * 1024 * 1024, max(size * 2, int(needed.value) + (1 << 20)))

    count = ctypes.c_size_t.from_buffer(buffer).value
    offset = ctypes.sizeof(ctypes.c_size_t) * 2
    entry_size = ctypes.sizeof(SYSTEM_HANDLE_TABLE_ENTRY_INFO_EX)

    def entry_at(index: int):
        start = offset + index * entry_size
        if start + entry_size > size:
            return None
        return SYSTEM_HANDLE_TABLE_ENTRY_INFO_EX.from_buffer_copy(buffer, start)

    target_by_name = {
        _normalize_windows_handle_path(str(Path(path).resolve())): str(Path(path).resolve())
        for path in paths
    }
    result = {}
    joyme_pids = set(_windows_joyme_process_ids())
    if not joyme_pids:
        raise WindowsCookieSnapshotError("未检测到运行中的 JoyME")

    process_handles = {}
    access = PROCESS_DUP_HANDLE | PROCESS_QUERY_LIMITED_INFORMATION
    for pid in joyme_pids:
        process = kernel32.OpenProcess(access, False, pid)
        if process:
            process_handles[pid] = process

    current_process = kernel32.GetCurrentProcess()
    try:
        for index in range(count):
            if len(result) == len(target_by_name):
                break
            item = entry_at(index)
            if item is None:
                break
            pid = int(item.UniqueProcessId)
            source_process = process_handles.get(pid)
            if not source_process:
                continue

            duplicate = wt.HANDLE()
            ok = kernel32.DuplicateHandle(
                source_process, wt.HANDLE(item.HandleValue), current_process,
                ctypes.byref(duplicate), 0, False, DUPLICATE_SAME_ACCESS,
            )
            if not ok:
                continue
            try:
                if kernel32.GetFileType(duplicate) != FILE_TYPE_DISK:
                    continue
                required = kernel32.GetFinalPathNameByHandleW(duplicate, None, 0, 0)
                if not required:
                    continue
                path_buffer = ctypes.create_unicode_buffer(required + 1)
                actual = kernel32.GetFinalPathNameByHandleW(
                    duplicate, path_buffer, len(path_buffer), 0
                )
                if not actual or actual >= len(path_buffer):
                    continue
                normalized = _normalize_windows_handle_path(path_buffer.value)
                source_name = target_by_name.get(normalized)
                if source_name is None or source_name in result:
                    continue

                file_size = ctypes.c_longlong()
                if not kernel32.GetFileSizeEx(duplicate, ctypes.byref(file_size)):
                    continue
                if file_size.value < 0 or file_size.value > _WINDOWS_COOKIE_SNAPSHOT_LIMIT:
                    continue
                if file_size.value == 0:
                    result[source_name] = b""
                    continue

                mapping = kernel32.CreateFileMappingW(
                    duplicate, None, PAGE_READONLY, 0, 0, None
                )
                if not mapping:
                    continue
                try:
                    view = kernel32.MapViewOfFile(mapping, FILE_MAP_READ, 0, 0, 0)
                    if not view:
                        continue
                    try:
                        result[source_name] = ctypes.string_at(view, file_size.value)
                    finally:
                        kernel32.UnmapViewOfFile(view)
                finally:
                    kernel32.CloseHandle(mapping)
            finally:
                kernel32.CloseHandle(duplicate)
    finally:
        for process in process_handles.values():
            kernel32.CloseHandle(process)

    missing = set(target_by_name.values()) - set(result)
    if missing:
        raise WindowsCookieSnapshotError("JoyME 未暴露所需 Cookie 文件的可读句柄")
    return result


# ══ 工具函数 ══════════════════════════════════════════

def _utc_now_str() -> str:
    return datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M:%S")


def _safe_exists(p: Path) -> bool:
    try:
        return p.exists()
    except (PermissionError, OSError):
        return False


def _joyme_aes_key(timestamp: str) -> bytes:
    """按 HiOffice 客户端协议从秒级时间戳派生本次请求的 AES-128 key。"""
    return hashlib.md5(timestamp.encode("ascii")).hexdigest()[:16].encode("ascii")


def _joyme_encrypt_payload(payload: Dict, key: bytes) -> bytes:
    """AES-CBC/PKCS7 -> 小写 hex ASCII -> Base64。"""
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    plain = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    padding_len = 16 - (len(plain) % 16)
    padded = plain + bytes([padding_len]) * padding_len
    encryptor = Cipher(algorithms.AES(key), modes.CBC(key)).encryptor()
    encrypted = encryptor.update(padded) + encryptor.finalize()
    return base64.b64encode(encrypted.hex().encode("ascii"))


def _joyme_decrypt_payload(encoded: str, key: bytes) -> Dict:
    """严格解码本地服务响应；异常信息不得包含任何响应或凭证明文。"""
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    if not isinstance(encoded, str) or not encoded or len(encoded) > _JOYME_LOCAL_RESPONSE_LIMIT:
        raise JoyMELocalServiceError("JoyME 本地服务返回的数据格式无效")
    try:
        hex_bytes = base64.b64decode(encoded.encode("ascii"), validate=True)
        hex_text = hex_bytes.decode("ascii")
        if not re.fullmatch(r"[0-9a-fA-F]+", hex_text) or len(hex_text) % 32:
            raise ValueError("invalid ciphertext")
        encrypted = bytes.fromhex(hex_text)
        decryptor = Cipher(algorithms.AES(key), modes.CBC(key)).decryptor()
        padded = decryptor.update(encrypted) + decryptor.finalize()
        padding_len = padded[-1]
        if padding_len < 1 or padding_len > 16 or padded[-padding_len:] != bytes([padding_len]) * padding_len:
            raise ValueError("invalid padding")
        value = json.loads(padded[:-padding_len].decode("utf-8"))
        if not isinstance(value, dict):
            raise ValueError("invalid object")
        return value
    except JoyMELocalServiceError:
        raise
    except Exception:
        raise JoyMELocalServiceError("JoyME 本地服务返回的数据无法解密") from None


def _windows_hioffice_roots() -> List[Path]:
    """从服务注册表和标准安装目录定位 HiOfficeII/JD 根目录。"""
    if platform.system() != "Windows":
        return []

    roots = []

    def add_registered_root(raw_path) -> None:
        expanded = os.path.expandvars(str(raw_path or "")).strip()
        match = re.match(r'^"([^"]+)"|^(.+?\.(?:exe|ico))(?:\s|$|,)', expanded, re.I)
        if not match:
            return
        registered_path = Path(match.group(1) or match.group(2))
        for parent in (registered_path.parent,) + tuple(registered_path.parents):
            if parent.name.lower() == "jd":
                roots.append(parent)
                return

    try:
        import winreg

        with winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE,
            r"SYSTEM\CurrentControlSet\Services\HioDaemon",
        ) as service_key:
            image_path, _ = winreg.QueryValueEx(service_key, "ImagePath")
        add_registered_root(image_path)
    except (ImportError, OSError, ValueError):
        pass

    try:
        import winreg

        registry_values = (
            (
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Uninstall\HiOfficeIII",
                "DisplayIcon",
            ),
            (
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Uninstall\HiOfficeIII",
                "UninstallString",
            ),
            (
                winreg.HKEY_LOCAL_MACHINE,
                r"Software\Classes\Hioffice\shell\open\command",
                "",
            ),
        )
        for hive, subkey, value_name in registry_values:
            try:
                with winreg.OpenKey(hive, subkey) as registry_key:
                    registered, _ = winreg.QueryValueEx(registry_key, value_name)
                add_registered_root(registered)
            except OSError:
                continue
    except ImportError:
        pass

    for variable in ("ProgramFiles(x86)", "ProgramFiles"):
        base = os.environ.get(variable)
        if base:
            roots.append(Path(base) / "HiOfficeII" / "JD")

    unique = {}
    for root in roots:
        try:
            unique.setdefault(str(root.resolve()).lower(), root)
        except OSError:
            continue
    return list(unique.values())


def _windows_joyme_public_key_paths() -> List[Path]:
    """列出当前 HiOffice 数字版本的 me.dat，优先较新版本。"""
    candidates = []
    for root in _windows_hioffice_roots():
        if not root.is_dir():
            continue
        try:
            for version_dir in root.iterdir():
                if not version_dir.is_dir() or not re.fullmatch(r"\d+(?:\.\d+)*", version_dir.name):
                    continue
                public_key = version_dir / "config" / "me.dat"
                if public_key.is_file():
                    version = tuple(int(part) for part in version_dir.name.split("."))
                    try:
                        mtime = public_key.stat().st_mtime_ns
                    except OSError:
                        mtime = 0
                    candidates.append((version, mtime, public_key))
        except (PermissionError, OSError):
            continue
    candidates.sort(key=lambda item: (item[0], item[1]), reverse=True)
    return [item[2] for item in candidates]


def _load_windows_joyme_public_keys() -> List:
    """加载 HiOffice 各候选版本的 RSA 公钥，以兼容升级期间多版本并存。"""
    if platform.system() != "Windows":
        raise JoyMELocalServiceError("JoyME 本地登录服务仅支持 Windows")
    try:
        from cryptography.hazmat.primitives import serialization
        from cryptography.hazmat.primitives.asymmetric import rsa
    except ImportError:
        raise JoyMELocalServiceError("缺少 cryptography，无法调用 JoyME 本地登录服务") from None

    keys = []
    seen = set()
    for path in _windows_joyme_public_key_paths():
        try:
            raw = path.read_bytes()
            if len(raw) > 8192 or not raw.strip().startswith(b"-----BEGIN PUBLIC KEY-----"):
                continue
            fingerprint = hashlib.sha256(raw.strip()).digest()
            if fingerprint in seen:
                continue
            public_key = serialization.load_pem_public_key(raw)
            if isinstance(public_key, rsa.RSAPublicKey) and public_key.key_size >= 2048:
                seen.add(fingerprint)
                keys.append(public_key)
        except (OSError, ValueError, TypeError):
            continue
    if not keys:
        raise JoyMELocalServiceError("未找到可用的 HiOffice JoyME 本地服务公钥")
    return keys


def _load_windows_joyme_public_key():
    """兼容旧调用方：返回最高优先级的 HiOffice JoyME 公钥。"""
    return _load_windows_joyme_public_keys()[0]


class _JoyMENoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _windows_joyme_local_call(method: str, param: str, port: Optional[int] = None) -> Tuple[Dict, int]:
    """诊断固定 loopback 端点；错误只包含脱敏后的阶段/状态信息。

    getSSOToken 返回 HiOffice 原生登录码，并非 jdmeUnionLogin 接受的
    jme_auth_code；主登录流程不得把该值提交给 SSA。
    """
    if platform.system() != "Windows":
        raise JoyMELocalServiceError("JoyME 本地登录服务仅支持 Windows")
    expected_params = {"getLoginUser": "appAccount", "getSSOToken": "ssoToken"}
    if method not in expected_params or param != expected_params[method]:
        raise JoyMELocalServiceError("不支持的 JoyME 本地服务方法")
    ports = (port,) if port is not None and port in _JOYME_LOCAL_PORTS else _JOYME_LOCAL_PORTS
    if port is not None and port not in _JOYME_LOCAL_PORTS:
        raise JoyMELocalServiceError("JoyME 本地服务端口不在允许列表中")

    public_keys = _load_windows_joyme_public_keys()
    try:
        from cryptography.hazmat.primitives.asymmetric import padding
    except ImportError:
        raise JoyMELocalServiceError("缺少 cryptography，无法调用 JoyME 本地登录服务") from None

    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({}),
        _JoyMENoRedirect(),
    )
    failures = []
    for key_index, public_key in enumerate(public_keys, 1):
        for candidate_port in ports:
            timestamp = str(int(_time.time()))
            key = _joyme_aes_key(timestamp)
            payload = {
                "method": method,
                "param": param,
                "timestamp": timestamp,
                "from": "HiOfficeClient",
                "to": "ME-Desktop",
            }
            label = "key={0}:port={1}".format(key_index, candidate_port)
            try:
                encrypted_key = public_key.encrypt(key, padding.PKCS1v15())
                request = urllib.request.Request(
                    "http://127.0.0.1:{0}{1}".format(candidate_port, _JOYME_LOCAL_PATH),
                    data=_joyme_encrypt_payload(payload, key),
                    headers={
                        "Content-Type": "application/json",
                        "X-AES-Key": base64.b64encode(encrypted_key).decode("ascii"),
                    },
                    method="POST",
                )
                response = opener.open(request, timeout=1.5)
                status = response.getcode()
                if status != 200:
                    failures.append("{0}:http={1}".format(label, status))
                    continue
                raw = response.read(_JOYME_LOCAL_RESPONSE_LIMIT + 1)
                if len(raw) > _JOYME_LOCAL_RESPONSE_LIMIT:
                    failures.append(label + ":oversize")
                    continue
                outer = json.loads(raw.decode("utf-8"))
                if not isinstance(outer, dict):
                    failures.append(label + ":invalid-json")
                    continue
                code = outer.get("code")
                if code != 0:
                    safe_code = code if isinstance(code, int) else "invalid"
                    failures.append("{0}:code={1}".format(label, safe_code))
                    continue
                decoded = _joyme_decrypt_payload(outer.get("data"), key)
                return decoded, candidate_port
            except urllib.error.HTTPError as exc:
                failures.append("{0}:http={1}".format(label, exc.code))
            except (urllib.error.URLError, TimeoutError, OSError):
                failures.append(label + ":network")
            except (UnicodeError, ValueError, TypeError, json.JSONDecodeError):
                failures.append(label + ":invalid-response")
            except JoyMELocalServiceError:
                failures.append(label + ":decrypt")
            except Exception:
                failures.append(label + ":protocol")
    raise JoyMELocalServiceError(
        "JoyME 本地登录服务调用失败（method={0}; {1}）".format(method, ", ".join(failures))
    )


def _connect_cookie_db(db_path: Path) -> sqlite3.Connection:
    """只读打开 Cookie 库，并在需要时复制数据库及 WAL 后读取。

    Windows 上 JoyME(Electron/Chromium)常以独占共享模式持有 Cookies 库，
    连只读打开都会在 CreateFile 层被系统拒绝。此时复用 JoyME 已打开的文件
    句柄生成只读快照；不退出、不暂停客户端，之后继续走与可读数据库相同的
    DPAPI/AES-GCM 解密流程。macOS/Linux 不进入该分支。
    普通只读连接会读取 WAL 中的最新提交；不能用 ``immutable=1``，否则可能
    静默漏掉尚未 checkpoint 的登录 Cookie。POSIX(mac/Linux)通常不会走回退。
    """
    key = str(db_path.resolve())
    if key in _CDB_CACHED:
        return _CDB_CACHED[key]
    if key in _LOCKED_COOKIE_PATHS:
        raise CookieDatabaseLockedError(key)
    resolved = db_path.resolve()
    if platform.system() == "Windows":
        # Python's plain file open surfaces Chromium's Win32 sharing violation
        # immediately.  SQLite may otherwise spend its full busy timeout before
        # reporting the same exclusive lock, making profile discovery feel hung.
        try:
            with open(resolved, "rb"):
                pass
        except OSError as exc:
            if _windows_sharing_violation(exc):
                try:
                    conn = _connect_via_windows_handle_snapshot(resolved)
                except WindowsCookieSnapshotError as snapshot_error:
                    _LOCKED_COOKIE_PATHS.add(key)
                    raise CookieDatabaseLockedError(key) from snapshot_error
                _CDB_CACHED[key] = conn
                return conn
            raise
    try:
        timeout = 0.2 if platform.system() == "Windows" else 5.0
        conn = sqlite3.connect(resolved.as_uri() + "?mode=ro", uri=True, timeout=timeout)
        # URI 连接是惰性的，主动读一次以在此处暴露 Windows 层的锁/共享冲突
        conn.execute("SELECT count(*) FROM sqlite_master")
    except sqlite3.OperationalError:
        conn = _connect_via_copy(resolved)
    _CDB_CACHED[key] = conn
    return conn


def _connect_via_copy(resolved: Path) -> sqlite3.Connection:
    """把 Cookies(含 -wal/-shm) 复制到临时目录后只读打开副本。"""
    tmp_dir = Path(tempfile.mkdtemp(prefix="jdme_ck_"))
    _TMP_COPIES.append(tmp_dir)
    tmp_db = tmp_dir / resolved.name
    try:
        shutil.copy2(resolved, tmp_db)
    except OSError as exc:
        if _windows_sharing_violation(exc):
            try:
                return _connect_via_windows_handle_snapshot(resolved)
            except WindowsCookieSnapshotError as snapshot_error:
                _LOCKED_COOKIE_PATHS.add(str(resolved))
                raise CookieDatabaseLockedError(str(resolved)) from snapshot_error
        raise
    for suffix in ("-wal", "-shm", "-journal"):
        side = resolved.parent / (resolved.name + suffix)
        if side.exists():
            try:
                shutil.copy2(side, tmp_dir / (resolved.name + suffix))
            except OSError as exc:
                if _windows_sharing_violation(exc):
                    try:
                        return _connect_via_windows_handle_snapshot(resolved)
                    except WindowsCookieSnapshotError as snapshot_error:
                        _LOCKED_COOKIE_PATHS.add(str(resolved))
                        raise CookieDatabaseLockedError(str(resolved)) from snapshot_error
                raise
    return sqlite3.connect(tmp_db.as_uri() + "?mode=ro", uri=True)


def _connect_via_windows_handle_snapshot(resolved: Path) -> sqlite3.Connection:
    """从运行中 JoyME 的已有句柄复制 Cookies 及日志，再打开本地只读副本。"""
    if platform.system() != "Windows":
        raise WindowsCookieSnapshotError("运行中 Cookie 快照仅支持 Windows")

    last_error = None
    for _attempt in range(3):
        tmp_dir = Path(tempfile.mkdtemp(prefix="jdme_live_ck_"))
        _TMP_COPIES.append(tmp_dir)
        sources = [resolved]
        for suffix in ("-wal", "-shm", "-journal"):
            side = resolved.parent / (resolved.name + suffix)
            if side.exists():
                sources.append(side)

        copied = {}
        locked = []
        try:
            for source in sources:
                try:
                    if source.stat().st_size > _WINDOWS_COOKIE_SNAPSHOT_LIMIT:
                        raise WindowsCookieSnapshotError("Cookie 快照文件大小异常")
                    copied[str(source.resolve())] = source.read_bytes()
                except FileNotFoundError:
                    if source == resolved:
                        raise WindowsCookieSnapshotError("Cookie 数据库已不存在")
                except OSError as error:
                    if _windows_sharing_violation(error):
                        locked.append(source)
                    else:
                        raise WindowsCookieSnapshotError("读取 Cookie 快照文件失败") from error

            if locked:
                copied.update(_windows_read_files_from_joyme_handles(locked))

            for source in sources:
                source_key = str(source.resolve())
                if source_key in copied:
                    (tmp_dir / source.name).write_bytes(copied[source_key])

            tmp_db = tmp_dir / resolved.name
            conn = sqlite3.connect(tmp_db.as_uri() + "?mode=ro", uri=True, timeout=1.0)
            try:
                check = conn.execute("PRAGMA quick_check").fetchone()
                if not check or check[0] != "ok":
                    raise sqlite3.DatabaseError("invalid Cookie snapshot")
            except sqlite3.Error:
                conn.close()
                raise
            return conn
        except (OSError, sqlite3.Error, WindowsCookieSnapshotError) as error:
            last_error = error
            continue

    raise WindowsCookieSnapshotError("运行中 JoyME Cookie 快照校验失败") from last_error


@atexit.register
def _cleanup_tmp_copies() -> None:
    for connection in _CDB_CACHED.values():
        try:
            connection.close()
        except sqlite3.Error:
            pass
    _CDB_CACHED.clear()
    for d in _TMP_COPIES:
        shutil.rmtree(d, ignore_errors=True)


# ══ 平台检测 ══════════════════════════════════════════

def _is_wsl() -> bool:
    if platform.system() != "Linux":
        return False
    return bool(
        Path("/mnt/c/Windows").exists()
        or Path("/mnt/c/Users").exists()
        or "microsoft" in platform.uname().release.lower()
    )


def _get_app_data_roots() -> List[Path]:
    """获取当前平台可能存放 Electron 应用数据的根目录"""
    home, roots = Path.home(), []
    sysname = platform.system()

    if sysname == "Darwin":
        roots.append(home / "Library" / "Application Support")
    elif sysname == "Windows":
        for var in ("APPDATA", "LOCALAPPDATA"):
            if v := os.environ.get(var):
                roots.append(Path(v))
        roots.extend([home / "AppData" / "Roaming", home / "AppData" / "Local"])
    elif _is_wsl():
        # WSL：扫描 /mnt/{A-Z}/Users/*/AppData
        for mnt in sorted(Path("/mnt").glob("*")):
            users = mnt / "Users"
            if not users.is_dir():
                continue
            try:
                for user_dir in users.iterdir():
                    if not user_dir.is_dir():
                        continue
                    for sub in ("Roaming", "Local"):
                        if (p := user_dir / "AppData" / sub).is_dir():
                            roots.append(p)
            except (PermissionError, OSError):
                continue
        roots.append(home / ".config")
    else:
        roots.append(home / ".config")
        if xdg := os.environ.get("XDG_CONFIG_HOME"):
            roots.append(Path(xdg))

    seen = set()
    return [r for r in roots if r and str(r) not in seen and seen.add(str(r)) is None and _safe_exists(r)]


# ══ Cookie 数据库发现 ════════════════════════════════

def _db_has_jd_cookies(db_path: Path, require_key: bool = True) -> bool:
    """检测 Cookie 库是否含京东相关 Cookie"""
    try:
        cur = _connect_cookie_db(db_path).cursor()
        if require_key:
            ph = ",".join("?" * len(KEY_COOKIE_NAMES))
            cur.execute(f"SELECT COUNT(*) FROM cookies WHERE name IN ({ph}) AND host_key LIKE '%jd.com%'",
                        list(KEY_COOKIE_NAMES))
        else:
            cur.execute("SELECT COUNT(*) FROM cookies WHERE host_key LIKE '%jd.com%'")
        return cur.fetchone()[0] > 0
    except CookieDatabaseLockedError:
        raise
    except Exception:
        return False


def _known_cookie_paths(root: Path, app: str) -> List[Path]:
    """列出应用的主库和多 Profile Cookie 库，不使用递归全盘扫描。"""
    app_root = root / app
    containers = [app_root]
    # JoyME 8.10+ on Windows moved Chromium data below "User Data" while
    # macOS keeps the historical JoyME/<profile> layout.  Supporting both
    # layouts here is additive and leaves the Darwin path semantics intact.
    user_data = app_root / "User Data"
    if app.lower() == "joyme" and _safe_exists(user_data):
        containers.append(user_data)

    paths = []
    if app.lower() == "joyme" and _safe_exists(app_root):
        for container in containers:
            paths.extend(container / sub for sub in _COOKIE_SUB_PATHS)
            try:
                for profile in container.iterdir():
                    if not profile.is_dir() or profile.name in {"Snapshots", "Crashpad"}:
                        continue
                    paths.extend(profile / sub for sub in _COOKIE_SUB_PATHS)
            except (PermissionError, OSError):
                pass
    else:
        paths.extend(app_root / sub for sub in _COOKIE_SUB_PATHS)

    unique = {}
    for path in paths:
        unique.setdefault(str(path), path)
    return list(unique.values())


def _find_associated_local_state(db_path: Path) -> Optional[Path]:
    """Find the Local State that owns a Chromium profile/Cookie database."""
    current = db_path.parent
    for _ in range(6):
        candidate = current / "Local State"
        if _safe_exists(candidate) and candidate.is_file():
            return candidate
        if current.parent == current:
            break
        current = current.parent
    return None


def _active_profile_score(db_path: Path) -> int:
    """Prefer the active named profile from its owning Local State."""
    if platform.system() != "Windows":
        return 0
    state_path = _find_associated_local_state(db_path)
    if state_path is None:
        return 0
    try:
        state = json.loads(state_path.read_text(encoding="utf-8-sig"))
        relative = db_path.resolve().relative_to(state_path.parent.resolve())
        profile_name = relative.parts[0] if len(relative.parts) >= 2 else ""
        profile = state.get("profile", {})
        active = set(profile.get("last_active_profiles", []) or [])
        if profile.get("last_used"):
            active.add(profile["last_used"])
        return int(profile_name in active)
    except (OSError, ValueError, json.JSONDecodeError):
        return 0


def _cookie_db_score(db_path: Path) -> Tuple[int, int, int, int, int, int]:
    """按有效登录 Cookie、最近访问时间和文件活跃度选择当前京ME库。"""
    direct_names = ("sso.jd.com", "ssa.global.ticket")
    try:
        conn = _connect_cookie_db(db_path)
        placeholders = ",".join("?" * len(KEY_COOKIE_NAMES))
        row = conn.execute(
            f"SELECT "
            f"SUM(CASE WHEN name IN (?, ?) THEN 1 ELSE 0 END), "
            f"MAX(CASE WHEN name IN ({placeholders}) THEN last_access_utc ELSE 0 END) "
            f"FROM cookies WHERE host_key LIKE '%jd.com%'",
            [*direct_names, *KEY_COOKIE_NAMES],
        ).fetchone()
        direct_count = int(row[0] or 0)
        last_access = int(row[1] or 0)
    except Exception:
        direct_count, last_access = 0, 0
    parts_lower = {part.lower() for part in db_path.parts}
    modern_windows = int(platform.system() == "Windows" and "joyme" in parts_lower and "user data" in parts_lower)
    active_profile = _active_profile_score(db_path)
    live_profile = int("Snapshots" not in db_path.parts)
    try:
        mtime = int(db_path.stat().st_mtime_ns)
    except OSError:
        mtime = 0
    return modern_windows, active_profile, live_profile, last_access, mtime, direct_count


def _wsl_quick_paths() -> List[Path]:
    """WSL 下快速扫描可能的 Cookie 路径（不依赖环境变量）。用 _safe_exists 防 PermissionError。"""
    paths = []
    c_users = Path("/mnt/c/Users")
    if not _safe_exists(c_users):
        return paths
    try:
        for user_dir in c_users.iterdir():
            if not user_dir.is_dir():
                continue
            for base in (user_dir / "AppData" / "Roaming", user_dir / "AppData" / "Local"):
                if not _safe_exists(base):
                    continue
                for app in _KNOWN_APP_DIRS:
                    for p in _known_cookie_paths(base, app):
                        if _safe_exists(p):
                            paths.append(p)
    except (PermissionError, OSError):
        pass
    return paths


def find_jdme_cookie_db() -> Optional[Path]:
    """自动发现京ME Cookie 数据库路径"""
    candidates = []

    def consider(path: Path, allow_locked: bool = False) -> None:
        if not (_safe_exists(path) and path.is_file()):
            return
        try:
            if _db_has_jd_cookies(path, require_key=False):
                candidates.append(path)
        except CookieDatabaseLockedError:
            # JoyME 8.10+ on Windows keeps the active Cookie DB exclusively
            # locked.  Retain that candidate so callers report the real
            # condition instead of silently selecting stale legacy ME data.
            if allow_locked:
                candidates.append(path)

    # 阶段 0：WSL 快速路径
    if _is_wsl():
        for p in _wsl_quick_paths():
            consider(p)

    # 阶段 1：Windows 标准路径
    if platform.system() == "Windows":
        if appdata := os.environ.get("APPDATA"):
            for app in _KNOWN_APP_DIRS:
                for p in _known_cookie_paths(Path(appdata), app):
                    consider(p, allow_locked=app.lower() == "joyme")

    # 阶段 2：全盘扫描
    roots = _get_app_data_roots()
    for root in roots:
        for app in _KNOWN_APP_DIRS:
            for p in _known_cookie_paths(root, app):
                consider(p, allow_locked=platform.system() == "Windows" and app.lower() == "joyme")

    # 兼容未知应用目录名
    for root in roots:
        if not root.is_dir():
            continue
        try:
            for app_dir in root.iterdir():
                if not app_dir.is_dir():
                    continue
                for sub in _COOKIE_SUB_PATHS:
                    p = app_dir / sub
                    consider(p)
        except (PermissionError, OSError):
            continue

    unique = {str(path.resolve()): path for path in candidates}
    return max(unique.values(), key=_cookie_db_score) if unique else None


# ══ Cookie 加密/解密 ══════════════════════════════════

def get_encryption_key(db_path: Optional[Path] = None) -> Optional[bytes]:
    """获取 Chromium Cookie 加密密钥（各平台）"""
    sysname = platform.system()
    try:
        if sysname == "Darwin":
            return _get_keychain_key()
        if sysname == "Windows":
            return _get_dpapi_key(db_path)
        return _get_linux_key()
    except Exception:
        return None


def _get_keychain_key() -> Optional[bytes]:
    for svc in ["JoyME Safe Storage", "ME Safe Storage", "JDME Safe Storage", "Chromium Safe Storage"]:
        try:
            r = subprocess.run(["security", "find-generic-password", "-s", svc, "-w"],
                               capture_output=True, text=True, timeout=5)
            if r.returncode == 0 and r.stdout.strip():
                return hashlib.pbkdf2_hmac("sha1", r.stdout.strip().encode(), b"saltysalt", 1003, 16)
        except (subprocess.TimeoutExpired, subprocess.SubprocessError):
            continue
    return None


def _get_dpapi_key(db_path: Optional[Path] = None) -> Optional[bytes]:
    for ls in _find_local_state_files(db_path):
        try:
            with open(ls, "r", encoding="utf-8-sig") as f:
                ek = json.load(f).get("os_crypt", {}).get("encrypted_key", "")
            if not ek:
                continue
            raw = base64.b64decode(ek)
            if raw[:5] == b"DPAPI":
                raw = raw[5:]
            if key := _dpapi_decrypt(raw):
                return key
        except (OSError, UnicodeError, ValueError, json.JSONDecodeError):
            continue
    return None


def _dpapi_decrypt(data: bytes) -> Optional[bytes]:
    import ctypes, ctypes.wintypes
    class D(ctypes.Structure):
        _fields_ = [("cb", ctypes.wintypes.DWORD), ("pb", ctypes.POINTER(ctypes.c_ubyte))]
    source = (ctypes.c_ubyte * len(data)).from_buffer_copy(data)
    inp = D(len(data), ctypes.cast(source, ctypes.POINTER(ctypes.c_ubyte)))
    out = D()
    try:
        crypt_unprotect = ctypes.windll.crypt32.CryptUnprotectData
        crypt_unprotect.argtypes = [ctypes.POINTER(D), ctypes.c_void_p, ctypes.c_void_p,
                                    ctypes.c_void_p, ctypes.c_void_p, ctypes.wintypes.DWORD,
                                    ctypes.POINTER(D)]
        crypt_unprotect.restype = ctypes.wintypes.BOOL
        ok = crypt_unprotect(ctypes.byref(inp), None, None, None, None, 0, ctypes.byref(out))
        if ok:
            return ctypes.string_at(out.pb, out.cb)
    except Exception:
        pass
    finally:
        if out.pb:
            local_free = ctypes.windll.kernel32.LocalFree
            local_free.argtypes = [ctypes.c_void_p]
            local_free.restype = ctypes.c_void_p
            local_free(ctypes.cast(out.pb, ctypes.c_void_p))
    return None


def _get_linux_key() -> Optional[bytes]:
    return hashlib.pbkdf2_hmac("sha1", b"peanuts", b"saltysalt", 1, 16)


def _find_local_state_files(db_path: Optional[Path] = None) -> List[Path]:
    files = []
    if db_path is not None:
        associated = _find_associated_local_state(Path(db_path))
        # A Chromium AES key only belongs to the User Data tree that owns the
        # selected Cookie DB.  Falling through to another Electron app's
        # Local State can produce a valid DPAPI result for the wrong key.
        return [associated] if associated is not None else []
    for root in _get_app_data_roots():
        try:
            for d in root.iterdir():
                if not d.is_dir():
                    continue
                for f in (d / "Local State", d / "User Data" / "Local State"):
                    if f.exists():
                        files.append(f)
        except (PermissionError, OSError):
            continue
    unique = {}
    for path in files:
        unique.setdefault(str(path.resolve()), path)
    return list(unique.values())


def _needs_key(db_path: Path) -> bool:
    try:
        cur = _connect_cookie_db(db_path).cursor()
        cur.execute(
            "SELECT COUNT(*) FROM cookies WHERE host_key LIKE '%jd.com%' "
            "AND encrypted_value IS NOT NULL AND length(encrypted_value) > 0 "
            "AND (value IS NULL OR value = '')"
        )
        return cur.fetchone()[0] > 0
    except CookieDatabaseLockedError:
        raise
    except Exception:
        return False


def _strip_cookie_host_digest(value: bytes, host: str) -> bytes:
    """Chromium Cookie DB v24+ 在明文前附加 SHA256(host_key)。"""
    if host:
        digest = hashlib.sha256(host.encode("utf-8")).digest()
        if value.startswith(digest):
            return value[len(digest):]
    return value


def decrypt_value(enc_val: bytes, key: Optional[bytes], host: str = "") -> Optional[str]:
    if not enc_val:
        return None
    prefix = next((item for item in CHROMIUM_COOKIE_PREFIXES if enc_val.startswith(item)), None)
    if prefix is None:
        try:
            return enc_val.decode("utf-8")
        except UnicodeDecodeError:
            return None
    if not key:
        return None

    payload = enc_val[len(prefix):]
    try:
        if platform.system() == "Windows":
            from cryptography.hazmat.primitives.ciphers.aead import AESGCM
            plain = AESGCM(key).decrypt(payload[:12], payload[12:], None)
        else:
            from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
            decryptor = Cipher(algorithms.AES(key), modes.CBC(b" " * 16)).decryptor()
            padded = decryptor.update(payload) + decryptor.finalize()
            padding = padded[-1]
            if padding < 1 or padding > 16 or padded[-padding:] != bytes([padding]) * padding:
                return None
            plain = padded[:-padding]
        return _strip_cookie_host_digest(plain, host).decode("utf-8")
    except ImportError:
        print("提示: 缺 cryptography，pip install cryptography", file=sys.stderr)
    except Exception:
        pass
    return None


def extract_cookies(db_path: Path, key: Optional[bytes]) -> Dict:
    cookies = {}
    try:
        cur = _connect_cookie_db(db_path).cursor()
        cur.execute("SELECT name, value, encrypted_value, host_key, path, "
                    "is_secure, is_httponly, expires_utc, last_access_utc FROM cookies "
                    "WHERE host_key LIKE '%jd.com%' OR host_key LIKE '%jdcloud%'")
        for name, plain, enc, host, path, secure, httponly, expires, last_access in cur.fetchall():
            if value := (plain or decrypt_value(enc, key, host) or ""):
                candidate = {
                    "value": value,
                    "domain": host,
                    "path": path,
                    "secure": bool(secure),
                    "httponly": bool(httponly),
                    "expires_utc": int(expires or 0),
                    "last_access_utc": int(last_access or 0),
                }
                current = cookies.get(name)
                if current is None or _cookie_candidate_score(candidate) > _cookie_candidate_score(current):
                    cookies[name] = candidate
    except sqlite3.OperationalError as e:
        print(f"Error: SQLite 查询失败: {e}", file=sys.stderr)
    return cookies


def _load_auth_cookies(db_path: Path) -> Dict:
    """读取落盘 Cookie；锁定的 Windows 库由连接层透明创建只读句柄快照。"""
    key = get_encryption_key(db_path) if _needs_key(db_path) else None
    return extract_cookies(db_path, key)


def _cookie_candidate_score(cookie: Dict) -> Tuple[int, int, int]:
    domain = cookie.get("domain", "")
    broad_jd_domain = int(domain in (".jd.com", "jd.com"))
    return broad_jd_domain, int(cookie.get("last_access_utc", 0)), len(domain)


def extract_device_info(db_path: Path) -> Dict:
    info = {"deviceAccountName": os.environ.get("USER", os.environ.get("USERNAME", ""))}
    d = Path(db_path).parent
    for _ in range(4):
        if (d / "global.json").exists():
            try:
                with open(d / "global.json", "r", encoding="utf-8-sig") as stream:
                    device_id = json.load(stream).get("DeviceId", "")
                if device_id:
                    info["uuid"] = device_id
            except (OSError, UnicodeError, json.JSONDecodeError):
                pass
        if (d / "login.json").exists():
            try:
                with open(d / "login.json", "r", encoding="utf-8-sig") as stream:
                    eid = json.load(stream).get("KEY_RISK_JS_EID", "")
                if eid:
                    info["eid"] = eid
            except (OSError, UnicodeError, json.JSONDecodeError):
                pass
        if (d / "Local State").exists():
            try:
                with open(d / "Local State", "r", encoding="utf-8-sig") as stream:
                    state = json.load(stream)
                eid = state.get("joyme.login.eid", "")
                if not eid and isinstance(state.get("joyme"), dict):
                    login = state["joyme"].get("login", {})
                    if isinstance(login, dict):
                        eid = login.get("eid", "")
                if eid and not info.get("eid"):
                    info["eid"] = eid
                old_device_id = state.get("old_device_id", "")
                if old_device_id and not info.get("uuid"):
                    info["uuid"] = old_device_id
            except (OSError, UnicodeError, json.JSONDecodeError):
                pass
        if d.parent == d:
            break
        d = d.parent
    return info


# ══ HTTP 请求 ═══════════════════════════════════════

def http_request(
    url: str,
    method: str = "GET",
    data: Optional[bytes] = None,
    headers: Optional[Dict] = None,
    cookies: Dict = None,
    timeout: int = 30,
    allow_redirects: bool = True,
) -> Tuple[int, Dict[str, str], str]:
    """
    支持手动跟随重定向链的 HTTP 请求。
    返回 (status_code, headers_dict, body_text)
    headers 字典额外包含 "_setcookie" 键（list），收集所有重定向中的 Set-Cookie。
    """
    ctx = ssl.create_default_context()

    class _NoRedir(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **kw):
            return None

    opener = urllib.request.build_opener(_NoRedir, urllib.request.HTTPSHandler(context=ctx))

    if isinstance(data, str):
        data = data.encode("utf-8")

    def _mk_headers(h) -> Dict:
        out = dict(h or {})
        if cookies:
            if isinstance(cookies, dict):
                out["Cookie"] = "; ".join(f"{k}={v}" for k, v in cookies.items())
            else:
                out["Cookie"] = str(cookies)
        return out

    cur_url, cur_method, redir_cnt = url, method, 0
    all_setcookie = []

    while True:
        req = urllib.request.Request(
            cur_url,
            data=data if redir_cnt == 0 else b"",
            headers=_mk_headers(headers if redir_cnt == 0 else None),
            method=cur_method,
        )
        try:
            resp = opener.open(req, timeout=timeout)
            for sc in (resp.headers.get_all("Set-Cookie") or []):
                all_setcookie.append(sc)
            return resp.status, {"_setcookie": all_setcookie}, _decode_body(resp.read(), resp.headers)
        except urllib.error.HTTPError as e:
            body = _decode_body(e.read(), e.headers) if e.fp else ""
            for sc in (e.headers.get_all("Set-Cookie") or []):
                all_setcookie.append(sc)

            if allow_redirects and e.code in (301, 302, 303, 307, 308) and redir_cnt < 10:
                loc = e.headers.get("Location", "")
                if loc:
                    redir_cnt += 1
                    cur_url = urllib.parse.urljoin(cur_url, loc)
                    if e.code in (302, 303):
                        cur_method = "GET"
                    headers = None  # 清除自定义 headers，跟随浏览器行为
                    cookies = None  # 让 urllib 自动管理 CookieJar 不太可行，这里简单处理
                    continue
            return e.code, {"_setcookie": all_setcookie}, body


def _decode_body(raw: bytes, headers=None) -> str:
    if not raw:
        return ""
    charset = None
    if headers:
        ct = (headers.get("Content-Type", "") if hasattr(headers, "get") else "") or ""
        if "charset=" in ct.lower():
            charset = ct.lower().split("charset=")[1].split(";")[0].strip().strip("'\"")
    for enc in ([charset] if charset else []) + ["utf-8", "gb18030", "gbk", "utf-8"]:
        try:
            return raw.decode(enc)
        except (UnicodeDecodeError, LookupError):
            continue
    return raw.decode("utf-8", errors="replace")


# ══ SSO 登录流程 ════════════════════════════════════

def _get_os_info() -> Tuple[str, str]:
    """返回 (client_val, brand)。"""
    sysname = platform.system()
    if sysname in _OS_MAP:
        _, client, brand = _OS_MAP[sysname]
    else:
        _, client, brand = _LINUX_OS
    return client, brand


def perform_sso_login(cookies: Dict, device: Dict, debug: bool = False) -> Dict:
    """
    完整 SSO 流程：me_token → eopen.getCode → SSA → sso.jd.com

    带自动重试（MAX_SSO_RETRIES 次）。
    """
    me_token = cookies.get("me_token", {}).get("value", "")
    if not me_token:
        print("Error: 未找到可用的京ME认证信息，请登录京ME", file=sys.stderr)
        return {}

    ua = _build_desktop_ua()
    jdsec = cookies.get("jdsec_client_info", {}).get("value", "")

    for attempt in range(1 + MAX_SSO_RETRIES):
        try:
            # ── Step 1: eopen.getCode ──
            auth_code = _eopen_get_code(cookies, device, ua)
            if not auth_code:
                raise RuntimeError("未获取到京ME授权码")

            if debug:
                print("[SSO] Step 1: eopen.getCode OK", file=sys.stderr)

            # ── Step 2: OIDC authorize ──
            state = uuid.uuid4().hex[:43] + "="
            nonce = uuid.uuid4().hex[:43] + "="
            redirect_uri = "http%3A%2F%2Fkaoqin.jd.com%2F"
            client_id = "kaoqin.jd.com"

            oidc_url = (
                f"https://ssa.jd.com/oidc/authorize?"
                f"oauth2ParamPrefixPolicy=Default&scope=openid&response_type=code"
                f"&redirect_uri={redirect_uri}&state={state}&nonce={nonce}"
                f"&client_id={client_id}&hideUriCodeAndState=display"
            )

            _, h2, _ = http_request(
                oidc_url,
                headers={"Cookie": f"jdsec_client_info={jdsec}" if jdsec else "", "User-Agent": ua},
                timeout=30, allow_redirects=False,
            )
            ssa_cookies = _cookies_from_setcookie(h2.get("_setcookie", []))
            redirect_b64 = ""
            for sc in h2.get("_setcookie", []):
                if "redirect_uri=" in sc:
                    redirect_b64 = sc.split("redirect_uri=")[1].split("&")[0]

            if debug:
                print(f"[SSO] Step 2: OIDC authorize OK (ssa cookies: {list(ssa_cookies.keys())})", file=sys.stderr)

            # ── Step 3: SSA login page ──
            login_url = f"https://ssa.jd.com/sso/login?redirect_uri={redirect_b64}" if redirect_b64 else "https://ssa.jd.com/sso/login"
            _, h3, _ = http_request(
                login_url,
                headers={
                    "Cookie": f"jdsec_client_info={jdsec}; {'; '.join(f'{k}={v}' for k,v in ssa_cookies.items())}" if jdsec else f"{'; '.join(f'{k}={v}' for k,v in ssa_cookies.items())}",
                    "User-Agent": ua,
                },
                timeout=30, allow_redirects=False,
            )
            for k, v in _cookies_from_setcookie(h3.get("_setcookie", [])).items():
                ssa_cookies[k] = v

            if debug:
                print(f"[SSO] Step 3: SSO login page OK", file=sys.stderr)

            # ── Step 4: jdmeUnionLogin ──
            union_url = f"https://ssa.jd.com/sso/jdmeUnionLogin?redirect_uri={redirect_b64}"
            form2 = f"jme_auth_code={auth_code}&name=sL5qtKu71X8H25ysaaHB&source=ssa".encode()

            _, h4, body4 = http_request(
                union_url, method="POST", data=form2,
                headers={
                    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
                    "User-Agent": ua, "Origin": "https://ssa.jd.com",
                    "Referer": "https://ssa.jd.com/sso/login",
                },
                cookies={**({"jdsec_client_info": jdsec} if jdsec else {}), **ssa_cookies},
                timeout=30,
            )
            sso_tickets = _cookies_from_setcookie(h4.get("_setcookie", []))

            login_msg = ""
            try:
                r4 = json.loads(body4.strip())
                login_msg = r4.get("REQ_MSG", "")
            except (json.JSONDecodeError, TypeError):
                pass

            if debug:
                print(f"[SSO] Step 4: jdmeUnionLogin OK (tickets: {list(sso_tickets.keys())}, msg: {login_msg})",
                      file=sys.stderr)

            if "sso.jd.com" in sso_tickets:
                return sso_tickets

            print(f"[SSO] 第 {attempt+1} 次尝试未获取 sso.jd.com，重试中...", file=sys.stderr)
            _time.sleep(2)

        except Exception as e:
            print(f"[SSO] 第 {attempt+1} 次尝试异常: {e}", file=sys.stderr)
            if attempt < MAX_SSO_RETRIES:
                _time.sleep(2)

    return {}


def _cookies_from_setcookie(setcookie_list: List[str]) -> Dict[str, str]:
    """从 Set-Cookie 列表解析 key=value"""
    out = {}
    for item in setcookie_list:
        if "=" in item:
            name = item.split(";")[0].strip()
            k, _, v = name.partition("=")
            if k:
                out[k] = v
    return out


# ══ 本机 Chrome/Edge 现成 sso.jd.com（JoyME 失败后的静默旁路）══

_BROWSER_PROFILE_NAMES = ("Default", "Profile 1", "Profile 2")
_BROWSER_COOKIE_REL = ("Network/Cookies", "Cookies")
_BROWSER_SPECS = (
    # label, mac Application Support 相对路径, Windows LocalAppData 相对 User Data, Keychain
    ("Chrome", Path("Google") / "Chrome", Path("Google") / "Chrome" / "User Data",
     "Chrome Safe Storage", "Chrome"),
    ("Edge", Path("Microsoft Edge"), Path("Microsoft") / "Edge" / "User Data",
     "Microsoft Edge Safe Storage", "Microsoft Edge"),
)
_BROWSER_ERP_TRIES = 2


def _browser_fallback_supported() -> bool:
    return platform.system() in ("Darwin", "Windows") or _is_wsl()


def _windows_localapp_dirs() -> List[Path]:
    roots: List[Path] = []
    if platform.system() == "Windows":
        local = os.environ.get("LOCALAPPDATA")
        if local:
            roots.append(Path(local))
        roots.append(Path.home() / "AppData" / "Local")
    elif _is_wsl():
        mnt = Path("/mnt")
        if mnt.is_dir():
            try:
                for drive in sorted(mnt.iterdir()):
                    users = drive / "Users"
                    if not users.is_dir():
                        continue
                    for user_dir in users.iterdir():
                        local = user_dir / "AppData" / "Local"
                        if local.is_dir():
                            roots.append(local)
            except (PermissionError, OSError):
                pass
    unique: Dict[str, Path] = {}
    for root in roots:
        try:
            unique.setdefault(str(root.resolve()), root)
        except OSError:
            unique.setdefault(str(root), root)
    return list(unique.values())


def _browser_user_data_dirs() -> List[Tuple[str, Path, str, str]]:
    """(浏览器名, User Data / 配置根目录, Keychain service, Keychain account)。"""
    found: List[Tuple[str, Path, str, str]] = []
    sysname = platform.system()
    if sysname == "Darwin":
        support = Path.home() / "Library" / "Application Support"
        for label, mac_rel, _win_rel, svc, acct in _BROWSER_SPECS:
            root = support / mac_rel
            if _safe_exists(root) and root.is_dir():
                found.append((label, root, svc, acct))
        return found
    for local in _windows_localapp_dirs():
        for label, _mac_rel, win_rel, svc, acct in _BROWSER_SPECS:
            root = local / win_rel
            if _safe_exists(root) and root.is_dir():
                found.append((label, root, svc, acct))
    return found


def _browser_cookie_db_candidates() -> List[Tuple[str, Path, str, str]]:
    """有界扫描：Chrome/Edge 的 Default + Profile 1/2，Network/Cookies 优先。"""
    out: List[Tuple[str, Path, str, str]] = []
    seen = set()
    for label, root, svc, acct in _browser_user_data_dirs():
        for profile in _BROWSER_PROFILE_NAMES:
            for rel in _BROWSER_COOKIE_REL:
                db = root / profile / rel
                if not (_safe_exists(db) and db.is_file()):
                    continue
                try:
                    key = str(db.resolve())
                except OSError:
                    key = str(db)
                if key in seen:
                    continue
                seen.add(key)
                out.append((label, db, svc, acct))
    return out


def _get_browser_keychain_key(service: str, account: str) -> Optional[bytes]:
    for args in (
        ["security", "find-generic-password", "-w", "-s", service, "-a", account],
        ["security", "find-generic-password", "-w", "-s", service],
    ):
        try:
            r = subprocess.run(args, capture_output=True, text=True, timeout=5)
            if r.returncode == 0 and r.stdout.strip():
                return hashlib.pbkdf2_hmac("sha1", r.stdout.strip().encode(), b"saltysalt", 1003, 16)
        except (subprocess.TimeoutExpired, subprocess.SubprocessError, OSError):
            continue
    return None


def _get_browser_encryption_key(db_path: Path, service: str, account: str) -> Optional[bytes]:
    sysname = platform.system()
    try:
        if sysname == "Darwin":
            return _get_browser_keychain_key(service, account)
        if sysname == "Windows":
            return _get_dpapi_key(db_path)
    except Exception:
        return None
    return None


def _connect_browser_cookie_db(db_path: Path) -> Optional[sqlite3.Connection]:
    """只拷库再读。不用 JoyME 进程句柄，锁库/拒绝访问则当作没有这条旁路。"""
    try:
        resolved = db_path.resolve()
    except OSError:
        return None
    tmp_dir = Path(tempfile.mkdtemp(prefix="jd_browser_ck_"))
    _TMP_COPIES.append(tmp_dir)
    tmp_db = tmp_dir / resolved.name
    try:
        shutil.copy2(resolved, tmp_db)
    except OSError:
        return None
    for suffix in ("-wal", "-shm", "-journal"):
        side = resolved.parent / (resolved.name + suffix)
        if side.exists():
            try:
                shutil.copy2(side, tmp_dir / (resolved.name + suffix))
            except OSError:
                pass
    try:
        conn = sqlite3.connect(tmp_db.as_uri() + "?mode=ro", uri=True)
        conn.execute("SELECT count(*) FROM sqlite_master")
        return conn
    except sqlite3.Error:
        return None


def _sso_values_from_browser_db(db_path: Path, key: Optional[bytes]) -> List[Tuple[int, str]]:
    """返回 [(last_access_utc, sso_value), ...]，v20 与解密失败的行直接跳过。"""
    conn = _connect_browser_cookie_db(db_path)
    if conn is None:
        return []
    rows: List[Tuple[int, str]] = []
    try:
        cur = conn.execute(
            "SELECT value, encrypted_value, host_key, last_access_utc FROM cookies "
            "WHERE name = 'sso.jd.com' AND host_key LIKE '%jd.com%'"
        )
        for plain, enc, host, last_access in cur.fetchall():
            value = (plain or "").strip() if isinstance(plain, str) else ""
            blob = enc if isinstance(enc, (bytes, bytearray)) else b""
            if not value and blob:
                if blob.startswith(b"v20"):
                    continue
                value = (decrypt_value(bytes(blob), key, host or "") or "").strip()
            if value:
                rows.append((int(last_access or 0), value))
    except sqlite3.Error:
        return []
    finally:
        try:
            conn.close()
        except sqlite3.Error:
            pass
    rows.sort(key=lambda item: item[0], reverse=True)
    return rows


def _try_emit_browser_sso(*, debug: bool = False) -> bool:
    """JoyME 失败后：静默读取本机 Chrome/Edge 里现成的 sso.jd.com。

    成功则 ERP 校验、写共享缓存并输出 JSON，返回 True。
    没有票、解不开、v20、钥匙串拒绝、ERP 不过 —— 一律当没发生，返回 False。
    """
    if not _browser_fallback_supported():
        return False
    try:
        candidates = _browser_cookie_db_candidates()
    except Exception:
        return False
    if not candidates:
        if debug:
            print("[DEBG] 本机未发现 Chrome/Edge Cookie 库，跳过浏览器旁路", file=sys.stderr)
        return False

    ranked: List[Tuple[int, str, str]] = []
    seen_values = set()
    for label, db_path, svc, acct in candidates:
        try:
            key = _get_browser_encryption_key(db_path, svc, acct)
            for last_access, value in _sso_values_from_browser_db(db_path, key):
                if value in seen_values:
                    continue
                seen_values.add(value)
                ranked.append((last_access, value, label))
        except Exception:
            continue
    ranked.sort(key=lambda item: item[0], reverse=True)
    if debug:
        print(f"[DEBG] 浏览器旁路候选 sso.jd.com: {len(ranked)} 个", file=sys.stderr)
    if not ranked:
        return False

    for last_access, value, label in ranked[:_BROWSER_ERP_TRIES]:
        try:
            info = query_erp(value)
        except Exception:
            continue
        if not info or not info.get("userCode"):
            continue
        result = {
            "sso.jd.com": value,
            "userCode": info["userCode"],
            "userName": info.get("userName", ""),
            "createTime": _utc_now_str(),
            "source": "browser-cookie",
        }
        write_cache(result)
        print(f"已使用本机 {label} 中现成的 sso.jd.com", file=sys.stderr)
        _emit(result)
        return True
    return False


# ══ ERP 用户信息查询 ════════════════════════════════

def query_erp(sso_jd_val: str) -> Optional[Dict]:
    """Bundled adaptation: validate the same SSO over HTTPS and preserve upstream fields."""
    function = "login.getUserProfile"
    body = urllib.parse.urlencode({
        "body": json.dumps({"jdmeAppId": "ee"}), "cthr": "1", "functionId": function,
        "appid": "joyclaw", "t": str(int(_time.time() * 1000)), "loginType": "7", "uuid": uuid.uuid4().hex,
    }).encode("utf-8")
    try:
        _, _, raw = http_request(
            "https://api.m.jd.com/api?functionId=" + function, method="POST", data=body,
            headers={"Content-Type": "application/x-www-form-urlencoded", "functionId": function,
                     "loginType": "7", "x-team-id": "00046419"},
            cookies={"sso.jd.com": sso_jd_val}, timeout=30)
        result = json.loads(raw)
        user = (result.get("content") or {}).get("teamUserInfo") or {}
        if str(result.get("errorCode")) == "0" and user.get("account"):
            return {"userCode": user["account"], "userName": user.get("realName") or user.get("name", "")}
    except (OSError, ValueError, TypeError, AttributeError):
        pass
    return None


# ══ 缓存管理 ════════════════════════════════════════

def _cache_file() -> Path:
    return Path.home() / ".joyclaw" / "workspace" / "jd-sso-token.json"


def read_cache() -> Optional[Dict]:
    p = _cache_file()
    if p.exists():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            pass
    return None


def write_cache(data: Dict):
    p = _cache_file()
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        p.chmod(0o600)
    except OSError as e:
        print(f"[WARN] 缓存写入失败: {e}", file=sys.stderr)


# ══ URL 模式：兑换任意内部系统专属登录态（ssa.<app>）═══════════

def _normalize_system_url(target_url: str) -> str:
    """Use the deployed HTTP entry for systems whose HTTPS root skips SSA."""
    parsed = urllib.parse.urlparse(target_url)
    if not parsed.scheme:
        target_url = "https://" + target_url.lstrip("/")
        parsed = urllib.parse.urlparse(target_url)
    if parsed.hostname in _HTTP_LOGIN_HOSTS and parsed.scheme == "https":
        netloc = parsed.hostname if parsed.port == 443 else parsed.netloc
        return parsed._replace(scheme="http", netloc=netloc).geturl()
    return target_url

def get_default_version() -> str:
    """从 JoyME 快照目录读取客户端版本，旧版环境回退到兼容值。"""
    system = platform.system()
    if system == "Darwin":
        snapshot_roots = [Path.home() / "Library" / "Application Support" / "JoyME" / "Snapshots"]
    elif system == "Windows":
        local = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
        snapshot_roots = [local / "JoyME" / "User Data" / "Snapshots", local / "JoyME" / "Snapshots"]
    else:
        snapshot_roots = []

    versions = []
    for snapshots in snapshot_roots:
        if not snapshots.is_dir():
            continue
        try:
            for path in snapshots.iterdir():
                if path.is_dir() and re.fullmatch(r"\d+(?:\.\d+)+", path.name):
                    versions.append((tuple(int(item) for item in path.name.split(".")), path.name))
        except (PermissionError, OSError):
            continue
    if versions:
        return max(versions)[1]
    return "7.20.64"


def _system_cache_file(host: str) -> Path:
    """各系统登录态缓存文件（按 host 隔离，与 jd-sso-token.json 互不覆盖）。"""
    safe = host.replace(":", "_").replace("/", "_")
    return Path.home() / ".joyclaw" / "workspace" / ("jd-system-" + safe + ".json")


def _build_desktop_ua() -> str:
    """构造京ME桌面端 UA（按真实平台）。"""
    system = platform.system()
    if system == "Darwin":
        ua_os = "Macintosh; Intel Mac OS X 10_15_7"
    elif system == "Windows":
        ua_os = "Windows NT 10.0; Win64; x64"
    else:
        ua_os = "X11; Linux x86_64"
    version = get_default_version()
    short_version = ".".join(version.split(".")[:3])
    return ("Mozilla/5.0 ({os}) AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/140.0.0.0 Safari/537.36 JoyME/{ver} ME/{short} "
            "JoymeNativeCap/1.0.0").format(os=ua_os, ver=version, short=short_version)


def _eopen_get_code(cookies: Dict, device: Dict, ua: str) -> Optional[str]:
    """用 me_token 取得 jdmeUnionLogin 接受的一次性授权码。"""
    me_token = cookies.get("me_token", {}).get("value", "")
    if not me_token:
        print("Error: me_token not found, cannot perform SSO login.", file=sys.stderr)
        return None

    eid = device.get("eid", "")
    dev_uuid = device.get("uuid", str(uuid.uuid4()))
    focus_team_id = cookies.get("focus-team-id", {}).get("value", "")
    user = device.get("deviceAccountName", "")
    version = get_default_version()

    system = platform.system()
    client_val = "mac" if system == "Darwin" else ("windows" if system == "Windows" else "linux")
    default_brand = "Mac.local" if system == "Darwin" else ("Win.local" if system == "Windows" else "Linux.local")

    main_cookie_header = "; ".join(
        f"{k}={v['value']}" for k, v in cookies.items()
        if v.get("value", "")
    )

    t = str(int(_time.time() * 1000))
    request_id = uuid.uuid4().hex[:20]
    body_json = '{"appKey":"sL5qtKu71X8H25ysaaHB","requestId":"' + request_id + '","jdmeAppId":"ee"}'
    form_data = (
        f"appName=JDME&appid=JDME_DESKTOP&body={urllib.parse.quote(body_json, safe='')}"
        f"&client={client_val}&clientVersion={version}&d_brand={device.get('d_brand', default_brand)}"
        f"&d_model={device.get('d_model', '')}&eid={urllib.parse.quote(eid, safe='')}"
        f"&functionId=eopen.getCode&lang=zh_CN&loginType=15&networkType=unknown"
        f"&osVersion={device.get('osVersion', '')}&t={t}&uuid={dev_uuid}"
    )

    _, _, body = http_request(
        "https://api.m.jd.com/api/?functionId=eopen.getCode",
        method="POST",
        data=form_data,
        headers={
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": ua,
            "X-Sso-DeviceAccountName": user,
            "X-Sso-DeviceDomain": "360BUYAD",
            "functionId": "eopen.getCode",
            "loginType": "15",
            "x-device-type": client_val,
            "x-language": "zh_CN",
            "x-team-id": focus_team_id,
            "x-tenant-code": "CN.JD.GROUP",
        },
        cookies=main_cookie_header,
        timeout=30,
    )
    try:
        resp = json.loads(body)
        if resp.get("code") != 0:
            print(f"Error: eopen.getCode failed: {resp.get('msg', 'unknown')}", file=sys.stderr)
            return None
        return resp["data"]["code"]
    except Exception as e:
        print(f"Error: eopen.getCode parse failed: {e}", file=sys.stderr)
        return None


def cookie_header_for(jar, url: str) -> str:
    """用 CookieJar 按 domain/path 规则算出"浏览器会发给该 url"的精确 Cookie 头。"""
    req = urllib.request.Request(url)
    jar.add_cookie_header(req)
    return req.get_header("Cookie", "")


def _looks_like_login_page(html: str, final_url: str) -> bool:
    """判定响应是否被打回了 SSA 登录页（兑换失败的标志）。"""
    if "ssa.jd.com/sso/login" in (final_url or ""):
        return True
    return ("账密登录" in html) or ("login_form" in html and "<title>ERP登录</title>" in html)


def _chromium_expiry_to_unix(expires_utc: int) -> Optional[int]:
    if not expires_utc:
        return None
    return max(0, int(expires_utc / 1_000_000 - 11_644_473_600))


def _seed_cookie_jar(jar, cookies: Dict) -> None:
    """把京ME Cookie 元数据装入 CookieJar，保留 domain/path/secure 语义。"""
    import http.cookiejar

    for name, item in cookies.items():
        domain = item.get("domain", "")
        value = item.get("value", "")
        if not domain or not value:
            continue
        jar.set_cookie(http.cookiejar.Cookie(
            version=0,
            name=name,
            value=value,
            port=None,
            port_specified=False,
            domain=domain,
            domain_specified=True,
            domain_initial_dot=domain.startswith("."),
            path=item.get("path") or "/",
            path_specified=True,
            secure=bool(item.get("secure")),
            expires=_chromium_expiry_to_unix(int(item.get("expires_utc", 0))),
            discard=not bool(item.get("expires_utc")),
            comment=None,
            comment_url=None,
            rest={"HttpOnly": bool(item.get("httponly"))},
            rfc2109=False,
        ))


def _infer_client_id(jar, host: str) -> str:
    exact = []
    fallback = []
    for cookie in jar:
        if (not cookie.name.startswith("ssa.")
                or cookie.name.endswith(".state")
                or cookie.name in {"ssa.global.ticket", "ssa.oidc.qc", "ssa.trace.res"}):
            continue
        client_id = cookie.name[4:]
        fallback.append(client_id)
        if cookie.domain.lstrip(".") == host:
            exact.append(client_id)
    return (exact or fallback or [""])[0]


def _build_system_result(target_url: str, host: str, final_url: str, html: str, jar, client_id: str) -> Dict:
    title_match = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    title = re.sub(r"\s+", " ", title_match.group(1)).strip() if title_match else ""
    target_cookies = [
        cookie for cookie in jar
        if cookie.domain.lstrip(".") == host and not cookie.name.endswith(".state")
    ]
    if target_cookies:
        cookie_header = "; ".join(f"{cookie.name}={cookie.value}" for cookie in target_cookies)
    else:
        cookie_header = cookie_header_for(jar, target_url)
    cookie_map = {}
    for part in cookie_header.split("; "):
        if "=" in part:
            name, _, value = part.partition("=")
            cookie_map[name] = value

    return {
        "url": target_url,
        "host": host,
        "clientId": client_id or _infer_client_id(jar, host),
        "cookieHeader": cookie_header,
        "cookies": cookie_map,
        "finalUrl": final_url,
        "title": title,
        "createTime": _utc_now_str(),
    }


def login_to_system(target_url: str, cookies: Dict, device: Dict) -> Dict:
    """对任意京东内部系统 URL 兑换其专属登录态（如 to.jd.com -> ssa.ispman）。

    返回 {url, host, clientId, cookieHeader, cookies, finalUrl, title, createTime}，
    失败返回 {"error": "..."}。
    """
    import http.cookiejar
    from urllib.parse import urlparse, parse_qs, quote

    ua = _build_desktop_ua()
    original_url = target_url
    target_url = _normalize_system_url(target_url)
    parsed = urlparse(target_url)
    host = parsed.hostname or target_url
    if target_url != original_url:
        print(f"[sys-login] {host} 当前使用 HTTP 登录入口，已自动切换协议", file=sys.stderr)

    ctx = ssl.create_default_context()
    jar = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=ctx),
        urllib.request.HTTPCookieProcessor(jar),
    )
    _seed_cookie_jar(jar, cookies)

    def _open(url, method="GET", data=None, headers=None):
        h = {"User-Agent": ua}
        if headers:
            h.update(headers)
        if isinstance(data, str):
            data = data.encode("utf-8")
        req = urllib.request.Request(url, data=data, headers=h, method=method)
        try:
            resp = opener.open(req, timeout=30)
            return resp.status, resp.geturl(), _decode_body(resp.read(), resp.headers)
        except urllib.error.HTTPError as e:
            body = _decode_body(e.read(), e.headers) if e.fp else ""
            return e.code, e.url, body
        except urllib.error.URLError as e:
            return 599, url, str(e.reason)

    # 新版京ME已经持有 sso.jd.com，优先复用并让 OIDC 自动回调目标站。
    status, final_url, html = _open(target_url)
    if status < 400 and not _looks_like_login_page(html, final_url):
        result = _build_system_result(target_url, host, final_url, html, jar, "")
        print(f"[sys-login] 新版 JoyME SSO 直连成功 "
              f"(client_id={result['clientId'] or '?'}, cookies={list(result['cookies'])})",
              file=sys.stderr)
        return result

    # 旧版兼容：SSA 会话失效时，回退 me_token -> eopen.getCode -> jdmeUnionLogin。
    qs = parse_qs(urlparse(final_url).query)
    redirect_uri_b64 = qs.get("redirect_uri", [""])[0]

    # 从重定向链中发现 client_id（app cookie 名 = ssa.<client_id>）
    client_id = ""
    if redirect_uri_b64:
        try:
            decoded = base64.b64decode(redirect_uri_b64 + "===").decode("utf-8", "ignore")
            cid = parse_qs(decoded).get("client_id", [""])[0]
            if cid:
                client_id = cid
        except Exception:
            pass

    if "ssa.jd.com/sso/login" not in final_url:
        return {
            "error": f"目标站登录失败且未进入 SSA 登录页（final={final_url}）。",
            "finalUrl": final_url,
        }
    print(f"[sys-login] 新版 SSO 不可用，进入旧版兼容流程 (client_id={client_id or '?'}, "
          f"jar={[c.name for c in jar]})", file=sys.stderr)

    union = "https://ssa.jd.com/sso/jdmeUnionLogin?redirect_uri=" + quote(redirect_uri_b64, safe="")
    attempts = 1
    for attempt in range(attempts):
        auth_code = _eopen_get_code(cookies, device, ua)
        if not auth_code:
            return {"error": "现有 SSO 已失效，且京ME授权码获取失败，请在京ME重新登录。"}

        form2 = f"jme_auth_code={auth_code}&name=sL5qtKu71X8H25ysaaHB&source=ssa"
        _open(union, "POST", form2, {
            "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
            "Origin": "https://ssa.jd.com",
            "Referer": "https://ssa.jd.com/sso/login",
        })

        # 再 GET 目标 URL：完成 code 回调，确认登录态
        status, final_url, html = _open(target_url)
        if not _looks_like_login_page(html, final_url):
            result = _build_system_result(target_url, host, final_url, html, jar, client_id)
            if client_id and ("ssa." + client_id) not in result["cookies"]:
                print(f"[sys-login] 警告：未在目标站 cookie 中发现 ssa.{client_id}，"
                      f"实际 cookie：{list(result['cookies'])}", file=sys.stderr)

            print(f"[sys-login] 旧版兼容登录成功 "
                  f"(title={result['title']}, cookies={list(result['cookies'])})", file=sys.stderr)
            return result
        if attempt + 1 < attempts:
            print("[sys-login] 首次动态授权未完成，刷新 JoyME 授权码后重试...", file=sys.stderr)

    return {
        "error": "兑换后仍被打回登录页（登录态可能过期或该系统需额外授权）。",
        "finalUrl": final_url,
    }


def _emit_system_result(result: Dict, cache_file: Path, header_only: bool) -> None:
    """输出 --url 模式结果。header_only=True 时仅打印 Cookie 头（便于直接 curl）。"""
    if header_only:
        print(result.get("cookieHeader", ""))
        return
    print(f"登录态缓存位置：{cache_file}")
    print(json.dumps(result, indent=2, ensure_ascii=False))


def _exit_locked_cookie_db(db_path: Path) -> None:
    """句柄快照不可用时明确失败，不回退到旧版过期 Profile。"""
    print(f"Error: 无法为运行中的 JoyME Cookie 数据库创建只读快照：{db_path}", file=sys.stderr)
    print("请确认 JoyME 已登录并保持运行，且脚本与 JoyME 使用同一 Windows 用户。", file=sys.stderr)
    print("为避免误用旧版 ME 的过期登录态，本次不会静默回退到其他 Cookie 数据库。", file=sys.stderr)
    raise SystemExit(2)


def _exit_joyme_local_service(error: JoyMELocalServiceError) -> None:
    """输出由 provider 保证脱敏的错误，不回显响应、密钥或凭证。"""
    print(f"Error: {error}", file=sys.stderr)
    print("请确认 JoyME 已登录且保持运行，并确认 HiOffice 客户端服务正常。", file=sys.stderr)
    raise SystemExit(2)


# ══ 主入口 ══════════════════════════════════════════

def main():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

    ap = argparse.ArgumentParser(description="京ME SSO 登录态提取")
    ap.add_argument("--cookie-path", help="Cookie 数据库路径（默认自动探测）")
    ap.add_argument("--url", help="兑换目标系统专属 SSA 登录态")
    ap.add_argument("--cookie-header", action="store_true", help="仅输出 Cookie 头")
    ap.add_argument("--no-cache", action="store_true", help="强制重新兑换")
    ap.add_argument("--debug", action="store_true", help="调试模式")
    ap.add_argument("--dry-run", action="store_true", help="只检查环境不执行 SSO")
    args = ap.parse_args()

    # 强制 UTF-8 环境
    os.environ.setdefault("PYTHONIOENCODING", "utf-8")

    # ── 1. 探测 Cookie 数据库 ──
    if args.dry_run:
        p = Path(args.cookie_path) if args.cookie_path else find_jdme_cookie_db()
        if p:
            print(f"✓ Cookie 数据库: {p}", file=sys.stderr)
            try:
                dry_cookies = _load_auth_cookies(p)
            except CookieDatabaseLockedError:
                _exit_locked_cookie_db(p)
            except JoyMELocalServiceError as error:
                _exit_joyme_local_service(error)
            auth_names = [name for name in ("me_token", "sso.jd.com", "ssa.global.ticket") if name in dry_cookies]
            if auth_names:
                print(f"✓ 可用认证 Cookie: {', '.join(auth_names)}", file=sys.stderr)
            else:
                print("✗ 未解出可用认证 Cookie，请在京ME重新登录", file=sys.stderr)
        else:
            print("✗ Cookie 数据库未找到", file=sys.stderr)
            print("  → 检查 JoyME/ME 的 Cookies 或 Network/Cookies", file=sys.stderr)
        return

    db = args.cookie_path and Path(args.cookie_path) or find_jdme_cookie_db()
    if db is None or not db.exists():
        if _try_emit_browser_sso(debug=args.debug):
            return
        print("Error: 未找到京ME Cookie 数据库。", file=sys.stderr)
        print("请确保京ME桌面客户端已安装并运行。", file=sys.stderr)
        print("新版 Windows 默认路径:", file=sys.stderr)
        print(r"  %LOCALAPPDATA%\JoyME\User Data\<profile>\Network\Cookies", file=sys.stderr)
        sys.exit(1)

    if args.debug:
        print(f"[DEBG] Cookie 数据库: {db.resolve()}", file=sys.stderr)

    # ── 2-3. 获取加密密钥并提取 Cookie ──
    try:
        cookies = _load_auth_cookies(db)
    except CookieDatabaseLockedError:
        if _try_emit_browser_sso(debug=args.debug):
            return
        _exit_locked_cookie_db(db)
    except JoyMELocalServiceError as error:
        if _try_emit_browser_sso(debug=args.debug):
            return
        _exit_joyme_local_service(error)

    if args.debug:
        print(f"[DEBG] 提取到 Cookie: {list(cookies.keys())}", file=sys.stderr)

    # ── 4. 设备信息 ──
    device = extract_device_info(db)

    # ── 4.5 URL 模式：兑换目标系统专属 ssa.<app> 登录态 ──
    if args.url:
        from urllib.parse import urlparse
        host = urlparse(args.url).hostname or args.url
        validation_url = _normalize_system_url(args.url)
        cache_file = _system_cache_file(host)

        # 缓存命中校验：实访目标确认未被打回登录页
        if not args.no_cache and cache_file.exists():
            try:
                cached = json.loads(cache_file.read_text(encoding="utf-8"))
                hdr = cached.get("cookieHeader", "")
                if hdr:
                    ctx2 = ssl.create_default_context()
                    op2 = urllib.request.build_opener(urllib.request.HTTPSHandler(context=ctx2))
                    rq = urllib.request.Request(validation_url, headers={"Cookie": hdr, "User-Agent": _build_desktop_ua()})
                    try:
                        rsp = op2.open(rq, timeout=15)
                        body2 = _decode_body(rsp.read(), rsp.headers)
                        if not _looks_like_login_page(body2, rsp.geturl()):
                            print("[sys-login] 缓存登录态有效，跳过重新兑换", file=sys.stderr)
                            _emit_system_result(cached, cache_file, args.cookie_header)
                            return
                        print("[sys-login] 缓存登录态已失效，重新兑换中...", file=sys.stderr)
                    except Exception:
                        print("[sys-login] 缓存校验请求失败，重新兑换中...", file=sys.stderr)
            except Exception:
                print("[sys-login] 缓存文件损坏，重新兑换...", file=sys.stderr)

        result = login_to_system(args.url, cookies, device)
        if result.get("error"):
            print(f"Error: {result['error']}", file=sys.stderr)
            sys.exit(1)

        try:
            cache_file.parent.mkdir(parents=True, exist_ok=True)
            cache_file.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
            cache_file.chmod(0o600)
        except OSError:
            print(f"Warning: Failed to save to {cache_file}", file=sys.stderr)

        _emit_system_result(result, cache_file, args.cookie_header)
        return

    # ── 5. 读缓存（非 --url 模式）──
    if not args.url and not args.no_cache:
        cached = read_cache()
        if cached and cached.get("sso.jd.com"):
            user = query_erp(cached["sso.jd.com"])
            if user and user.get("userCode"):
                if args.debug:
                    print("[DEBG] 缓存 token 有效，跳过 SSO", file=sys.stderr)
                _emit(cached)
                return
            if args.debug:
                print("[DEBG] 缓存 token 已过期", file=sys.stderr)

    # ── 6. 新版 JoyME：直接复用本地 sso.jd.com ──
    direct_sso = cookies.get("sso.jd.com", {}).get("value", "")
    if direct_sso:
        info = query_erp(direct_sso)
        if info and info.get("userCode"):
            if args.debug:
                print("[DEBG] 新版 JoyME sso.jd.com 有效，跳过旧版兑换流程", file=sys.stderr)
            result = {
                "sso.jd.com": direct_sso,
                "userCode": info["userCode"],
                "userName": info.get("userName", ""),
                "createTime": _utc_now_str(),
            }
            write_cache(result)
            _emit(result)
            return
        if args.debug:
            print("[DEBG] 本地 sso.jd.com 已失效，尝试旧版兼容流程", file=sys.stderr)

    # ── 7. 旧版兼容：me_token 兑换 SSO ──
    if "me_token" not in cookies:
        if _try_emit_browser_sso(debug=args.debug):
            return
        print("Error: 未找到可用的 sso.jd.com 或 me_token，请在京ME重新登录。", file=sys.stderr)
        sys.exit(1)

    sso_tickets = perform_sso_login(cookies, device, debug=args.debug)
    sso_val = sso_tickets.get("sso.jd.com", "")
    if not sso_val:
        if _try_emit_browser_sso(debug=args.debug):
            return
        print("Error: SSO 获取 sso.jd.com 失败", file=sys.stderr)
        sys.exit(1)

    # ── 8. 查询 ERP ──
    info = query_erp(sso_val)
    if not info or not info.get("userCode"):
        if _try_emit_browser_sso(debug=args.debug):
            return
        print("Error: ERP 查询失败（token 可能无效）", file=sys.stderr)
        sys.exit(1)

    # ── 9. 输出 ──
    result = {
        "sso.jd.com": sso_val,
        "userCode": info["userCode"],
        "userName": info.get("userName", ""),
        "createTime": _utc_now_str(),
    }
    write_cache(result)
    _emit(result)


def _emit(result: Dict):
    print(f"登录态缓存位置：{_cache_file()}")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
