import sys
from pathlib import Path

#Setup library paths
src_path = Path(__file__).parent / ".." / "src"
src_path = src_path.resolve()
sys.path.append(str(src_path))

#Import local libraries
from avatar import get_avatar, get_helm, get_body, get_body_with_layer

#TESTING DATA
username = "mrdexterssj"
uuid = None

#------------

#All are PNGs in base64
print("===Avatar===")
print(get_avatar(username=username))
print("===Helm===")
print(get_helm(username=username))
print("===Body===")
print(get_body(username=username))
print("===Body & layer===")
print(get_body_with_layer(username=username))