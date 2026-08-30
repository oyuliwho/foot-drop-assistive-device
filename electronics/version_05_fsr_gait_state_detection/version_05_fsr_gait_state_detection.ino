// Version 05: Use two FSR sensors to detect the walking stage.

#include <SoftwareSerial.h>

// Arduino RX = D9, Arduino TX = D4
SoftwareSerial Bluetooth(9, 4);

// FSR 1 is under the heel.
int fsrPin1 = A1;
int fsrReading1;

// FSR 2 is under the forefoot.
int fsrPin2 = A2;
int fsrReading2;

int fsrThreshold = 100;

void setup() {
  Serial.begin(9600);
  Bluetooth.begin(9600);
}

void loop() {
  fsrReading1 = analogRead(fsrPin1);
  fsrReading2 = analogRead(fsrPin2);

  Serial.print("FSR1:");
  Serial.print(fsrReading1);
  Serial.print(" ");
  Serial.print("FSR2:");
  Serial.print(fsrReading2);
  Serial.print(" Stage:");

  Bluetooth.print("FSR1:");
  Bluetooth.print(fsrReading1);
  Bluetooth.print(" ");
  Bluetooth.print("FSR2:");
  Bluetooth.print(fsrReading2);
  Bluetooth.print(" Stage:");

  if (fsrReading1 >= fsrThreshold && fsrReading2 < fsrThreshold) {
    Serial.println("HEEL CONTACT");
    Bluetooth.println("HEEL CONTACT");
  } else if (fsrReading1 >= fsrThreshold && fsrReading2 >= fsrThreshold) {
    Serial.println("STANCE");
    Bluetooth.println("STANCE");
  } else if (fsrReading1 < fsrThreshold && fsrReading2 >= fsrThreshold) {
    Serial.println("PRE-SWING");
    Bluetooth.println("PRE-SWING");
  } else {
    Serial.println("SWING");
    Bluetooth.println("SWING");
  }

  delay(10);
}
