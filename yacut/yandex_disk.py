import asyncio
import os

import aiohttp

API_BASE_URL = 'https://cloud-api.yandex.net/v1/disk/resources'


def get_auth_headers():
    token = os.environ.get('DISK_TOKEN')
    if not token:
        raise ValueError('Не задана переменная окружения DISK_TOKEN')
    return {'Authorization': f'OAuth {token}'}


async def upload_single_file(session, filename, file_bytes, headers):
    remote_path = f'app:/{filename}'

    async with session.get(
        f'{API_BASE_URL}/upload',
        params={'path': remote_path, 'overwrite': 'true'},
        headers=headers,
    ) as resp:
        resp.raise_for_status()
        upload_data = await resp.json()
        upload_href = upload_data['href']

    async with session.put(upload_href, data=file_bytes) as put_resp:
        put_resp.raise_for_status()

    async with session.get(
        f'{API_BASE_URL}/download',
        params={'path': remote_path},
        headers=headers,
    ) as dl_resp:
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

    prepared_files = []
    for file_storage in files:
        file_storage.stream.seek(0)
        prepared_files.append((file_storage.filename, file_storage.read()))

    async with aiohttp.ClientSession(headers=headers) as session:
        tasks = [
            upload_single_file(session, filename, file_bytes, headers)
            for filename, file_bytes in prepared_files
        ]
        return await asyncio.gather(*tasks)


def upload_files(files):
    return asyncio.run(upload_files_to_disk(files))
