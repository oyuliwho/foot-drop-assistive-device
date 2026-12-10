# YouTube blueprint — Building a foot-drop prototype

Working assumption: this video covers the foot-drop project. Prepared September 5, 2026 from prototype 00–04 test logs and the daily log through September 1. Media files were located, but footage has not been watched or timed. This is a production plan, not a finished script or verified edit list.

## The video to make

Make a roughly 6–8 minute engineering progress story for a curious viewer who knows nothing about the project. The promise: see how a simple shoe-lifting idea became a sensor-and-motor prototype, and what the experiments actually taught you.

Working title: **I’m Building a Foot-Drop Device — Here’s What Keeps Going Wrong**

Alternative: **From Hair Ties to Motors: My Foot-Drop Prototype So Far**

Thumbnail concept: you holding the shoe and cable assembly, with the spool clearly visible and a short caption: **WHY WON’T IT LIFT?** Photograph this separately; a frame grabbed from footage may obscure the mechanism. Use this question only if it still accurately describes the current result.

The story's central question: **How do I get a useful pull to the shoe, at the right time, without making the wearable uncomfortable?** You do not need to finish the device before making this video. An unresolved experiment can be the ending if viewers understand what you learned and what you will test next.

## Timeline and storyboard

| Time target | Story beat / draft narration direction | What viewers should see |
|---|---|---|
| 0:00–0:20 | “I added a motor to this shoe-lifting prototype. But in an early test, the motor moved and I couldn’t see a noticeable difference at the shoe. Here’s how I got here—and what I think I need to test next.” Adapt to what the selected footage actually shows. | A real powered-test clip, then a wide view showing the whole mechanism. If the failure was not captured clearly, describe it over a labeled explanatory demonstration. |
| 0:20–0:55 | Explain your motivation and the particular shoe-lifting problem you chose to investigate. Keep the personal story in your own words. | You speaking; a simple original sketch showing the intended upward pull. Use interview material only with the person's permission to share it publicly. |
| 0:55–1:40 | Prototype 00: hair ties, shin plate, hooks. It changed the resting foot position, but tension loss and discomfort appeared. | Existing prototype 00 footage and photos. Point directly to the shoelace attachment and shin plate. |
| 1:40–2:15 | Prototype 01: a drill and direct cord could lift in a favorable alignment; routing close to the body became the next problem. | Existing seated test; draw an arrow along the pull direction. Describe this as an early experiment, without recreating a powered test on a person for the camera. |
| 2:15–3:00 | Prototype 02: string inside tubing allowed the pull to change direction. The next challenge was a wearable mounting arrangement. | Existing direction-test footage plus a close-up of string sliding through tubing. Explain “Bowden-style cable” after showing it. |
| 3:00–3:50 | Prototype 03: thigh wrap and waist belt improved positioning in qualitative tests; the wrap interfered with knee bending. | Existing seated before/after evidence, full routing view, and photos 06–07 showing the knee-bend issue. Do not repeat a painful movement to obtain footage. |
| 3:50–4:50 | Prototype 04: heel and forefoot sensors feed the Arduino; a servo winds the string. Explain the intended sequence. | Sensors → controller → spool → string → shoe, shown one piece at a time. Show the current setup, not only code. |
| 4:50–5:50 | The hard part: sensor noise, housing movement, and motor troubleshooting. Pick the one clearest example rather than listing every code version. | Sensor plot and close-up of colored cable markers. Label housing movement as a possible explanation for the weak output, not a confirmed cause. |
| 5:50–6:40 | State what is established and what remains unknown. “I’ve demonstrated manual pulling in these setups. I haven’t measured reliable powered foot lift or shown that it improves walking for someone with foot drop.” | Two short on-screen lists: observed / still to measure. Show the actual test setup. |
| 6:40–7:10 | End with a specific next experiment: secure both housing ends and measure repeatable string travel on an empty shoe or model. | Close-up of the planned measurement arrangement. “Next I want to find out how much motor movement actually reaches the shoe.” |

These timings are editing targets. Shorten sections if the available evidence supports a tighter story. For narration, start around 800–950 words and leave space for mechanisms moving and natural sound.

## What you already have

- Prototype 00: `../prototypes/prototype-00-foot-lift/media/videos/prototype00_test_video.mp4`.
- Prototype 01: `../prototypes/prototype-01-direct-cord-drill/media/videos/prototype01_test_video.mp4`.
- Prototype 02: `../prototypes/prototype-02-bowden-cable-routing/media/videos/prototype02_build_test_video.mp4` and `prototype02_test_video.mp4`.
- Prototype 03: `../prototypes/prototype-03-wearable-bowden-cable/media/videos/prototype03_test_video.mp4`, plus documented before/after and knee-interference photos.
- Prototype 04: five organized images in its test log: component layout, motor/spool, sensor placement, string markers, and sensor plot. Raw MP4s exist under `../big-raw-files/04-proto-motor`.
- CAD sources, wiring images, and code history for short explanatory inserts.

The raw folders `05-proto` and `06-proto` need identification before use. Some filenames and sizes repeat between `04-proto-motor` and `05-proto`; do not assume these are separate experiments or delete them based on names alone. Folder numbers are not verified prototype identities.

## Do these before writing the full script

