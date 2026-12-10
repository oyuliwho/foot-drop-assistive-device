# Foot Drop Project Completion Roadmap

## Finish Line

This project is finished when all of the following are true:

- [ ] A prototype detects foot-off and foot-contact events reliably.
- [ ] A guarded actuator produces a limited, repeatable cable pull.
- [ ] The sensing, control, actuation, and mechanical cable path work together.
- [ ] The system stops safely after a time limit, at its travel limit, on foot contact, and when the emergency stop is used.
- [ ] The final design is evaluated with predefined measurements and repeated trials.
- [ ] The design, code, failures, changes, and results are documented honestly.
- [ ] A paper or engineering report is completed and submitted to an appropriate venue.
- [ ] A final YouTube video explaining the complete project is published.

This does **not** require proving that the device treats MS or is medically effective. A school project can be complete as a documented engineering prototype with clear limitations.

## Current Completion Estimate — 2026-08-27

**Estimated overall completion: 35–40%. Estimated work remaining: 60–65%.**

This is a range, not a measured percentage. It is based on the stated finish line above.

| Area | Current state | Rough completion |
|---|---|---:|
| Problem and background research | Several research notes and two main papers collected; final design requirement still needs to be fixed | 60% |
| Mechanical development | Prototypes 00–03 built and tested qualitatively; Prototype 03 restricts knee flexion | 55% |
| Sensors and gait detection | Two-FSR code exists through Version 05; thresholds and walking accuracy are not validated | 45% |
| Actuator and power | Early servo test completed; final motor, driver, power, spool, and limits are not integrated | 15% |
| Complete system integration | Mechanical, sensing, and actuation work have not yet been combined into one controlled system | 5% |
| Quantitative evaluation | Earlier tests are mainly qualitative; final measurements and repeated trials are not complete | 10% |
| Paper / science-fair package | Sources and an eligibility assessment exist; study question, data, analysis, and manuscript remain | 15% |
| Final YouTube video | Prototype/test footage exists; the complete-project video cannot be finished until final results exist | 25% |

The percentage is not a judgment of effort. Integration and reliable testing usually take longer than early research or a one-time proof of concept.

## Ordered Task List

Complete the phases in order. A phase is complete only when its exit check is satisfied.

### Phase 1 — Freeze the Project Scope

- [ ] Write the primary problem in one sentence.
  - Suggested scope: detect swing and provide limited dorsiflexion assistance for a bench or wearable engineering prototype.
- [ ] Decide whether the final prototype is:
  - [ ] a non-wearable bench demonstration, or
  - [ ] a wearable prototype used only under an approved, adult-supervised test plan.
- [ ] Write 3–5 measurable requirements, including:
  - [ ] detection accuracy or missed-event limit,
  - [ ] maximum activation delay,
  - [ ] target cable travel or toe lift,
  - [ ] maximum pull duration,
  - [ ] knee-flexion clearance.
- [ ] Write explicit exclusions: no claim of diagnosis, treatment, fall prevention, or medical effectiveness.
- [ ] Choose the target paper/competition category with an adult mentor.
- [ ] Confirm the current OCSEF/ISEF approval requirements **before any new human-subject experiment**.

**Exit check:** A one-page design specification states the problem, user, requirements, safety limits, and intended evidence.

### Phase 2 — Validate the Two-FSR Gait Detector

- [ ] Finish documenting the two voltage-divider circuits.
- [ ] Record resistor values, Arduino pins, power, ground, and sensor placement.
- [ ] Secure one FSR under the heel and one under the forefoot so they do not slide.
- [ ] Record untouched, standing, and walking readings from each sensor.
- [ ] Save raw timestamped data rather than only watching the Serial Monitor.
- [ ] Plot heel and forefoot readings for several steps.
- [ ] Select a separate contact threshold for each FSR if their ranges differ.
- [ ] Add hysteresis so values near a threshold do not rapidly switch states.
- [ ] Replace the purely instantaneous four-state logic with an ordered state machine.
- [ ] Detect at minimum:
  - [ ] loaded stance,
  - [ ] foot leaving the ground / start of swing,
  - [ ] next foot contact.
- [ ] Add detection timestamps to the saved output.
- [ ] Film a side-view reference video while recording sensor data.
- [ ] Test at least 20–30 steps at a slow, consistent pace.
- [ ] Compare detected events with visible events in the video.
- [ ] Count correct events, missed events, false events, and unusable steps.
- [ ] Measure approximate detection delay.
- [ ] Repeat after repositioning the sensors once to check sensitivity to placement.
- [ ] Create a Version 05 test log with wiring, code version, procedure, raw-data link, results, and limitations.
- [ ] Commit and push Version 05 after the test record is complete.

