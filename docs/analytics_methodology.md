# ThingSpeak Analytics Methodology
## Smart Waste Management and Bin Level Detection System

### 1. Introduction

The Smart Waste Management System uses sensor data and cloud-based analytics to monitor waste-bin filling levels.

The system collects distance measurements using an ultrasonic sensor, calculates the corresponding fill percentage and estimates the time remaining until the bin reaches full capacity.

ThingSpeak is used to store and visualize the collected data for monitoring and analysis.

### 2. Data Collection

The ESP32-based system uses an HC-SR04 ultrasonic sensor to measure the distance between the sensor and the waste surface.

The sensor is positioned beneath the bin lid, facing downward.

The bin depth used in the current implementation is 30 cm.

The collected distance measurement is converted into a fill percentage before being transmitted.

### 3. Fill-Level Calculation

The system calculates the waste-bin fill percentage using the measured distance.

**Formula:**

Fill Level (%) = ((Bin Depth − Measured Distance) / Bin Depth) × 100

For the current prototype:

Bin Depth = 30 cm

Therefore:

Fill Level (%) = ((30 − Measured Distance) / 30) × 100

**Example:**

If the measured distance is 15 cm:

Fill Level = ((30 − 15) / 30) × 100

Fill Level = 50%

This means the bin is approximately 50% full.

The calculated percentage is used by the dashboard and analytics system to monitor bin capacity.

### 4. MQTT Communication

After calculating the fill percentage, the ESP32 prepares the sensor information in JSON format.

The data is published using the MQTT protocol.

For BIN_004, the MQTT topic is:

`smartbin/BIN_004/data`

The published data contains:

- Bin ID
- Distance measurement
- Fill percentage

A Python MQTT bridge receives the published information from the public EMQX broker and forwards it to the local Mosquitto broker.

The bridge also processes the received information for cloud storage.

### 5. ThingSpeak Cloud Integration

ThingSpeak is used to store and visualize the sensor readings.

The Python MQTT bridge sends HTTP POST requests to the ThingSpeak update endpoint.

The current implementation uses the following channel fields:

| Field | Parameter | Description |
|---|---|---|
| Field 1 | Fill Level | Calculated waste-bin capacity percentage |
| Field 2 | Distance | Measured distance in centimetres |
| Field 5 | Time to Full | Estimated remaining time in minutes |

Fields 3 and 4 are not populated because temperature and humidity sensors are not implemented in the current prototype.

The system follows the ThingSpeak free-plan update interval of approximately 15 seconds.

### 6. Time-to-Full Estimation

The system estimates how much time remains before a bin reaches 100% capacity.

The Python bridge maintains a history of recent fill-level readings using a rolling data structure.

For each new reading, the system records:

- Timestamp
- Fill percentage

The filling rate is calculated using the difference between the latest and earliest readings in the available history.

**Filling Rate:**

Filling Rate = (Latest Fill Level − Earliest Fill Level) / Elapsed Time

The remaining time is then estimated using:

Time to Full = (100 − Current Fill Level) / Filling Rate

The implementation converts the resulting time from seconds into minutes.

The calculation is performed only when:
- At least three readings are available.
- The elapsed time is positive.
- The observed fill-level increase is positive.

If a reliable estimate cannot be calculated, the system uploads 0 to indicate that an estimate is currently unavailable.

**Note:** Time-to-full is an estimate based on recent filling behaviour. It is not a guaranteed prediction because waste disposal rates can change over time.

### 7. Data Visualization and Monitoring

ThingSpeak stores the uploaded readings and provides graphical visualization of the collected data.

The analytics support monitoring of:

- Changes in waste-bin fill percentage.
- Distance measurements as the bin fills.
- Estimated time remaining until full capacity.

The dashboard provides additional real-time monitoring through MQTT-based communication.

### 8. System Workflow

1. HC-SR04 measures the distance to the waste surface.
2. ESP32 calculates the fill percentage.
3. Sensor information is formatted as JSON.
4. ESP32 publishes the information through MQTT.
5. Python MQTT bridge receives the published data.
6. Bridge forwards the data to the local Mosquitto broker.
7. Python bridge calculates the estimated time-to-full using recent readings.
8. Data is uploaded to ThingSpeak through HTTP POST requests.
9. ThingSpeak stores the readings for graphical visualization.

### 9. Implementation Status

| Feature | Status |
|---|---|
| Ultrasonic distance measurement | Implemented in Wokwi |
| Fill-percentage calculation | Implemented |
| MQTT data transmission | Working |
| Python MQTT bridge | Working |
| ThingSpeak integration | Working |
| Fill-level cloud storage | Working |
| Distance cloud storage | Working |
| Time-to-full estimation | Implemented |
| Temperature monitoring | Not implemented |
| Humidity monitoring | Not implemented |

### 10. Limitations

- The current prototype uses Wokwi-based ESP32 testing and simulation.
- Physical dustbin measurements have not been validated.
- Time-to-full predictions depend on recent fill-level readings.
- Sudden changes in waste disposal rates may affect prediction accuracy.
- Temperature and humidity analytics are not available because the corresponding sensors have not been integrated.
- ThingSpeak cloud updates follow the configured 15-second upload interval.

### 11. Conclusion

The ThingSpeak analytics component enables cloud-based monitoring of waste-bin fill levels, distance measurements and estimated time-to-full.

By combining ultrasonic sensing, ESP32 processing, MQTT communication and ThingSpeak cloud storage, the system provides a foundation for monitoring multiple waste bins and supporting more efficient waste collection planning.