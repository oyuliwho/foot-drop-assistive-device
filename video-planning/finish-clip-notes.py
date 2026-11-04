import json
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
root=Path(__file__).parent
p=root/'clip-notes.json';n=json.loads(p.read_text())
def add(start,text):
 for i,s in enumerate(text.strip().split('\n')): n[f'R{start+i:03}']=s
add(85,'''Close-up of worn controller, wiring and white spool; strong electronics overview.
Top-down waist-mounted spool and electronics; handheld detail.
Top-down spool and electronics, alternate short take.
Tighter top-down white spool and mount; useful mechanism detail.''')
add(110,'''Front/back/side worn-device view with orange marker at waist; system overview.
Wide worn-device view, adjusting leg then turning; alternate setup take.
Side/front device view and waist adjustment; verify activation in playback.
Brief back view, empty frame, then partial body; low-priority transition.
Back/side/front device views; candidate overview.
Wide front/side device view; alternate demonstration take.
Top-down motor and orange/green markers; marker positions differ across samples, verify motion in playback.
Close waist view then full body; candidate transition from part to whole.
Medium front/side lower-body view with worn electronics and shoe routing.''')
add(154,'''Phone held while wearing device, then back belt adjustment; setup coverage.
Long front/side standing device demonstration; candidate full-system test, verify continuous action.
Standing setup, hair adjustment then front device view; favor later coverage.
Top-down white spool with orange marker; clear motor detail.
Top-down motor and shoe with leg extended; candidate mechanism-to-shoe relationship.
Alternate top-down motor and shoe view; short detail take.
Top-down spool with changing marker orientation; candidate motor-motion detail, confirm in playback.
Close-up colored markers on line/housing below thigh guide; strong troubleshooting detail.
Very close body/electronics framing; most samples occluded, low priority.
Front waist-mounted spool and orange marker; clear mount detail.
Wide front/side view of full worn assembly; candidate opening/ending overview.
Medium front/side electronics and spool view; system detail.
Close-up shoelace clasp and attached cord; strong shoe-connection detail.
Short desk shot with notebook, tape and tools; build B-roll.
Tight white spool/orange marker/servo view; strong mechanism insert.
Close-up breadboard and jumper wires; electronics insert.
Desk/tools/monitor overview; workshop B-roll.
Alternate desk/tools/monitor view; workshop B-roll.
Keyboard, loose wires and monitor; coding/workbench context.
Notebook, tape and pen close-up; design-process B-roll.
Breadboard/resistor/jumper close-up; circuit detail.
Controller board with lit LEDs and USB cable; controller insert.
Alternate controller/USB close-up; controller insert.
Shoe underside with taped sensors and wires; sensor placement detail.
Full shoe sole with wired sensors; strong sensor overview.
Breadboard, controller and batteries beside shoe; system layout.
Closer breadboard and battery holder view; power/wiring detail.''')
add(197,'''Hands assembling sensor wiring and breadboard at desk; build sequence.
Person handling a camera at desk; behind-the-scenes cutaway, audio unreviewed.
Hands soldering wires at worktable; useful fabrication sequence.
Worktable tools, wires and soldering station; workshop insert.
Desk overview with breadboard and shoe wiring; setup coverage.
Attaching small sensor to shoe underside; strong assembly detail.
Taping sensor and wires onto sole; strong assembly detail.
Short close-up of taped sensor on sole; clean sensor insert.
Wide standing/stepping view beside monitor while wearing wired shoe; sensor-test context, no signal correlation established.
Shoe held up and rotated; overview of sensor-equipped shoe.
Close sensor on sole with pointing finger; strong sensor explanation shot.
Breadboard/controller wiring close-up with pointing hand; circuit explanation.
Seated electronics work at monitor; troubleshooting/build B-roll.
Wide standing test beside desk, handling wiring and looking down; long sensor-test take.''')
n['R222']='Screen recording of graph traces with peaks; useful sensor-data visual. Axis labels and test conditions require source-size playback.'
n['R223']='Screen recording of graph traces; early sample includes a music-app window over graph. Favor unobstructed later material; audio unreviewed.'
p.write_text(json.dumps(n,indent=2),encoding='utf-8')
rows=json.loads((root/'raw-media-inventory.json').read_text(encoding='utf-8-sig'))
stills=[r for r in rows if r['Kind']=='Image' and not r['DuplicateOf']]
for k in range(0,len(stills),16):
 page=Image.new('RGB',(1200,1000),'#181c24');d=ImageDraw.Draw(page)
 for j,r in enumerate(stills[k:k+16]):
  im=ImageOps.exif_transpose(Image.open(root.parent/'big-raw-files'/r['RelativePath']));im.thumbnail((294,216));x=(j%4)*300;y=(j//4)*250;page.paste(im,(x,y+20));d.text((x+2,y+2),r['Id']+' '+Path(r['RelativePath']).name,fill='white')
 page.save(root/'clip-previews'/f'stills-{k//16+1:02}.jpg')
print('Video notes complete; still contact sheets generated')
