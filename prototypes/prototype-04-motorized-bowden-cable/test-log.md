# Prototype 04 — Sensor-Activated Motorized Bowden Cable

- **Status:** In development; initial observations documented
- **Designer and tester:** the project author

## Purpose

Prototype 04 adds electronic gait detection and motorized cable pulling to the wearable Bowden-style arrangement developed in Prototype 03. The intended system detects the beginning of swing, pulls the inner string to lift the shoe, and then releases the string.

This prototype has not undergone a complete controlled test. The notes below record changes and preliminary observations.

## Changes From Prototype 03

- Added two force-sensitive resistors under the foot.
- Added an Arduino Uno to interpret the sensor readings.
- Added a servo and spool to pull the inner string.
- Added software that divides the walking cycle into four stages.
- Added automatic activation during swing instead of pulling the string by hand.
- Added HC-05 Bluetooth output for sensor readings, walking stage, and motor state.

## Current Electronics

| Component or setting | Current use |
|---|---|
| FSR 1 on `A1` | Heel sensor |
| FSR 1 threshold | `1000` |
| FSR 2 on `A2` | Forefoot sensor |
| FSR 2 threshold | `100` |
| Servo on `D3` | Rotates the cable spool |
| Spool diameter | 20 mm |
| Pull position | `180` degrees |
| Release position | `0` degrees |
| Maximum pull time | 1,000 milliseconds |
| HC-05 on `D9` and `D4` | Sends monitoring information |
| Arduino program | [Version 07](../../electronics/version_07_gait_controlled_servo_bluetooth/version_07_gait_controlled_servo_bluetooth.ino) |

## Components Laid Out

Photo 01 shows the Prototype 04 components laid out together. The photograph includes the shoe and FSR wiring, wearable cable guides, Bowden-style tubing, waist-mounted servo and spool, Arduino, breadboard, battery holder, and external power equipment.

![Prototype 04 components laid out together](media/photos/prototype-04-motorized-bowden-cable-photo-01.jpg)

## Motor and Spool

Photo 02 shows the servo mounted inside a white housing and the string wrapped around the spool. An orange marker was attached above the spool to make its rotation easier to see.

![Close-up of the Prototype 04 servo and spool](media/photos/prototype-04-motorized-bowden-cable-photo-02.jpg)

## CAD Files

The STL links below are the primary links because GitHub can display them in its 3D-file viewer. The Fusion 360 (`.f3d`) files preserve the editable source models, and the STEP files provide an exchange format for other CAD programs.

| Part | STL preview | Other file types |
|---|---|---|
| Servo case | [Preview the servo case](cad/prototype-04-motorized-bowden-cable-servo-case.stl) | [Fusion 360 source](cad/prototype-04-motorized-bowden-cable-servo-case.f3d) · [STEP file](cad/prototype-04-motorized-bowden-cable-servo-case.step) |
| Spool | [Preview the spool](cad/prototype-04-motorized-bowden-cable-spool.stl) | [Fusion 360 source](cad/prototype-04-motorized-bowden-cable-spool.f3d) · [STEP file](cad/prototype-04-motorized-bowden-cable-spool.step) |

## How Gait Detection Changed

| Code stage | Detection method | Motor behavior | Important change |
|---|---|---|---|
| Version 04 | FSR 2 pressure was mapped directly to a servo position | More pressure produced a larger servo command | This controlled the servo from pressure but did not identify walking stages |
| Version 05 | Heel and forefoot FSRs were compared with one shared threshold of `100` | No motor control | Added `HEEL CONTACT`, `STANCE`, `PRE-SWING`, and `SWING` labels |
| Version 06 | Used the same four stages and remembered whether `PRE-SWING` occurred before `SWING` | Pulled to 30 degrees during a valid swing and released at contact or after one second | Prevented both unloaded sensors at startup from automatically activating the motor |
| Version 07 | Kept the pre-swing-to-swing sequence but gave each FSR its own threshold | Pulls to 180 degrees and returns to 0 degrees | Raised FSR 1 to `1000` because noise reached approximately `800`; FSR 2 remained at `100` |

## Current Activation Sequence

![Eight phases of the normal gait cycle across stance and swing](media/diagrams/prototype-04-eight-phase-gait-cycle.webp)

The code combines the eight gait phases into four sensor states. Heel strike corresponds to `HEEL CONTACT`; loading response through terminal stance corresponds to `STANCE`; pre-swing corresponds to `PRE-SWING`; and toe-off through terminal swing corresponds to `SWING`.

