#include <ESP8266WiFi.h>
#include <FirebaseESP8266.h>
#include <DHT.h>

// Define Firebase project details"
#define FIREBASE_HOST "iotsamrt-default-rtdb.firebaseio.com"
#define FIREBASE_AUTH "zwTSc7oEPBrsraTJkU5nvtHSbrA5JAdpEy5N0q1w"


// Define WiFi credentials
#define WIFI_SSID "iotproject"
#define WIFI_PASSWORD "iotproject01"


// Define DHT sensor details
#define DHTPIN D4
#define DHTTYPE DHT11

DHT dht(DHTPIN, DHTTYPE);

// Define Firebase objects
FirebaseData firebaseData;
FirebaseAuth firebaseAuth;
FirebaseConfig firebaseConfig;

void setup() {
  Serial.begin(115200);

  // Connect to WiFi
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  Serial.print("Connecting to Wi-Fi");
  while (WiFi.status() != WL_CONNECTED) {
    Serial.print(".");
    delay(500);
  }
  Serial.println();
  Serial.println("Connected to Wi-Fi");

  // Configure Firebase
  firebaseConfig.host = FIREBASE_HOST;
  firebaseConfig.signer.tokens.legacy_token = FIREBASE_AUTH;

  // Initialize Firebase
  Firebase.begin(&firebaseConfig, &firebaseAuth);

  // Initialize DHT sensor
  dht.begin();
}

void loop() {
  float temp = dht.readTemperature();
  float humidity = dht.readHumidity();
  int rainState = digitalRead(D3); // Assuming rain sensor is connected to D3

  if (isnan(temp) || isnan(humidity)) {
    Serial.println("Failed to read from DHT sensor!");
    return;
  }

  // Send temperature data to Firebase
  if (Firebase.setFloat(firebaseData, "NIT_AGG/TEMP", temp)) {
    Serial.println("Temperature data sent to Firebase");
  } else {
    Serial.print("Failed to send temperature data: ");
    Serial.println(firebaseData.errorReason());
  }

  // Send humidity data to Firebase
  if (Firebase.setFloat(firebaseData, "NIT_AGG/HUMIDITY", humidity)) {
    Serial.println("Humidity data sent to Firebase");
  } else {
    Serial.print("Failed to send humidity data: ");
    Serial.println(firebaseData.errorReason());
  }

  // Send rain state data to Firebase
  if (Firebase.setInt(firebaseData, "NIT_AGG/RAIN", rainState)) {
    Serial.println("Rain state data sent to Firebase");
  } else {
    Serial.print("Failed to send rain state data: ");
    Serial.println(firebaseData.errorReason());
  }

  // Delay before the next loop iteration
  delay(2000);
}