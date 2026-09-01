# Foot-Drop Electronics Code Version History

## Purpose

This document records how the Arduino code developed across seven versions. It connects each program to the available circuit evidence and explains what changed between versions.

The version order was confirmed by the project author:

1. Read one sensor through USB only.
2. Test two sensors through USB only.
3. Read two sensors through USB and Bluetooth.
4. Use an FSR to control a servo.
5. Detect basic gait states using heel and forefoot FSRs.
6. Activate the cable servo during a detected swing.
7. Send monitoring information through Bluetooth and use the servo's 180-degree pull range.


## Version Index

| Version | Name | Arduino sketch | Main change |
|---|---|---|---|
| 01 | One FSR Through USB Only | [Open code](version_01_single_fsr_usb_only/version_01_single_fsr_usb_only.ino) | Established the first sensor reading |
| 02 | Two FSRs Through USB Only | [Open code](version_02_two_fsr_usb_only/version_02_two_fsr_usb_only.ino) | Added a second independent sensor |
| 03 | Two FSRs Through USB and Bluetooth | [Open code](version_03_two_fsr_usb_bluetooth/version_03_two_fsr_usb_bluetooth.ino) | Added HC-05 wireless output |
| 04 | FSR Servo Control | [Open code](version_04_fsr_servo_control/version_04_fsr_servo_control.ino) | Added sensor-controlled servo movement |
| 05 | FSR Gait-State Detection | [Open code](version_05_fsr_gait_state_detection/version_05_fsr_gait_state_detection.ino) | Added stance, pre-swing, and swing detection without motor control |
| 06 | Gait-Controlled Servo | [Open code](version_06_gait_controlled_servo/version_06_gait_controlled_servo.ino) | Activates the cable servo during swing |
| 07 | Gait-Controlled Servo with Bluetooth Output | [Open code](version_07_gait_controlled_servo_bluetooth/version_07_gait_controlled_servo_bluetooth.ino) | Uses separate sensor thresholds, Bluetooth output, and a 180-degree pull during swing |

Each version record below follows the same order: purpose, changes, code behavior, circuit evidence, result, and next step.

## Version 01 — One FSR Through USB Only

[Open the Version 01 Arduino sketch](version_01_single_fsr_usb_only/version_01_single_fsr_usb_only.ino)

### Purpose

Connect one force-sensitive resistor to the Arduino and verify that pressure changes could be read through the Arduino IDE's USB Serial Monitor.

### What the Code Does

- Reads one FSR from analog pin `A0`.
- Classifies the reading as `No pressure`, `Light touch`, `Light squeeze`, `Medium squeeze`, or `Big squeeze` using thresholds of `10`, `200`, `500`, and `800`.
- Produces raw values from `0` to `1023` based on the voltage measured at `A0`.
- Waits 1,000 milliseconds between readings.


| Single-FSR wiring diagram | Physical single-FSR circuit |
|---|---|
| ![Single-FSR wiring diagram](media/wiring-diagrams/hardware-01-single-fsr-diagram.png) | ![Physical Arduino and breadboard circuit with one FSR](media/breadboard-photos/hardware-01-single-fsr-photo-01.jpg) |

### Result of This Version

This version established the basic input path from one pressure sensor to an Arduino analog reading. It also translated ranges of raw readings into simple descriptions of the applied pressure.

### Limitations and Next Step

One sensor could report pressure at only one location. The next version added a second FSR so two locations could be measured independently.

## Version 02 — Two FSRs Through USB Only

[Open the Version 02 Arduino sketch](version_02_two_fsr_usb_only/version_02_two_fsr_usb_only.ino)

### Purpose

Read two force-sensitive resistors independently

### Changes From Version 01

- Added a second FSR input.
- Changed the input pins from one sensor on `A0` to two sensors on `A1` and `A2`.
- Added labels so both readings could be distinguished in the Serial Monitor.
- Changed the interval between readings from 1,000 to 500 milliseconds.

### What the Code Does

- Reads FSR 1 from analog pin `A1`.
- Reads FSR 2 from analog pin `A2`.
- Prints both readings through the USB serial connection
- Waits 500 milliseconds between readings.


### Breadboard Evidence

| Two-FSR wiring diagram | Physical two-FSR circuit |
|---|---|
| ![Two-FSR wiring diagram](media/wiring-diagrams/hardware-02-two-fsr-diagram.png) | ![Physical Arduino and breadboard circuit with two FSR sensors](media/breadboard-photos/hardware-02-two-fsr-photo-01.jpg) |

### Result of This Version

This version established that the Arduino could read two separate sensor inputs.

### Limitations and Next Step

This version required a USB cable and could not transmit data wirelessly. The next version added HC-05 Bluetooth output while retaining the USB readings.

## Version 03 — Two FSRs Through USB and Bluetooth

[Open the Version 03 Arduino sketch](version_03_two_fsr_usb_bluetooth/version_03_two_fsr_usb_bluetooth.ino)

### Purpose

Send the two FSR readings wirelessly while retaining the USB output used for testing and comparison.

### Changes From Version 02

