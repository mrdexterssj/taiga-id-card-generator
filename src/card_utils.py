from base64 import b64encode, b64decode
from pathlib import Path
import traceback
from main import PRIVATE_KEY, PUBLIC_KEY, CARD_BACK, CARD_FRONT
import re
from qrcode import QRCode, constants
from qrcode.image import svg
from barcode import Code128
from cryptography.exceptions import InvalidSignature
import logging

#INFO: this card will be changed to a generic MC Card because I didn't receive permission to use Taiga Assets yet :(

class Card():
    def __init__(self, data: dict):
        self.data = data

    def gen_svg_card(self, ofld: Path, front: bool=True, back: bool=True, preview: bool=False):
        #WARNING: so far, the card saves to disk, but it should not, only return as base64
        if not preview:
            _vt = self._sign_card()
        elif preview:
            logging.info("Generating a preview")
            _vt = "Invalid.Invalid"

        if front:
            with open(f"{str(ofld)}/card_front.svg", "wt") as output_file:
                card_front_formatted = CARD_FRONT.format(
                    pfp=self.data["pfp"], 
                    pfp_small=self.data["pfp_small"], 
                    b64_qrcode=self._gen_qr(_vt), 
                    barcode=self._gen_barcode(), 
                    mc_username=self.data["mc_username"], 
                    id_number=self.data["id_number"],
                    alias=self.data["alias"],
                    city=self.data["city"],
                    occupation=self.data["occupation"],
                    gender=self.data["gender"],
                    valid_date=self.data["valid_date"],
                    issue_date=self.data["issue_date"]
                )
                try:
                    logging.info(f"Saving to: {str(ofld)}/card_front.svg")
                    output_file.write(card_front_formatted)

                    return card_back_formatted
                except Exception as e:
                    traceback.print_exc()
                    logging.error("Error generating the front side of a card", exc_info=True, stack_info=True)

        if back:
            with open(f"{str(ofld)}/card_back.svg", "wt") as output_file:
                card_back_formatted = CARD_BACK.format(
                    username=self.data["contact_username"], 
                    platform=self.data["contact_platform"], 
                    id_image_source=self.data["id_img_source"], 
                    issue_server=self.data["issue_server"], 
                    encryption_code_line_1='self.data["mc_username"]', 
                    encryption_code_line_2='self.data["id_number"]',
                    encryption_code_line_3='self.data["alias"]'
                )
                try:
                    logging.info(f"Saving to: {str(ofld)}/card_back.svg")
                    output_file.write(card_back_formatted)

                    return card_back_formatted
                except Exception as e:
                    traceback.print_exc()
                    logging.error("Error generating the back side of a card", exc_info=True, stack_info=True)

    def _sign_card(self) -> str:
        num_id = ""
        for i in re.findall(r'\d+', self.data["id_number"]):
            num_id += i

        unsigned_str = f"{self.data["mc_username"]};{num_id};vdt:{self.data["valid_date"]}".encode("utf-8")

        #Sign str
        signed_bytes = PRIVATE_KEY.sign(unsigned_str)
        signed_str = b64encode(signed_bytes).decode("utf-8")

        #Construct verification token
        verification_token = b64encode(unsigned_str).decode("utf-8") + "." + signed_str

        return verification_token

    def _gen_qr(self, verification_token) -> str:
        qr_code_gen = QRCode(version=1, error_correction=constants.ERROR_CORRECT_L,)
        qr_code_gen.add_data(verification_token)
        qr_code_gen.make()
        raw_qr_code = qr_code_gen.make_image(image_factory=svg.SvgPathFillImage)
        qr_code = b64encode(raw_qr_code.to_string()).decode("utf-8")

        #Pending: change the layout of the QR Code to make it bigger
        #Or nononono, instead print the card at IRL size to see if the code is legible!!!
        #Update: need to change the qrcode placement
        return qr_code

    def _gen_barcode(self) -> str:
        raw_barcode = Code128(self.data["id_number"])
        b64_barcode = b64encode(raw_barcode.render(text="")).decode("utf-8")

        return b64_barcode


def verify_signature(signature: str) -> bool:
    splt_sigt = signature.split(sep=".")
    verification_success = False
    if splt_sigt[0] == "Invalid" and splt_sigt[1] == "Invalid":
        logging.warning("The Invalid verification token was received. This is caused when attempting to verify a preview card.")
        return verification_success
    
    try:
        PUBLIC_KEY.verify(signature=b64decode(splt_sigt[1]), data=b64decode(splt_sigt[0]))
        verification_success = True
    except InvalidSignature:
        logging.error(f"A verification failed: {splt_sigt[0]}")
    
    return verification_success

# Tests in /tests