import requests
from base64 import b64encode
from main import HEADERS

def get_avatar(username: str=None, uuid: str=None):
    if username:
        avatar = requests.get(f"https://crafthead.net/avatar/{username}", headers=HEADERS)
        b64_avatar = b64encode(avatar.content)
        return b64_avatar
    elif uuid:
        avatar = requests.get(f"https://crafthead.net/avatar/{uuid}", headers=HEADERS)
        b64_avatar = b64encode(avatar.content)
        return b64_avatar

def get_helm(username: str=None, uuid: str=None):
    if username:
        helm = requests.get(f"https://crafthead.net/helm/{username}", headers=HEADERS)
        b64_helm = b64encode(helm.content)
        return b64_helm
    elif uuid:
        helm = requests.get(f"https://crafthead.net/helm/{uuid}", headers=HEADERS)
        b64_helm = b64encode(helm.content)
        return b64_helm

def get_body(username: str=None, uuid:str=None):
    if username:
        body = requests.get(f"https://crafthead.net/body/{username}", headers=HEADERS)
        b64_body = b64encode(body.content)
        return b64_body
    elif uuid:
        body = requests.get(f"https://crafthead.net/body/{uuid}", headers=HEADERS)
        b64_body = b64encode(body.content)
        return b64_body

def get_body_with_layer(username: str=None, uuid:str=None):
    if username:
        body = requests.get(f"https://crafthead.net/armor/body/{username}", headers=HEADERS)
        b64_body = b64encode(body.content)
        return b64_body
    elif uuid:
        body = requests.get(f"https://crafthead.net/armor/body/{uuid}", headers=HEADERS)
        b64_body = b64encode(body.content)
        return b64_body

#Tests in /tests
