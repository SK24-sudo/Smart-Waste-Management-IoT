import time
import random

# Simulated battery configuration
BATTERY_CAPACITY = 100
battery_level = 100

LOW_BATTERY_THRESHOLD = 20


def calculate_voltage(percentage):
    """Estimate battery voltage for demonstration."""
    return 3.0 + (percentage / 100) * 1.2


def check_battery(level):

    voltage = calculate_voltage(level)

    print(f"Battery Level: {level}%")
    print(f"Battery Voltage: {voltage:.2f} V")

    if level <= LOW_BATTERY_THRESHOLD:
        print("WARNING: LOW BATTERY!")
        print("Battery charging or replacement required.")

    else:
        print("Battery Status: NORMAL")


def simulate_battery():

    global battery_level

    print("SMART BIN BATTERY MONITORING")
    print("--------------------------------")

    try:
        for cycle in range(25):

            print(f"\nCycle {cycle + 1}")

            # Simulate battery consumption
            battery_level -= random.randint(5, 10)
            battery_level = max(0, battery_level)

            check_battery(battery_level)

            if battery_level == 0:
                print("Battery depleted. Simulation stopped.")
                break

            time.sleep(2)

    except KeyboardInterrupt:
        print("\nSimulation stopped.")

    print("\nBATTERY MONITORING COMPLETED.")


if __name__ == "__main__":
    simulate_battery()