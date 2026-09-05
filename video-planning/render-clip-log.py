import json
from pathlib import Path
from collections import defaultdict, Counter
from urllib.parse import quote

root = Path(__file__).parent
records = json.loads((root / 'raw-media-inventory.json').read_text(encoding='utf-8-sig'))
groups = defaultdict(list)
for row in records:
    groups[row['RelativePath'].split('/')[0]].append(row)

def duration(seconds):
    if seconds is None:
        return '—'
    minutes, sec = divmod(round(seconds), 60)
    return f'{minutes // 60:02}:{minutes % 60:02}:{sec:02}'

lines = ['# Raw Media Clip Log', '',
    'Inventory of every file under `big-raw-files`, prepared September 5, 2026.', '',
    '**Review status:** File metadata and exact duplicates have been checked. Video content and audio have not been reviewed; shot descriptions, selects, and in/out points remain to be logged. Folder names are organizational labels, not verified prototype identities.', '',
    f"**Files:** {len(records)} total: 127 videos, 82 images, 14 camera RAW photos. Video runtime including duplicate copies: {duration(sum(r['DurationSeconds'] or 0 for r in records))}. Exact duplicate copies: {sum(bool(r['DuplicateOf']) for r in records)}.", '',
    'Media links work in the local workspace. Raw media may not be available on GitHub. Missing metadata is shown as —. Dates in the JSON inventory are Windows-reported media metadata and are not independently verified recording dates.', '',
    '## Folder Index', '', '| Folder | Files | Videos | Video runtime |', '|---|---:|---:|---|']
for folder, rows in groups.items():
    lines.append(f"| {folder} | {len(rows)} | {sum(r['Kind'] == 'Video' for r in rows)} | {duration(sum(r['DurationSeconds'] or 0 for r in rows))} |")
lines += ['', '## How to Finish the Editorial Log', '',
    'Watch each unique video and fill its review row with what is visible, the actual prototype, useful in/out timestamps, audio quality, and where it belongs in the story. Use HH:MM:SS for source timestamps. For stills, describe the image and intended use. Duplicate references identify identical file bytes, confirmed with SHA-256; no files were deleted.', '',
    'Suggested story beats: opening / motivation / elastic lift / direct cord / cable routing / wearable fit / sensors and motor / current obstacle / next experiment. Do not assign an experiment solely from the raw folder number.', '']
for folder, rows in groups.items():
    lines += [f'## {folder}', '', '| ID | File | Type | Duration | Dimensions | FPS | MiB | Duplicate of |', '|---|---|---|---|---|---:|---:|---|']
    for r in rows:
        name = Path(r['RelativePath']).name
        link = quote('../big-raw-files/' + r['RelativePath'], safe='/')
        dims = f"{r['Width']} × {r['Height']}" if r['Width'] and r['Height'] else '—'
        lines.append(f"| {r['Id']} | [{name}]({link}) | {r['Kind']} | {duration(r['DurationSeconds'])} | {dims} | {r['FPS'] or '—'} | {r['Bytes']/1048576:.1f} | {r['DuplicateOf'] or '—'} |")
    lines += ['', '### Editorial Review', '', '| ID | What happens / actual prototype | Select in → out | Audio / image quality | Story beat / editing notes |', '|---|---|---|---|---|']
    for r in rows:
        status = f"Exact copy of {r['DuplicateOf']}; refer to that review" if r['DuplicateOf'] else 'Not reviewed'
        lines.append(f"| {r['Id']} | {status} | — | — | — |")
    lines.append('')
(root / 'raw-clip-log.md').write_text('\n'.join(lines), encoding='utf-8')
assert len(records) == len(list((root.parent / 'big-raw-files').rglob('*.*')))
assert len({r['Id'] for r in records}) == len(records)
print(f'Created raw-clip-log.md with {len(records)} inventory rows and editorial review rows.')
