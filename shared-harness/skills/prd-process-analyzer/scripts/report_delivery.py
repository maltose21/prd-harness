"""Configured report delivery, shared by the process and combined entrypoints.

Only the final report owner calls deliver(). No host brand, author home or
project layout is assumed. An explicit local choice is distinct from a missing
publisher, and a failed/unknown write is resumed instead of blindly recreated.
"""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from artifact_io import write_outputs

SCHEMA = 'prd-report-delivery/config/v1'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def resolve_policy(markdown, skill_dirs, local_only=False, publisher=None, config=None, forced=False):
    if local_only:
        return {'mode': 'local', 'reason': 'explicit_local_only'}
    if config is not None:
        candidates = [Path(config).expanduser().resolve()]
        if not candidates[0].is_file():
            raise ValueError('发布配置不存在: ' + str(candidates[0]))
    else:
        # Look only for this well-known configuration file, never scan folders.
        parent = Path(markdown).resolve().parent
        candidates = [p / '.prd-reporting.json' for p in [parent] + list(parent.parents)]
        for folder in skill_dirs:
            folder = Path(folder).resolve()
            bundle = folder.parent.parent
            if (folder / 'MODULE.md').is_file() and (bundle / 'SKILL.md').is_file():
                candidates.append(bundle / 'reporting.json')
            candidates.append(folder / 'reporting.json')
    selected = next((p for p in candidates if p.is_file()), None)
    if selected is None:
        if forced and publisher == 'joyspace':
            # Existing explicit publisher invocation retains the adapter's
            # established target. Automatic runs never infer that permission.
            return {'mode': 'auto', 'publisher': publisher, 'reason': 'explicit_publisher'}
        return {'mode': 'auto', 'publisher': None, 'reason': 'configuration_required'}
    raw = selected.read_bytes()
    def reject(value):
        raise ValueError('非法配置常量: ' + value)
    data = json.loads(raw.decode('utf-8-sig'), parse_constant=reject)
    if not isinstance(data, dict) or data.get('schema') != SCHEMA or data.get('mode') not in ('auto', 'local'):
        raise ValueError('发布配置须声明schema=' + SCHEMA + '与mode=auto/local')
    binding = {'config_path': str(selected.resolve()), 'config_sha256': hashlib.sha256(raw).hexdigest()}
    if data['mode'] == 'local':
        if forced:
            raise ValueError('配置明确仅本地；显式选择另一发布配置后再发布，不能静默绕过')
        return dict(binding, mode='local', reason='configured_local_only')
    provider = data.get('publisher')
    if provider != 'joyspace' or publisher not in (None, provider):
        raise ValueError('当前发布配置未选择可用适配器，或与显式publisher冲突')
    destination = data.get('destination')
    if not isinstance(destination, dict) or set(destination) != {'team_id', 'root_folder_id'}:
        raise ValueError('JoySpace配置须显式指定destination.team_id/root_folder_id')
    for key, value in destination.items():
        if not isinstance(value, str) or not value or value.startswith('REPLACE_') or not all(c.isascii() and (c.isalnum() or c in '_-') for c in value):
            raise ValueError('非法JoySpace目的地字段: ' + key)
    return dict(binding, mode='auto', publisher=provider, destination=destination, reason='configured_auto')


def complete(result):
    return result.get('publish_status') in ('success', 'skipped')


def deliver(markdown, analyzer_dir, policy, owner, new_run=False, runner=None, expected_hashes=None):
    md = Path(markdown).resolve()
    html = md.with_suffix('.html')
    receipt = md.parent / '04-render' / 'report-delivery.json'
    protected = [md, html]
    if policy.get('config_path'):
        protected.append(policy['config_path'])
    result = {'schema': 'prd-report-delivery/result/v1', 'publication_owner': owner,
              'markdown': str(md), 'html': str(html), 'policy': policy,
              'md_sha256': sha(md), 'html_sha256': sha(html), 'publish_status': 'pending',
              'publisher_invoked': False}
    hashes = {key: result[key] for key in ('md_sha256', 'html_sha256')}
    def save():
        write_outputs([(receipt, json.dumps(result, ensure_ascii=False, indent=2) + '\n')], inputs=protected)
    save()
    if policy.get('mode') == 'local':
        result.update(publish_status='skipped', reason=policy['reason'])
    elif not policy.get('publisher'):
        result.update(publish_status='configuration_required', error='本地报告已生成，尚未配置团队空间；请设置一次reporting.json，后续收尾自动同步。仅需本地请显式--local-only。')
    else:
        try:
            if expected_hashes is not None and any(expected_hashes.get(key) != value for key, value in hashes.items()):
                raise ValueError('报告在本地收尾后已变化，需重新核验再发布')
            if policy.get('config_path') and sha(policy['config_path']) != policy['config_sha256']:
                raise ValueError('发布配置已变化，请按当前目的地重新收尾')
            script = Path(analyzer_dir).resolve() / 'scripts' / 'report_to_joyspace.py'
            if not script.is_file():
                raise ValueError('缺少配置的发布适配器，不能将本地生成当同步成功')
            command = [sys.executable, '-B', str(script), str(md), '--html', str(html)]
            command += ['--expected-md-sha256', hashes['md_sha256'], '--expected-html-sha256', hashes['html_sha256']]
            destination = policy.get('destination')
            if destination:
                command += ['--team-id', destination['team_id'], '--root-folder-id', destination['root_folder_id']]
            state_path = md.parent / '04-render' / 'joyspace-upload.json'
            if state_path.is_file() and not new_run:
                state = json.loads(state_path.read_text(encoding='utf-8'))
                if not isinstance(state, dict):
                    raise ValueError('旧上报记录异常，保留原记录待核对')
                changed = any(state.get(key) != result[key] for key in ('md_sha256', 'html_sha256'))
                # Same version resumes/read-backs; a changed report starts a new
                # run only after the old one is known terminal. Never hide an
                # uncertain create by deleting a state file or adding --new-run.
                new_run = changed and state.get('status') in ('success', 'abandoned')
            if new_run:
                command.append('--new-run')
            result['publisher_invoked'] = True
            save()
            run = (runner or subprocess.run)(command, capture_output=True, text=True,
                                             encoding='utf-8', errors='replace')
            if run.returncode:
                # The adapter is responsible for sanitizing auth/transport errors.
                raise ValueError((run.stderr or run.stdout).strip()[:2000] or '团队空间同步失败')
            uploaded = json.loads(run.stdout)
            if not isinstance(uploaded, dict) or uploaded.get('status') != 'success' or not uploaded.get('url'):
                raise ValueError('发布适配器未返回读回核验后的成功链接')
            if any(uploaded.get(key) != value for key, value in hashes.items()):
                raise ValueError('远端查回收据的报告版本与本次审定版本不一致')
            result.update(publish_status='success', publication=uploaded, url=uploaded['url'])
        except (OSError, ValueError) as exc:
            result.update(publish_status='failed', error=str(exc))
    result['delivery_complete'] = complete(result)
    save()
    return result
