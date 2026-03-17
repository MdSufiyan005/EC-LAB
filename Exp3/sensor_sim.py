import requests
import random
import time
import os


SERVICE_A_URL = os.getenv("SERVICE_A_URL", "http://data-logger:8000/log")

print("Simulator started. Sending data every 10 seconds...")


def generate_temperature():
    """Generate random temperature value."""
    return round(random.uniform(20.0, 30.0), 2)


def send_data(temp):
    """Send temperature data to API."""
    try:
        response = requests.post(
            SERVICE_A_URL,
            json={"temperature": temp},
            timeout=5
        )
        print(f"Sent temp {temp}°C | Status: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"Connection Error: {e}")

try:
    while True:
        temperature = generate_temperature()
        send_data(temperature)

        # Wait before next request
        time.sleep(10)

except KeyboardInterrupt:
    print("\nSimulator stopped.")