1. **Make a clip log.** Watch the existing videos and record filename, in/out time, actual prototype, what happens, and what claim the clip supports. Mark usable audio. A filename is not evidence of a result.
2. **Choose the ending first.** Decide whether it ends at the currently documented obstacle or includes a new bench experiment. This tells you which shots and narration are necessary.
3. **Make a claim-to-shot checklist.** Every important statement should have a demonstration, measurement, source, or explicit “this is my hypothesis” label. Do not invent measurements to make the ending stronger.
4. **Confirm the latest state.** The older project inventory still describes an early problem-definition stage. Use the specific test logs and verified newer footage when explaining your current progress.
5. **Write only the missing-shot list.** Avoid rebuilding footage you already have. Prioritize a clear whole-device shot and close-ups that explain why it behaves as observed.

## Missing-shot checklist

- [ ] 20-second opening and a separate closing spoken to camera.
- [ ] A stable wide view connecting the shoe, cable routing, and motor visually.
- [ ] Close-up showing the inner string separately from the outer housing.
- [ ] Current sensor-to-motor behavior, first reviewed in existing raw footage.
- [ ] Motor-side and leg-side housing attachment details; these are explicitly missing from the current evidence checklist.
- [ ] Original simple diagram of the intended signal and mechanical path.
- [ ] Thumbnail photo with enough empty space for a short caption.
- [ ] Quiet voiceover for explanations that existing recordings cannot carry.

For new powered footage, follow the existing test log: begin disconnected from a person, using an empty shoe or model; keep clear of the spool and stop for unexpected pulling, heat, or stalling. A successful human walking demonstration is not required for this video.

## Things you may not know you need to know

**A moving motor is not a measured output.** The current 20 mm spool and 180° command imply about 31.4 mm of theoretical single-layer take-up. That is not measured cable travel or toe lift. If using this calculation on screen, label it “theoretical” and keep actual results separate.

**Sensor labels are estimates.** Your software labels pressure combinations as walking stages; independent validation is still unfinished. Say “the code estimates the stage from two pressure sensors.” The higher heel threshold is a troubleshooting change, not proof that the underlying noise problem is fixed.

**The useful footage often sits between the beautiful shots.** Film a wide view for orientation, a medium view for the action, and a close-up for the failure. Hold each new shot steady for about 8–12 seconds, leaving a few seconds before and after movement. This gives you room to edit.

**Audio deserves a test before a recording session.** Record 20 seconds in a quiet room and listen with headphones. Place the available microphone close enough for clear speech without rubbing or breath noise. Record narration separately from motor noise when needed. Use the camera and phone you already have before buying equipment.

**Comparisons need consistent framing.** Use the same camera position and scale for before/after footage. Put a ruler in the same plane as the movement for a bench measurement. Label slow motion and reconstructed demonstrations; do not cut separate attempts together as one continuous successful test.

**Your first viewer cannot read your mind.** Show where the string starts and ends before naming parts. Explain one technical term at a time. A wiring diagram with every connection is usually less useful here than a simple view of the signal path.

**Public storytelling is a separate use of an interview.** Before including a person's name, face, voice, quotation, or health details, confirm that they agree to those specific details being public. You can explain your motivation without identifying them. Review screen recordings for private information and notifications.

**An online diagram is not automatically reusable.** Prefer original drawings and your own footage. Record permission/license details for outside images, music, or clips. YouTube's Audio Library includes tracks with different attribution requirements; copy the provided credit when required. [YouTube Audio Library guidance](https://support.google.com/youtube/answer/3376882?hl=en).

**File organization affects editing speed.** Keep originals untouched, edit from organized copies or references, and back up the source media and edit project. If large camera clips lag, use your editor's proxy workflow: smaller editing copies that remain linked to originals for export.

## A practical production sequence

**Session 1 — Select evidence:** review and log clips, resolve prototype numbering, choose the central failure and ending. Deliverable: one selected clip or photo for each storyboard row.

**Session 2 — Record gaps:** capture the opening, ending, mechanism close-ups, original diagram, and thumbnail. Only add a new experiment if you want its result in this episode; document the setup and repeated observations honestly.

**Session 3 — Build the rough cut:** arrange the evidence first, record draft narration, and remove repeated explanations. Keep the failure → change → result connections clear. Add music after speech is understandable.

**Session 4 — Review and publish:** show the draft to someone unfamiliar with the project. Ask: “What am I trying to build? What worked? What is still unproven?” If their answers differ from yours, revise the explanation.

- [ ] Title and thumbnail accurately match the video.
- [ ] Every prototype and demonstration is correctly labeled.
- [ ] No claim of clinical benefit or reliable powered walking exceeds the evidence.
- [ ] Speech is clear on both headphones and a phone speaker.
- [ ] Captions correctly spell Bowden, Arduino, and any names you are authorized to include.
- [ ] Description credits sources and music and explains that this is an experimental prototype update.
- [ ] Upload privately for a final playback check; review YouTube's upload checks before choosing public visibility. An unlisted link can be reshared. [YouTube upload guidance](https://support.google.com/youtube/answer/57407?hl=en).

Suggested description opening: “I’m developing an experimental foot-drop assistance prototype. This video covers the progression from an elastic foot lift to a sensor-activated motor-and-cable system, including failures and the measurements I still need to make. Current tests do not establish clinical benefit.”

Your first concrete task: review the prototype 03 test video and the prototype 04 raw footage, and pick one moment that makes the central engineering problem visible. Build the opening around that moment.
