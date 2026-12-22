# STEP 4 — ESP32 FIRMWARE
## Data Acquisition, Processing and MQTT Communication

### 1. Introduction

The ESP32 is the main microcontroller responsible for processing bin-level information and transmitting it to the monitoring system.

The system uses an HC-SR04 ultrasonic sensor to measure the distance between the dustbin lid and the garbage surface.

The measured distance is converted into a fill percentage. This information is transmitted using MQTT and displayed on the monitoring dashboard.

### 2. System Architecture

The complete data communication architecture is:

```text
       HC-SR04 ULTRASONIC SENSOR
                  |
                  v
              ESP32
                  |
             Wi-Fi Network
                  |
                  v
           EMQX MQTT BROKER
                  |
                  v
          PYTHON MQTT BRIDGE
                  |
                  v
          LOCAL MOSQUITTO
                  |
                  v
              NODE-RED
                  |
        +---------+---------+
        |         |         |
        v         v         v
    Dashboard  World Map  Email Alert

          PYTHON MQTT BRIDGE
                  |
                  v
              THINGSPEAK
             Cloud Analytics

          PYTHON ROUTE OPTIMIZER
                  |
                  v
          Collection Route
```

### 3. Sensor Initialization and Connections

The HC-SR04 ultrasonic sensor is connected to the ESP32.

| HC-SR04 Pin | ESP32 Connection |
|---|---|
| VCC | 5V |
| GND | GND |
| TRIG | GPIO 5 |
| ECHO | GPIO 18 through voltage divider |

The voltage divider protects the ESP32 input by reducing the HC-SR04 echo signal from 5V to approximately 3.3V.

### 4. Working Principle

The ultrasonic sensor sends a high-frequency sound pulse towards the garbage surface.

The sound wave reflects from the surface and returns to the sensor.

The ESP32 measures the time taken by the sound wave to travel to the garbage surface and return.

```text
       HC-SR04 SENSOR
       Under the lid
             |
             | Ultrasonic pulse
             v
       Garbage surface
             |
             | Reflected echo
             v
       HC-SR04 SENSOR
             |
             v
       ESP32 calculates
       distance
```

As garbage accumulates, the distance between the sensor and garbage surface decreases.

Therefore:

- Greater distance = less garbage.
- Smaller distance = more garbage.

### 5. Distance Calculation

The distance is calculated using:

Distance = (Echo Duration × Speed of Sound) / 2

The firmware uses:

```cpp
float distance = duration * 0.0343 / 2;
```

Where:

- `duration` represents the echo pulse duration in microseconds.
- `0.0343` represents the approximate speed of sound in centimetres per microsecond.
- Division by 2 accounts for the outgoing and returning sound waves.

### 6. Fill Percentage Calculation

The assumed bin depth is 30 cm.

The fill percentage is calculated using:

**Fill Level (%) = ((Bin Depth − Measured Distance) / Bin Depth) × 100**

Firmware calculation:

```cpp
float fillLevel =
    ((BIN_DEPTH - distance) / BIN_DEPTH) * 100;

fillLevel = constrain(fillLevel, 0, 100);
```

Example:

Given:

Bin Depth = 30 cm

Measured Distance = 15 cm

Fill Level = ((30 − 15) / 30) × 100

Fill Level = 50%

#### Calibration Reference

| Distance | Fill Percentage |
|---|---:|
| 30 cm | 0% |
| 24 cm | 20% |
| 18 cm | 40% |
| 15 cm | 50% |
| 12 cm | 60% |
| 9 cm | 70% |
| 6 cm | 80% |
| 3 cm | 90% |
| 0 cm | 100% |

### 7. Bin Status Classification

The system classifies the bin according to its fill percentage.

```text
          FILL PERCENTAGE
                 |
                 v
          Check fill level
                 |
       +---------+---------+
       |         |         |
      <40%    40–59%    60–79%
       |         |         |
       v         v         v
      LOW    MODERATE    HIGH

          80% or above
                 |
                 v
              CRITICAL
```

| Fill Percentage | Status |
|---|---|
| Below 40% | LOW |
| 40% to below 60% | MODERATE |
| 60% to below 80% | HIGH |
| 80% and above | CRITICAL |

### 8. Wi-Fi Connectivity

The ESP32 connects to the available Wi-Fi network using the ESP32 Wi-Fi library.

The firmware checks the connection status and attempts reconnection if the connection is interrupted.

The Wokwi simulation uses:

- Network: Wokwi-GUEST
- Wi-Fi channel: 6

### 9. MQTT Communication

The ESP32 uses the PubSubClient library to communicate with the EMQX public MQTT broker.

Broker:
broker.emqx.io

Port:
1883

Topic:
smartbin/BIN_004/data

The ESP32 publishes sensor information as a JSON message.

Example:

```json
{
  "bin_id": "BIN_004",
  "distance_cm": 9.00,
  "fill_level": 70.00
}
```

### 10. Automatic Fill-Level Simulation

For the automatic demonstration, the firmware uses a software-generated distance value instead of continuously reading the physical ultrasonic sensor.

The simulated distance starts at 30 cm.

After each successful MQTT publication, the distance decreases by 3 cm.

Since the assumed bin depth is 30 cm, every 3 cm decrease represents a 10% increase in fill level.

Example:

| Update | Simulated Distance | Fill Level |
|---|---:|---:|
| 1 | 30 cm | 0% |
| 2 | 27 cm | 10% |
| 3 | 24 cm | 20% |
| 4 | 21 cm | 30% |
| 5 | 18 cm | 40% |
| 6 | 15 cm | 50% |
| 7 | 12 cm | 60% |
| 8 | 9 cm | 70% |
| 9 | 6 cm | 80% |
| 10 | 3 cm | 90% |
| 11 | 0 cm | 100% |

After reaching 100%, the simulated distance resets to 30 cm.

This feature demonstrates automatic changes in bin fill levels without manually adjusting the Wokwi sensor.

**Note:** This is a software simulation mode. It does not represent an actual change in garbage quantity or a live ultrasonic measurement.

### 11. Complete Firmware Workflow

```text
             START
               |
               v
        Initialize ESP32
               |
               v
          Connect Wi-Fi
               |
               v
          Connect MQTT
               |
               v
        Acquire Distance
               |
               v
       Calculate Fill Level
               |
               v
       Classify Bin Status
               |
               v
        Prepare JSON Data
               |
               v
        Publish MQTT Data
               |
               v
       Check Fill Percentage
               |
         +-----+-----+
         |           |
       <80%         >=80%
         |           |
         v           v
      Normal     Critical Alert
         |           |
         +-----+-----+
               |
               v
        Continue Monitoring
```

### 12. Integration with Monitoring Platforms

After publication, the Python MQTT bridge receives the data from EMQX.

It forwards the message to the local Mosquitto broker.

Node-RED receives and processes the data.

The information is used for:

1. Live bin-level dashboard.
2. Multi-bin monitoring.
3. World map visualization.
4. Critical-level email notifications.

The Python bridge also uploads selected readings to ThingSpeak.

ThingSpeak stores:
- Fill percentage.
- Distance.
- Estimated time to full.

### 13. Conclusion

The ESP32 firmware forms the foundation of the Smart Waste Management System.

It provides the processing and communication functions needed to monitor bin fill levels, transmit information through MQTT and integrate with cloud analytics and automated notification services.

The implementation demonstrates how embedded systems and IoT communication can be combined to support smarter waste collection.