| Heel FSR | Forefoot FSR | Detected stage | Servo behavior |
|---|---|---|---|
| Pressed | Not pressed | Heel contact | Released at 0 degrees |
| Pressed | Pressed | Stance | Released at 0 degrees |
| Not pressed | Pressed | Pre-swing | Arms the motor |
| Not pressed after pre-swing | Not pressed | Swing | Pulls to 180 degrees |

The motor does not activate just because both sensors are unloaded. `PRE-SWING` must occur first. This sequence helps distinguish an actual step from an unloaded shoe at startup.

## FSR Placement

Photo 03 shows the two FSRs taped to the bottom of the shoe. One sensor is positioned near the heel and the other is positioned under the forefoot. Their wires run away from the shoe toward the electronics.

![Heel and forefoot FSRs attached to the bottom of the shoe](media/photos/prototype-04-motorized-bowden-cable-photo-03.jpg)

## Observations

### Sensor Readings

- FSR 1 produced unwanted readings ranging from approximately `0` to `800`.
- The original threshold of `100` caused some of this noise to be interpreted as pressure.
- Raising the FSR 1 threshold to `1000` worked during the later check.
- FSR 2 continued using a threshold of `100`.
- The cause of FSR 1's large noise range has not been identified.

Photo 05 shows the sensor information in the serial plotter. FSR 1 and FSR 2 are displayed as separate lines so their changes over time can be compared.

![Serial plotter showing the FSR 1 and FSR 2 readings](media/photos/prototype-04-motorized-bowden-cable-photo-05.png)

### Motor and Cable

- During an early powered attempt, motor movement did not create a noticeable difference at the shoe.
- The outer tubing moved while the motor pulled.
- A possible explanation is that part of the motor movement moved the outer housing instead of moving only the inner string.
- The motor command was later increased from 30 degrees to 180 degrees.
- The current spool diameter is 20 mm.
- A 180-degree rotation of a 20 mm diameter spool theoretically winds about 31.4 mm of string at a single layer. Actual string movement has not been measured and may be lower because of slipping, housing movement, or a changing winding diameter.

### Making Cable Movement More Visible

Photo 04 shows colored markers attached at different locations along the string. The green and blue markers make small changes in string position easier to see in photographs and video.

![Colored markers attached to the string to make cable movement easier to observe](media/photos/prototype-04-motorized-bowden-cable-photo-04.jpg)

### Servo Troubleshooting

- The original servo stopped responding during development.
- A separate [servo motor test sketch](../../electronics/servo_motor_test/servo_motor_test.ino) was created to isolate the servo from the sensors, Bluetooth, and gait logic.
- The servo was replaced during troubleshooting.
- Continuous Bluetooth output remains a possible source of servo timing interference, but this has not been confirmed through a controlled comparison.

## Information Not Yet Measured

- Actual inner-string movement
- Movement of the outer housing
- Toe-height change
- Foot-angle change
- Cable force
- Number of successful and missed motor activations
- Delay between detected swing and motor movement

## Evidence

- [x] Components laid out
- [x] Motor and spool close-up
- [x] FSR placement under the shoe
- [x] Method for making string movement more visible
- [x] FSR reading plot
- [x] Servo-case and spool CAD files
- [ ] Photograph of the complete prototype worn on a person
- [ ] Additional views of the worn cable routing
- [ ] Motor-side housing attachment
- [ ] Leg-side housing attachment
- [ ] Electronics wiring diagram
- [ ] Video of the sensor and motor behavior

The worn-configuration photographs can begin with Photo 06 when they are added.

## Photo Index

| Photo | Description |
|---|---|
| 01 | All Prototype 04 parts laid out |
| 02 | Close-up of the motor and spool |
| 03 | Close-up of the heel and forefoot FSR sensors |
| 04 | Colored markers used to make string movement easier to see |
| 05 | FSR reading information in the serial plotter |
| 06 onward | Reserved for photographs showing the prototype worn on a person |

## Next Step

The next step is to secure both ends of the outer housing and observe whether a 180-degree spool rotation produces repeatable movement of the inner string. This should first be observed on an empty shoe or model foot.

## Safety Notes

- Keep the spool disconnected from the person during initial powered checks.
- Keep fingers, hair, clothing, and wires away from the rotating spool.
- Include a quick-release connection before wearable powered testing.
- Stop if the servo stalls, becomes hot, or pulls unexpectedly.
