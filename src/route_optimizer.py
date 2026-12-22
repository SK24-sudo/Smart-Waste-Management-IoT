import paho.mqtt.client as mqtt
import json
import math
import time

# Illustrative bin locations used in our simulation
BIN_LOCATIONS = {
    "BIN_001": (15.4909, 73.8278),
    "BIN_002": (15.4960, 73.8500),
    "BIN_003": (15.4700, 73.8200),
    "BIN_004": (15.4800, 73.8400)
}

bin_data = {}

def calculate_distance(point1, point2):
    lat1, lon1 = point1
    lat2, lon2 = point2

    R = 6371  # Earth's radius in km

    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(dlon / 2) ** 2
    )

    return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def optimize_route():
    if len(bin_data) < 4:
        return

    remaining = list(bin_data.keys())
    current_location = BIN_LOCATIONS["BIN_001"]

    # Prioritise bins above 80%
    critical = [
        b for b in remaining if bin_data[b] > 80
    ]

    normal = [
        b for b in remaining if bin_data[b] <= 80
    ]

    priority_order = critical + normal
    route = []

    while priority_order:
        next_bin = min(
            priority_order,
            key=lambda b: calculate_distance(
                current_location, BIN_LOCATIONS[b]
            )
        )

        route.append(next_bin)
        current_location = BIN_LOCATIONS[next_bin]
        priority_order.remove(next_bin)

    print("\n========== OPTIMIZED COLLECTION ROUTE ==========")

    for index, bin_id in enumerate(route, 1):
        level = bin_data[bin_id]
        status = "CRITICAL" if level > 80 else "NORMAL"

        print(f"{index}. {bin_id} | Fill: {level:.2f}% | {status}")

    print("================================================")


def on_connect(client, userdata, flags, reason_code, properties):
    print("Connected to MQTT broker!")
    client.subscribe("smartbin/+/data")


def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())

        bin_id = data["bin_id"]
        fill_level = float(data["fill_level"])

        if bin_id in BIN_LOCATIONS:
            bin_data[bin_id] = fill_level

            if len(bin_data) == 4:
                optimize_route()

    except Exception as error:
        print("Error:", error)


client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2
)

client.on_connect = on_connect
client.on_message = on_message

client.connect("localhost", 1883, 60)

print("Waiting for live bin data...")
client.loop_forever()