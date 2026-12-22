# SMART WASTE MANAGEMENT AND BIN LEVEL DETECTION SYSTEM

## 1. Abstract

The Smart Waste Management and Bin Level Detection System is an IoT-based solution designed to monitor waste-bin fill levels and improve waste collection management.

The system uses an ESP32 and HC-SR04 ultrasonic sensor to measure the distance between the sensor and the waste surface. The measured distance is converted into a percentage representing the estimated bin fill level.

MQTT is used for communication between the data sources and monitoring platform. Node-RED provides dashboard visualization, map-based monitoring and email notifications. Python-based applications support multi-bin simulation and collection route optimization. ThingSpeak is integrated for cloud data storage and analytics.

The project demonstrates how IoT technologies can support smarter waste monitoring and provide a foundation for future physical deployment.

## 2. Introduction

Traditional waste collection systems often depend on fixed collection schedules or manual inspection. This can result in unnecessary collection trips and overflowing bins.

The proposed system monitors bin fill levels and provides information that can help collection staff identify bins requiring attention.

The project demonstrates a connected waste monitoring system using sensor simulation, MQTT communication, Python processing, Node-RED and cloud analytics.

## 3. Objectives

- Monitor waste-bin fill levels.
- Measure the distance between the sensor and waste surface.
- Transmit bin readings using MQTT.
- Display bin status through a monitoring dashboard.
- Generate email notifications when configured fill-level thresholds are exceeded.
- Visualize bin locations on a map.
- Demonstrate multi-bin monitoring.
- Calculate a simulated waste collection sequence.
- Store selected readings using ThingSpeak.

## 4. System Components

### 4.1 Hardware and Simulation Components

| Component | Purpose |
|---|---|
| ESP32 DevKit V4 | Microcontroller for sensor data acquisition |
| HC-SR04 | Ultrasonic distance measurement |
| Voltage Divider | Reduces Echo voltage to a suitable ESP32 GPIO level |
| Wokwi | Simulates the ESP32 and sensor circuit |
| Computer | Runs Python, MQTT and Node-RED applications |

### 4.2 Software Components

| Technology | Purpose |
|---|---|
| Python | Simulation and data processing |
| Paho MQTT | MQTT communication |
| EMQX | Public MQTT broker |
| Mosquitto | Local MQTT broker |
| Node-RED | Data processing and automation |
| Node-RED Dashboard | Monitoring interface |
| Node-RED Worldmap | Map visualization |
| ThingSpeak | Cloud analytics |
| Requests | HTTP communication with ThingSpeak |

## 5. System Architecture

The system uses two data-generation paths.

**Path 1: BIN_001–BIN_003**
- Readings are generated using a Python multi-bin simulator.
- Data is published directly to the local Mosquitto broker.

**Path 2: BIN_004**
- Sensor readings are generated through the Wokwi ESP32 and HC-SR04 simulation.
- Data is published to the public EMQX broker.
- A Python MQTT bridge forwards the readings to local Mosquitto.
- The bridge also uploads selected readings to ThingSpeak.

Node-RED receives data from the local broker and updates the monitoring interface.

Refer to `system_architecture.md` for the architecture diagram.

## 6. Working Principle

### 6.1 Distance Measurement

The HC-SR04 sensor measures the distance between the sensor mounted beneath the bin lid and the waste surface.

As the bin fills, the distance between the sensor and the waste surface decreases.

### 6.2 Fill-Level Calculation

The system uses the following formula:

**Fill Level (%) = ((Bin Depth − Measured Distance) / Bin Depth) × 100**

Configured bin depth = 30 cm.

Example:

If the measured distance is 15 cm:

Fill Level = ((30 − 15) / 30) × 100

Fill Level = 50%

The calculated percentage is used to represent the estimated bin fill level.

## 7. MQTT Communication

MQTT is used to transmit readings between the system components.

The project uses the following topic structure:

`smartbin/{bin_id}/data`

Example:

`smartbin/BIN_004/data`

BIN_004 communicates through the EMQX public broker and Python bridge, while BIN_001–BIN_003 publish directly to the local Mosquitto broker.

The data is formatted as JSON containing the bin ID, distance and fill percentage.

## 8. Monitoring Dashboard

Node-RED is used to process incoming MQTT messages and provide a monitoring interface.

The dashboard includes:

- Individual bin fill-level gauges.
- Bin status visualization.
- Map-based bin markers.
- Email notification flow.

Four bin markers have been demonstrated on the map. Their coordinates are illustrative and are not obtained from physical GPS hardware.

