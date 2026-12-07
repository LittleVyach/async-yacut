import asyncio
import os
from urllib.parse import quote

import aiohttp

API_BASE_URL = 'https://cloud-api.yandex.net/v1/disk/resources'


def get_auth_headers():
    token = os.environ.get('DISK_TOKEN')
    return {'Authorization': f'OAuth {token}'}


async def upload_single_file(session, file_storage, headers):
    filename = file_storage.filename
    remote_path = f'app:/{filename}'
    encoded_path = quote(remote_path)

    upload_url_endpoint = (
        f'{API_BASE_URL}/upload?path={encoded_path}&overwrite=true'
    )
    async with session.get(upload_url_endpoint, headers=headers) as resp:
        resp.raise_for_status()
        upload_data = await resp.json()
        upload_href = upload_data['href']

    file_bytes = file_storage.read()
    async with session.put(upload_href, data=file_bytes) as put_resp:
        put_resp.raise_for_status()

    download_endpoint = f'{API_BASE_URL}/download?path={encoded_path}'
    async with session.get(download_endpoint, headers=headers) as dl_resp:
        dl_resp.raise_for_status()
        dl_data = await dl_resp.json()
        return {
            'filename': filename,
            'download_url': dl_data['href'],
        }


async def upload_files_to_disk(files):
    if not files:
        return []
    headers = get_auth_headers()
    async with aiohttp.ClientSession(headers=headers) as session:
        tasks = [
            upload_single_file(session, file_storage, headers)
            for file_storage in files
        ]
        return await asyncio.gather(*tasks)


def upload_files(files):
    return asyncio.run(upload_files_to_disk(files))
