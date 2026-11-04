import sys,json,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'tmp/clip-log-deps'))
import cv2
from PIL import Image,ImageDraw
root=Path(__file__).resolve().parent
rows=json.loads((root/'raw-media-inventory.json').read_text(encoding='utf-8-sig'))
out=root/'clip-previews';out.mkdir(exist_ok=True)
pages=[]
for r in rows:
 if r['Kind']!='Video' or r['DuplicateOf']:continue
 cap=cv2.VideoCapture(str(root.parent/'big-raw-files'/r['RelativePath']))
 strip=Image.new('RGB',(960,205),'#161c24');d=ImageDraw.Draw(strip)
 times=[float(r['DurationSeconds'] or 0)*p for p in [.15,.5,.85]]
 for i,t in enumerate(times):
  cap.set(cv2.CAP_PROP_POS_MSEC,t*1000);ok,f=cap.read()
  if ok:
   im=Image.fromarray(cv2.cvtColor(f,cv2.COLOR_BGR2RGB));im.thumbnail((316,170));strip.paste(im,(i*320,22))
  d.text((i*320+4,190),f'{t:.1f}s',fill='white')
 d.text((4,4),r['Id']+' '+r['RelativePath']+' / '+str(r['DurationSeconds'])+'s',fill='white')
 cap.release();strip.save(out/(r['Id']+'.jpg'));pages.append(strip)
 if len(pages)==8:
  page=Image.new('RGB',(960,1640));[page.paste(s,(0,j*205)) for j,s in enumerate(pages)];page.save(out/f'page-{len(list(out.glob("page-*")))+1:02}.jpg');pages=[]
if pages:
 page=Image.new('RGB',(960,len(pages)*205));[page.paste(s,(0,j*205)) for j,s in enumerate(pages)];page.save(out/f'page-{len(list(out.glob("page-*")))+1:02}.jpg')
print('Preview extraction complete',flush=True)
