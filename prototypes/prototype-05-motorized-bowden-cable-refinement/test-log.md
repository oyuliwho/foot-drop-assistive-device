# Prototype 05 — Refined Sensor-Activated Motorized Bowden Cable

- **Development period:** August 29, 2026 onward
- **Status:** Tested; step-triggered inner-cable movement confirmed, but foot pull was insufficient
- **Designer and tester:** the project author

## Purpose

Prototype 05 continues the motorized Bowden-cable system after the August 28 version recorded as [Prototype 04](../prototype-04-motorized-bowden-cable/test-log.md). Its main mechanical change was securing the motor-side end of the outer housing to the waist-belt platform. This kept the housing endpoint a fixed distance from the motor so servo motion could be transferred to the inner cable.

## Changes From Prototype 04

- Secured the motor-side end of the outer tube to the waist-belt platform.
- Kept the end of the outer housing at a fixed distance from the motor.
- Increased the servo pull command from 30 degrees to 180 degrees.
- Kept the release position at 0 degrees.
- Replaced the single shared FSR threshold with a separate threshold for each sensor.
- Raised the heel-sensor threshold to `1000` after unwanted readings reached approximately `800`.
- Kept the forefoot-sensor threshold at `100`.
- Used HC-05 Bluetooth for the live sensor readings, gait stage, and motor state.
- Added colored markers to make small inner-string movements easier to see.
- Created a separate servo test sketch and tried a replacement servo during troubleshooting.

## Configuration

| Component or setting | Prototype 05 use |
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

Prototype 05 reused the [servo-case and spool CAD files](../prototype-04-motorized-bowden-cable/test-log.md#cad-files) created for Prototype 04.

## Components Laid Out

Photo 01 shows the later motorized prototype components together, including the shoe and FSR wiring, wearable cable guides, Bowden-style tubing, waist-mounted servo and spool, Arduino, breadboard, battery holder, and external power equipment.

![Prototype 05 components laid out together](media/photos/prototype-05-motorized-bowden-cable-refinement-photo-01.jpg)

## Motor and Spool

Photo 02 shows the servo inside the 3D-printed housing and the string wrapped around the 20 mm spool. The orange marker makes spool rotation easier to see.

![Close-up of the Prototype 05 servo and spool](media/photos/prototype-05-motorized-bowden-cable-refinement-photo-02.jpg)

## FSR Placement

Photo 03 shows the heel and forefoot FSRs taped to the bottom of the shoe.

![Heel and forefoot FSRs attached to the shoe](media/photos/prototype-05-motorized-bowden-cable-refinement-photo-03.jpg)

## Activation Sequence

![Eight phases of the normal gait cycle across stance and swing](../prototype-04-motorized-bowden-cable/media/diagrams/prototype-04-eight-phase-gait-cycle.webp)

| Heel FSR | Forefoot FSR | Detected stage | Servo behavior |
|---|---|---|---|
| Pressed | Not pressed | Heel contact | Released at 0 degrees |
| Pressed | Pressed | Stance | Released at 0 degrees |
| Not pressed | Pressed | Pre-swing | Arms the motor |
| Not pressed after pre-swing | Not pressed | Swing | Pulls to 180 degrees |

The servo does not activate only because both sensors are unloaded. `PRE-SWING` must occur before `SWING`, which helps distinguish a step from an unloaded shoe at startup.

## Observations

### Sensor Readings

- FSR 1 produced unwanted readings from approximately `0` to `800`.
- A threshold of `100` caused some noise to be interpreted as pressure.
- Raising the FSR 1 threshold to `1000` worked during the later check.
- FSR 2 continued using a threshold of `100`.
- The cause of the larger FSR 1 readings was not identified.

Photo 05 shows FSR 1 and FSR 2 as separate lines in the serial plotter.

![Serial plotter showing FSR 1 and FSR 2 readings](media/photos/prototype-05-motorized-bowden-cable-refinement-photo-05.png)

### Motor and Cable

- Securing the outer housing prevented the entire cable assembly from moving as it did in Prototype 04.
- The markers showed that the motor moved the inner cable with every detected step. This confirmed that the gait-triggered pulling mechanism was operating.
- The movement was not large or strong enough to create a noticeable pull on the foot.
- It was not determined whether this was caused by insufficient cable travel, insufficient motor force, or both.
- The motor command was increased from 30 degrees to 180 degrees.
- A 180-degree rotation of a 20 mm spool theoretically winds about 31.4 mm of string in one layer.
- Actual inner-string movement was not measured and may have been lower because of slipping or the changing winding diameter.

### Making Movement Easier to See

Photo 04 shows colored markers placed along the inner cable so small changes in its position could be seen more clearly in photographs and video. The markers confirmed that the inner cable moved with every step.

![Colored markers used to make string movement easier to observe](media/photos/prototype-05-motorized-bowden-cable-refinement-photo-04.jpg)

### Servo Troubleshooting

- The original servo stopped responding during development.
- A separate [servo motor test sketch](../../electronics/servo_motor_test/servo_motor_test.ino) was created to isolate the servo from the sensors, Bluetooth, and gait logic.
- Another servo was tried during troubleshooting.
- Bluetooth interference was considered as a possible cause, but it was not confirmed through a controlled comparison.

## Information Not Yet Measured

- Amount of inner-string movement per step
- Whether the secured outer housing shifted under load
- Toe-height change
- Foot-angle change
- Cable force
- Number of successful and missed activations
- Delay between detected swing and servo movement

## Evidence

- [x] Components laid out
- [x] Servo and spool close-up
- [x] FSR placement under the shoe
- [x] Colored string markers
- [x] FSR reading plot
- [ ] Photograph of the complete Prototype 05 configuration worn on a person
- [ ] Motor-side and leg-side housing attachment close-ups
- [ ] Complete electronics wiring diagram
- [ ] Edited Prototype 05 test video

### Photo Placeholders

> **Photo 06:** Add a full view of Prototype 05 worn on a person.

> **Photo 07:** Add a close-up showing how the outer housing is secured at the motor end.

> **Photo 08:** Add a close-up showing how the outer housing is secured at the leg end.

### Video Placeholder

> Add the edited Prototype 05 test video, local file link, and YouTube link here.

## Photo Index

| Photo | Description |
|---|---|
| 01 | All later motorized-prototype parts laid out |
| 02 | Close-up of the servo and spool |
| 03 | Heel and forefoot FSR placement |
| 04 | Colored markers used to observe string movement |
| 05 | FSR readings in the serial plotter |
| 06–08 | Reserved for the worn configuration and housing attachments |

## Next Step

Measure how far the inner cable moves when the servo rotates from 0 to 180 degrees, then test whether the limitation is cable travel, motor force, or both. Keep the housing endpoint fixed and perform these checks on an empty shoe or model foot before another powered wearable test.

## Safety Notes

- Keep the spool disconnected from a person during initial powered checks.
- Keep fingers, hair, clothing, and wires away from the rotating spool.
- Include a quick-release connection before wearable powered testing.
- Stop if the servo stalls, becomes hot, or pulls unexpectedly.
