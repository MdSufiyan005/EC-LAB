from flask import Flask, render_template
import requests

app = Flask(__name__)

# CONFIGURATION: MIT ADT University, Loni Kalbhor
LAT = 18.491
LON = 74.018
LOCATION = "MIT ADT Campus, Loni Kalbhor"

# Open-Meteo API URL (Free, No Key required)
URL = (
    f"https://api.open-meteo.com/v1/forecast"
    f"?latitude={LAT}&longitude={LON}"
    f"&current=temperature_2m,relative_humidity_2m"
)


@app.route('/')
def home():
    temp = "--"
    humidity = "--"

    try:
        # 1. Request data from the cloud
        response = requests.get(URL, timeout=5)
        data = response.json()

        # 2. Parse the JSON response
        current = data.get('current', {})
        temp = current.get('temperature_2m', 'N/A')
        humidity = current.get('relative_humidity_2m', 'N/A')

    except Exception as e:
        print(f"Error: {e}")

    # 3. Render the HTML with the data
    return render_template(
        'index.html',
        place=LOCATION,
        temp=temp,
        hum=humidity
    )


if __name__ == '__main__':
    # Run on Port 5000, accessible to the network
    app.run(host='0.0.0.0', port=5000, debug=True)