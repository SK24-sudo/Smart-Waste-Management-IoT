#include <WiFi.h>
#include <PubSubClient.h>

// Wi-Fi settings
const char* WIFI_SSID = "Wokwi-GUEST";
const char* WIFI_PASSWORD = "";

// MQTT settings
const char* MQTT_SERVER = "broker.emqx.io";
const int MQTT_PORT = 1883;

const char* MQTT_TOPIC = "smartbin/BIN_004/data";

WiFiClient espClient;
PubSubClient client(espClient);

// Ultrasonic sensor pins
#define TRIG_PIN 5
#define ECHO_PIN 18
float simulatedDistance = 30.0;
const float BIN_DEPTH = 30.0;

bool connectWiFi() {
  Serial.println("\nConnecting to WiFi...");

  WiFi.mode(WIFI_STA);
  WiFi.setSleep(false);

  WiFi.begin(WIFI_SSID, WIFI_PASSWORD, 6);

  int attempts = 0;

  while (WiFi.status() != WL_CONNECTED && attempts < 40) {
    delay(500);
    Serial.print(".");
    attempts++;
  }

  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\nWiFi connected!");
    Serial.print("IP Address: ");
    Serial.println(WiFi.localIP());
    return true;
  }

  Serial.println("\nWiFi connection failed!");
  return false;
}

void connectMQTT() {
  while (!client.connected()) {
    Serial.println("Connecting to MQTT...");

    if (client.connect("WokwiSmartBin004_2026_X7")) {
      Serial.println("MQTT connected!");
    } else {
      Serial.print("MQTT connection failed. State: ");
      Serial.println(client.state());
      delay(3000);
    }
  }
}

void setup() {
  Serial.begin(115200);

  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);

  if (!connectWiFi()) {
    Serial.println("Restarting ESP32...");
    delay(5000);
    ESP.restart();
  }

  client.setServer(MQTT_SERVER, MQTT_PORT);
  client.setKeepAlive(60);
  client.setSocketTimeout(15);

  connectMQTT();

  delay(2000);
}

void loop() {

  if (WiFi.status() != WL_CONNECTED) {
    Serial.println("WiFi disconnected. Reconnecting...");

    if (!connectWiFi()) {
      delay(3000);
      return;
    }
  }

  if (!client.connected()) {
    connectMQTT();
  }

  client.loop();

  // Read HC-SR04
  // Automatic fill simulation
  float distance = simulatedDistance;

  float fillLevel =
    ((BIN_DEPTH - distance) / BIN_DEPTH) * 100;

  fillLevel = constrain(fillLevel, 0, 100);

  String status;

  if (fillLevel >= 80) {
    status = "CRITICAL";
  } else if (fillLevel >= 60) {
    status = "HIGH";
  } else if (fillLevel >= 40) {
    status = "MODERATE";
  } else {
    status = "LOW";
  }

  Serial.println("\n----------------------");

  Serial.print("Distance: ");
  Serial.print(distance);
  Serial.println(" cm");

  Serial.print("Fill Level: ");
  Serial.print(fillLevel);
  Serial.println("%");

  Serial.print("Status: ");
  Serial.println(status);

  // JSON payload
  String payload = "{";
  payload += "\"bin_id\":\"BIN_004\",";
  payload += "\"distance_cm\":" + String(distance, 2) + ",";
  payload += "\"fill_level\":" + String(fillLevel, 2);
  payload += "}";

  // Publish MQTT
  bool success = client.publish(
    MQTT_TOPIC,
    payload.c_str(),
    true
  );

  Serial.print("Publish result: ");
  Serial.println(success ? "SUCCESS" : "FAILED");

  Serial.println(payload);

// Increase fill level after each successful publish
  if (success) {
  simulatedDistance -= 3.0;

  if (simulatedDistance < 0) {
    simulatedDistance = 30.0;
  }
  }

  delay(15000);
}