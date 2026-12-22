import time
import random

# Monitoring intervals in seconds
# These represent actual minutes, scaled down for demonstration.

MONITORING_INTERVALS = {
    "normal": 15,
    "moderate": 5,
    "warning": 2,
    "critical": 1
}


def get_monitoring_interval(fill_level):

    if fill_level >= 95:
        return MONITORING_INTERVALS["critical"]

    elif fill_level >= 80:
        return MONITORING_INTERVALS["warning"]

    elif fill_level >= 50:
        return MONITORING_INTERVALS["moderate"]

    else:
        return MONITORING_INTERVALS["normal"]


def get_bin_status(fill_level):

    if fill_level >= 95:
        return "CRITICAL"

    elif fill_level >= 80:
        return "WARNING"

    elif fill_level >= 50:
        return "MODERATE"

    else:
        return "NORMAL"


def simulate_power_saving():

    fill_level = 25

    print("SMART BIN POWER-SAVING SIMULATION")
    print("----------------------------------")

    try:
        for cycle in range(10):

            # 1. Wake up
            print("\nESP32 WAKING UP...")

            # 2. Simulate sensor reading
            fill_level += random.uniform(2, 10)
            fill_level = min(fill_level, 100)

            # 3. Determine bin status
            status = get_bin_status(fill_level)

            # 4. Select monitoring interval
            sleep_time = get_monitoring_interval(fill_level)

            # 5. Simulate MQTT publishing
            print(f"Fill Level: {fill_level:.2f}%")
            print(f"Bin Status: {status}")
            print("Sensor Data: Published to MQTT")

            # 6. Enter sleep
            print(f"POWER-SAVING MODE: Sleeping for {sleep_time} seconds")

            time.sleep(sleep_time)

    except KeyboardInterrupt:
        print("\nSimulation stopped.")

    print("\nPOWER-SAVING SIMULATION COMPLETED.")


if __name__ == "__main__":
    simulate_power_saving()