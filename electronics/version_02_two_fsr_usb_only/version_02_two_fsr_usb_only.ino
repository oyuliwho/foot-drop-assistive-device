// Version 02: Read two FSR sensors through the USB Serial Monitor only.

int fsrPin1 = A1;
int fsrReading1;

int fsrPin2 = A2;
int fsrReading2;

void setup(void) {
  Serial.begin(9600);
}

void loop(void) {
  fsrReading1 = analogRead(fsrPin1);
  fsrReading2 = analogRead(fsrPin2);

  Serial.print("FSR1:");
  Serial.print(fsrReading1);
  Serial.print(" ");
  Serial.print("FSR2:");
  Serial.println(fsrReading2);

  delay(500);
}
