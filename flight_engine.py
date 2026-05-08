import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("AMADEUS_API_KEY")
API_SECRET = os.getenv("AMADEUS_API_SECRET")

TOKEN_URL = "https://test.api.amadeus.com/v1/security/oauth2/token"
FLIGHT_URL = "https://test.api.amadeus.com/v2/shopping/flight-offers"

def get_token():
    data = {
        "grant_type": "client_credentials",
        "client_id": API_KEY,
        "client_secret": API_SECRET
    }

    r = requests.post(TOKEN_URL, data=data)
    return r.json()["access_token"]

def search_flights():
    token = get_token()
    headers = {"Authorization": f"Bearer {token}"}

    results = []

    origins = ["IAD", "DCA", "BWI"]
    destinations = ["HND", "NRT"]

    for origin in origins:
        for dest in destinations:

            params = {
                "originLocationCode": origin,
                "destinationLocationCode": dest,
                "departureDate": "2026-05-28",
                "returnDate": "2026-06-18",
                "adults": 4,
                "currencyCode": "USD",
                "max": 5
            }

            r = requests.get(FLIGHT_URL, headers=headers, params=params)

            if r.status_code != 200:
                continue

            data = r.json()

            for offer in data.get("data", []):
                results.append({
                    "price": float(offer["price"]["total"]),
                    "origin": origin,
                    "destination": dest,
                    "airline": offer["validatingAirlineCodes"][0]
                })

    return results