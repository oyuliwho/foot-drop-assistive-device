// Version 03: Read two FSR sensors through USB and HC-05 Bluetooth.

#include <SoftwareSerial.h>

// Arduino RX = D9, Arduino TX = D4
SoftwareSerial Bluetooth(9, 4);

int fsrPin1 = A1;
int fsrReading1;

int fsrPin2 = A2;
int fsrReading2;

void setup() {
  Serial.begin(9600);       // USB connection
  Bluetooth.begin(9600);    // HC-05 connection
}

void loop() {
  fsrReading1 = analogRead(fsrPin1);
  fsrReading2 = analogRead(fsrPin2);

  // Send through the USB cable
  Serial.print("FSR1:");
  Serial.print(fsrReading1);
  Serial.print(" ");
  Serial.print("FSR2:");
  Serial.println(fsrReading2);

  // Send through Bluetooth
  Bluetooth.print("FSR1:");
  Bluetooth.print(fsrReading1);
  Bluetooth.print(" ");
  Bluetooth.print("FSR2:");
  Bluetooth.println(fsrReading2);

  delay(500);
}
