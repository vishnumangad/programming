import os
from dotenv import load_dotenv
import requests
load_dotenv()
class DataManager:
    def __init__(self):
        self.SHEETY_ENDPOINT=os.getenv("SHEETY_ENDPOINT")
        self.SHEETY_USERNAME=os.getenv("SHEETY_USERNAME")
        self.SHEETY_PASSWORD=os.getenv("SHEETY_PASSWORD")
        self.response=requests.get(url=self.SHEETY_ENDPOINT, auth=(self.SHEETY_USERNAME, self.SHEETY_PASSWORD))
        self.sheet_data=self.response.json()
    def update_lowest_price(self, row_id, new_price):
        update_params={"price":{"lowestPrice":new_price}}
        response=requests.put(url=f"{self.SHEETY_ENDPOINT}/{row_id}",json=update_params, auth= (self.SHEETY_USERNAME, self.SHEETY_PASSWORD))
        response.raise_for_status()
        print("Updated")