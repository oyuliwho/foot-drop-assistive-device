# Prototype-04-motorized-bowden-cable

- **Prototype date:** August 28, 2026
- **Status:** Tested; outer-housing attachment failure identified
- **Designer and tester:** the project author

## Purpose

Prototype 04 was the first version that combined the wearable Bowden-style cable from Prototype 03 with force-sensitive resistors (FSRs), gait-stage detection, and a motorized spool. The goal was to detect the transition into swing and automatically pull the inner string toward the waist to assist foot lift.

This page records the device as it existed on August 28, 2026. Changes made after that date are documented as [Prototype 05](../prototype-05-motorized-bowden-cable-refinement/test-log.md).

## Changes From Prototype 03

- Added one FSR under the heel and one under the forefoot.
- Added an Arduino Uno to interpret the two sensor readings.
- Added a servo and 20 mm spool to pull the inner string.
- Added a 3D-printed servo case to hold the motor.
- Added four-stage gait detection: `HEEL CONTACT`, `STANCE`, `PRE-SWING`, and `SWING`.
- Added automatic pulling during swing instead of pulling the string by hand.
- Added USB and HC-05 Bluetooth output for monitoring.

## August 28 Configuration

| Component or setting | Prototype 04 use |
|---|---|
| FSR 1 on `A1` | Heel sensor |
| FSR 2 on `A2` | Forefoot sensor |
| Shared FSR threshold | `100` |
| Servo on `D3` | Rotates the cable spool |
| Spool diameter | 20 mm |
| Pull position | `30` degrees |
| Release position | `0` degrees |
| Maximum pull time | 1,000 milliseconds |
| HC-05 on `D9` and `D4` | Sends monitoring information |
| Arduino program | [Version 06](../../electronics/version_06_gait_controlled_servo/version_06_gait_controlled_servo.ino) |

## Complete Prototype

Photo 01 shows the August 28 device laid out. It includes the shoe with two FSRs, thigh wrap, waist belt, Bowden-style tubing and inner string, servo and spool, Arduino, breadboard, battery holder, and external power equipment.

![Prototype 04 components laid out on August 28, 2026](media/photos/prototype-04-motorized-bowden-cable-photo-01.jpg)

## Motor, Spool, and Electronics

Photos 02 and 05 show the first wearable motorized assembly. The servo, spool, Arduino, breadboard, and wiring were mounted to the cardboard waist structure.

![Top view of the worn Prototype 04 motor, spool, and electronics](media/photos/prototype-04-motorized-bowden-cable-photo-02.jpg)

![Front view of the worn Prototype 04 electronics and spool](media/photos/prototype-04-motorized-bowden-cable-photo-05.jpg)

## Worn Configuration

Photo 03 shows Prototype 04 worn during the August 28 trial. The motor and electronics were positioned at the waist, the cable passed through the thigh wrap, and the inner string continued to the shoe.

![Prototype 04 worn during the August 28 trial](media/photos/prototype-04-motorized-bowden-cable-photo-03.png)

## Shoe Sensors and Electronics

Photo 04 shows the sensor-equipped shoe beside the Arduino, breadboard, power equipment, and the rest of the cable system.

![Prototype 04 electronics and sensor-equipped shoe](media/photos/prototype-04-motorized-bowden-cable-photo-04.jpg)

Photo 06 shows the two FSRs attached to the bottom of the shoe. One sensor was positioned under the heel and the other under the forefoot.

![Heel and forefoot FSRs attached to the bottom of the shoe](media/photos/prototype-04-motorized-bowden-cable-photo-06.jpg)

## Sensor Readings

Photo 07 shows the FSR 1 and FSR 2 readings as separate lines in the serial plotter. This made it possible to compare how the heel and forefoot sensor values changed during steps.

![Serial plotter showing the heel and forefoot FSR readings](media/photos/prototype-04-motorized-bowden-cable-photo-07.png)

## Current Activation Sequence

![Eight phases of the normal gait cycle across stance and swing](media/diagrams/prototype-04-eight-phase-gait-cycle.webp)

Version 06 grouped the gait cycle into four sensor states:

| Heel FSR | Forefoot FSR | Detected stage | Servo behavior |
|---|---|---|---|
| Pressed | Not pressed | Heel contact | Released at 0 degrees |
| Pressed | Pressed | Stance | Released at 0 degrees |
| Not pressed | Pressed | Pre-swing | Arms the motor |
| Not pressed after pre-swing | Not pressed | Swing | Pulls to 30 degrees |

The servo only pulled after `PRE-SWING` was detected immediately before `SWING`. This prevented an unloaded shoe at startup from automatically activating the motor. The servo returned to 0 degrees at contact or after one second.

## Initial Trial

The August 28 trial checked whether the sensors, gait logic, servo, spool, cable, and wearable structure could operate together. The prototype was worn and short walking movements were recorded.

The main problem was that the motor-side end of the outer tube was not secured. When the motor pulled, the entire cable assembly moved and changed position instead of the outer housing remaining fixed. Because a Bowden cable depends on fixed housing endpoints, the motor could not create a useful pull through the inner cable or produce a noticeable pull on the foot.

The trial established that the sensors, gait logic, servo, and wearable structure could be combined, but the mechanical transmission did not work as intended.

## CAD Files

The STL links are provided first because GitHub can display them in its 3D-file viewer. The Fusion 360 (`.f3d`) files are editable source models, and the STEP files can be opened in other CAD programs.

| Part | STL preview | Other file types |
|---|---|---|
| Servo case | [Preview the servo case](cad/prototype-04-motorized-bowden-cable-servo-case.stl) | [Fusion 360 source](cad/prototype-04-motorized-bowden-cable-servo-case.f3d) · [STEP file](cad/prototype-04-motorized-bowden-cable-servo-case.step) |
| Spool | [Preview the spool](cad/prototype-04-motorized-bowden-cable-spool.stl) | [Fusion 360 source](cad/prototype-04-motorized-bowden-cable-spool.f3d) · [STEP file](cad/prototype-04-motorized-bowden-cable-spool.step) |



### Test Video

- [Watch the Prototype 04 test video](media/videos/prototype04_test_video.mp4)
- [Watch the Prototype 04 test video on YouTube](https://youtu.be/gW0cVYA1z4w)

## Photo Index

| Photo | Description |
|---|---|
| 01 | Complete August 28 device laid out |
| 02 | Top view of the worn motor, spool, and electronics |
| 03 | Full prototype worn during the initial trial |
| 04 | Electronics and sensor-equipped shoe |
| 05 | Front view of the worn electronics and spool |
| 06 | Heel and forefoot FSR placement under the shoe |
| 07 | Heel and forefoot FSR readings in the serial plotter |

## Limitations

- The trial was qualitative rather than a controlled experiment.
- The motor-side end of the outer housing was not anchored to the waist platform.
- Movement was transferred into the whole cable assembly instead of only the inner cable.
- The motor and inner cable did not produce a useful pull on the foot.
- Cable travel and foot movement were not measured.
- The shared threshold of `100` had not yet been adjusted for different sensor behavior.
- The 30-degree motor command had not been shown to create a measurable change at the shoe.

## Next Iteration

Prototype 05 secured the end of the outer housing to the waist-belt platform so its endpoint remained a fixed distance from the motor. It also added a larger motor command, separate sensor thresholds, and markers for observing the inner cable. These changes are documented in [Prototype 05](../prototype-05-motorized-bowden-cable-refinement/test-log.md).
