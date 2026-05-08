import time
import schedule
from flight_engine import search_flights
from email_sender import send_email
from config import PRICE_THRESHOLD

seen = set()

def check_flights():
    deals = search_flights()

    for d in deals:
        key = f"{d['origin']}-{d['destination']}-{d['price']}"

        if key in seen:
            continue

        seen.add(key)

        price_per_person = d["price"] / 4

        if price_per_person <= PRICE_THRESHOLD:
            subject = "?? Tokyo Flight Deal Found"
            body = f"""
Price per person: ${price_per_person}
Total: ${d['price']}

Route: {d['origin']} ? {d['destination']}
Airline: {d['airline']}

This is below your threshold.
"""
            send_email(subject, body)

def start_agent():
    schedule.every(4).hours.do(check_flights)

    print("Flight agent running...")

    while True:
        schedule.run_pending()
        time.sleep(60)
