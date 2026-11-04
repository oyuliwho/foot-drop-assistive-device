import json
from pathlib import Path
p=Path(__file__).with_name('clip-notes.json');n=json.loads(p.read_text())
def add(start,text):
 for i,s in enumerate(text.strip().split('\n')):n[f'R{start+i:03}']=s
add(45,'''Leg routing detail followed by seated front/side tube-and-shoe test; candidate demonstration.
Long workshop build take: cutting and assembling cardboard wrap with white guide; montage source.
Cardboard wrap held open to show shape and fasteners; component explanation.
Close-up rotating wrap and white cable guide; strong detail shot.
Workshop adjustment of cardboard wrap and fasteners; build montage.
Close cutting/trimming view of marked cardboard wrap; useful fabrication detail.
Thigh wrap worn above knee; front and angled fit views.
Wide standing view wearing thigh wrap; brief fit coverage.
Front lower-body view wearing thigh wrap; alternate fit coverage.
Tubing routed through thigh guide, handled while standing; mechanism overview.
Waist-level close-up holding curved tubing; opening sample soft/close.
Waist-level tubing handling; alternate routing detail.
Long floor-level cardboard cutting and belt construction; montage source.
Fitting cardboard waist belt, front/side views; wearable assembly.
Close-up attaching tubing to thigh guide; strong routing detail.
Waist-to-thigh routing demonstration, pointing down toward guide.
Holding separated belt/wrap/cable assemblies in wide view; useful parts introduction.
Wide standing setup, adjusting thigh attachment then holding pull line.
Wide standing front/side wearable demonstration; verify action in playback.
Seated manual line demonstration with full device visible.
Medium standing view pointing toward thigh cable guide.
Medium front/side wearable demonstration with pull line held at waist.
Bending knee and adjusting thigh wrap; candidate fit-limit illustration, no discomfort inferred.
Seated front/side manual pull demonstration; useful comparison angles.
Lower-body front/side views of shoe and thigh routing.
Wide presentation of wearable setup with bent-leg pose; audio unreviewed.
Close-up cardboard waist guide and line; strong mechanism detail.
Close-up thigh wrap and tube routing; strong mechanism detail.
Removing and holding belt/wrap assembly; overview and transition coverage.
Wide room setup, collecting cardboard and tubing; preparation coverage.
Wide view holding long cardboard assembly and parts; preparation/explanation coverage.
Brief room/workbench movement while holding cardboard; low-priority setup coverage.
Standing gesturing and approaching camera; audio unreviewed.
Room setup with two people at workstations; behind-the-scenes coverage.
Wide view putting on belt assembly; short setup take.
Front/side view wearing electronics and spool on waist belt; candidate system reveal.
Back/side view of worn electronics, ending close to camera.
Wide front/back worn-device view and steps; candidate whole-system coverage.
Wide worn-device view with adjustments and steps; verify actual activation in playback.
Close waist electronics/spool view; strong component detail, end partly occluded.''')
p.write_text(json.dumps(n,indent=2),encoding='utf-8')
