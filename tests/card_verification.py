import sys
from pathlib import Path

#Setup library paths
src_path = Path(__file__).parent / ".." / "src"
src_path = src_path.resolve()
sys.path.append(str(src_path))

#Import local libraries
from card_utils import verify_signature

#TESTING DATA

signature = "bXJkZXh0ZXJzc2o7MDAwMDAwMDAwMDAwO3ZkdDozMS8xMi8yMDMw.tGhAhFbKoLuDEayeqALOjD6d6OQdX1xsGmoJ1C7JxoL2IpNfkPde1JclHumN95HBOw3mYamnduoVCQUi77TbDQ=="
#signature = "Invalid.Invalid" #This tests the Invalid verification token, used as a placeholder for preview cards

#------------

print("Passed verification: " + str(verify_signature(signature)))