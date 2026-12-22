# TESTING AND VALIDATION REPORT
## Smart Waste Management and Bin Level Detection System

### 1. Introduction

Testing and validation are performed to evaluate the functionality, reliability and performance of the Smart Waste Management System.

The testing process covers sensor calibration, fill-level calculation, MQTT communication, dashboard updates, email alerts, multi-bin monitoring, cloud analytics and power-management simulation.

The current prototype has been developed and tested primarily using software simulation and virtual hardware.

### 2. Testing Environment

The following tools and technologies were used:

| Tool / Technology | Purpose |
|---|---|
| ESP32 | Main microcontroller |
| Wokwi | ESP32 and sensor simulation |
| HC-SR04 | Ultrasonic distance measurement |
| EMQX | Public MQTT broker |
| Mosquitto | Local MQTT broker |
| Python | MQTT bridge, analytics and simulation |
| Node-RED | Dashboard and monitoring |
| ThingSpeak | Cloud data storage and visualization |
| Gmail SMTP | Email alert delivery |

### 3. Sensor Calibration Testing

**Objective:** To verify the conversion of ultrasonic distance measurements into waste-bin fill percentages.

The system uses a bin depth of 30 cm.

Formula:

Fill Level (%) = ((30 − Measured Distance) / 30) × 100

#### Test Cases

| Test Case | Distance | Expected Fill Level |
|---|---:|---:|
| TC01 | 30 cm | 0% |
| TC02 | 22.5 cm | 25% |
| TC03 | 15 cm | 50% |
| TC04 | 7.5 cm | 75% |
| TC05 | 0 cm | 100% |

**Observed Result:** All five calibration test cases passed.

**Test Status: PASS — 5/5**

Note: These results verify the software calibration formula. They do not establish physical sensor accuracy.

### 4. Fill-Level Calculation Testing

**Objective:** To verify that distance measurements are converted into appropriate fill percentages.

The system calculates the fill percentage using the configured bin depth and measured distance.

| Condition | Expected Behaviour |
|---|---|
| Bin empty | Fill level approaches 0% |
| Bin partially filled | Fill percentage increases |
| Bin nearly full | Fill percentage approaches 100% |
| Bin full | Fill level reaches 100% |

**Observed Result:** The fill-level calculation was implemented and verified through calibration testing.

**Test Status: PASS — Software verification**

Physical accuracy within the specified ±2 cm tolerance has not been validated.

### 5. MQTT Communication Testing

**Objective:** To verify reliable transfer of sensor information between the ESP32 simulation, MQTT brokers and monitoring dashboard.

#### Communication Workflow

Wokwi ESP32 → EMQX Public Broker → Python MQTT Bridge → Local Mosquitto Broker → Node-RED

#### Test Cases

| Test Case | Expected Result | Observed Result |
|---|---|---|
| ESP32 Wi-Fi connection | Successful connection | Successful |
| EMQX connection | Broker connection established | Successful |
| MQTT publishing | Sensor data published | Successful |
| Python bridge reception | Incoming messages received | Successful |
| Local MQTT forwarding | Messages forwarded | Successful |
| Node-RED reception | Sensor data received | Successful |

**Test Status: PASS — Communication workflow verified**

### 6. Dashboard Testing

**Objective:** To verify that sensor information from multiple bins is displayed through the monitoring dashboard.

#### Tested Features

- Individual fill-level gauges.
- Four-bin monitoring.
- MQTT-based data updates.
- World map visualization.
- Bin identification through MQTT topics.

#### Observed Result

Four bin monitoring interfaces were successfully configured.

The dashboard received sensor information through the local MQTT broker. Four bin markers were also displayed on the map.

**Test Status: PASS — Dashboard functionality verified**

Note: The map coordinates are illustrative simulation coordinates, not actual GPS measurements.

### 7. Email Alert Testing

**Objective:** To verify that email notifications are generated when a bin crosses the configured critical fill-level threshold.

The alert logic uses:

- Alert condition: Fill level greater than 80%.
- Reset condition: Fill level less than or equal to 75%.
- Duplicate alert prevention while the bin remains in the alert state.

#### Test Cases

The alert test script evaluated five fill-level conditions:

10%, 40%, 60%, 80% and 100%.

All five test cases passed.

**Test Status: PASS — 5/5 software tests**

An actual email notification was also successfully received through the Node-RED Gmail flow.

### 8. Multi-bin Monitoring Testing

**Objective:** To verify independent monitoring and collection planning for multiple waste bins.

