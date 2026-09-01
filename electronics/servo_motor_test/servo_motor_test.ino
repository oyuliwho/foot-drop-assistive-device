// Simple servo motor test.
// Disconnect the spool and cable before running this sketch.

#include <Servo.h>

Servo cableServo;

const int servoPin = 3;

void setup() {
  Serial.begin(9600);

  cableServo.attach(servoPin);

  Serial.println("Servo motor test started");
}

void loop() {
  Serial.println("Moving to 0 degrees");
  cableServo.write(0);
  delay(2000);

  Serial.println("Moving to 90 degrees");
  cableServo.write(90);
  delay(2000);

  Serial.println("Moving to 180 degrees");
  cableServo.write(180);
  delay(2000);

  Serial.println("Moving to 90 degrees");
  cableServo.write(90);
  delay(2000);
}
