import time
import board
import adafruit_dht


sensor = adafruit_dht.DHT11(board.D4)

print("Reading DHT Sensor on Pi 5 (GPIO 4)...")

try:
    while True:
        try:
            # Attempt to read values
            temperature_c = sensor.temperature
            humidity = sensor.humidity

            if humidity is not None and temperature_c is not None:
                print(f"Temp: {temperature_c:.1f} °C | Humidity: {humidity}%")
            else:
                print("Sensor reading empty, retrying...")

        except RuntimeError as error:
            # Timing errors are common on Pi 5; just retry
            print(f"Runtime error: {error}")
            time.sleep(2.0)
            continue

        # DHT sensors require a 2-second polling interval
        time.sleep(2.0)

except KeyboardInterrupt:
    print("\nExiting...")
    sensor.exit()

except Exception as error:
    sensor.exit()
    raise error