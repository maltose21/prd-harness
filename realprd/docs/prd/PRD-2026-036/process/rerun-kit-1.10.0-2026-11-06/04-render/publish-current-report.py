#!/usr/bin/env python3
"""运行指定包原上报器；限制为已授权目录与Zero注入登录态。"""
import os
import sys
from pathlib import Path

scripts = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(scripts))
import report_to_joyspace as uploader
import joyspace_auth


def injected_auth(skill_dir=None, force=False):
    if force:
        raise uploader.UploadError('宿主SSO登录态已失效，停止上报；请在Zero完成登录，不读取桌面凭证或Cookie数据库')
    token = joyspace_auth._token(os.environ.get('SSO_TOKEN'))
    if not token:
        raise uploader.UploadError('未取得Zero注入的SSO登录态，停止上报；不使用桌面凭证兜底')
    return token


original_check = uploader.Client.check_folder


def authorized_folder(client, folder):
    if folder.get('id') != '7WqARMTwC6dS2OjiaGiI':
        raise uploader.UploadError('自动匹配目录与用户授权目录不一致，停止上报')
    return original_check(client, folder)


uploader.load_auth = injected_auth
uploader.Client.check_folder = authorized_folder
sys.exit(uploader.main(sys.argv[2:]))
