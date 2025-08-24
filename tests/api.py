from urllib.parse import urlencode

import requests

import config

ADVERTISEMENTS_URL = f'{config.APP_URL}/api/v1/advertisements/'

def get_advertisement(aid: int) -> requests.Response:
    return requests.get(f'{ADVERTISEMENTS_URL}{aid}')

def post_advertisement(data: dict) -> requests.Response:
    return requests.post(ADVERTISEMENTS_URL, json=data)

def patch_advertisement(aid: int, data: dict) -> requests.Response:
    return requests.patch(f'{ADVERTISEMENTS_URL}{aid}', json=data)

def delete_advertisement(aid) -> requests.Response:
    return requests.delete(f'{ADVERTISEMENTS_URL}{aid}')

def search_advertisement(**kwargs) -> requests.Response:
    return requests.get(f'{ADVERTISEMENTS_URL}?' + urlencode(kwargs))
