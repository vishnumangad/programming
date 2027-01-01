import os
from dotenv import load_dotenv
import requests
load_dotenv()
APP_ID=os.getenv("APP_ID")
API_KEY=os.getenv("API_KEY")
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
print(response.text)
