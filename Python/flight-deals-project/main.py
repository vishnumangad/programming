import requests_cache
requests_cache.install_cache("flight_cache")
from data_manager import DataManager
from pprint import pprint
data_manager=DataManager()
sheet_data=data_manager.sheet_data['prices']
pprint(sheet_data)