**Exit check:** Two FSRs consistently identify foot-off and next contact across repeated steps, with numerical results recorded.

### Phase 3 — Build a Safe Actuation Bench Test

- [ ] Define the required cable travel before choosing the final actuator.
- [ ] Estimate the required pulling force using a static model or force gauge.
- [ ] Compare actuator candidates by voltage, speed, torque, controllability, weight, and stall current.
- [ ] Select the actuator, motor driver, and protected power source as a matched set.
- [ ] Draw the complete power/control schematic.
- [ ] Include a fuse, main switch, shared ground where required, and accessible emergency stop.
- [ ] Build a guarded spool or lever so the cord cannot tangle around an exposed shaft.
- [ ] Add a physical travel stop.
- [ ] Add position feedback or limit switches.
- [ ] Add a software maximum-run timer.
- [ ] Add a default-off behavior for reset, sensor failure, or impossible sensor input.
- [ ] Test the actuator without attaching it to a person.
- [ ] Measure cable travel, activation time, repeatability, and current draw.
- [ ] Run repeated cycles and check for heat, loosening, tangling, or inconsistent travel.
- [ ] Document failed tests and changes.

**Exit check:** The actuator repeatedly produces a bounded cable pull and safely stops on every stop condition during bench testing.

### Phase 4 — Make Prototype 04 Mechanical Hardware

- [ ] List the failures of Prototype 03 that Prototype 04 must address.
- [ ] Move, shorten, narrow, or reshape the thigh wrap so it does not enter the knee crease.
- [ ] Add padding and rounded edges at body-contact points.
- [ ] Replace temporary cardboard where it affects repeatability or safety.
- [ ] Fix the Bowden-cable housing at both required reaction points.
- [ ] Create a secure, repeatable shoe connection.
- [ ] Add a mechanical quick release.
- [ ] Add adjustable tension without leaving a loose line.
- [ ] Mark the cable's zero position and maximum travel.
- [ ] Test knee bending without powered assistance.
- [ ] Test whether the cable path stays fixed during slow movement.
- [ ] Measure knee-flexion clearance, cable travel, and toe-height change during manual pulls.
- [ ] Create a bill of materials and labeled mechanical diagram.
- [ ] Create the Prototype 04 build and test log.

**Exit check:** The revised cable path transfers a manual pull repeatably without restricting knee flexion or creating an obvious snag point.

### Phase 5 — Integrate Detection, Control, and Actuation on a Bench Model

- [ ] Connect the validated gait detector to the motor-control code.
- [ ] Keep the motor power circuit electrically separate from the Arduino logic supply where appropriate.
- [ ] Confirm the motor driver, not the Arduino pin, supplies motor current.
- [ ] Command assistance only after a valid loaded-stance-to-foot-off sequence.
- [ ] Stop or release at the earliest safe event among:
  - [ ] travel limit reached,
  - [ ] maximum run time reached,
  - [ ] next foot contact detected,
  - [ ] emergency stop pressed,
  - [ ] invalid sensor state detected.
- [ ] Prevent a new activation until a complete valid step sequence occurs.
- [ ] Log sensor values, detected state, motor command, and stop reason together.
- [ ] Test normal sequences on a bench model.
- [ ] Test each fault intentionally, one at a time.
- [ ] Perform at least 30 repeated bench cycles.
- [ ] Record failed activations, false activations, stop failures, travel variation, and response time.

**Exit check:** The complete control loop operates on a bench model for repeated cycles and every fail-safe has a recorded pass/fail result.

### Phase 6 — Safety and Approval Gate

- [ ] Review the integrated system with a qualified adult mentor, teacher, or engineer.
- [ ] Write a hazard list covering pinch points, excess force, trips, electrical faults, hot components, battery faults, cable breaks, and sensor errors.
- [ ] Record a mitigation for every hazard.
- [ ] Decide whether a wearable powered test is necessary for the final claim.
- [ ] If people will be research subjects, obtain every required fair/SRC/IRB approval before collecting data.
- [ ] Do not use earlier informal wearable trials as approved human-subject evidence.
- [ ] Establish stop rules and an emergency-removal procedure.

**Exit check:** The mentor signs off on the test plan and all required approval documents exist before testing begins.

