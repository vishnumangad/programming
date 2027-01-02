import requests_cache
requests_cache.install_cache("flight_cache")
from pprint import pprint
from datetime import datetime, timedelta
from data_manager import DataManager
from flight_search import FlightSearch
tomorrow = datetime.now() + timedelta(days=1)
six_month_from_today = datetime.now() + timedelta(days=180)
tomorrow = tomorrow.strftime("%Y-%m-%d")
six_month_from_today = six_month_from_today.strftime("%Y-%m-%d")
flight_search=FlightSearch()
flight_data=flight_search.check_flights(
    origin_city_code="LHR",
    destination_city_code="CDG",
    from_time=tomorrow,
    to_time=six_month_from_today
)
pprint(flight_data)
data_manager=DataManager()
sheet_data=data_manager.sheet_data['prices']


