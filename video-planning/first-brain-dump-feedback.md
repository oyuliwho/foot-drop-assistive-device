# Feedback on the First Video Brain Dump

The original is preserved in [first-brain-dump-transcript.md](first-brain-dump-transcript.md). This feedback evaluates the transcript, not the filmed delivery or footage.

## What Is Working

Your mechanical sections already have a clear chain of decisions: the pull needed a better direction, the cable needed a stable mounting point, and the wearable needed to allow knee movement. That makes each prototype feel necessary.

Keep the moments that sound like you: discovering the name “Bowden-style cable,” learning to solder, being excited when the readings finally appeared, and admitting that you could not feel a difference in the final test. These give viewers a person to follow alongside the engineering.

## The Highest-Impact Changes

### 1. Give the opening a specific unresolved problem

Your opening introduces the project, but repeats the goal several times before the first prototype. Combine the goal and definition, and give viewers a question to follow.

Possible replacement:

> This is my latest prototype for helping lift the front of a foot. It has sensors, a motor, and a cable connected to the shoe. But in an early powered test, the motor moved and I couldn't feel a difference at my foot. To understand why, I need to show you how I got here—starting with hair ties.

Then explain foot drop briefly before beginning prototype zero. Pair the opening with matching evidence, or describe the early test over a labeled setup shot if its behavior is not clearly visible in the footage.

### 2. Replace “worked pretty well” with the actual observation

These words recur throughout the draft but leave viewers unsure what succeeded. Use one concrete result and one limitation for each prototype.

- Elastic: “The elastic held the front of my foot higher while I was seated, but the plate dug into my shin.”
- Direct cord: “The cord lifted the foot when the pulling direction lined up with the shoe.”
- Tube and string: “I could change the pulling direction and still see the foot lift. I hadn't measured the force or angle.”
- Wearable routing: “The exit point stayed in place during the standing check, but the wrap restricted my knee bend.”
- Powered version: “I could see motor movement, but I couldn't confirm useful lift at the shoe.”

The two adjacent prototype-three sentences describing the seated pull say essentially the same thing. Keep one and show the comparison.

### 3. Make the electronics section answer three questions

The draft becomes more like a component tour here. Organize it around:

1. **When should it pull?** Explain stance and swing with one simple visual.
2. **How could it detect that moment?** Introduce the two sensors, their readings, and the simplified state estimate.
3. **Does that command reach the shoe?** Introduce the servo, spool, moving housing, and uncertain output.

Keep the soldering struggle as a short human moment. Explain the serial plotter and Bluetooth only as much as viewers need to understand what you learned from them. You can show the wiring under narration instead of describing every connection.

### 4. End with the next test

“Stay tuned for the next phase” does not tell viewers what remains to solve. Try:

> I’ve shown that a manual pull can change the foot’s position in these setups. I’ve also added sensors and a motor, but I still need to measure how much motor movement reaches the shoe. Next, I'm going to secure both ends of the tubing and measure the string travel on an empty shoe or model foot. That should help me understand where the movement is going.

## Corrections Before Recording the Final Narration

| Draft wording or claim | Suggested correction |
|---|---|
| “An AFO brace uses elastic…” | AFO is a broad category, not one elastic mechanism. Say “I took inspiration from a soft foot-lifting brace that pulls upward on the shoe,” if that accurately identifies your reference. [NHS AFO guide](https://www.dorsethealthcare.nhs.uk/our-services-and-sites/physical-health/orthotics-insoles-braces-and-supports/ankle-foot-orthosis-guide). |
| “A normal person” / “a foot drop can't properly lift” | Use “walking without foot drop” and “a person with foot drop may have difficulty lifting the front of the foot.” Foot dragging and increased trip risk are possibilities, not an inevitable result in every step. [NHS: Foot drop](https://www.nhs.uk/conditions/foot-drop/). |
| “PVC” | Your prototype-two log identifies polyethylene tubing. Check the actual material before naming it; “plastic tubing” is sufficient for the story. |
| “Two cables are over each other” | Describe your build as “an inner string sliding through an outer tube.” Show the two parts separately. |
| “This is made from Velcro” | Your prototype-three log describes a cardboard wrap with a Velcro closure. |
| “Eight-gait system” | Use “eight phases of the gait cycle,” or keep only stance and swing if the additional terminology does not help the viewer. |
| “If I fix this one step, the other steps will get better too” | Frame this as a question: “I want to investigate whether assisting the foot during swing could help, but I haven't tested the effect on walking.” |
| Four sensor states are “enough for this project” | Say “This gave me a simplified starting point to test.” The labels still need validation against actual movement. |
| Sending information every 1,000 milliseconds makes it more accurate | Check which code version you mean. In version 07, 1,000 ms is the maximum servo pull time; the loop ends with a 10 ms delay, and there is also a 500 ms release delay. Display/reporting rate, sampling, and actuation timing are different. Do not equate slower reporting with better measurement accuracy. |
| “All the energy was being transferred” to the housing | You observed housing movement, not an energy measurement. Say “The tubing moved too, so some of the motion may not have reached the shoe.” |
| “I accidentally burnt the motor” | “The motor stopped responding; I suspected it might be damaged.” Failure alone does not establish the cause. |
| The replacement is definitely too weak / motor speed caused the timing problem | Unless measured independently, use “I wasn't sure it had enough force or speed.” Separate observations from possible causes such as control timing, power, friction, and housing movement. |

## Suggested Editing Pass

First remove repeated goals and repeated “it worked” statements. Then make every prototype transition explain why the next change was necessary. Finally, match every claimed result to a clip, photo, measurement, or explicit uncertainty label. Keep your casual voice; tighten repeated ideas before polishing individual words.
