# Foot Drop Project Tasks by Area

This list contains the same remaining work as the completion roadmap, organized by subsystem or deliverable instead of chronological order. Use the [completion roadmap](project-completion-roadmap.md) when deciding what to do next.

## Project Definition and Requirements

- [ ] Fix the final problem statement and intended user.
- [ ] Decide whether the final demonstration is bench-only or includes approved wearable testing.
- [ ] Define detection, response-time, cable-travel, toe-lift, safety, comfort, and knee-clearance requirements.
- [ ] State the project's non-medical scope and limitations.
- [ ] Select the target paper and science-fair category.
- [ ] Confirm approval requirements before new human-subject research.

## Medical and Gait Research

- [x] Research the distinction between foot drop and MS-related foot drop.
- [x] Research the basic gait cycle and the role of dorsiflexion.
- [x] Collect published examples of soft ankle exoskeletons.
- [ ] Finish reading and annotating the most relevant primary sources.
- [ ] Make a source table: question, method, sensors, actuator, results, limitations, and relevance.
- [ ] Identify which claims require citations in the paper and video.
- [ ] Separate published findings from observations made in this project.
- [ ] Define what the project can test without making a medical-effectiveness claim.

## Sensors and Electronics

- [x] Read one FSR through USB.
- [x] Read two FSR inputs in code.
- [x] Send FSR readings over HC-05 Bluetooth.
- [x] Use an FSR reading to command a servo in an early test.
- [x] Draft Version 05 gait-state code.
- [ ] Document final voltage-divider wiring and resistor values.
- [ ] Fix heel and forefoot sensor locations.
- [ ] Record untouched, standing, and walking data.
- [ ] Select and document separate thresholds when needed.
- [ ] Add hysteresis and sensor-disconnect checks.
- [ ] Build an ordered gait state machine.
- [ ] Log timestamps, sensor readings, states, motor commands, and stop reasons.
- [ ] Validate foot-off and contact detection against synchronized video.
- [ ] Record correct, missed, false, and delayed events.
- [ ] Finish the Version 05 test log.
- [ ] Commit and push Version 05.

## Software and Control Logic

- [ ] Separate sensor reading, gait-state detection, actuator command, safety checks, and data logging into clear functions.
- [ ] Require a valid stance sequence before activation.
- [ ] Prevent repeat activation during the same step.
- [ ] Add a maximum motor-run timer.
- [ ] Stop at the travel limit.
- [ ] Stop or release at the intended contact event.
- [ ] Default to motor-off after reset or invalid sensor readings.
- [ ] Record why each activation stopped.
- [ ] Make adjustable parameters easy to find and document.
- [ ] Save every tested software version with its matching hardware/test record.

## Actuator, Motor Driver, and Power

- [ ] Measure or estimate required cable travel and pull force.
- [ ] Select a motor/actuator using speed, torque, voltage, current, weight, and control method.
- [ ] Select a compatible motor driver.
- [ ] Select a protected bench supply or battery system.
- [ ] Draw the complete schematic.
- [ ] Add a fuse and main power switch.
- [ ] Add an emergency stop.
- [ ] Add physical travel limits and position feedback or limit switches.
- [ ] Build a guarded spool or lever.
- [ ] Test current draw, heat, travel, speed, repeatability, and stopping on a bench.
- [ ] Test every electrical/software fault response.

## Mechanical Design

- [x] Build and test passive Prototype 00.
- [x] Build and test direct-cord Prototype 01.
- [x] Build and test Bowden-routing Prototype 02.
- [x] Build and qualitatively test wearable Prototype 03.
- [ ] Convert Prototype 03 failures into Prototype 04 requirements.
- [ ] Redesign the thigh wrap so it does not restrict knee flexion.
- [ ] Round and pad body-contact edges.
- [ ] Replace unstable temporary construction where needed.
- [ ] Fix the Bowden housing at its reaction points.
- [ ] Make a repeatable shoe attachment.
- [ ] Add adjustable pretension.
- [ ] Add a quick release.
- [ ] Eliminate loose line and snag hazards.
- [ ] Mark zero and maximum cable travel.
- [ ] Measure manual cable travel, toe height, foot angle, and repeatability.
- [ ] Create Prototype 04 drawings, bill of materials, build log, and test log.

