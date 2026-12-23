#define THINGSPEAK_URL "api.mokxi"
#include <DHT.h>
#include <ESP8266WiFi.h>
#include <ThingSpeak.h>

#define DHTPIN D4
#define DHTTYPE DHT11

const char* ssid = "Mokxi-Lab";
const char* password = "breadboard";
const char* apiKey = "69UNKJKV6GMY7SUF";
unsigned long channelID = 3626168;

WiFiClient client;
DHT dht(DHTPIN, DHTTYPE);

void setup() {
  Serial.begin(115200);
  dht.begin();
  WiFi.begin(ssid, password);
  ThingSpeak.begin(client);
  Serial.print("Connecting to Wi-Fi");
  while (WiFi.status() != WL_CONNECTED) {
    delay(500); Serial.print(".");
  }
  Serial.println(" Connected!");
}

void loop() {
  float h = dht.readHumidity();
  float t = dht.readTemperature();
  if (isnan(h) || isnan(t)) {
    Serial.println("Sensor read failed!"); return;
  }
  Serial.printf("Temp: %.1f C  Humidity: %.1f %%\n", t, h);
  ThingSpeak.setField(1, t);
  ThingSpeak.setField(2, h);
  int code = ThingSpeak.writeFields(channelID, apiKey);
  Serial.println(code == 200 ? "Sent OK" : "Send failed: " + String(code));
  delay(10000);
}
