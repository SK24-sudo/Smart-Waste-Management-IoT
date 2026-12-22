# Software Architecture
## Smart Waste Management and Bin Level Detection System

### 1. Objective

The software architecture describes the interaction between Python applications, MQTT brokers, Node-RED, the monitoring dashboard and ThingSpeak cloud services.

### 2. Software Architecture Diagram

```mermaid
flowchart TB

    subgraph PYTHON["Python Applications"]
        A["Multi-Bin Simulator<br/>BIN_001–BIN_003"]
        B["MQTT Bridge"]
        C["Route Optimizer"]
    end

    subgraph HARDWARE["IoT Simulation"]
        D["Wokwi ESP32 Firmware<br/>BIN_004"]
    end

    subgraph MQTT["MQTT Communication"]
        E["EMQX Public Broker"]
        F["Mosquitto Local Broker"]
    end

    subgraph DASHBOARD["Node-RED Monitoring"]
        G["MQTT Input"]
        H["Data Processing"]
        I["Bin Gauges"]
        J["World Map"]
        K["Email Notifications"]
    end

    subgraph CLOUD["Cloud Platform"]
        L["ThingSpeak"]
        M["Analytics Fields"]
    end

    A --> F
    D --> E
    E --> B
    B --> F
    B -->|"HTTP POST"| L
    L --> M
    F --> G
    G --> H
    H --> I
    H --> J
    H --> K
    F --> C
```

### 3. Software Components

| Software / Platform | Purpose |
|---|---|
| Python | Simulation, MQTT bridge and route optimization |
| Wokwi | ESP32 and ultrasonic sensor simulation |
| EMQX | Public MQTT message broker |
| Mosquitto | Local MQTT broker |
| Paho MQTT | Python MQTT communication |
| Node-RED | Message processing and automation |
| Node-RED Dashboard | Bin monitoring interface |
| Node-RED Worldmap | Map-based bin visualization |
| ThingSpeak | Cloud data storage and analytics |
| HTTP Requests | Uploading data to ThingSpeak |

### 4. Software Workflow

**A. Data Generation**
- Python generates readings for BIN_001, BIN_002 and BIN_003.
- Wokwi simulates ESP32 sensor readings for BIN_004.

**B. Communication**
- BIN_001–BIN_003 publish data directly to local Mosquitto.
- BIN_004 publishes data through EMQX.
- The Python MQTT bridge forwards BIN_004 data to local Mosquitto.

**C. Monitoring**
- Node-RED subscribes to the local MQTT topics.
- Incoming messages are processed.
- Dashboard gauges display bin fill levels.
- Worldmap displays illustrative bin locations.
- Configured alert flows send email notifications.

**D. Route Optimization**
- The Python route optimizer subscribes to bin data.
- It calculates a simulated collection sequence based on fill level and distance.

**E. Cloud Analytics**
- The Python bridge uploads BIN_004 readings to ThingSpeak using HTTP requests.
- ThingSpeak stores fill level, distance and estimated time-to-full data.

### 5. Implementation Status

- Python simulation implemented.
- MQTT communication tested.
- Node-RED dashboard operational.
- Map visualization operational.
- Email notification flow tested.
- Route optimization implemented.
- ThingSpeak integration tested.

### 6. Conclusion

The software architecture integrates IoT simulation, message communication, monitoring, notification, route optimization and cloud analytics into a unified smart waste management application.