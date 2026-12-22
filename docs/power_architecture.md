# Solar and Battery Power Architecture

## 1. Objective

To design an energy-efficient power supply for the outdoor Smart Waste Management System using solar energy and rechargeable battery storage.

## 2. Proposed Architecture

Solar Panel → Solar-Compatible Charging Circuit → Rechargeable Battery → Voltage Regulation → ESP32 and Sensors

## 3. Component Functions

- **Solar Panel:** Converts sunlight into electrical energy.
- **Charging Circuit:** Regulates solar charging and provides suitable battery charging protection.
- **Rechargeable Battery:** Stores energy for operation during nighttime or low sunlight.
- **Voltage Regulator:** Provides the required regulated voltage to the ESP32 and sensors.
- **ESP32:** Controls sensor readings, data processing and wireless communication.
- **HC-SR04:** Measures the distance between the sensor and the waste surface.

## 4. Advantages

- Reduces dependence on continuous external power.
- Supports outdoor deployment.
- Allows energy storage for nighttime operation.
- Can improve system autonomy when appropriately sized.

## 5. Deployment Status

The solar-powered architecture is proposed as part of the outdoor deployment design.

No physical solar panel, battery or charging circuit has been installed or tested in the current prototype.

## 6. Solar Power Management

The proposed power architecture uses solar energy to support autonomous operation.

### Power Flow

Solar Panel → Compatible Solar Charging Circuit → Rechargeable Li-ion Battery → Voltage Regulator → ESP32 and HC-SR04.

A suitable charging circuit must be selected according to the solar panel output and battery specifications. A TP4056 module may be used only with an appropriate regulated charging input and suitable battery protection.

### Power-Saving Mechanism

The proposed ESP32 power-saving workflow uses timer-based deep sleep to reduce energy consumption.

1. ESP32 wakes up.
2. Connects to Wi-Fi.
3. Connects to the MQTT broker.
4. Reads ultrasonic sensor data.
5. Calculates the bin fill level.
6. Publishes sensor information through MQTT.
7. Enters the configured sleep period.
8. Repeats the monitoring cycle.

The intended deployment monitoring interval is 15 minutes.

### Simulation Verification

The ESP32 sleep-and-wake workflow was tested in Wokwi using a 15-second timer to verify the intended wake-up, Wi-Fi reconnection, MQTT reconnection and data-publishing sequence.

The 15-second interval is used for simulation verification. The intended deployment interval is 15 minutes.

### Limitations

- Solar charging has not been physically tested.
- Battery operation has not been physically validated.
- Actual power consumption has not been measured.
- Seven-day battery endurance has not been demonstrated.
- Deep-sleep performance and power savings require physical hardware validation.
