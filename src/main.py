# This is the app's entrypoint
# It sets up env vars and loads config, then launches the GUI

from PySide6.QtWidgets import QApplication
from setup_ui import MainWindow
import sys
import argparse
from base64 import b64decode
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey, Ed25519PrivateKey
from dotenv import load_dotenv
from pathlib import Path
import traceback
from os import getenv
from ui.card_bin import CARD_BACK_B64, CARD_FRONT_B64
import logging
from flask import Flask
import weakref

#Set up logger
logging.basicConfig(
    format="[%(asctime)s] [%(levelname)s] %(message)s",
    datefmt="%Y/%m/%d %H:%M:%S",
    level=logging.DEBUG,
    filename="log.txt",
    filemode="w"
    )

console = logging.StreamHandler()
console.setLevel(logging.INFO)
console.setFormatter(logging.Formatter("[%(asctime)s] [%(levelname)s] %(message)s", datefmt="%Y/%m/%d %H:%M:%S"))
logging.getLogger().addHandler(console)

logging.info("Application started!")

#Setup argument parser
argparser = argparse.ArgumentParser()
argparser.add_argument("--private-key", type=str, help="Input the private key to be used for card signing")
argparser.add_argument("--public-key", type=str, help="Input the public key to be used for card validation")
argparser.add_argument("--env", type=str, help="Path where the .env file is located")
args = argparser.parse_args()

if args.env == None:
    env_path = str(Path(".env").resolve())
else:
    try:
        env_path = str(Path(args.env).expanduser().resolve())
    except Exception as e:
        logging.warning(f"Bad argument: --env: {args.env}", stack_info=True, exc_info=True)

#=====Detect private (and public) key=====
#Detect from args
b64_private_key = args.private_key
b64_public_key = args.public_key

#Detect from .env
if b64_private_key == None or b64_public_key == None:
    logging.info("No keys specified through args")
    logging.info("Attempting to load from .env file")
    try:
        load_dotenv(env_path)
        logging.info(f"env path: {env_path}")
        b64_public_key = getenv("TAIGA_PUBLIC_KEY")
        b64_private_key = getenv("TAIGA_PRIVATE_KEY")
    except Exception:
        logging.warning("No .env file found or couldn't load.")

#Detect from env vars
if b64_private_key == None or b64_public_key == None:
    logging.info("Couldn't load keys from .env file")
    logging.info("Attempting to load from environment variables")
    b64_public_key = getenv("TAIGA_PUBLIC_KEY")
    b64_private_key = getenv("TAIGA_PRIVATE_KEY")

#Final check
if b64_public_key == None or b64_public_key == None:
    logging.critical("No keys detected")
    raise TypeError("Some of your keys weren't properly set or retrieved, please make sure you specify both through the same method")

#=========================================

#Decrypt and reconstruct Private and Public keys
PRIVATE_KEY = Ed25519PrivateKey.from_private_bytes(b64decode(b64_private_key))
PUBLIC_KEY  = Ed25519PublicKey.from_public_bytes(b64decode(b64_public_key))

#Setup flask
app = Flask(__name__)

#Setup caching
cache = weakref.WeakValueDictionary() #"hash": Card()

#Decode and load card .svg files
try:
    CARD_FRONT = b64decode(CARD_FRONT_B64).decode('utf-8')
    CARD_BACK = b64decode(CARD_BACK_B64).decode('utf-8')
except:
    logging.critical("Error decoding card .svg files", exc_info=True, stack_info=True)
    traceback.print_exc()
    raise RuntimeError("Error decoding card .svg files")

#User agent
HEADERS = {'user-agent': 'my-app/0.0.1'}

#Launch GUI
if __name__ == "__main__":
    appqt = QApplication(sys.argv)
    window = MainWindow(appqt)
    window.show()

    sys.exit(appqt.exec())