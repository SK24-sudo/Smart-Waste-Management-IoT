import time
import random
import json
import paho.mqtt.client as mqtt
from datetime import datetime

# MQTT configuration
MQTT_BROKER = "localhost"
MQTT_PORT = 1883

# Simulated bin configurations
BINS = {
    "BIN_001": {
        "fill_level": 25.0,
        "latitude": 15.4909,
        "longitude": 73.8278
    },
    "BIN_002": {
        "fill_level": 55.0,
        "latitude": 15.4960,
        "longitude": 73.8350
    },
    "BIN_003": {
        "fill_level": 85.0,
        "latitude": 15.4850,
        "longitude": 73.8200
    }
}

BIN_DEPTH_CM = 30.0
ALERT_THRESHOLD = 80

# Track alerts to avoid repeated notifications
alert_sent = {bin_id: False for bin_id in BINS}


def generate_bin_data(bin_id, bin_info):

    bin_info["fill_level"] += random.uniform(0.5, 2.0)
    bin_info["fill_level"] = min(bin_info["fill_level"], 100)

    fill_level = bin_info["fill_level"]

    distance = BIN_DEPTH_CM * (1 - fill_level / 100)

    temperature = random.uniform(25, 35)
    humidity = random.uniform(40, 70)

    if fill_level >= 95:
        status = "CRITICAL"
    elif fill_level >= 80:
        status = "WARNING"
    elif fill_level >= 50:
        status = "MODERATE"
    else:
        status = "NORMAL"

    return {
        "bin_id": bin_id,
        "fill_level": round(fill_level, 2),
        "distance_cm": round(distance, 2),
        "temperature": round(temperature, 2),
        "humidity": round(humidity, 2),
        "latitude": bin_info["latitude"],
        "longitude": bin_info["longitude"],
        "status": status,
        "timestamp": datetime.now().isoformat()
    }


def main():

    client = mqtt.Client(
        callback_api_version=mqtt.CallbackAPIVersion.VERSION2
    )

    try:
        client.connect(MQTT_BROKER, MQTT_PORT, 60)
        client.loop_start()

        print("Connected to MQTT broker!")
        print("MULTI-BIN MQTT SIMULATION STARTED")

        while True:

            for bin_id, bin_info in BINS.items():

                data = generate_bin_data(bin_id, bin_info)

                # Publish sensor data
                data_topic = f"smartbin/{bin_id}/data"

                client.publish(
                    data_topic,
                    json.dumps(data),
                    qos=0
                )

                print(f"\nPublished: {data_topic}")
                print(json.dumps(data, indent=4))

                # Publish alert if fill exceeds 80%
                if data["fill_level"] > ALERT_THRESHOLD:

                    if not alert_sent[bin_id]:

                        alert = {
                            "bin_id": bin_id,
                            "fill_level": data["fill_level"],
                            "message": "Bin level is above 80%!",
                            "timestamp": data["timestamp"]
                        }

                        alert_topic = f"smartbin/{bin_id}/alert"

                        client.publish(
                            alert_topic,
                            json.dumps(alert),
                            qos=0
                        )

                        alert_sent[bin_id] = True

                        print(f"ALERT PUBLISHED: {alert_topic}")

                # Rearm alert when level falls below 75%
                elif data["fill_level"] <= 75:
                    alert_sent[bin_id] = False

            print("\nNext cycle in 5 seconds...")
            time.sleep(5)

    except KeyboardInterrupt:
        print("\nSimulation stopped.")

    except Exception as error:
        print("MQTT Error:", error)

    finally:
        client.loop_stop()
        client.disconnect()


if __name__ == "__main__":
    main()