"""Bundled current-user authentication. Never print or persist tickets in reports."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys

EXTRACTOR = Path(__file__).resolve().parent / 'vendor' / 'extract_jdme_cookies.py'


class LoginError(Exception):
    pass


def _token(value):
    if not isinstance(value, str):
        return None
    value = value.strip()
    if 'sso.jd.com=' in value:
        value = value.split('sso.jd.com=', 1)[1].split(';', 1)[0]
    return value if value and ';' not in value and '\n' not in value and '\r' not in value else None


def dependency_status():
    files_ok = False
    try:
        manifest = json.loads(EXTRACTOR.with_name('provenance.json').read_text(encoding='utf-8'))
        files_ok = hashlib.sha256(EXTRACTOR.read_bytes()).hexdigest() == manifest['files'][EXTRACTOR.name]
    except (OSError, ValueError, KeyError):
        pass
    return {'bundled_extractor_ok': files_ok,
            'cryptography_installed': importlib.util.find_spec('cryptography') is not None}


def get_token(force=False, allow_browser=False):
    # force bypasses both environment and token cache so an expired ticket is not recycled.
    if not force:
        for name in ('SSO_TICKET', 'SSO_TOKEN', 'sso_token', 'JD_SSO_TOKEN'):
            value = _token(os.environ.get(name))
            if value:
                return value
        cache = Path.home() / '.joyclaw' / 'workspace' / 'jd-sso-token.json'
        try:
            value = _token(json.loads(cache.read_text(encoding='utf-8')).get('sso.jd.com'))
            if value:
                return value
        except (OSError, ValueError, AttributeError):
            pass
    status = dependency_status()
    if not status['bundled_extractor_ok']:
        raise LoginError('登录组件缺失或损坏，请重新解压完整安装包')
    if not status['cryptography_installed']:
        raise LoginError('桌面登录缺少 cryptography；请运行本包 scripts/setup_reporting.py --install-deps')
    command = [sys.executable, '-X', 'utf8', str(EXTRACTOR)]
    if force:
        command.append('--no-cache')
    try:
        result = subprocess.run(command, capture_output=True, text=True, encoding='utf-8',
                                errors='replace', timeout=90)
    except (OSError, subprocess.TimeoutExpired):
        raise LoginError('京 ME 登录提取未完成，请确认客户端已登录、内网可达后重试') from None
    # The upstream extractor emits a short status line followed by a JSON object.
    # Parse stdout without forwarding it: it includes the SSO ticket.
    if result.returncode == 0:
        position = result.stdout.find('{')
        if position >= 0:
            try:
                payload, _ = json.JSONDecoder().raw_decode(result.stdout[position:])
                value = _token(payload.get('sso.jd.com'))
                if value:
                    return value
            except (ValueError, AttributeError):
                pass
    raise LoginError('JoySpace 登录态获取失败。请先打开京ME并确认已登录，然后重试；若使用环境注入票据，请更新票据')
