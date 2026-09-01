// Version 07: Use gait stages to control the cable servo and report through Bluetooth.

#include <SoftwareSerial.h>
#include <Servo.h>

// Arduino RX = D9, Arduino TX = D4
SoftwareSerial Bluetooth(9, 4);

// Servo
Servo cableServo;

const int servoPin = 3;
const int servoMinimum = 0;

const int servoMaximum = 180;

int servoPosition = 0;
int previousServoPosition = -1;

bool swingReady = false;
bool servoPulling = false;

unsigned long servoStartTime;
const unsigned long servoMaximumTime = 1000;

// FSR 1 is under the heel.
int fsrPin1 = A1;
int fsrReading1;

// FSR 2 is under the forefoot.
int fsrPin2 = A2;
int fsrReading2;

int fsrThreshold1 = 1000;
int fsrThreshold2 = 100;

void disableServoSignal() {
  cableServo.detach();

  // Keep the signal pin LOW while detached.
  pinMode(servoPin, OUTPUT);
  digitalWrite(servoPin, LOW);
}

void moveToRestAndDetach() {
  if (cableServo.attached()) {
    cableServo.write(servoMinimum);

    // Give the servo time to release the cable.
    delay(500);

    disableServoSignal();
  }

  servoPosition = servoMinimum;
  previousServoPosition = servoMinimum;
  servoPulling = false;
}

void setup() {
  Bluetooth.begin(9600);

  // Move to the released position once, then disable the signal.
  cableServo.attach(servoPin);
  moveToRestAndDetach();
}

void loop() {
  fsrReading1 = analogRead(fsrPin1);
  fsrReading2 = analogRead(fsrPin2);

  const char* walkingStage;
  const char* motorState = "RELEASED";
  bool swingStage = false;

  if (fsrReading1 >= fsrThreshold1 && fsrReading2 < fsrThreshold2) {
    walkingStage = "HEEL CONTACT";
    swingReady = false;
  } else if (fsrReading1 >= fsrThreshold1 && fsrReading2 >= fsrThreshold2) {
    walkingStage = "STANCE";
    swingReady = false;
  } else if (fsrReading1 < fsrThreshold1 && fsrReading2 >= fsrThreshold2) {
    walkingStage = "PRE-SWING";
    swingReady = true;
  } else {
    walkingStage = "SWING";
    swingStage = true;
  }

  // Pull only during SWING after PRE-SWING was detected.
  if (swingStage && swingReady) {
    if (!servoPulling) {
      cableServo.attach(servoPin);
      cableServo.write(servoMaximum);

      servoPosition = servoMaximum;
      previousServoPosition = servoMaximum;
      servoStartTime = millis();
      servoPulling = true;
    }

    if (millis() - servoStartTime < servoMaximumTime) {
      motorState = "PULLING";
    } else {
      moveToRestAndDetach();
      swingReady = false;
      motorState = "TIMEOUT";
    }
  } else {
    moveToRestAndDetach();
  }

  Bluetooth.print("FSR1:");
  Bluetooth.print(fsrReading1);
  Bluetooth.print(" ");
  Bluetooth.print("FSR2:");
  Bluetooth.print(fsrReading2);
  Bluetooth.print(" Stage:");
  Bluetooth.print(walkingStage);
  Bluetooth.print(" Motor:");
  Bluetooth.println(motorState);

  delay(10);
}
