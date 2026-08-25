# Foot-Drop Project Electronics

## Purpose

The electronics portion of this project is intended to investigate whether pressure sensors can identify useful events in the walking cycle. A future powered prototype could use these events to decide when foot-lifting assistance should begin and end.

The current work is an **early sensor proof of concept**. It does not yet automatically control a motor or provide powered assistance.

## Three Electronics Subsystems

The electronics can be divided into three subsystems. These names are more precise than simply calling them activation, deactivation, and power delivery.

| Subsystem | Main question | Current status |
|---|---|---|
| **1. Gait Detection and Assistance Activation** | How will the device recognize the correct moment to begin lifting the foot? | FSR sensing is being tested |
| **2. Assistance Deactivation and Fail-Safe Release** | How will the device stop pulling at the correct time, and how will it release during a fault? | Concept only |
| **3. Actuation, Power, and Force Transmission** | How will electrical energy become a controlled cable pull that reaches the foot? | Concept only; no motor system completed |

### Subsystem 1: Gait Detection and Assistance Activation

This subsystem observes the person's step and decides when assistance should begin.

**Possible inputs:**

- Heel FSR
- Forefoot FSR
- Timing and order of previous pressure changes
- An inertial measurement unit (IMU), if pressure sensors alone are not enough

**Possible activation event:**

The forefoot sensor changes from loaded to unloaded after a valid stance sequence. This may indicate toe-off and the beginning of swing. The Arduino would then send an activation command to the motor driver.

This is only a hypothesis. MS-related foot drop can change the person's contact pattern, so the activation rule must be tested rather than assumed.

### Subsystem 2: Assistance Deactivation and Fail-Safe Release

This subsystem decides when normal assistance should end and makes sure the cord releases if something goes wrong.

**Possible normal deactivation methods:**

- Stop after a carefully tested maximum pull time.
- Stop when a motor encoder or limit switch shows that the maximum cord travel has been reached.
- Use an IMU or another sensor to detect late swing and prepare for foot contact.
- Release when the next step begins, while avoiding a pull that continues into stance.

Heel and forefoot FSRs alone can detect when the foot contacts the ground, but both may remain unloaded throughout most of swing. Therefore, they may not identify the exact point during swing when assistance should begin decreasing. A timer, motor-position feedback, an IMU, or a combination of signals may be needed.

**Fail-safe deactivation should occur if:**

- The emergency stop is pressed.
- A sensor disconnects or produces an impossible value.
- The motor runs longer than the allowed time.
- Motor current or cable force exceeds a safe limit.
- Cord travel reaches its mechanical limit.
- The controller loses power or resets.

The mechanical design should also include a quick release so the user can remove tension without relying on software.

### Subsystem 3: Actuation, Power, and Force Transmission

This subsystem supplies electrical energy, turns the motor, and transfers the resulting force to the foot-lift mechanism.

```text
Battery or bench supply
        ↓
Fuse and main power switch
        ↓
Motor driver ← low-power command from Arduino
        ↓
Motor and guarded spool
        ↓
Inner cord moving through fixed Bowden-cable housing
        ↓
Limited upward assistance at the shoe
```

The Arduino supplies the **control signal**, not the motor's power. The motor requires a suitable motor driver and power source. The Bowden-cable housing must remain fixed so movement of the inner cord is transferred to the shoe rather than moving the entire cable.

The word **actuation** describes producing movement. **Force transmission** describes carrying the motor's pull through the cord and Bowden cable to the shoe. **Power delivery** describes safely supplying electrical energy to the driver and motor.

## Current Status

Completed or started so far:

- [x] Selected an Arduino Uno as the current controller.
- [x] Began testing force-sensitive resistors (FSRs).
- [x] Created a sketch that reads two analog sensor inputs.
- [x] Displayed FSR readings through the Arduino USB serial connection.
- [x] Created code for sending readings through an HC-05 Bluetooth connection.
- [ ] Confirm and document the complete wiring of both FSR voltage dividers.
- [ ] Connect and test both FSRs at the same time.
- [ ] Choose and record the placement of each sensor in or under the shoe.
- [ ] Record resting, standing, and walking data.
- [ ] Determine a threshold for contact versus no contact for each sensor.
- [ ] Write and test gait-event detection code.
- [ ] Save results in a test log.

## Current Components

