import requests
import re
import os
from dotenv import load_dotenv
load_dotenv(override=True)
USERNAME=os.getenv("USERNAME")
TOKEN=os.getenv("TOKEN")
print("Username valid:", bool(re.fullmatch(
    r"[a-z][a-z0-9-]{1,32}", USERNAME
)))
print(repr(USERNAME))
print(len(USERNAME))
user_params={
    
    "token":TOKEN,
    "username":USERNAME,
    "agreeTermsOfService":"yes",
    "notMinor":"yes"
}
response=requests.post("https://pixe.la/v1/users", json=user_params)
print(response.text)