import requests

import config


def get_advertisement(aid: int) -> requests.Response:
    return requests.get(f'{config.APP_URL}/api/v1/advertisements/{aid}')

def post_advertisement(data: dict) -> requests.Response:
    return requests.post(
        f'{config.APP_URL}/api/v1/advertisements',
        json=data
    )

def patch_advertisement(aid: int, data: dict) -> requests.Response:
    return requests.patch(
        f'{config.APP_URL}/api/v1/advertisements/{aid}',
        json=data
    )

def delete_advertisement(aid) -> requests.Response:
    return requests.delete(
        f'{config.APP_URL}/api/v1/advertisements/{aid}'
    )
