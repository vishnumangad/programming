import requests
import os
from dotenv import load_dotenv
from datetime import datetime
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
today=datetime(year=2026, month=12, day=30)
pixel_creation_endpoint=f"{pixela_endpoint}/{USERNAME}/graphs/{ID}"
pixel_data={
    "date":today.strftime("%Y%m%d"),
    "quantity":"30.68"
}
#response=requests.post(url=pixel_creation_endpoint, json=pixel_data, headers=headers)
#print(response.text)
update_endpoint=f"{pixela_endpoint}/{USERNAME}/graphs/{ID}/{today.strftime("%Y%m%d")}"
new_pixel_data={
    "quantity":"9.74"
}
#response=requests.put(url=update_endpoint, json=new_pixel_data, headers=headers)
#print(response.text)
delete_endpoint=f"{pixela_endpoint}/{USERNAME}/graphs/{ID}/{today.strftime("%Y%m%d")}"
response=requests.delete(url=delete_endpoint, headers=headers)
print(response.text)
