import sys
import os
import json
import time
import random
from datetime import datetime
from collections import deque

import requests
import paho.mqtt.client as mqtt

# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

# Allow Python to access config.py in the project root
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from config import CHANNEL_ID, WRITE_API_KEY

# Bin configuration
BIN_ID = "BIN_001"
BIN_DEPTH_CM = 30.0

# MQTT configuration
MQTT_BROKER = "localhost"
MQTT_PORT = 1883

MQTT_DATA_TOPIC = f"smartbin/{BIN_ID}/data"
MQTT_ALERT_TOPIC = f"smartbin/{BIN_ID}/alert"

# ThingSpeak configuration
THINGSPEAK_URL = "https://api.thingspeak.com/update.json"
THINGSPEAK_INTERVAL = 15

# Alert configuration
ALERT_THRESHOLD = 80.0
RESET_THRESHOLD = 75.0

# Simulation configuration
SIMULATION_INTERVAL = 3

# Store recent readings for time-to-full calculation
reading_history = deque(maxlen=20)

# Prevent repeated alerts
alert_sent = False


# --------------------------------------------------
# 2. MQTT CONNECTION
# --------------------------------------------------

mqtt_client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2
)

try:
    mqtt_client.connect(MQTT_BROKER, MQTT_PORT, 60)
    mqtt_client.loop_start()

    print("MQTT connected successfully!")

except Exception as error:
    print("MQTT connection failed:", error)
    print("Check whether Mosquitto is running.")


# --------------------------------------------------
# 3. SENSOR SIMULATION
# --------------------------------------------------

fill_level = 10.0


def generate_sensor_data():

    global fill_level

    # Simulate increasing garbage level
    fill_level += random.uniform(0.5, 2.0)
    fill_level = min(fill_level, 100.0)

    # Calculate distance from sensor to garbage
    distance_cm = BIN_DEPTH_CM * (1 - fill_level / 100)

    # Add small sensor measurement variation
    distance_cm += random.uniform(-0.3, 0.3)
    distance_cm = max(0, distance_cm)

    # Simulate temperature and humidity
    temperature = round(random.uniform(25, 35), 2)
    humidity = round(random.uniform(40, 70), 2)

    return {
        "bin_id": BIN_ID,
        "distance_cm": round(distance_cm, 2),
        "fill_level": round(fill_level, 2),
        "temperature": temperature,
        "humidity": humidity,
        "timestamp": datetime.now().isoformat()
    }


# --------------------------------------------------
# 4. TIME-TO-FULL ESTIMATION
# --------------------------------------------------

def calculate_time_to_full(current_data):

    reading_history.append({
        "fill_level": current_data["fill_level"],
        "timestamp": time.time()
    })

    if len(reading_history) < 2:
        return None

    first_reading = reading_history[0]
    latest_reading = reading_history[-1]

    elapsed_minutes = (
        latest_reading["timestamp"] - first_reading["timestamp"]
    ) / 60

    if elapsed_minutes <= 0:
        return None

    fill_difference = (
        latest_reading["fill_level"] - first_reading["fill_level"]
    )

    filling_rate = fill_difference / elapsed_minutes

    if filling_rate <= 0:
        return None

    time_to_full = (
        100 - current_data["fill_level"]
    ) / filling_rate

    return round(time_to_full, 2)


# --------------------------------------------------
# 5. THINGSPEAK CLOUD UPLOAD
# --------------------------------------------------

def upload_to_thingspeak(data, time_to_full):

    payload = {
        "api_key": WRITE_API_KEY,
        "field1": data["fill_level"],
        "field2": data["distance_cm"],
        "field3": data["temperature"],
        "field4": data["humidity"],
        "field5": time_to_full if time_to_full is not None else ""
    }

    try:
        response = requests.post(
            THINGSPEAK_URL,
            params=payload,
            timeout=10
        )

        if response.status_code == 200:

            result = response.json()

            if result.get("entry_id"):
                print("ThingSpeak: Data uploaded successfully!")
            else:
                print("ThingSpeak: Upload not accepted. Check API key/channel.")

        else:
            print("ThingSpeak HTTP error:", response.status_code)

    except requests.exceptions.RequestException as error:
        print("ThingSpeak connection error:", error)


# --------------------------------------------------
# 6. MQTT SENSOR DATA PUBLISHING
# --------------------------------------------------

def publish_sensor_data(data):

    try:
        message = json.dumps(data)

        result = mqtt_client.publish(
            MQTT_DATA_TOPIC,
            message
        )

        if result.rc == mqtt.MQTT_ERR_SUCCESS:
            print("MQTT: Sensor data published!")

        else:
            print("MQTT: Publishing failed.")

    except Exception as error:
        print("MQTT publishing error:", error)


# --------------------------------------------------
# 7. BIN LEVEL ALERT SYSTEM
# --------------------------------------------------

def check_bin_alert(data):

    global alert_sent

    current_level = data["fill_level"]

    # Send an alert once when the bin crosses 80%
    if current_level > ALERT_THRESHOLD and not alert_sent:

        alert = {
            "bin_id": BIN_ID,
            "alert": "BIN_LEVEL_HIGH",
            "fill_level": current_level,
            "message": "Warning! Bin is more than 80% full.",
            "timestamp": datetime.now().isoformat()
        }

        mqtt_client.publish(
            MQTT_ALERT_TOPIC,
            json.dumps(alert)
        )

        print("\nWARNING: BIN LEVEL EXCEEDED 80%!")
        print("MQTT: High-level alert published!\n")

        alert_sent = True

    # Re-arm the alert after the bin level falls to 75% or below
    elif current_level <= RESET_THRESHOLD:

        alert_sent = False


# --------------------------------------------------
# 8. MAIN SIMULATION LOOP
# --------------------------------------------------

def main():

    print("\n======================================")
    print(" SMART WASTE MANAGEMENT SYSTEM")
    print(" SIMULATION STARTED")
    print("======================================\n")

    last_thingspeak_upload = 0

    try:

        while True:

            # Generate simulated sensor readings
            current_data = generate_sensor_data()

            # Estimate time required to fill the bin
            time_to_full = calculate_time_to_full(current_data)

            current_data["time_to_full_minutes"] = time_to_full

            # Display sensor readings
            print("\n---------- SENSOR DATA ----------")

            print(json.dumps(current_data, indent=4))

            # Publish sensor data through MQTT
            publish_sensor_data(current_data)

            # Check whether bin level exceeds 80%
            check_bin_alert(current_data)

            # Upload data to ThingSpeak every 15 seconds
            current_time = time.time()

            if current_time - last_thingspeak_upload >= THINGSPEAK_INTERVAL:

                upload_to_thingspeak(
                    current_data,
                    time_to_full
                )

                last_thingspeak_upload = current_time

            time.sleep(SIMULATION_INTERVAL)

    except KeyboardInterrupt:

        print("\nSimulation stopped by user.")

    finally:

        mqtt_client.loop_stop()
        mqtt_client.disconnect()

        print("MQTT connection closed.")


# --------------------------------------------------
# 9. START PROGRAM
# --------------------------------------------------

if __name__ == "__main__":
    main()
