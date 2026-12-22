# ESP32 Firmware Flowchart
## Smart Waste Management and Bin Level Detection System

### 1. Objective

The firmware controls the ESP32-based smart bin monitoring system. It reads distance measurements from the HC-SR04 ultrasonic sensor, calculates the bin fill percentage and transmits the readings through MQTT.

### 2. Firmware Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Initialize ESP32]
    B --> C[Configure Ultrasonic Sensor Pins]
    C --> D[Connect to Wi-Fi]
    D --> E{Wi-Fi Connected?}
    E -- No --> D
    E -- Yes --> F[Connect to MQTT Broker]
    F --> G{MQTT Connected?}
    G -- No --> F
    G -- Yes --> H[Read HC-SR04 Sensor]
    H --> I[Calculate Distance]
    I --> J[Calculate Fill Percentage]
    J --> K[Prepare JSON Payload]
    K --> L[Publish Data to MQTT]
    L --> M[Wait for Next Reading]
    M --> H
```

### 3. Working Procedure

1. **Initialization:** The ESP32 initializes its GPIO pins for the ultrasonic sensor.
2. **Wi-Fi Connection:** The ESP32 connects to the configured Wi-Fi network.
3. **MQTT Connection:** The ESP32 establishes communication with the MQTT broker.
4. **Distance Measurement:** The HC-SR04 measures the distance between the sensor and the waste surface.
5. **Fill-Level Calculation:** The measured distance is converted into a percentage.

   Formula:

   Fill Level (%) = ((Bin Depth − Measured Distance) / Bin Depth) × 100

   Configured bin depth = 30 cm.

6. **Data Formatting:** The readings are arranged into a JSON payload containing the bin ID, distance and fill percentage.
7. **Data Transmission:** The ESP32 publishes the payload to the MQTT topic:

   `smartbin/BIN_004/data`

8. **Continuous Monitoring:** The process repeats to provide updated bin readings.

### 4. Implementation Status

- ESP32 firmware tested through Wokwi simulation.
- HC-SR04 sensor readings simulated.
- Fill-level calculation implemented.
- MQTT communication through the EMQX public broker tested.
- Python MQTT bridge successfully forwards readings to the local Mosquitto broker.

### 5. Conclusion

The firmware enables continuous monitoring of bin fill levels and transmits the readings to the monitoring system using MQTT.