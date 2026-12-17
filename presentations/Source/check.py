from zipfile import ZipFile
from pathlib import Path
from lxml import etree as E
from pptx import Presentation
from posixpath import normpath,dirname,join
import json,subprocess,fitz
for name in ('CampusFix_Presentation_Static.pptx','CampusFix_Presentation.pptx'):
 p=Presentation(name)
 assert len(p.slides)==15
 assert all(len(s.notes_slide.notes_text_frame.text)>110 for s in p.slides)
 with ZipFile(name) as z:
  assert z.testzip()==None
  for f in z.namelist():
   if f.endswith(('.xml','.rels')):root=E.fromstring(z.read(f))
   if f.endswith('.rels'):
    for link in root:
     if link.get('TargetMode')=='External':assert link.get('Target')=='http://127.0.0.1:8000/'
     else:assert normpath(join(dirname(dirname(f)),link.get('Target'))) in z.namelist()
  vids=[n for n in z.namelist() if n.endswith('.mp4')]
  print(name,len(p.slides),'slides, notes OK, links OK,',len(vids),'videos')
  if 'Static' in name:assert not vids;continue
  assert len(vids)==3
  for j,s in enumerate(p.slides,1):
   x=s._element
   assert x.xpath('./p:transition/p:fade')
   ids={a.get('id') for a in x.xpath('.//p:cNvPr')}
   assert all(a.get('spid') in ids for a in x.xpath('.//p:spTgt'))
   if j in [1,5,15]:
    assert x.xpath('.//p:video/p:cMediaNode/p:cTn/p:stCondLst/p:cond')[0].get('delay')=='0'
    assert x.xpath('.//a:videoFile') and x.xpath('.//p:pic/p:blipFill/a:blip')
    assert len([r for r in s.part.rels.values() if r.reltype.endswith(('/video','/media')) and not r.is_external])==2
for f in Path().glob('*.mp4'):
 d=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(f)]))['streams']
 assert len(d)==1
 v=d[0];print(f,v['duration'],v['nb_frames'])
 assert (v['width'],v['height'],v['codec_name'],v['pix_fmt'],v['r_frame_rate'])==(1920,1080,'h264','yuv420p','30/1')
for path in Path('.').glob('*.pdf'):
 doc=fitz.open(path);print(path,len(doc))
 for p in doc:
  assert '�' not in p.get_text()
  for b in p.get_text('blocks'):
   if b[0]<-1 or b[2]>p.rect.width+1 or b[3]>p.rect.height+1:print('bounds',p.number,b[:4])
