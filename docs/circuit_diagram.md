# Circuit Diagram Documentation
## Smart Waste Management and Bin Level Detection System

### 1. Objective

The circuit connects an HC-SR04 ultrasonic sensor to an ESP32 development board to measure the distance between the sensor and the waste surface.

### 2. Components Required

1. ESP32 DevKit V4
2. HC-SR04 Ultrasonic Sensor
3. Voltage divider for Echo signal
4. Connecting wires
5. 5V power supply

### 3. Circuit Connections

| HC-SR04 Pin | ESP32 Connection |
|---|---|
| VCC | 5V |
| GND | GND |
| TRIG | GPIO 5 |
| ECHO | GPIO 18 through a voltage divider |

**Important:** The ESP32 uses 3.3V GPIO logic. The HC-SR04 Echo output must be reduced through a voltage divider before connecting to GPIO 18.

### 4. Circuit Connection Diagram

```mermaid
flowchart LR
    subgraph SENSOR["HC-SR04 Ultrasonic Sensor"]
        V["VCC"]
        G["GND"]
        T["TRIG"]
        E["ECHO"]
    end

    subgraph ESP["ESP32 DevKit V4"]
        P["5V"]
        Q["GND"]
        R["GPIO 5"]
        S["GPIO 18"]
    end

    V --> P
    G --> Q
    T --> R
    E --> D["Voltage Divider"]
    D --> S
```

### 5. Working Principle

1. The ESP32 sends a trigger signal through GPIO 5.
2. The HC-SR04 emits ultrasonic waves.
3. The waves reflect from the waste surface.
4. The sensor produces an Echo signal.
5. The voltage divider reduces the Echo voltage to a level suitable for the ESP32.
6. The ESP32 calculates the distance using the Echo pulse duration.
7. The distance is converted into a bin fill percentage.

### 6. Implementation Status

- ESP32 and HC-SR04 circuit configured in Wokwi.
- Trigger and Echo pins configured.
- Echo voltage reduction represented through a voltage divider.
- Sensor readings tested in simulation.
- Physical circuit construction and hardware testing have not been confirmed.

### 7. Conclusion

The circuit enables the ESP32 to obtain ultrasonic distance measurements safely and use them to estimate the waste-bin fill level.