import os
from dotenv import load_dotenv
from datetime import datetime
import requests
today=datetime.now()
date=today.strftime('%d/%m/%Y')
time=today.strftime('%H:%M:%S')
load_dotenv()
APP_ID=os.getenv("APP_ID")
API_KEY=os.getenv("API_KEY")
SHEETY_ENDPOINT=os.getenv("SHEETY_ENDPOINT")
SHEETY_USERNAME=os.getenv("SHEETY_USERNAME")
SHEETY_PASSWORD=os.getenv("SHEETY_PASSWORD")
BASE_URL="https://app.100daysofpython.dev"
headers={
     'x-app-id':APP_ID,
     'x-app-key':API_KEY
}
query=input("Tell me what exercise you did today:")
request={
    'query':query
}
request_url=f"{BASE_URL}/v1/nutrition/natural/exercise"
response=requests.post(url=request_url, json=request, headers=headers)
data=response.json()
for exercise in data["exercises"]:
    sheet_inputs={
        'workout':{
            "date":date,
            "time":time,
            "exercise":exercise['name'].title(),
            "duration":exercise['duration_min'],
            "calories":exercise['nf_calories']
        }
    }
sheet_response=requests.post(url=SHEETY_ENDPOINT, json=sheet_inputs, auth=(SHEETY_USERNAME, SHEETY_PASSWORD))
print(sheet_response.text)