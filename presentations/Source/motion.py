import subprocess as sp
from PIL import Image
from pathlib import Path
def ease(a,b,k):
 q=min(1,max(0,(k-a)/(b-a)))
 return q*q*(3-2*q)
size=(1920,1080)
for n,(name,frames,page,start,end) in enumerate([('Intro',279,1,206,242),('Outro',192,15,109,157),('Floor_Selection',207,5,143,169)]):
 print(name,flush=True)
 draw=sp.Popen(['../work/render',str(n),str(end)],stdout=sp.PIPE)
 video=sp.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-framerate','30','-i','-','-an','-c:v','libx264','-threads','2','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',f'CampusFix_{name}.mp4'],stdin=sp.PIPE)
 last=Image.open(f'Graphics/slide{page}.png').convert('RGB').resize(size)
 if n==2:
  plan=Image.open('Graphics/planOnly.png').convert('RGB').resize((1340,856),Image.Resampling.LANCZOS)
  view=Image.new('RGB',size,'#ffffff');view.paste(plan,(290,112))
 for i in range(frames):
  if i<end:
   raw=draw.stdout.read(1920*1080*4)
   scene=Image.frombytes('RGBA',size,raw).convert('RGB')
   if n==2 and i>=112:scene=Image.blend(scene,view,ease(112,139,i))
   if i>=start:scene=Image.blend(scene,last,ease(start,end,i))
  else:scene=last
  if i in (0,frames-1):scene.save(name+('_First_Frame.png' if not i else '_Final_Frame.png'))
  video.stdin.write(scene.tobytes())
 video.stdin.close()
 assert video.wait()==0 and draw.wait()==0