- Added the `SoftwareSerial` library.
- Added an HC-05 serial connection at `9600` baud.
- Assigned Arduino pin `D9` as software receive and pin `D4` as software transmit.
- Sent the same FSR 1 and FSR 2 readings through both USB and Bluetooth.
- Kept the 500-millisecond reading interval.

### What the Code Does

- Reads FSR 1 from analog pin `A1`.
- Reads FSR 2 from analog pin `A2`.
- Prints both readings through USB at `9600` baud.
- Transmits the same readings through the HC-05 at `9600` baud.
- Waits 500 milliseconds between readings.

### Breadboard Evidence

| HC-05 wiring diagram | Physical two-FSR and HC-05 circuit |
|---|---|
| ![HC-05 and Arduino breadboard wiring diagram](media/wiring-diagrams/hardware-03-hc05-wiring-diagram.png) | ![Physical Arduino, breadboard, two FSR sensors, and HC-05 circuit](media/breadboard-photos/hardware-03-two-fsr-hc05-photo-01.jpg) |

### Result of This Version

This version added a second output path. The Arduino could continue displaying readings over USB while also transmitting them through the HC-05.

### Limitations and Next Step

idk yet

## Version 04 — FSR Servo Control

[Open the Version 04 Arduino sketch](version_04_fsr_servo_control/version_04_fsr_servo_control.ino)

### Purpose

Use pressure measured by FSR 2 to command a servo position as an early actuation experiment.

### Changes From Version 03

- Removed the HC-05 and `SoftwareSerial` code.
- Added the Arduino `Servo` library.
- Assigned the servo signal to digital pin `D3`.
- Added an FSR 2 dead zone of `50` and an upper mapping value of `900`.
- Mapped FSR 2 readings from `50–900` to servo commands from `0–180` degrees.
- Returned the servo to the resting command and detached its signal when FSR 2 was within the dead zone.
- Increased the update rate from one reading every 500 milliseconds to one every 100 milliseconds.
- Added USB output for the commanded servo position and whether the servo signal was attached.

### What the Code Does

- Reads FSR 1 from analog pin `A1` and FSR 2 from analog pin `A2`.
- Uses FSR 2 as the servo-control input.
- Sends the servo control signal through digital pin `D3`.
- Maps FSR 2 readings above the dead zone to a commanded servo position.
- Returns to the resting command and detaches the servo signal when FSR 2 is within the dead zone.
- Prints both sensor readings and the servo command through USB every 100 milliseconds.
- Does not use Bluetooth.

FSR 1 is still read and displayed, but it does not affect the servo in this version.

### Circuit Evidence

| Earlier servo-and-battery wiring plan | Physical FSR and servo test circuit |
|---|---|
| ![Draft two-FSR, servo, Arduino, and battery wiring plan](../daily-log/evidence/2026-08-13-battery-motor-wiring-plan.png) | ![Physical Arduino, breadboard, FSR, and servo circuit](../daily-log/evidence/2026-08-20-servo-fsr-circuit.jpg)<br><br>![Version 04 FSR and servo circuit](media/breadboard-photos/hardware-04-fsr-servo-photo-02.png)<br><br>![Version 04 servo power connection](media/breadboard-photos/hardware-04-fsr-servo-photo-03.jpg) |


### Result of This Version

- Demonstrated a basic pressure-to-servo command: the harder the fsr sensor is pressed, the more the motor changes
- bluetooth had to be removed because it  caused the motor to shake even when no pressure was applied
- The displayed servo value is a commanded position, not a measurement of the servo's actual angle.

## Version 05 — FSR Gait-State Detection

[Open the Version 05 Arduino sketch](version_05_fsr_gait_state_detection/version_05_fsr_gait_state_detection.ino)

### Purpose

Detect stance, pre-swing, swing, and ground-contact events before reconnecting the motor.

### Changes From Version 04

- Removed the servo code.
- Assigned FSR 1 on `A1` to the heel and FSR 2 on `A2` to the forefoot.
- Added one threshold to decide whether each FSR is pressed.
- Added walking-stage labels using simple `if` statements.
- Reused the HC-05 connection from Version 03 on pins `D9` and `D4`.
- Changed the reading interval to 10 milliseconds.

### What the Code Does

- Reads the heel and forefoot FSRs.
- Displays `HEEL CONTACT` when only the heel sensor is pressed.
- Displays `STANCE` when both sensors are pressed.
- Displays `PRE-SWING` when only the forefoot sensor is pressed.
- Displays `SWING` when neither sensor is pressed.
- Prints both sensor readings and the detected walking stage through USB and Bluetooth.
- Does not control a motor.

### Circuit Evidence

| Wiring diagram | Physical circuit |
|---|---|
| Add diagram | ![Version 05 physical FSR gait-state circuit](media/breadboard-photos/hardware-05-fsr-gait-state-photo-01.jpg) |

### Result of This Version

Add results after testing.

### Limitations and Next Step

- The FSR threshold needs to be adjusted from recorded walking data.
- A single contact pattern cannot always distinguish pre-swing from a forefoot-first landing.
- Test the detector without a motor and compare detected events with a side-view video.
- Add motor control only after toe-off and ground contact are detected consistently.


