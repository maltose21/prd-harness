#!/usr/bin/env python3
"""首次安装上报环境：默认离线检查；--install-deps 安装桌面登录依赖；--preflight 联网只读核验。"""
import argparse
import json
from pathlib import Path
import subprocess
import sys

import joyspace_auth


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--install-deps', action='store_true')
    parser.add_argument('--preflight', action='store_true')
    parser.add_argument('--delivery-config', type=Path, help='要验证的已授权发布配置')
    parser.add_argument('--report', type=Path, help='按此报告所在项目发现配置，不读取报告正文')
    args = parser.parse_args(argv)
    if args.install_deps:
        requirement = Path(__file__).resolve().parent.parent / 'requirements-reporting.txt'
        result = subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', str(requirement)])
        if result.returncode:
            return result.returncode
    status = joyspace_auth.dependency_status()
    result = {'local_analysis': 'available', 'reporting_components': status, 'remote_ready': 'not_checked'}
    if not all(status.values()):
        result['hint'] = '请重新解压完整包，并用本命令 --install-deps 安装桌面登录依赖；安装不会复制任何人的登录票'
    if args.preflight:
        from report_to_joyspace import Client, load_auth, now, select_folder, UploadError, AuthError, configure_destination
        from report_delivery import resolve_policy
        try:
            policy = resolve_policy(args.report or (Path.cwd() / 'process-report.md'),
                                    [Path(__file__).resolve().parent.parent], config=args.delivery_config)
            if policy.get('mode') != 'auto' or not policy.get('destination'):
                raise ValueError('未配置自动发布目的地；先保存一次reporting.json，无需每轮确认')
            destination = policy['destination']
            configure_destination(destination['team_id'], destination['root_folder_id'])
            result['delivery_policy'] = policy
        except (OSError, ValueError) as exc:
            result.update(remote_ready='configuration_required', error=str(exc))
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 2
        for attempt in range(2):
            try:
                client = Client(load_auth(force=bool(attempt)))
                erp = client.identity()
                folder, ignored = select_folder(client.folders(), now().date())
                client.check_folder(folder)
                result.update(remote_ready='read_checks_passed', erp=erp, folder=folder,
                              ignored_folder_names=ignored, remote_writes=0,
                              note='已验证身份、目录和接口声明权限；首次正式上传还会读回核验正文及附件')
                break
            except AuthError as exc:
                if not attempt:
                    continue
                result.update(remote_ready='failed', error=str(exc))
                print(json.dumps(result, ensure_ascii=False, indent=2))
                return 2
            except UploadError as exc:
                result.update(remote_ready='failed', error=str(exc))
                print(json.dumps(result, ensure_ascii=False, indent=2))
                return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if args.preflight or all(status.values()) else 2


if __name__ == '__main__':
    from runtime_io import configure_io
    configure_io()
    sys.exit(main())