| Component | Current purpose | Status |
|---|---|---|
| Arduino Uno | Reads sensor signals and sends data | In use |
| Force-sensitive resistor 1 | Planned pressure measurement at one area of the foot | Testing |
| Force-sensitive resistor 2 | Planned pressure measurement at another area of the foot | Code prepared; connection needs confirmation |
| Breadboard and jumper wires | Temporary circuit connections | In use |
| Fixed resistors | Form voltage dividers with the FSRs | Resistance values need to be recorded |
| HC-05 Bluetooth module | Sends sensor data wirelessly | Code prepared; full test status needs to be recorded |
| Computer with Arduino IDE | Uploads code and displays serial data | In use |
| Motor and motor driver | Possible future actuation system | Not yet part of this electronics prototype |

## System Diagram

```mermaid
flowchart LR
    subgraph S1["1. Gait Detection and Assistance Activation"]
        H["Heel-area FSR"] --> P["Arduino evaluates gait signals"]
        T["Forefoot-area FSR"] --> P
        P --> A["Activation command"]
    end

    subgraph S3["3. Actuation, Power, and Force Transmission"]
        PS["Protected power source"] --> D["Motor driver"]
        A -. "Control signal" .-> D
        D --> M["Motor and guarded spool"]
        M --> C["Bowden cable pulls at shoe"]
    end

    subgraph S2["2. Assistance Deactivation and Fail-Safe Release"]
        E["Timer, position, gait signal, or fault"] --> X["Stop or release command"]
        X -. "Disables pull" .-> D
    end

    P --> U["USB data log"]
    P --> B["HC-05 Bluetooth data"]
    C --> E
```

The FSR reading and data-output work is the current focus. Motor activation, powered actuation, and automatic deactivation are future stages and have not yet been completed.

## FSR Wiring Concept

Each FSR needs its own voltage divider so the Arduino receives a stable voltage that changes with pressure.

```text
5 V ---- FSR 1 ----+---- A1
                   |
             fixed resistor
                   |
                  GND

5 V ---- FSR 2 ----+---- A2
                   |
             fixed resistor
                   |
                  GND
```

The exact fixed-resistor value and the direction in which the readings change should be measured and recorded. All components must share a common ground.

### Important: Unconnected Analog Inputs

The current code reads both `A1` and `A2` every 500 milliseconds. If only one sensor is connected, the unused input is **floating**. A floating pin can pick up electrical noise and display changing numbers even though no sensor is attached.

During a one-sensor test:

- Remove the unused sensor reading from the temporary code, or
- Connect the unused analog input to ground through a resistor so it has a defined state.

A changing number from a floating pin is not evidence that the disconnected sensor is measuring pressure.

## Proposed Sensor Placement

An initial two-sensor experiment could use:

1. **Heel FSR:** detects initial heel contact and heel lift.
2. **Forefoot FSR:** detects loading of the front of the foot and toe-off.

The sensors should first be attached temporarily and tested at low walking speed. Their locations may need to change depending on the shoe, the person's pressure pattern, and whether the sensors shift during walking.

## Simplified Walking-State Logic

This table is a starting hypothesis, not a completed gait-detection system. Actual thresholds must be found through testing.

| Heel pressure | Forefoot pressure | Possible walking state |
|---|---|---|
| Low | Low | Foot may be in swing or completely unloaded |
| High | Low | Initial heel contact may have occurred |
| High | High | Foot may be loaded during stance |
| Low | High | Heel may be rising and the foot may be approaching toe-off |
| Low after forefoot pressure was high | Low | Toe-off may have occurred; swing may be beginning |

The **order and timing** of sensor changes are more useful than a single reading. For example, `forefoot pressure high → forefoot pressure low` may indicate toe-off only if it follows a loaded stance period.

MS-related foot drop can change where and how the foot contacts the ground. A person may contact with a flatter foot or forefoot rather than producing a clear heel-first pattern. The final system therefore should not assume that every step follows exactly the same pressure sequence.

See [Typical Walking Cycle vs. MS-Related Foot Drop](../research/normal-walking-vs-ms-foot-drop.md) for the gait-cycle comparison.

## Current Arduino Files

### USB-only FSR readings

[Open the USB-only FSR sketch](../prototypes/sketch_aug15a/fsr-though-usb-only/fsr-though-usb-only.ino)

This sketch:

