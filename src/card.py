from card_utils import Card
from main import cache, app
import secrets
import logging

@app.route("/subscribepreview", methods=["POST"])
def subscribe_preview(data) -> str:
    #Generate a card with given data
    c = Card(data=data)
    #Generate an identifier
    idtf = secrets.token_urlsafe(8)
    #Append to cache
    cache.update({idtf: c})

    #PENDING: although getting the same token is EXTREMELY UNLIKELY, check for that and handle it

@app.route("/cardpreview", methods=["POST"])
def fetch_preview(data, identifier: str):
    if not identifier:
        logging.warning("Request attempted without sending data")
        raise ValueError("Invalid value: Data not defined")
    
    if identifier:
        if not identifier in cache:
            logging.warning("Request attempted to operate on non existant Card objects")
            raise ValueError("Invalid value: Identifier not registered in cache")

        c = cache[identifier]
        return c.gen_svg_card(preview=True) #WARNING: Don't run, as this doesn't return b64 yet
        #This return gives back the full card, not good, this must be replaced for the preview() method