import time
import board
import adafruit_dht
import BlynkLib

BLYNK_AUTH = '...Auth...'

blynk = BlynkLib.Blynk(BLYNK_AUTH, server='blynk.cloud', port=80)


sensor = adafruit_dht.DHT11(board.D4)

print("Starting Blynk DHT11 Monitoring on Pi 5...")


def send_sensor_data():
    try:
        # Read values from sensor
        temp = sensor.temperature
        humi = sensor.humidity

        if humi is not None and temp is not None:
            # Print to local console for debugging
            print(f"Blynk Update -> Temp: {temp:.1f}°C | Hum: {humi:.1f}%")

            # Send to Blynk Virtual Pins
            blynk.virtual_write(0, temp)   # V0 → Temperature
            blynk.virtual_write(1, humi)   # V1 → Humidity
        else:
            print("Sensor returned null reading...")

    except RuntimeError:
        # DHT timing errors are common; ignore and retry
        pass

    except Exception as error:
        sensor.exit()
        raise error


last_send_time = 0

try:
    while True:
        blynk.run()

        # Send data every 5 seconds (avoid flooding Blynk)
        current_time = time.time()
        if current_time - last_send_time > 5.0:
            send_sensor_data()
            last_send_time = current_time

except KeyboardInterrupt:
    print("\nStopping program...")
    sensor.exit()