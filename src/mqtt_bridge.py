
import json
import time
import sys
import requests
import paho.mqtt.client as mqtt

sys.path.append(".")

from config import CHANNEL_ID, WRITE_API_KEY
from collections import deque

PUBLIC_BROKER = "broker.emqx.io"
PUBLIC_PORT = 1883
PUBLIC_TOPIC = "smartbin/BIN_004/data"

LOCAL_BROKER = "127.0.0.1"
LOCAL_PORT = 1883

last_upload_time = 0
fill_history = deque(maxlen=20)
def estimate_time_to_full(fill_level):
    current_time = time.time()
    fill_history.append((current_time, fill_level))

    if len(fill_history) < 3:
        return None

    elapsed = fill_history[-1][0] - fill_history[0][0]
    increase = fill_history[-1][1] - fill_history[0][1]

    if elapsed <= 0 or increase <= 0:
        return None

    rate_per_second = increase / elapsed

    remaining = 100 - fill_level
    seconds_to_full = remaining / rate_per_second

    return round(seconds_to_full / 60, 2)

def send_to_thingspeak(data):
    global last_upload_time

    current_time = time.time()

    if current_time - last_upload_time < 15:
        return

    time_to_full = estimate_time_to_full(data["fill_level"])

    payload = {
    "api_key": WRITE_API_KEY,
    "field1": data["fill_level"],
    "field2": data["distance_cm"],
    "field5": time_to_full if time_to_full is not None else 0
    }

    try:
        response = requests.post(
            "https://api.thingspeak.com/update",
            data=payload,
            timeout=10
        )

        if response.text.strip() != "0":
            print("ThingSpeak upload successful. Entry:", response.text)
            last_upload_time = current_time
        else:
            print("ThingSpeak rejected update.")

    except requests.RequestException as error:
        print("ThingSpeak error:", error)


def on_local_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Connected to local Mosquitto!")


def on_public_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Connected to EMQX!")
        client.subscribe(PUBLIC_TOPIC)
        print("Subscribed to:", PUBLIC_TOPIC)


def on_message(client, userdata, msg):
    payload = msg.payload.decode()

    print("\nReceived from Wokwi:")
    print(payload)

    local_client.publish(
        msg.topic,
        msg.payload,
        qos=0,
        retain=True
    )

    print("Forwarded to local Mosquitto!")

    try:
        data = json.loads(payload)
        send_to_thingspeak(data)
    except (json.JSONDecodeError, KeyError) as error:
        print("Invalid sensor data:", error)


local_client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id="SWM_LOCAL_BRIDGE"
)

local_client.on_connect = on_local_connect
local_client.connect(LOCAL_BROKER, LOCAL_PORT)
local_client.loop_start()


public_client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id="SWM_PUBLIC_BRIDGE"
)

public_client.on_connect = on_public_connect
public_client.on_message = on_message

print("Starting MQTT bridge...")
public_client.connect(PUBLIC_BROKER, PUBLIC_PORT)

try:
    public_client.loop_forever()

except KeyboardInterrupt:
    print("Stopping MQTT bridge...")
    public_client.disconnect()
    local_client.loop_stop()
    local_client.disconnect()
