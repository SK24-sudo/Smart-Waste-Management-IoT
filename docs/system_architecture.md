# System Architecture
## Smart Waste Management and Bin Level Detection System

### 1. Architecture Overview

The Smart Waste Management System uses an IoT-based architecture to monitor waste-bin fill levels, transmit sensor information, generate alerts and visualize bin status.

The system consists of sensor simulation, MQTT communication, data processing, cloud analytics and dashboard monitoring components.

### 2. System Architecture Diagram

```mermaid
flowchart TB

    subgraph SOURCES["Data Sources"]
        A["BIN_001–BIN_003<br/>Python Multi-Bin Simulator"]
        B["BIN_004<br/>Wokwi ESP32 + HC-SR04"]
    end

    subgraph COMMUNICATION["MQTT Communication"]
        C["Local Mosquitto Broker"]
        D["Public EMQX Broker"]
        E["Python MQTT Bridge"]
    end

    subgraph MONITORING["Monitoring and Processing"]
        F["Node-RED"]
        G["Dashboard Gauges"]
        H["World Map"]
        I["Email Alert System"]
        J["Route Optimizer<br/>Python"]
    end

    subgraph CLOUD["Cloud Analytics"]
        K["ThingSpeak"]
        L["Fill Level, Distance<br/>and Time-to-Full"]
    end

    A -->|"MQTT"| C
    B -->|"MQTT"| D
    D --> E
    E -->|"Forwarded MQTT"| C
    E -->|"HTTP POST"| K
    K --> L
    C --> F
    F --> G
    F --> H
    F --> I
    C --> J
```

### 3. Architecture Components

| Component | Function |
|---|---|
| ESP32 | Reads ultrasonic sensor data in BIN_004 |
| HC-SR04 | Measures distance to the waste surface |
| Python Multi-Bin Simulator | Generates readings for BIN_001–BIN_003 |
| EMQX | Public MQTT broker for BIN_004 |
| Python MQTT Bridge | Forwards BIN_004 messages to the local broker and uploads analytics |
| Mosquitto | Local MQTT message broker |
| Node-RED | Processes incoming messages and manages dashboard flows |
| Dashboard | Displays individual bin fill levels |
| World Map | Displays illustrative bin locations |
| Email Alert System | Sends notifications when configured thresholds are exceeded |
| Route Optimizer | Calculates a simulated collection sequence |
| ThingSpeak | Stores cloud analytics |

### 4. Data Flow

1. BIN_001–BIN_003 generate simulated waste-bin readings using Python.
2. Their readings are published directly to the local Mosquitto broker.
3. BIN_004 obtains readings through the Wokwi ESP32 and HC-SR04 simulation.
4. BIN_004 publishes sensor information to the public EMQX broker.
5. The Python MQTT bridge receives BIN_004 messages.
6. The bridge forwards the messages to local Mosquitto.
7. Node-RED receives the bin information and updates monitoring interfaces.
8. The alert flow checks configured fill-level thresholds and sends email notifications.
9. The route optimizer processes multi-bin readings to calculate a collection sequence.
10. The Python bridge uploads BIN_004 analytics to ThingSpeak.

### 5. Conclusion

The architecture combines IoT simulation, MQTT communication, Python-based processing, Node-RED monitoring and cloud analytics to demonstrate a smart waste-bin monitoring system.

The design supports multi-bin monitoring and provides a foundation for future physical deployment.