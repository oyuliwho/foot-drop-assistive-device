import json
from pathlib import Path
from collections import Counter
from urllib.parse import quote
root=Path(__file__).resolve().parent
rows=json.loads((root/'raw-media-inventory.json').read_text(encoding='utf-8-sig'))
notes=json.loads((root/'clip-notes.json').read_text())
byid={r['Id']:r for r in rows}
def stamp(t):
 t=round(t or 0,1);h=int(t//3600);m=int(t%3600//60);s=t%60
 return f'{h:02}:{m:02}:{s:04.1f}'
def link(r):return f"[{r['RelativePath']}]({quote('../big-raw-files/'+r['RelativePath'],safe='/')})"
videos=[r for r in rows if r['Kind']=='Video']
unique=[r for r in videos if not r['DuplicateOf']]
for r in rows:
 if r['DuplicateOf']:continue
 if r['Kind']=='Camera RAW':
  partner=next((x for x in rows if x['RelativePath']==str(Path(r['RelativePath']).with_suffix('.JPG')).replace('\\','/')),None)
  notes[r['Id']]=f"Camera RAW; not decoded. Same-basename JPEG {partner['Id']} reviewed: {notes[partner['Id']]} RAW rendering/color not verified." if partner else 'Camera RAW; not visually decoded.'
 assert r['Id'] in notes,r
lines=['# Foot-drop raw clip log','',
 'Prepared September 5, 2026. Covers every file in `big-raw-files`; originals remain unchanged.','',
 f"**223 files:** {len(videos)} video files ({len(unique)} unique), 82 images and 14 camera RAW files. Total video runtime **{stamp(sum(r['DurationSeconds'] or 0 for r in videos))}**; excluding exact duplicate videos **{stamp(sum(r['DurationSeconds'] or 0 for r in unique))}**. **21 exact duplicate copies** are cross-referenced by SHA-256.",'',
 '**Review basis:** Three frames per unique video were visually reviewed at approximately 15%, 50% and 85% of its duration. All unique JPEG/PNG images were reviewed in contact sheets. RAW entries reference their matching JPEG, rather than claiming a RAW review. Audio has not been listened to or transcribed. This is a visual clip log, not a continuous-action review or final edit decision list. Suggested uses are editorial judgments; sampled frames alone do not establish motor activation, foot-lift performance, discomfort, or sensor timing.','',
 'Times below are elapsed source times, not embedded camera timecode. Preview times are navigation cues, not selected in/out points. Full decimal durations and original metadata remain in [raw-media-inventory.json](raw-media-inventory.json). Folder names are preserved as source organization; they do not independently verify prototype identity.','',
 '## Start with these shots','',
 '| Story beat | Clip | Where to look | Suggested use |','|---|---|---|---|']
selects=[('Early elastic mechanism','R007',10,'Top-down hooks and elastic detail; pair with R006 seated view.'),('Early components','R023',None,'Parts flat lay for explaining wrap, insert, hooks and loops.'),('Drill and direct cord','R039',57.3,'Seated demonstration; check the continuous action before claiming lift.'),('Redirecting the pull','R045',69.1,'Seated tubing test; R043 gives standing routing context.'),('Building the wearable','R048',34,'White guide and cardboard wrap detail; R046 is the long build take.'),('Wearable routing','R071',8.5,'Waist guide close-up; pair with R072 thigh guide at 12.5 s.'),('Sensor attachment','R203',7.5,'Taping sensor to sole; R207 at 6 s points to placement.'),('Current assembly','R164',17.3,'Wide device overview, candidate opening/ending setup shot.'),('Motor detail','R168',4.3,'Tight spool and orange marker insert; review motion continuously.'),('Shoe connection','R166',6.3,'Clasp and cord at shoelaces.'),('Troubleshooting detail','R161',4.3,'Colored markers on line/housing; illustrates where to observe movement.'),('Sensor layout','R178',5.5,'Full sole and wired sensor placement.'),('Controller','R175',2.8,'Controller LEDs and USB cable.'),('Signal recording','R222',62.3,'Unobstructed graph sample; check labels and test context at full size.')]
for beat,id,t,use in selects:lines.append(f"| {beat} | {id} · {link(byid[id])} | {stamp(t) if t is not None else 'Still'} | {use} |")
lines+=['','## Coverage and edit notes','',
 '- There is coverage for the elastic mechanism, drill/cord, cable routing, wearable assembly, sensors, electronics and motor detail. Construction and detail shots can support the existing story outline.',
 '- No reviewed sample establishes the personal motivation story or a definitive measured result. Those are not marked as captured evidence.',
 '- `04-proto-motor` and `05-proto` share 15 identical video files and six identical photos. Use the referenced originals once; the nine additional `05-proto` videos are separate assets.',
 '- `china` contains no files in this inventory. No clips from it are omitted.',
 '- Review source playback and audio when setting final in/out points. R223 has an app window over the graph in its early sample; R162 is largely occluded. Similar-looking takes are retained unless their file hashes match.','',
 '## Folder index','', '| Folder | Videos | Other assets | Video duration incl. copies |','|---|---:|---:|---|']
folders=list(dict.fromkeys(r['RelativePath'].split('/')[0] for r in rows))
for f in folders:
 rr=[r for r in rows if r['RelativePath'].split('/')[0]==f]
 lines.append(f"| {f} | {sum(r['Kind']=='Video' for r in rr)} | {sum(r['Kind']!='Video' for r in rr)} | {stamp(sum(r['DurationSeconds'] or 0 for r in rr))} |")
lines+=['','## Preview sheets','', 'Video frames: '+ ' · '.join(f'[{p.stem}](clip-previews/{p.name})' for p in sorted((root/'clip-previews').glob('page-*.jpg'))),'','Stills: '+' · '.join(f'[{p.stem}](clip-previews/{p.name})' for p in sorted((root/'clip-previews').glob('stills-*.jpg'))),'']
for f in folders:
 lines += [f'## {f}','','| ID / source | Duration / format | Visual description and editing use | Sample times / review |','|---|---|---|---|']
 for r in rows:
  if r['RelativePath'].split('/')[0]!=f:continue
  dim=f"{r['Width']} × {r['Height']}" if r['Width'] and r['Height'] else 'Dimensions unavailable'
  fmt=f"{stamp(r['DurationSeconds'])} · {dim} · {r['FPS']} fps" if r['Kind']=='Video' else f"{r['Kind']} · {dim}"
  if r['DuplicateOf']:
   other=byid[r['DuplicateOf']];desc=f"Exact duplicate of **{other['Id']}** ({other['RelativePath']}); same visual content. Keep one in edit.";review='SHA-256 match'
  else:
   desc=notes[r['Id']]
   if r['Kind']=='Video':
    review=' / '.join(stamp(r['DurationSeconds']*p) for p in [.15,.5,.85])+f" · [frames](clip-previews/{r['Id']}.jpg)"
   else:review='JPEG companion only' if r['Kind']=='Camera RAW' else 'Still visually reviewed'
  lines.append(f"| **{r['Id']}** · {link(r)} | {fmt} | {desc} | {review} |")
 lines.append('')
(root/'raw-clip-log.md').write_text('\n'.join(lines),encoding='utf-8')
inventory_paths={r['RelativePath'] for r in rows}
actual={str(p.relative_to(root.parent/'big-raw-files')).replace('\\','/') for p in (root.parent/'big-raw-files').rglob('*') if p.is_file()}
assert actual==inventory_paths
assert all((root/'clip-previews'/f"{r['Id']}.jpg").exists() for r in unique)
assert all((root.parent/'big-raw-files'/r['RelativePath']).stat().st_size==r['Bytes'] for r in rows)
print(f'Validated {len(rows)} source entries, {len(unique)} reviewed video previews, {len(notes)} descriptions; log written.')