- Reads FSR 1 from analog pin `A1`.
- Reads FSR 2 from analog pin `A2`.
- Prints both readings to the USB serial monitor.
- Takes a new reading every 500 milliseconds.

### Bluetooth and FSR readings

[Open the Bluetooth FSR sketch](../prototypes/bluetooth_fsr_reading/bluetooth_fsr_reading.ino)

This sketch:

- Reads the two FSR inputs.
- Prints readings through the USB connection.
- Sends the same readings through the HC-05 connection.
- Uses Arduino pins `D9` and `D4` for software serial communication.

### Duplicate or earlier sketch

[Open the earlier sketch](../prototypes/sketch_aug12a/sketch_aug12a.ino)

This file currently appears to contain the same program as the Bluetooth FSR sketch. It should be kept until its history and purpose are confirmed. Later, it can either be labeled as an earlier version or removed if it is a true duplicate.

## Electronics Test Plan

### Test 1: Verify Each Sensor Separately

**Question:** Does each connected FSR produce stable and repeatable changes when pressure is applied?

1. Connect only FSR 1 with its voltage divider.
2. Record its untouched reading.
3. Press it lightly, moderately, and firmly.
4. Repeat each pressure level at least five times.
5. Repeat the procedure with FSR 2.
6. Check whether the unused input remains stable rather than floating.

### Test 2: Test Both Sensors Together

**Question:** Can the Arduino read both sensors without one sensor interfering with the other?

1. Connect both voltage-divider circuits.
2. Press only the heel sensor.
3. Press only the forefoot sensor.
4. Press both sensors.
5. Release both sensors.
6. Record whether each channel responds only to its own sensor.

### Test 3: Stationary Shoe Test

**Question:** Do the proposed sensor locations distinguish heel pressure from forefoot pressure?

1. Place both sensors in their planned shoe locations.
2. With support nearby, shift weight toward the heel.
3. Shift weight toward the forefoot.
4. Lift the foot completely.
5. Repeat each condition at least five times.
6. Check whether the sensors move inside the shoe.

### Test 4: Slow-Walking Data Collection

**Question:** Do the two sensor signals show a repeatable sequence during slow steps?

1. Test sensing only; do not connect a motor.
2. Walk a short, clear path at a comfortable speed.
3. Record both sensor readings continuously.
4. Record synchronized side-view video if possible.
5. Compare the signal changes with heel contact, forefoot loading, toe-off, and swing in the video.
6. Repeat multiple trials rather than judging the system from one step.

## Data Table Template

| Trial | Activity or gait event | FSR 1 reading | FSR 2 reading | Expected response? | Notes |
|---:|---|---:|---:|---|---|
| 1 | No pressure |  |  |  |  |
| 2 | Heel pressure |  |  |  |  |
| 3 | Forefoot pressure |  |  |  |  |
| 4 | Both sensors loaded |  |  |  |  |
| 5 | Foot lifted |  |  |  |  |

## Measurements to Record

- Fixed-resistor value for each voltage divider
- Minimum and maximum raw reading from each FSR
- No-load baseline reading
- Selected contact threshold for each sensor
- Sensor location in the shoe
- Sampling interval or sampling rate
- Number of steps and trials
- Missed or falsely detected gait events
- Delay between the visible event in video and the detected event, if measurable
- Sensor movement, wire movement, or connection failures

## Future Integration of the Three Subsystems

The three subsystems should be developed and tested separately before they are combined. Motor control should begin only after sensor detection is reliable. The Arduino cannot safely power a motor directly; a suitable motor driver and separate power system would be needed.

Before any powered wearable test, the system should include:

- A bench-mounted motor test
- A physical emergency stop
- A quick-release connection
- A mechanical limit on cord travel
- A software time limit for each pull
- A limit on force or current
- A guarded spool
- A method for releasing tension if power or code fails
- Adult supervision and a spotter for any later human-worn testing

The first powered tests should use a model foot or bench setup, not a person's ankle.

## Questions Still to Answer

- What exact FSR models are being used?
- What resistor values are installed?
- Where will each FSR be positioned?
- How much variation occurs between repeated steps?
- Can the system distinguish standing from the stance phase of walking?
- Which event should trigger assistance: heel lift, toe-off, or another signal pattern?
- How quickly must the system respond?
- Is Bluetooth only for recording data, or is it intended to send commands?
- What should happen if a sensor disconnects or produces an impossible value?
