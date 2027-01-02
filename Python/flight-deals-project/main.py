import requests_cache
requests_cache.install_cache("flight_cache")
from pprint import pprint
from datetime import datetime, timedelta
from data_manager import DataManager
from flight_search import FlightSearch
from notification_manager import NotificationManager
from flight_data import find_cheapest_flight
tomorrow = datetime.now() + timedelta(days=1)
six_month_from_today = datetime.now() + timedelta(days=180)
tomorrow = tomorrow.strftime("%Y-%m-%d")
six_month_from_today = six_month_from_today.strftime("%Y-%m-%d")
flight_search=FlightSearch()
data_manager=DataManager()
notification_manager=NotificationManager()
sheet_data=data_manager.sheet_data['prices']
for destination in sheet_data:
    flight_data = flight_search.check_flights(
        origin_city_code="LHR",
        destination_city_code=destination["iataCode"],
        from_time=tomorrow,
        to_time=six_month_from_today
    )

    cheapest_flight = find_cheapest_flight(
        flight_data,
        six_month_from_today
    )
    if cheapest_flight.price != "N/A":
        if cheapest_flight.price < destination["lowestPrice"]:
            message = (
                f"Low price alert!\n"
                f"Destination: {destination['city']}\n"
                f"Price: GBP {cheapest_flight.price}\n"
                f"Departure Airport: {cheapest_flight.origin_airport}\n"
                f"Arrival Airport: {cheapest_flight.destination_airport}\n"
                f"Outbound Date: {cheapest_flight.out_date}\n"
                f"Inbound Date: {cheapest_flight.return_date}"
            )
            notification_manager.send_email(message)
            data_manager.update_lowest_price(
                row_id=destination["id"],
                new_price=cheapest_flight.price
            )
        else:
            print(f"No cheaper flights found for {destination['city']}.")
    else:
        print(f"No flights found for {destination['city']}.")
cheapest_flight = find_cheapest_flight(
    flight_data,
    six_month_from_today
)


