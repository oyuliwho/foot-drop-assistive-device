// Version 04: Use an FSR to control a servo and report results through USB.

#include <Servo.h>

// Servo
Servo cableServo;

const int servoPin = 3;
const int servoMinimum = 0;
const int servoMaximum = 180;

// FSR sensors
const int fsrPin1 = A1;
const int fsrPin2 = A2;

const int fsr2Deadzone = 50;
const int fsr2Maximum = 900;

int fsrReading1;
int fsrReading2;

int servoPosition = 0;
int previousServoPosition = -1;

void disableServoSignal() {
  cableServo.detach();

  // Keep the signal pin LOW while detached
  pinMode(servoPin, OUTPUT);
  digitalWrite(servoPin, LOW);
}

void moveToRestAndDetach() {
  if (cableServo.attached()) {
    cableServo.write(servoMinimum);

    // Give the servo time to reach 0 degrees
    delay(500);

    disableServoSignal();
  }

  servoPosition = servoMinimum;
  previousServoPosition = servoMinimum;
}

void setup() {
  Serial.begin(9600);

  // Move to 0 degrees once, then disable the signal
  cableServo.attach(servoPin);
  moveToRestAndDetach();
}

void loop() {
  fsrReading1 = analogRead(fsrPin1);
  fsrReading2 = analogRead(fsrPin2);

  if (fsrReading2 <= fsr2Deadzone) {
    moveToRestAndDetach();
  } else {
    int limitedFsrReading = constrain(
      fsrReading2,
      fsr2Deadzone,
      fsr2Maximum
    );

    servoPosition = map(
      limitedFsrReading,
      fsr2Deadzone,
      fsr2Maximum,
      servoMinimum,
      servoMaximum
    );

    if (!cableServo.attached()) {
      cableServo.attach(servoPin);
    }

    if (servoPosition != previousServoPosition) {
      cableServo.write(servoPosition);
      previousServoPosition = servoPosition;
    }
  }

  // USB Serial Monitor only
  Serial.print("FSR1:");
  Serial.print(fsrReading1);

  Serial.print(" FSR2:");
  Serial.print(fsrReading2);

  Serial.print(" Servo:");
  Serial.print(servoPosition);

  Serial.print(" Attached:");
  Serial.println(cableServo.attached() ? 1 : 0);

  delay(100);
}