#### Tested Features

- Four-bin simulation.
- Individual MQTT topics.
- Independent fill-level updates.
- Multiple dashboard gauges.
- Multiple map markers.
- Route optimization.

The route optimizer receives bin information through MQTT and calculates a collection sequence using critical-fill prioritization and nearest-neighbour selection.

**Observed Result:** Four-bin monitoring and route optimization were successfully tested in the simulation environment.

**Test Status: PASS — Simulation verification**

Note: Bin locations are illustrative and do not represent actual deployed GPS coordinates.

### 9. ThingSpeak Analytics Testing

**Objective:** To verify cloud-based storage of waste-bin monitoring information.

#### Tested Parameters

| Parameter | ThingSpeak Field | Status |
|---|---|---|
| Fill Level | Field 1 | Working |
| Distance | Field 2 | Working |
| Estimated Time to Full | Field 5 | Working |
| Temperature | Field 3 | Not implemented |
| Humidity | Field 4 | Not implemented |

The Python MQTT bridge sends HTTP POST requests to ThingSpeak.

Uploads are rate-limited to approximately 15 seconds to comply with the configured free-plan update interval.

The time-to-full estimate is calculated using recent fill-level readings.

**Observed Result:** Successful cloud uploads were confirmed through ThingSpeak responses.

**Test Status: PASS — Implemented analytics verified**

### 10. Power Management Testing

**Objective:** To evaluate the proposed power-saving approach and monitoring workflow.

#### Tested Features

- Adaptive monitoring interval simulation.
- Battery-level simulation.
- Battery voltage simulation.
- ESP32 sleep-and-wake workflow in Wokwi.
- Wi-Fi reconnection.
- MQTT reconnection.
- Sensor data publishing after wake-up.

The Wokwi sleep-and-wake workflow was tested using a 15-second timer.

The intended outdoor deployment monitoring interval is 15 minutes.

**Test Status: PASS — Software and simulation verification**

#### Limitations

- Battery readings are simulated.
- Actual battery discharge characteristics have not been measured.
- Solar charging has not been physically tested.
- Seven-day battery endurance has not been demonstrated.
- Physical power consumption has not been measured.

### 11. Hardware and Environmental Validation

The proposed hardware design includes:

- Protective housing for the HC-SR04 sensor.
- Separate electronics enclosure.
- Protected wiring and cable entry points.
- Battery compartment.
- Proposed IP65-rated enclosure.

Conceptual hardware designs have been generated for documentation.

However, physical enclosure construction and environmental testing have not been completed.

| Validation Requirement | Status |
|---|---|
| Physical sensor mounting | Not verified |
| Physical fill-level accuracy | Not verified |
| ±2 cm accuracy requirement | Not verified |
| IP65 protection | Not verified |
| Dust resistance | Not verified |
| Water resistance | Not verified |
| Physical solar integration | Not implemented |
| Seven-day battery endurance | Not verified |

### 12. Overall Test Summary

| Testing Area | Result |
|---|---|
| Sensor calibration | PASS — 5/5 |
| Fill-level calculation | PASS |
| MQTT communication | PASS |
| Dashboard monitoring | PASS |
| Email alert software tests | PASS — 5/5 |
| Email delivery | PASS |
| Multi-bin monitoring | PASS |
| Route optimization | PASS — Simulation |
| ThingSpeak integration | PASS |
| Power-management simulation | PASS |
| Physical sensor validation | Not verified |
| Physical battery endurance | Not verified |
| Environmental protection | Not verified |

### 13. Limitations

The current prototype has the following limitations:

1. Testing has primarily been conducted using software simulation and virtual hardware.
2. Physical sensor accuracy has not been validated.
3. Battery monitoring values are simulated.
4. Solar charging and physical battery integration are pending.
5. Seven-day battery endurance has not been demonstrated.
6. The proposed IP65 enclosure has not undergone physical testing.
7. Multi-bin geographical coordinates are illustrative.
8. Temperature and humidity monitoring have not been implemented.

### 14. Conclusion

The testing process demonstrates the successful implementation of the major software and communication components of the Smart Waste Management System.

Sensor calibration, fill-level calculation, MQTT communication, dashboard monitoring, email alerts, multi-bin monitoring, route optimization and ThingSpeak cloud integration have been verified in the simulation and software environment.

The proposed enclosure and power architecture provide a foundation for future physical deployment.

Further hardware testing is required to validate sensor accuracy, battery endurance, solar charging and environmental protection under real operating conditions.