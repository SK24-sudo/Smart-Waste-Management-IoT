# Step 10: Ultrasonic Sensor Calibration and Alert System Validation

## 1. Objective

The objective is to establish a testing procedure for calibrating ultrasonic sensors used in smart waste bins and validating the reliability of the alert notification system.

## 2. Ultrasonic Sensor Calibration Procedure

The HC-SR04 ultrasonic sensor measures the distance between the sensor mounted inside the bin lid and the garbage surface.

The following procedure is proposed for physical hardware testing:

1. Mount the ultrasonic sensor vertically inside the bin lid.
2. Measure the actual internal depth of the empty bin.
3. Record the sensor reading when the bin is empty.
4. Introduce waste gradually at known fill levels.
5. Record the measured distance at 25%, 50%, 75%, and 100% fill levels.
6. Compare measured distances with expected distances.
7. Adjust the calibration values to account for sensor mounting position and bin dimensions.
8. Repeat measurements to identify inconsistent readings and false echoes.

### Distance-to-Fill Calculation

Fill percentage is calculated using:

**Fill Level (%) = ((Bin Depth - Measured Distance) / Bin Depth) × 100**

Example:

- Bin depth = 30 cm
- Measured distance = 15 cm
- Fill level = 50%

## 3. Sensor Accuracy Validation

The following reference values can be used for a 30 cm bin:

| Fill Level | Expected Distance |
|---|---:|
| 0% | 30 cm |
| 25% | 22.5 cm |
| 50% | 15 cm |
| 75% | 7.5 cm |
| 100% | 0 cm (theoretical reference) |

Physical testing should compare actual sensor measurements against these reference values.

Repeated measurements should be taken at each level to identify fluctuations.

**Note:** The 0 cm value is a theoretical calculation reference. The HC-SR04 has a practical minimum measurement distance, so a physical sensor cannot be assumed to measure accurately at 0 cm. Actual full-bin calibration must account for the sensor's mounting position and minimum operating distance.

## 4. Alert System Validation

The system uses the following alert thresholds:

| Fill Level | Status | Action |
|---|---|---|
| Below 40% | Normal | No alert |
| 40–59% | Moderate | Dashboard update |
| 60–79% | Warning | Dashboard warning |
| 80–100% | Critical | High-level alert and email when fill level exceeds 80% |

### Testing Procedure

1. Start the Python multi-bin simulator.
2. Verify that BIN_001, BIN_002 and BIN_003 publish data through MQTT.
3. Set a bin's initial fill level below 80%.
4. Verify that no high-level alert is generated.
5. Set its fill level above 80%.
6. Verify that an MQTT alert is published.
7. Verify that Node-RED receives the alert.
8. Verify that an email notification is delivered.
9. Repeat the test for the three simulated bins where the alert flow is configured.
10. Verify that duplicate alerts are prevented while the bin remains above the threshold.
11. Verify that the alert system rearms when the fill level falls to 75% or below.

### Additional BIN_004 Testing

BIN_004 was tested separately using the Wokwi ESP32 simulation.

Its sensor readings were transmitted through the public EMQX broker and forwarded through the Python MQTT bridge to the local Mosquitto broker.

The Node-RED dashboard received the forwarded readings, and the BIN_004 email alert workflow was successfully verified.

## 5. Expected Results

- Sensor distance should decrease as the bin fills.
- Calculated fill percentage should increase as waste accumulates.
- Dashboard indicators should display the correct bin status.
- Critical-level alerts should activate when fill level exceeds 80%.
- Email notifications should identify the correct bin.
- Each bin should be monitored independently.
- The alert system should prevent repeated notifications until the fill level returns to 75% or below.

## 6. Testing Limitations

The current implementation uses simulated sensor readings and illustrative GPS coordinates.

Physical HC-SR04 calibration, measurement accuracy, environmental interference and hardware-level testing have not yet been performed.

The software simulation validates the calculation logic, MQTT communication, dashboard updates and alert workflow.

Physical validation is required before real-world deployment.

The specified sensor accuracy requirement of ±2 cm has not yet been physically verified.