## 9. Alert Notification System

The alert system monitors bin fill percentages.

The configured notification condition is:

**Fill level greater than 80%**

When the threshold is exceeded, the system generates an alert and sends an email notification through the configured Node-RED email flow.

A reset condition is used when the fill level falls to 75% or below, allowing a later alert to be generated again.

## 10. Multi-Bin Monitoring and Route Optimization

A Python multi-bin simulator generates independent readings for BIN_001, BIN_002 and BIN_003.

BIN_004 is demonstrated separately through the Wokwi ESP32 simulation and MQTT bridge.

The route optimizer subscribes to local MQTT data and calculates a simulated collection sequence using fill-level priority and nearest-neighbour distance calculations.

The map coordinates used for this demonstration are illustrative.

## 11. Cloud Analytics

ThingSpeak is integrated through the Python MQTT bridge.

The bridge uploads selected BIN_004 readings using HTTP requests.

The configured fields include:

- Field 1: Fill Level (%)
- Field 2: Distance (cm)
- Field 5: Estimated Time to Full (minutes)

The time-to-full value is calculated using recent fill-level readings and their rate of increase.

This is an approximate estimate and depends on the availability and quality of recent readings.

Temperature and humidity fields are not populated by the current implementation.

## 12. Power Management

A low-power architecture has been proposed for future deployment.

The proposed arrangement consists of:

Solar Panel → Suitable Charging Circuit → Rechargeable Battery → Voltage Regulation → ESP32 and Sensors.

A sleep-and-wake workflow was tested in Wokwi using a shortened 15-second interval to demonstrate wake-up, reconnection and data transmission.

The intended deployment interval is 15 minutes.

Physical solar charging, battery performance and long-term power consumption have not been tested.

## 13. Outdoor Protection and Enclosure Design

A conceptual enclosure design has been prepared for possible outdoor deployment.

The proposed design includes:

- An IP65-style enclosure for the ESP32 and electronics.
- Protected wiring with cable glands.
- A protected battery compartment.
- An HC-SR04 mounting arrangement beneath the lid.
- A protective mechanical housing that keeps the sensor openings unobstructed.

The enclosure is a conceptual design. Its actual waterproofing and outdoor protection have not been physically tested.

## 14. Testing and Validation

The project has undergone software and simulation-based testing.

| Test | Result |
|---|---|
| Fill-level calibration calculations | 5/5 passed |
| Fill-level status tests | 5/5 passed |
| MQTT communication | Successful |
| Node-RED dashboard updates | Successful |
| Four-bin map visualization | Successful |
| Email alert flow | Tested successfully |
| Multi-bin simulation | Successful |
| ThingSpeak data upload | Successful |
| Simulated sleep-and-wake workflow | Tested |

### Testing Limitations

- Physical ultrasonic sensor calibration has not been completed.
- Physical bin accuracy has not been verified.
- Solar and battery performance have not been tested.
- Outdoor enclosure protection has not been tested.
- Map coordinates are illustrative.
- Time-to-full values are estimates rather than guaranteed predictions.

Refer to `testing_calibration.md` and `testing_report.md` for detailed testing documentation.

## 15. Advantages

- Provides continuous simulated bin-level monitoring.
- Reduces the need for manual level inspection in a future deployment.
- Supports monitoring of multiple bins.
- Provides email notifications for high fill levels.
- Offers map-based visualization.
- Demonstrates cloud-based data storage.
- Provides a foundation for route optimization.
- Uses modular software components that can be extended.

## 16. Future Scope

The following improvements can be considered for future development:

1. Physical deployment using ESP32 and HC-SR04 hardware.
2. Integration of actual GPS modules for accurate bin locations.
3. Solar-powered operation with a tested battery-management circuit.
4. Physical outdoor enclosure and waterproofing validation.
5. Improved fill-level accuracy through physical calibration.
6. More advanced waste collection route optimization.
7. Deployment of the system across a larger number of bins.
8. Improved analytics using historical waste-generation patterns.

## 17. Conclusion

The Smart Waste Management and Bin Level Detection System demonstrates an IoT-based approach to waste-bin monitoring.

By combining ultrasonic sensing simulation, ESP32 firmware, MQTT communication, Python processing, Node-RED visualization and ThingSpeak integration, the project demonstrates the essential software workflow of a smart waste monitoring solution.

The implementation establishes a foundation for future physical deployment, real-world sensor validation, improved power management and large-scale waste collection optimization.