class FlightData:
    def __init__(self, price, origin_airport, destination_airport, out_date, return_date):
        self.price=price
        self.origin_airport=origin_airport
        self.destination_airport=destination_airport
        self.out_date=out_date
        self.return_date=return_date
def find_cheapest_flight(data, return_date):
    if not data:
        return FlightData("N/A", "N/A", "N/A", "N/A", "N/A")
    all_flights = data.get("best_flights", []) + data.get("other_flights", [])
    if not all_flights:
        return FlightData("N/A", "N/A", "N/A", "N/A", "N/A")
    valid_flights = []
    for flight in all_flights:
        try:
            flight["price"]
            valid_flights.append(flight)
        except KeyError:
            continue
    if not valid_flights:
        return FlightData("N/A", "N/A", "N/A", "N/A", "N/A")
    cheapest_flight = min(valid_flights, key=lambda flight: flight["price"])
    price = cheapest_flight["price"]
    origin_airport = cheapest_flight["flights"][0]["departure_airport"]["id"]
    destination_airport = cheapest_flight["flights"][-1]["arrival_airport"]["id"]
    out_date = cheapest_flight["flights"][0]["departure_airport"]["time"].split(" ")[0]
    return FlightData(
        price,
        origin_airport,
        destination_airport,
        out_date,
        return_date
    )    