### Phase 7 — Run the Final Engineering Experiment

- [ ] Write one testable engineering question or hypothesis before collecting final data.
- [ ] Define the independent variable.
- [ ] Define each outcome measurement and its units.
- [ ] Define the control or comparison condition.
- [ ] Predetermine the number of trials.
- [ ] Predetermine exclusion and stopping rules.
- [ ] Calibrate measurement tools.
- [ ] Photograph and diagram the exact test setup.
- [ ] Record raw data without deleting failed trials.
- [ ] Repeat every condition consistently.
- [ ] Calculate summary values and variability appropriate to the data.
- [ ] Create graphs with labels, units, sample size, and error bars when applicable.
- [ ] State whether the requirements and hypothesis were supported.
- [ ] Separate observations from conclusions.
- [ ] Record limitations and remaining failure modes.

**Exit check:** Another person could reproduce the experiment from the written method, and the conclusions are supported by saved numerical data.

### Phase 8 — Freeze and Document the Final Prototype

- [ ] Assign the final prototype and code version numbers.
- [ ] Photograph the complete device from multiple angles.
- [ ] Film the complete test procedure and representative results.
- [ ] Save the final code, schematic, CAD/design files, bill of materials, and test data.
- [ ] Update the prototype and electronics indexes.
- [ ] Update the main project README with the final purpose, result, and limitations.
- [ ] Confirm that every image/video link works from the repository.
- [ ] Remove personal/private information from public material.
- [ ] Tag or record the exact Git commit used for the paper and video.

**Exit check:** The repository contains one clearly identified, reproducible final version rather than several ambiguous working versions.

### Phase 9 — Complete the Paper or Engineering Report

- [ ] Choose the correct venue before formatting the manuscript.
- [ ] Confirm that the venue accepts engineering-design work.
- [ ] If targeting JEI, first obtain written confirmation that the planned non-human hypothesis-driven study is in scope.
- [ ] Follow the target venue's current authorship, ethics, figure, citation, and AI rules.
- [ ] Write the title and research question.
- [ ] Write the introduction from sources you personally read.
- [ ] Describe materials and methods precisely.
- [ ] Present results without overstating them.
- [ ] Discuss failures, limitations, and future work.
- [ ] Create original figures or use properly licensed figures with citations.
- [ ] Have the adult mentor review the manuscript.
- [ ] Revise it using the venue checklist.
- [ ] Submit it and save the submission confirmation.

**Exit check:** The paper/report is submitted to an appropriate venue and the submitted version is archived.

### Phase 10 — Publish the Final YouTube Video

- [ ] Decide the audience and one-sentence message.
- [ ] Outline: problem, research, prototypes 00–03, sensing, actuator, final integration, experiment, failures, result, and limitations.
- [ ] Select dated footage that supports each factual claim.
- [ ] Film missing close-ups, diagrams, narration, and final tests.
- [ ] Show failures and design changes, not only successful clips.
- [ ] Avoid claiming medical effectiveness.
- [ ] Cite papers, images, music, and third-party footage in the description.
- [ ] Edit a rough cut.
- [ ] Check that graphs and labels are readable on a phone.
- [ ] Ask an adult mentor to check safety and claim accuracy.
- [ ] Correct captions and add chapters.
- [ ] Export and watch the complete file before uploading.
- [ ] Publish the video.
- [ ] Add the YouTube link to the repository and paper/project page.

**Exit check:** The public video accurately explains what was built, tested, learned, and not proven.

### Phase 11 — Final Science-Fair / College Portfolio Package

- [ ] Make a one-page project summary.
- [ ] Make a poster or slide deck using the final data.
- [ ] Create a 30-second explanation and a 3-minute explanation.
- [ ] Prepare answers about originality, prior art, failures, safety, ethics, and personal contribution.
- [ ] Link the repository, paper/report, video, and final evidence from one portfolio page.
- [ ] Submit registration, approvals, forms, and project materials by their actual deadlines.
- [ ] Preserve the daily activity log and Git history as evidence of the development process.

**Exit check:** A reviewer can understand the problem, process, evidence, individual contribution, result, and limitations from one organized package.

## Immediate Next Work Session

Do only this milestone before returning to motor integration:

- [ ] Secure the heel and forefoot FSRs.
- [ ] Collect synchronized sensor data and side-view video for 20–30 steps.
- [ ] measure missed events, false events, and approximate delay.
- [ ] update Version 05 and its test log from the evidence.