## Version 06 — Gait-Controlled Servo

[Open the Version 06 Arduino sketch](version_06_gait_controlled_servo/version_06_gait_controlled_servo.ino)

### Purpose

Use the four gait stages from Version 05 to activate and release the cable servo.

### Changes From Version 05

- Restored the servo connection on pin `D3`.
- Arms the motor during `PRE-SWING`.
- Pulls the cable during `SWING`.
- Releases the cable during `HEEL CONTACT`, `STANCE`, and `PRE-SWING`.
- Limits one pull to 1,000 milliseconds.
- Starts with a 30-degree pull command for unloaded bench testing.

### What the Code Does

- Reads the heel FSR on `A1` and forefoot FSR on `A2`.
- Detects `HEEL CONTACT`, `STANCE`, `PRE-SWING`, and `SWING`.
- Activates the servo only when `SWING` follows `PRE-SWING`.
- Reports the FSR readings, walking stage, and motor state through USB and Bluetooth.

### Circuit Evidence

| Wiring diagram | Physical circuit |
|---|---|
| Add diagram | ![Version 06 gait-controlled servo circuit](media/breadboard-photos/hardware-06-gait-controlled-servo-photo-01.jpg) |

### Result of This Version

Add results after testing.

### Limitations and Next Step

- The 30-degree pull command is only a starting value and must be calibrated using measured cable movement.
- USB and Bluetooth output may cause servo jitter, as observed during Version 04 testing.
- Test the motor and spool on a rigid bench mount and empty shoe before a wearable test.

## Version 07 — Gait-Controlled Servo with Bluetooth Output

[Open the Version 07 Arduino sketch](version_07_gait_controlled_servo_bluetooth/version_07_gait_controlled_servo_bluetooth.ino)

### Purpose

Use the gait detection from Version 06, command the servo through its 180-degree range during swing, and send monitoring information through the HC-05 Bluetooth module.

### Changes From Version 06

- Removed the USB Serial output.
- Kept the HC-05 connection on pins `D9` and `D4`.
- Kept the FSR readings, gait-state logic, and pull timing unchanged.
- Changed the pull command from 30 degrees to 180 degrees.
- Changed from one shared threshold to separate thresholds: `1000` for FSR 1 and `100` for FSR 2.
- Raised the FSR 1 threshold because unwanted sensor readings fluctuated from approximately `0` to `800` and were being treated as pressure.

### What the Code Does

- Reads the heel FSR on `A1` and forefoot FSR on `A2`.
- Detects the same four walking stages as Version 06.
- Commands the servo to 180 degrees during `SWING` after `PRE-SWING`.
- Returns the servo to 0 degrees when ground contact is detected or after the 1,000-millisecond limit.
- Sends the FSR readings, walking stage, and motor state through Bluetooth.

### Result of This Version

The separate thresholds worked during testing. Raising the FSR 1 threshold to `1000` prevented its approximately `0–800` noise range from being classified as contact. FSR 2 continued using a threshold of `100`.

### Limitations and Next Step

- Bluetooth must be connected to view the monitoring information.
- The mechanical cable problem still needs to be corrected separately.
- The 180-degree command must first be tested on an empty shoe or bench setup because the resulting cable movement depends on the spool size.


## Version Comparison

| Feature | Version 01 | Version 02 | Version 03 | Version 04 | Version 05 | Version 06 | Version 07 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Reads one FSR on `A0` | Yes | No | No | No | No | No | No |
| Reads FSR 1 on `A1` | No | Yes | Yes | Yes | Yes | Yes | Yes |
| Reads FSR 2 on `A2` | No | Yes | Yes | Yes | Yes | Yes | Yes |
| USB Serial output | Yes | Yes | Yes | Yes | Yes | Yes | No |
| HC-05 Bluetooth output | No | No | Yes | No | Yes | Yes | Yes |
| Servo control | No | No | No | Yes | No | Yes | Yes |
| Sensor used for servo control | None | None | None | FSR 2 only | None | Gait stages | Gait stages |
| Detects gait states | No | No | No | No | Yes | Yes | Yes |
| Reading interval | 1,000 ms | 500 ms | 500 ms | 100 ms | 10 ms | 10 ms | 10 ms |



### Copyable Version Record Template

```markdown
## Version 08 — Descriptive Name

[Open the Version 08 Arduino sketch](version_08_short_description/version_08_short_description.ino)

### Purpose

State the specific question or capability this version was intended to test.

### Changes From Version 07

- List each code change.
- List each wiring or hardware change.
- Explain why each important change was made.

### What the Code Does

- List the input pins and sensors.
- List the output pins and components.
- Describe the control logic.
- Record baud rates, thresholds, delays, and mapping ranges.

### Circuit Evidence

| Wiring diagram | Physical circuit |
|---|---|
| Add diagram | Add photograph |

### Result of This Version

Record what happened during testing. Separate observations from conclusions.

### Limitations and Next Step

State what this version did not demonstrate and what should change next.
```
