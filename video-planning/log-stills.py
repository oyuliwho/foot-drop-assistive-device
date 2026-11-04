exec((__import__('pathlib').Path(__file__).with_name('extend-notes.py')).read_text().split('add(45,')[0])
add(8,'''Top-down worn elastic shoe-lift assembly; whole mechanism.
Close-up white hooks and black shin wrap.
Portrait view of shoe and shin assembly.
Close hooks, elastic and shin wrap; alternate.
Tight hook/strap attachment detail.
Tight white hooks and wrap seam detail.
Side view of extended leg and elastic shoe attachment.
Portrait bent-leg pose with worn assembly.
Side profile of shoe and shin assembly against board.
Portrait shoe/shin assembly against board.
Clean side profile showing elastic links between shin and shoe.
Alternate side profile of elastic attachment.
Bare shin with visible surface indentation; do not infer pain or injury from photo.
Flat lay of wrap, insert, straps, hooks and elastic loops.
Soft/blurred component flat lay; favor sharper alternatives.
Component flat lay with all early-prototype parts.
Component flat lay, alternate framing.
Component flat lay, alternate framing.
Component flat lay, alternate framing.
Component flat lay, alternate framing.
Component flat lay, alternate framing.
Black wrap with pocket, isolated component.
Reverse side of black wrap with stitching.
Two black fastening straps.
White shaped insert, isolated.
White insert, reverse/alternate view.
Two white S-shaped hooks.
Two black elastic loops.''')
add(89,'''Top-down worn motor/spool/electronics assembly.
Oblique worn electronics and spool view.
Front worn electronics board, wires and spool.
Side worn electronics board and spool.
Whole device flat lay: belt, thigh wrap, shoe, cable and electronics.
Electronics, battery/power box and sensor-equipped shoe flat lay.''')
for i in [126,128,130,132,140,142,148,150,152]:n[f'R{i:03}']='Device flat lay showing belt, thigh wrap, shoe connection and electronics; useful system diagram background.'
for i,s in {134:'Belt and thigh wrap laid out with cable between them.',136:'Colored line/housing markers below thigh guide; troubleshooting detail.',138:'White spool with orange marker on servo; tight component view.',144:'Shoe sole with wired sensors attached.',146:'White spool, servo and mount on cardboard belt.',153:'Breadboard/resistor/jumper wiring close-up.'}.items():n[f'R{i:03}']=s
add(181,'''Physical controller/breadboard sensor circuit on desk.
Tinkercad single-sensor circuit and code screenshot.
Two-sensor controller and motor/power wiring diagram.
Physical controller and two-sensor wiring on desk.
Physical circuit beneath monitor showing simulation/code.
Two-sensor controller/breadboard diagram.
Physical wireless-module test setup and power box; identity follows filename.
HC-05/controller wiring diagram; diagram image, not verified as-built wiring.
Servo/sensor circuit at desk with colored spool assembly.
Wide servo-test workspace and monitor.
Two-sensor controller circuit diagram, alternate image.
Single-sensor controller circuit diagram.
Code-editor/chat screenshot; source-size reading needed for code details.
Two-sensor motor/power circuit diagram.
Serial Monitor screenshot with FSR1, FSR2 and Servo values; illustrative output, not a validated measurement summary.
Branded Last Minute Engineers FSR wiring graphic; external-source image, check reuse rights before publishing.''')
add(211,'''Pressure-sensor package and loose sensor on dark background.
Single pressure sensor on dark background; component insert.
Wide soldering worktable with wires and tools.
Soldering station and loose wires, closer angle.
Close sensor with attached wires on worktable.
Alternate sensor/wire detail, soft focus.
Coiled leads and sensors laid out on worktable.
Desk, breadboard and long shoe sensor leads.
Wide wired shoe on floor beneath workstation.
Shoe sole held toward camera showing taped sensor.
Breadboard and jumper wires, close-up.''')
p.write_text(json.dumps(n,indent=2),encoding='utf-8')
