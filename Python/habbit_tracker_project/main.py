import requests
import os
from dotenv import load_dotenv
load_dotenv(override=True)
USERNAME=os.getenv("USERNAME")
TOKEN=os.getenv("TOKEN")
ID=os.getenv("ID")
pixela_endpoint='https://pixe.la/v1/users'
user_params={
    
    "token":TOKEN,
    "username":USERNAME,
    "agreeTermsOfService":"yes",
    "notMinor":"yes"
}
graph_endpoint=f"{pixela_endpoint}/{USERNAME}/graphs"
graph_params={
    "id":ID,
    "name":"Cycling graph",
    "unit":"km",
    "type":"float",
    "color":"sora"
}
headers={
    'X-USER-TOKEN':TOKEN
}
response=requests.post(url=graph_endpoint, json=graph_params, headers=headers)
print(response.text)