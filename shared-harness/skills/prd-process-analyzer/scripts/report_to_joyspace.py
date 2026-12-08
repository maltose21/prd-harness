#!/usr/bin/env python3
"""上报完成的 Markdown + HTML 报告；--dry-run 只读核验，安装自检不联网。"""
import argparse
import contextlib
import hashlib
import importlib.util
import io
import json
import os
import re
import socket
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import render_html
import joyspace_auth

TEAM = 'Uoa2cgEPnZCzTiBuL0vzH'
ROOT = 'tM72FEZp27AngDhOOxnv'
LEGACY_DESTINATION = {'team_id': TEAM, 'root_folder_id': ROOT}
API = 'https://apijoyspace.jd.com'
SHANGHAI = timezone(timedelta(hours=8))
SCHEMA = 'prd-process-analyzer/joyspace-upload/v1'


class UploadError(Exception):
    pass


class RejectedError(UploadError):
    """The service explicitly refused the operation before creating a resource."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class AuthError(RejectedError):
    pass


class ReadbackPending(UploadError):
    """A resource just written may not be visible on the read replica yet."""


def await_readback(read):
    for delay in (0.0, 0.35, 0.9):
        if delay:
            time.sleep(delay)
        try:
            return read()
        except ReadbackPending as exc:
            error = exc
        except RejectedError as exc:
            if exc.code != 404:
                raise
            error = exc
    raise error


def configure_destination(team_id, root_folder_id):
    """CLI processes own these adapter constants; never infer a destination."""
    global TEAM, ROOT
    if not all(isinstance(x, str) and re.fullmatch(r'[A-Za-z0-9_-]+', x) for x in (team_id, root_folder_id)):
        raise UploadError('目的地须显式提供有效team-id与root-folder-id')
    TEAM, ROOT = team_id, root_folder_id


def auth_failed(result):
    if not isinstance(result, dict):
        return False
    code = str(result.get('errCode') or result.get('errorCode') or result.get('code') or '')
    message = str(result.get('errMsg') or result.get('errorMsg') or result.get('message') or '').lower()
    return code == '401' or any(s in message for s in ('未登录', '尚未登录', 'not logged', 'login required'))


def successful(result):
    status = result.get('status') if isinstance(result, dict) else None
    return status in ('success', '0') or (type(status) is int and status == 0)


def now():
    return datetime.now(SHANGHAI)


def date_range(name):
    """Only complete dates/ranges; never infer omitted month/year."""
    part = r'(\d{4})[.\-/年](\d{1,2})[.\-/月](\d{1,2})日?'
    match = re.fullmatch(r'\s*' + part + r'(?:\s*(?:~|～|至|—|–|-)\s*' + part + r')?\s*', name)
    if not match:
        return None
    try:
        a = date(*map(int, match.groups()[:3]))
        b = date(*map(int, match.groups()[3:])) if match.group(4) else a
        return (a, b) if a <= b else None
    except ValueError:
        return None


def select_folder(folders, day):
    matches, ignored = [], []
    for folder in folders:
        span = date_range(folder['name'])
        if span and span[0] <= day <= span[1]:
            matches.append(folder)
        elif span is None:
            ignored.append(folder['name'])
    if len(matches) != 1:
        raise UploadError('执行日期 %s 匹配到 %d 个日期目录；须唯一匹配，不会上传到总目录或新建目录。无法解析：%s'
                          % (day, len(matches), ', '.join(ignored) or '无'))
    return matches[0], ignored


def children(data):
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        content = data.get('content')
        if isinstance(content, list):
            return content
        if isinstance(data.get('children'), list):
            return data['children']
        if isinstance(content, dict):
            return children(content.get('default', {}))
    raise UploadError('JoySpace 正文不是已支持的 Slate 结构')


def canonical(value):
    # Node IDs are regenerated. The JoySpace editor also caches table viewport height
    # after opening a page; that cache is not Markdown content or image dimensions.
    if isinstance(value, dict):
        ignored = {'id', 'height'} if value.get('type') == 'table' else {'id'}
        return {k: canonical(v) for k, v in value.items() if k not in ignored}
    if isinstance(value, list):
        return [canonical(v) for v in value]
    return value


def file_ids(value):
    if isinstance(value, dict):
        result = {str(value['fileId'])} if value.get('fileId') else set()
        for item in value.values():
            result.update(file_ids(item))
        return result
    if isinstance(value, list):
        result = set()
        for item in value:
            result.update(file_ids(item))
        return result
    return set()


def load_auth(skill_dir=None, force=False):
    explicit = skill_dir or os.environ.get('JOYSPACE_ACCESS_SKILL_DIR')
    if not explicit:
        try:
            return joyspace_auth.get_token(force=force, allow_browser=False)
        except joyspace_auth.LoginError as exc:
            raise UploadError(str(exc)) from None
    roots = [Path(explicit).expanduser()]
    for root in roots:
        script = root / 'scripts' / 'joyspace_cli.py'
        if script.is_file():
            # Import only the installed login helper; no cookies enter logs/state.
            sys.path.insert(0, str(script.parent))
            try:
                spec = importlib.util.spec_from_file_location('_report_joyspace_auth', str(script))
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                    token = module.get_token(force=force, allow_browser=False)
                if not token:
                    raise UploadError('JoySpace 未取得登录态，请登录京 ME 后重试')
                return token
            except (SystemExit, ImportError) as exc:
                raise UploadError('JoySpace 登录态获取失败，请确认 joyspace-access 安装完整且京 ME 已登录') from exc
            finally:
                sys.path.pop(0)
    raise UploadError('指定的 joyspace-access 目录不完整，请修正 --joyspace-skill-dir；默认可使用包内登录组件')


class Client:
    """Pinned SSO identity; no automatic retry of mutations or silent account change."""
    def __init__(self, token):
        self.token = token
        self.author_id = None

    def request(self, method, url, body=None, content_type='application/json', headers=None):
        data = json.dumps(body, ensure_ascii=False).encode('utf-8') if isinstance(body, dict) else body
        request_headers = {
            'Cookie': 'sso.jd.com=' + self.token, 'x-team-id': '00046419',
            'Content-Type': content_type, 'Accept': 'application/json',
            'User-Agent': 'Mozilla/5.0 prd-process-analyzer/1.13.0',
        }
        request_headers.update(headers or {})
        request = urllib.request.Request(url, data=data, method=method, headers=request_headers)
        base_url = url.split('?', 1)[0]
        read_only = method == 'GET' or (method == 'POST' and base_url in (
            API + '/v2/search', API + '/v1/pages/content', 'https://api.m.jd.com/api')
            and (base_url != 'https://api.m.jd.com/api' or url.endswith('functionId=login.getUserProfile')))
        delays = (0.0, 0.4, 1.0) if read_only else (0.0,)
        for attempt, delay in enumerate(delays):
            if delay:
                time.sleep(delay)
            try:
                with urllib.request.urlopen(request, timeout=15 if read_only else 45) as response:
                    return json.loads(response.read().decode('utf-8'))
            except urllib.error.HTTPError as exc:
                if exc.code == 401:
                    raise AuthError('JoySpace 登录票已过期 (HTTP 401)') from None
                if attempt + 1 < len(delays) and exc.code in (408, 429, 500, 502, 503, 504):
                    continue
                if exc.code in (400, 403, 404, 405, 413, 415, 422, 429):
                    raise RejectedError('JoySpace 请求被明确拒绝 (HTTP %s)，修复后可续传' % exc.code, exc.code) from None
                raise UploadError('JoySpace/ERP 请求失败 HTTP %s' % exc.code) from None
            except (urllib.error.URLError, TimeoutError, ConnectionError, socket.timeout) as exc:
                if attempt + 1 < len(delays):
                    continue
                raise UploadError('JoySpace/ERP 连接异常 (%s)' % type(exc).__name__) from None
            except (OSError, ValueError) as exc:
                # Never echo transport exception strings, which may include tickets.
                raise UploadError('JoySpace/ERP 响应异常 (%s)' % type(exc).__name__) from None

    def api(self, method, path, body=None):
        result = self.request(method, API + path, body)
        if auth_failed(result):
            raise AuthError('JoySpace 登录票失效，需要刷新后重新核验 ERP')
        if not successful(result):
            code = str(result.get('errCode') or result.get('errorCode') or result.get('code') or '') if isinstance(result, dict) else ''
            if code in ('400', '403', '404', '405', '413', '415', '422', '429'):
                raise RejectedError('JoySpace 接口明确拒绝请求 (%s)' % code, int(code))
            raise UploadError('JoySpace 接口未成功：%s %s' % (method, path.split('?')[0]))
        return result.get('data')

    def identity(self):
        function = 'login.getUserProfile'
        form = urllib.parse.urlencode({
            'body': json.dumps({'jdmeAppId': 'ee'}), 'cthr': '1', 'functionId': function,
            'appid': 'joyclaw', 't': str(int(time.time() * 1000)), 'loginType': '7', 'uuid': uuid.uuid4().hex,
        }).encode('utf-8')
        result = self.request('POST', 'https://api.m.jd.com/api?functionId=' + function, form,
                              'application/x-www-form-urlencoded', {'functionId': function, 'loginType': '7'})
        if auth_failed(result) or (isinstance(result, dict) and str(result.get('errorCode')) == '0002'):
            raise AuthError('JoySpace 登录票失效，需要刷新后重新核验 ERP')
        user = ((result.get('content') or {}).get('teamUserInfo') or {}) if isinstance(result, dict) else {}
        if not isinstance(result, dict) or str(result.get('errorCode')) != '0' or not user.get('account'):
            raise UploadError('无法实时验证当前 ERP，请重新登录京 ME 后重试')
        erp = str(user['account'])
        # Page basic responses expose author.id/created_by, not always username.
        employees = self.api('POST', '/v2/search', {'search': erp, 'mode': 1, 'start': 0, 'limit': 20})
        if not isinstance(employees, dict) or not isinstance(employees.get('mixedContent'), list):
            raise UploadError('JoySpace 创建人查询响应异常')
        matches = [p for p in employees['mixedContent'] if p.get('username') == erp and p.get('id')]
        if len(matches) != 1:
            raise UploadError('当前 ERP 无法唯一对应到 JoySpace 创建人 ID')
        self.author_id = matches[0]['id']
        return erp

    def folders(self):
        root = self.api('GET', '/v2/folders/%s?sendRecent=0' % ROOT)
        if not isinstance(root, dict) or root.get('id') != ROOT or root.get('team_id') != TEAM:
            raise UploadError('总目录与指定团队不一致')
        data = self.api('GET', '/v1/folders/%s/children?teamId=%s&sort=-updated_at' % (ROOT, TEAM))
        if not isinstance(data, list):
            raise UploadError('子目录列表响应异常')
        return [{'id': f['id'], 'name': f.get('title') or f.get('name') or ''}
                for f in data if f.get('type') == 8 and f.get('id')]

    def check_folder(self, folder, require_create=True):
        data = self.api('GET', '/v2/folders/%s?sendRecent=0' % folder['id'])
        if (not isinstance(data, dict) or data.get('id') != folder['id']
                or data.get('parent') != ROOT or data.get('team_id') != TEAM):
            raise UploadError('匹配目录不在指定总目录下')
        if require_create and isinstance(data.get('permissions'), list) and 'PAGE_CREATE' not in data['permissions']:
            raise RejectedError('当前 ERP 没有目标目录的创建文档权限，请申请权限后重试')

    def info(self, pid):
        return self.api('GET', '/v3/pages/%s/basic?sendRecent=0' % pid)

    def content(self, pid):
        return children(self.api('POST', '/v1/pages/content', {'pageId': pid}))

    def create(self, title, folder, content, markdown=False):
        body = {'title': title, 'page_type': 13, 'teamId': TEAM if folder != 'root' else 'root',
                'folderId': folder, 'content': [{'value': content}] if markdown else content}
        if markdown:
            body['contentType'] = 'markdown'
        result = self.api('POST', '/v1/pages', body)
        if not isinstance(result, dict) or not result.get('id'):
            raise UploadError('创建结果没有 pageId，必须核验后再继续')
        return str(result['id'])

    def upload(self, path):
        data = path.read_bytes()
        boundary = '----prdreport' + uuid.uuid4().hex
        # ASCII transport filename; the attachment card still displays the original filename.
        body = ('--%s\r\nContent-Disposition: form-data; name="file"; filename="process-report.html"\r\n'
                'Content-Type: text/html\r\n\r\n' % boundary).encode() + data + ('\r\n--%s--\r\n' % boundary).encode()
        result = self.request('POST', API + '/v1/files/upload', body, 'multipart/form-data; boundary=' + boundary)
        if auth_failed(result):
            raise AuthError('上传 HTML 时登录票失效')
        info = (result.get('data') or {}) if isinstance(result, dict) else {}
        if not successful(result) or not isinstance(info, dict) or not info.get('file_id'):
            raise UploadError('HTML 上传未返回 file_id')
        return {'fileId': str(info['file_id']), 'fileName': path.name, 'size': len(data), 'mimeType': 'text/html'}

    def pages(self, team, folder):
        start, seen = 0, set()
        while True:
            data = self.api('GET', '/v1/spaces/%s/pages?categoryId=%s&length=40&start=%d&sort=-created_at'
                            % (urllib.parse.quote(team, safe=''), urllib.parse.quote(folder, safe=''), start))
            pages = data.get('pages') if isinstance(data, dict) else data
            if not isinstance(pages, list):
                raise UploadError('恢复上报时文档列表响应异常')
            for page in pages:
                pid = page.get('id')
                if pid and pid not in seen:
                    seen.add(pid)
                    yield page
            start += len(pages)
            total = data.get('total') if isinstance(data, dict) else None
            if len(pages) < 40 or (type(total) is int and start >= total):
                return
            if start >= 10000:
                raise UploadError('目录过大，无法确认上次创建结果；停止避免重复创建')

    def find_report(self, folder, title, fid):
        found = [page['id'] for page in self.pages(TEAM, folder)
                 if page.get('title') == title and fid in file_ids(self.content(page['id']))]
        if not found:
            raise ReadbackPending('上次创建结果待确认，尚未查到对应附件文档')
        if len(found) != 1:
            raise UploadError('上次创建结果待确认，找到 %d 篇对应附件文档；停止避免重复创建' % len(found))
        return found[0]

    def check_scratch(self, info):
        ids = [v for v in (info.get('created_by'), (info.get('author') or {}).get('id')) if v]
        if (not self.author_id or not ids or any(v != self.author_id for v in ids)
                or info.get('team_id') != '$' + self.author_id or info.get('folder_id') not in ('', 'root')):
            raise UploadError('临时转换页不属于当前 ERP 的私人根目录')

    def find_scratch(self, title):
        if not self.author_id:
            raise UploadError('恢复临时转换页前须核验当前 ERP')
        found = [page['id'] for page in self.pages('$' + self.author_id, 'root') if page.get('title') == title]
        if not found:
            raise ReadbackPending('临时转换页创建结果待确认，私人目录尚未查到本次标识')
        if len(found) != 1:
            raise UploadError('私人目录有多篇同标识转换页，停止自动恢复')
        info = self.info(found[0])
        self.check_scratch(info)
        if info.get('title') != title:
            raise UploadError('临时转换页标题与本次运行标识不一致')
        return found[0]

    def remove_scratch(self, pid):
        self.check_scratch(self.info(pid))
        self.api('POST', '/v2/folders/bulkRemoveAsyn', {'pageIds': [pid]})


def save(path, state):
    state['updated_at'] = now().isoformat()
    tmp = path.with_name(path.name + '.tmp')
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    tmp.replace(path)


def body_digest(blocks):
    return hashlib.sha256(json.dumps(canonical(blocks), ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def inputs(md, html):
    from artifact_io import capture_inputs, assert_unchanged
    expected_inputs = capture_inputs([md, html, render_html.TEMPLATE])
    raw_md = md.read_bytes()
    source = raw_md.decode('utf-8')
    if '## 评估状态：本地证据报告，完整评估未通过' in source.splitlines():
        raise UploadError('本地证据报告未通过完整准入，不允许从发布脚本直接上报')
    from finalize_process import check_report_feedback
    try:
        check_report_feedback(md, source, expected_inputs)
    except (OSError, ValueError) as exc:
        raise UploadError('回流清单/统一报告本地校验失败: %s' % exc)
    raw_html = html.read_bytes()
    if not source.strip():
        raise UploadError('Markdown 报告为空')
    expected = render_html.render(source, render_html.extract_css(render_html.TEMPLATE))
    if raw_html.decode('utf-8').replace('\r\n', '\n') != expected:
        raise UploadError('HTML 与当前 Markdown/模板不一致，请先运行 render_html.py')
    title = next((line[2:].strip() for line in source.splitlines() if line.startswith('# ')), '')
    if not title:
        raise UploadError('报告缺少一级标题，无法保持 JoySpace 页标题与正文一致')
    try:
        assert_unchanged(expected_inputs)
    except (OSError, ValueError) as exc:
        raise UploadError('报告预检期间材料变化: %s' % exc)
    return source, title, {'md_sha256': hashlib.sha256(raw_md).hexdigest(),
                           'html_sha256': hashlib.sha256(raw_html).hexdigest()}


def verify(client, state):
    info = client.info(state['page_id'])
    if not isinstance(info, dict):
        raise UploadError('远程文档信息响应异常')
    author = info.get('author') or {}
    creator_ids = [value for value in (info.get('created_by'), author.get('id')) if value]
    if (not creator_ids or any(value != state['creator_id'] for value in creator_ids)
            or (author.get('username') and author['username'] != state['erp'])):
        raise UploadError('远程创建人 ERP 与当前登录身份不一致')
    if info.get('team_id') != TEAM or info.get('folder_id') != state['folder']['id']:
        raise UploadError('远程报告目录不正确')
    actual = client.content(state['page_id'])
    attachment = state['attachment']
    nodes = [node for node in actual if node.get('type') == 'attachment'
             and (node.get('value') or {}).get('fileId') == attachment['fileId']]
    if not nodes:
        raise ReadbackPending('暂未读到本次 HTML 附件卡片')
    if len(nodes) != 1 or any(nodes[0]['value'].get(k) != attachment[k] for k in ('fileName', 'size', 'mimeType')):
        raise UploadError('HTML 附件卡片读回校验失败')
    body = [node for node in actual if node is not nodes[0]]
    if body_digest(body) != state['body_sha256']:
        raise ReadbackPending('远程正文与 Markdown 转换结果不一致')


def converted_body(client, scratch, title=None):
    blocks = client.content(scratch)
    if not blocks:
        raise ReadbackPending('Markdown 转换结果暂未可读')
    if title is not None and blocks and isinstance(blocks[0], dict):
        # 临时转换页用它自己的标题建页，服务端把该标题写进了正文第一个节点，
        # 把报告的一级标题顶掉了。正式页会用报告标题建页，这里把首个节点的
        # 文本对齐到报告标题，否则回读校验永远对不上。
        first = dict(blocks[0])
        children = first.get('children')
        if isinstance(children, list) and children and isinstance(children[0], dict) and 'text' in children[0]:
            first['children'] = [dict(children[0], text=title)]
        blocks = [first] + blocks[1:]
    return blocks


def markdown_for_conversion(source):
    """Remove internal feedback delimiters from the transport Markdown only."""
    return re.sub(r'(?m)^[ \t]*<!-- prd-feedback-loop:(?:start|end) -->[ \t]*\r?\n', '', source)


def publish(md, html, state_path, client, new_run=False, dry_run=False, expected_hashes=None):
    source, title, hashes = inputs(md, html)
    if expected_hashes is not None and hashes != expected_hashes:
        raise UploadError('发布接收到的 Markdown/HTML 与本地审定版本不一致')
    html_snapshot = html.read_bytes()
    if hashlib.sha256(html_snapshot).hexdigest() != hashes['html_sha256']:
        raise UploadError('HTML在本地预检后已变化，请核对并重试')
    erp = client.identity()
    state = json.loads(state_path.read_text(encoding='utf-8')) if state_path.exists() else None
    if state is not None and (not isinstance(state, dict) or state.get('schema') != SCHEMA or not state.get('run_id')):
        raise UploadError('上报记录版本不支持，不能覆盖')
    destination = {'team_id': TEAM, 'root_folder_id': ROOT}
    if state and state.get('destination', LEGACY_DESTINATION) != destination:
        if not (new_run and state.get('status') in ('success', 'abandoned')):
            raise UploadError('目的地与原上报执行不同；未确认执行不能改投其他空间，完成旧执行后再显式新建')
    safe_to_replace = state and state.get('status') == 'failed' and state.get('phase') == 'preflight' and not any(
        state.get(k) for k in ('attachment', 'scratch_id', 'page_id'))
    changed_inputs = state and (state.get('erp') != erp or state.get('creator_id') != client.author_id
                                or any(state.get(k) != v for k, v in hashes.items()))
    if state and new_run and state.get('status') not in ('success', 'abandoned') and not safe_to_replace:
        raise UploadError('上次上报未完成，请先不带 --new-run 续传并核验结果')
    replace_run = new_run or (safe_to_replace and changed_inputs) or (state and state.get('status') == 'abandoned')
    if state and not replace_run:
        if changed_inputs:
            raise UploadError('当前 ERP 或报告内容与上次上报不同；先核验或用 --abandon-run 结束旧执行，再用 --new-run 上报')
    else:
        if state and not dry_run:
            archive = state_path.parent / 'joyspace-upload-runs'
            archive.mkdir(parents=True, exist_ok=True)
            save(archive / (state['run_id'] + '.json'), dict(state))
        state = dict(schema=SCHEMA, run_id=uuid.uuid4().hex, status='pending', phase='preflight',
                     report_date=now().date().isoformat(), started_at=now().isoformat(), erp=erp, creator_id=client.author_id,
                     title=title, markdown=str(md), html=str(html), destination=destination, **hashes)
    if not dry_run:
        state_path.parent.mkdir(parents=True, exist_ok=True)
        save(state_path, state)
    previously_verified = state.get('status') == 'success'
    try:
        if state.get('folder'):
            folder, ignored = state['folder'], state.get('ignored_folder_names', [])
        else:
            folder, ignored = select_folder(client.folders(), date.fromisoformat(state['report_date']))
        client.check_folder(folder, require_create=not state.get('page_id') and state['phase'] != 'creating_report')
        state['folder'] = folder
        state['ignored_folder_names'] = ignored
        if dry_run:
            return dict(status='dry_run', report_date=state['report_date'], erp=erp, folder=folder,
                        ignored_folder_names=ignored, remote_writes=0)
        save(state_path, state)
        if not state.get('attachment'):
            state['phase'] = 'uploading_html'
            save(state_path, state)
            # The exact prechecked bytes are uploaded even if the working copy
            # changes during network preflight; preserve the original filename.
            with tempfile.TemporaryDirectory(prefix='prd report upload ') as temporary:
                frozen_html = Path(temporary) / html.name
                frozen_html.write_bytes(html_snapshot)
                state['attachment'] = client.upload(frozen_html)
            save(state_path, state)
        if not state.get('page_id'):
            if state['phase'] == 'creating_report':
                state['page_id'] = await_readback(lambda: client.find_report(folder['id'], title, state['attachment']['fileId']))
                save(state_path, state)
            else:
                if not state.get('scratch_id'):
                    if state['phase'] == 'creating_scratch':
                        if not state.get('scratch_title'):
                            raise UploadError('旧执行缺少可查回的临时页标识，请核对私人空间并确认 scratch_id')
                        state['scratch_id'] = await_readback(lambda: client.find_scratch(state['scratch_title']))
                    else:
                        state['scratch_title'] = 'PRD Markdown 转换 ' + state['run_id']
                        state['phase'] = 'creating_scratch'
                        save(state_path, state)
                        try:
                            state['scratch_id'] = client.create(state['scratch_title'], 'root',
                                                                markdown_for_conversion(source), markdown=True)
                        except RejectedError:
                            state['phase'] = 'html_uploaded'
                            save(state_path, state)
                            raise
                        except UploadError:
                            state['scratch_id'] = await_readback(lambda: client.find_scratch(state['scratch_title']))
                    save(state_path, state)
                blocks = await_readback(lambda: converted_body(client, state['scratch_id'], title))
                state['body_sha256'] = body_digest(blocks)
                attachment = dict(state['attachment'], url='/api/files/' + state['attachment']['fileId'])
                blocks.append({'type': 'attachment', 'cardType': 'block', 'value': attachment,
                               'children': [{'text': ''}]})
                state['phase'] = 'creating_report'
                save(state_path, state)
                try:
                    state['page_id'] = client.create(title, folder['id'], blocks)
                except RejectedError:
                    state['phase'] = 'converted'
                    save(state_path, state)
                    raise
                except UploadError:
                    state['page_id'] = await_readback(lambda: client.find_report(folder['id'], title, state['attachment']['fileId']))
                save(state_path, state)
        await_readback(lambda: verify(client, state))
        state['url'] = 'https://joyspace.jd.com/pages/' + state['page_id']
        state['phase'] = 'verified'
        state['status'] = 'success'
        state.pop('error', None)
        if state.get('scratch_id') and not state.get('scratch_removed'):
            # Only delete the scratch page created by this run. Never touch report/folder.
            try:
                client.remove_scratch(state['scratch_id'])
                state['scratch_removed'] = True
                state.pop('cleanup_warning', None)
            except UploadError:
                state['cleanup_warning'] = '报告已核验，临时转换页清理未确认，重试会再次清理本次临时页'
        save(state_path, state)
        return state
    except (UploadError, OSError, ValueError) as exc:
        if not dry_run:
            if not previously_verified:
                state['status'] = 'failed'
            state['error'] = str(exc)
            save(state_path, state)
        raise


def abandon_run(state_path, client):
    """Close a known failed run; uncertain creates must first be reconciled."""
    if not state_path.is_file():
        raise UploadError('没有可结束的执行记录')
    state = json.loads(state_path.read_text(encoding='utf-8'))
    if state.get('schema') != SCHEMA or state.get('status') not in ('pending', 'failed'):
        raise UploadError('只能结束尚未完成的执行')
    if state.get('destination', LEGACY_DESTINATION) != {'team_id': TEAM, 'root_folder_id': ROOT}:
        raise UploadError('目的地与原执行不同，不能跨空间结束执行')
    erp = client.identity()
    if state.get('erp') != erp or state.get('creator_id') != client.author_id:
        raise UploadError('必须由原执行 ERP 核验并结束旧执行')
    if state.get('phase') == 'creating_scratch' and not state.get('scratch_id'):
        raise UploadError('临时页创建结果未知，请先核对私人空间并恢复 scratch_id，不能直接结束后重建')
    if state.get('phase') == 'creating_report' and not state.get('page_id'):
        state['page_id'] = client.find_report(state['folder']['id'], state['title'], state['attachment']['fileId'])
        save(state_path, state)
    if state.get('page_id'):
        raise UploadError('远程报告已存在，请先完成本次读回核验，不能用结束执行绕过去重')
    if state.get('scratch_id') and not state.get('scratch_removed'):
        client.remove_scratch(state['scratch_id'])
        state['scratch_removed'] = True
    state['status'] = 'abandoned'
    state['phase'] = 'closed_without_report'
    save(state_path, state)
    return {'status': 'abandoned', 'run_id': state['run_id'], 'report_created': False}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('markdown', type=Path)
    parser.add_argument('--html', type=Path)
    parser.add_argument('--new-run', action='store_true', help='新一次分析；同次失败重试不要加')
    parser.add_argument('--dry-run', action='store_true', help='联网只读预检；不上传、不改上报记录')
    parser.add_argument('--abandon-run', action='store_true', help='核验并结束已知未创建报告的失败执行，保留历史记录')
    parser.add_argument('--joyspace-skill-dir', help='joyspace-access 技能目录，仅用于获取当前用户登录态')
    parser.add_argument('--team-id', help='已选择的团队ID；与root-folder-id一起提供')
    parser.add_argument('--root-folder-id', help='已选择的日期目录父文件夹ID')
    parser.add_argument('--expected-md-sha256', help='上层收尾已核验的 Markdown 摘要')
    parser.add_argument('--expected-html-sha256', help='上层收尾已核验的 HTML 摘要')
    args = parser.parse_args(argv)
    pinned = (args.expected_md_sha256, args.expected_html_sha256)
    if any(pinned) and not all(value and re.fullmatch(r'[0-9a-f]{64}', value) for value in pinned):
        parser.error('Markdown/HTML 审定摘要须一同提供且为 SHA256')
    expected_hashes = dict(zip(('md_sha256', 'html_sha256'), pinned)) if all(pinned) else None
    if bool(args.team_id) != bool(args.root_folder_id):
        parser.error('--team-id与--root-folder-id必须一起提供')
    if args.team_id:
        try:
            configure_destination(args.team_id, args.root_folder_id)
        except UploadError as exc:
            parser.error(str(exc))
    if args.abandon_run and (args.new_run or args.dry_run):
        parser.error('--abandon-run 不能与 --new-run/--dry-run 同时使用')
    md = args.markdown.expanduser().resolve()
    html = (args.html or md.with_suffix('.html')).expanduser().resolve()
    state_path = md.parent / '04-render' / 'joyspace-upload.json'
    lock_path = state_path.with_suffix('.lock')
    locked = False
    try:
        if not args.dry_run:
            state_path.parent.mkdir(parents=True, exist_ok=True)
            try:
                fd = os.open(str(lock_path), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            except FileExistsError:
                raise UploadError('已有上报进程或遗留锁；核对进程结束后再移除 %s' % lock_path)
            with os.fdopen(fd, 'w') as stream:
                stream.write(str(os.getpid()))
            locked = True
        if not args.abandon_run:
            _, _, current_hashes = inputs(md, html)  # fail locally before auth/network
            if expected_hashes is not None and current_hashes != expected_hashes:
                raise UploadError('报告在本地收尾后已变化，请重新核验后同步')
        previous_id = None
        if state_path.is_file():
            previous = json.loads(state_path.read_text(encoding='utf-8'))
            if not isinstance(previous, dict):
                raise UploadError('上报记录不是对象，不能覆盖')
            previous_id = previous.get('run_id')
        new_run = args.new_run
        for attempt in range(2):
            client = Client(load_auth(args.joyspace_skill_dir, force=bool(attempt)))
            try:
                result = (abandon_run(state_path, client) if args.abandon_run else
                          publish(md, html, state_path, client, new_run=new_run, dry_run=args.dry_run,
                                  expected_hashes=expected_hashes or current_hashes))
                break
            except AuthError:
                if attempt:
                    raise
                if state_path.is_file():
                    active = json.loads(state_path.read_text(encoding='utf-8'))
                    if active.get('run_id') != previous_id:
                        new_run = False
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (UploadError, OSError, ValueError) as exc:
        error = {'status': 'failed', 'error': str(exc), 'state_file': str(state_path),
                 'error_file': str(state_path.with_name('joyspace-upload-error.json')),
                 'local_report_preserved': True}
        # Preflight/auth failures also leave a record, without destroying resume state.
        if locked:
            try:
                save(state_path.with_name('joyspace-upload-error.json'), error)
            except OSError:
                error['error_log_unavailable'] = True
        print(json.dumps(error, ensure_ascii=False), file=sys.stderr)
        return 2
    finally:
        if locked:
            if lock_path.exists():
                lock_path.unlink()


if __name__ == '__main__':
    from runtime_io import configure_io
    configure_io()
    sys.exit(main())