## System Integration

- [ ] Connect validated FSR detection to motor-control logic.
- [ ] Integrate motor driver, protected power, actuator, and Bowden cable.
- [ ] Test the complete loop first on a bench model.
- [ ] Verify activation only at the chosen gait event.
- [ ] Verify stop at limit, timeout, contact, emergency stop, and invalid input.
- [ ] Complete at least 30 repeated bench cycles.
- [ ] Record false activation, missed activation, stop failure, response time, and travel variation.
- [ ] Resolve failures before considering wearable powered testing.

## Safety and Ethics

- [ ] Review the design with an adult mentor or qualified engineer.
- [ ] Create a hazard analysis.
- [ ] Guard pinch, entanglement, and moving parts.
- [ ] Limit force, travel, speed, and run time.
- [ ] Provide an accessible emergency stop and mechanical quick release.
- [ ] Create a safe power-loss state.
- [ ] Write stopping and emergency-removal procedures.
- [ ] Obtain required OCSEF/ISEF/SRC/IRB approval before human-subject data collection.
- [ ] Do not treat informal earlier trials as approved medical or human-subject evidence.

## Experimental Testing and Data

- [ ] Choose one final engineering question or hypothesis before data collection.
- [ ] Define variables, controls, measurements, units, trials, and exclusions.
- [ ] Build a repeatable test fixture or approved test procedure.
- [ ] Calibrate measurement tools.
- [ ] Save raw data and all failed/excluded trials.
- [ ] Repeat each condition consistently.
- [ ] Calculate summary values and variability.
- [ ] Make labeled graphs with units and sample sizes.
- [ ] Compare results with the predefined requirements.
- [ ] State limitations and unresolved failure modes.

## Documentation and GitHub

- [x] Maintain a dated activity log.
- [x] Store photos and videos with prototype/electronics records.
- [x] Record Prototypes 00–03.
- [x] Record Electronics Versions 01–04.
- [ ] Update outdated status text in project indexes as work changes.
- [ ] Add test logs for Version 05, actuator bench tests, integration, and Prototype 04.
- [ ] Store raw-data files in a clearly named data folder.
- [ ] Link each result to the exact code and hardware version used.
- [ ] Keep private interview or personal information out of the public package.
- [ ] Verify all repository links and media.
- [ ] Identify the final release commit or tag.

## Paper / Engineering Report

- [ ] Select a venue that accepts the final type of project.
- [ ] Confirm its current scope, ethics, authorship, citation, figure, and AI rules.
- [ ] Get an adult senior author or mentor if required.
- [ ] Write the manuscript from personally reviewed sources and original records.
- [ ] Include problem, prior work, question, method, results, discussion, limitations, and conclusion.
- [ ] Create or properly license every figure.
- [ ] Obtain mentor review.
- [ ] Complete the venue checklist.
- [ ] Submit and archive the submitted version and confirmation.

## Final YouTube Video

- [x] Record footage from several early builds and tests.
- [ ] Write an accurate story outline.
- [ ] Match each claim to project evidence or a cited source.
- [ ] Film the final prototype and final experiment.
- [ ] Include important failures and changes.
- [ ] Explain what the project did not prove.
- [ ] Edit the complete-project video.
- [ ] Add readable graphs, captions, chapters, and source credits.
- [ ] Obtain a safety/accuracy review.
- [ ] Export, watch, correct, and publish.
- [ ] Link the published video from the repository and portfolio.

## Science Fair and College Portfolio

- [ ] Complete registration, pre-approval, and forms by the official deadlines.
- [ ] Create a one-page summary.
- [ ] Create a poster or presentation using the final evidence.
- [ ] Prepare short and long spoken explanations.
- [ ] Clearly identify personal contributions.
- [ ] Explain prior art, failures, safety decisions, limitations, and next steps.
- [ ] Create one page linking the repository, report/paper, video, and evidence.
- [ ] Preserve dated notes and Git history as process evidence.
