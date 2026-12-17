from PIL import Image,ImageDraw,ImageFont,ImageFilter
from pathlib import Path
import fitz,math
G=Path('Graphics')
def font(sz,b=False):
 return ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-'+('Bold' if b else 'Regular')+'.ttf',sz)
def im(s):
 if s[:1].isdigit():return Image.open(next(Path('Screenshots').glob(s+'*.png'))).convert('RGBA')
 return Image.open(G/(s+'.png')).convert('RGBA')
def paste(bg,source,x,y,w,h=None):
 a=im(source) if isinstance(source,str) else source
 if h is None:h=round(w*a.height/a.width)
 a=a.resize((w,h),Image.Resampling.LANCZOS);bg.paste(a,(x,y),a)
def shade(p,rect,blur=24,r=24):
 lay=Image.new('RGBA',p.size);ImageDraw.Draw(lay).rounded_rectangle(rect,r,fill=(20,51,101,42));lay=lay.filter(ImageFilter.GaussianBlur(blur));p.paste(lay,(0,0),lay)
def mock(n):
 bg=Image.new('RGBA',(2400,1510))
 shade(bg,(150,1370,2250,1430),35)
 d=ImageDraw.Draw(bg)
 d.rounded_rectangle((97,32,2303,1390),64,'#8799a9')
 d.rounded_rectangle((105,40,2295,1383),56,'#101925')
 d.ellipse((1192,58,1208,74),'#364659')
 paste(bg,n,135,95,2130)
 d.polygon([(0,1320),(2400,1320),(2396,1368),(2290,1401),(110,1401),(4,1368)],'#566578')
 for j in range(46):
  c=int(203-j*1.5+23*math.cos(j/10));d.line((0,1320+j,2399,1320+j),fill=(c,c+7,c+14))
 d.rounded_rectangle((1010,1318,1390,1344),13,'#7d8c9c')
 bg.save(G/('laptop'+n+'.png'))
def projector():
 bg=Image.new('RGBA',(1440,1180));d=ImageDraw.Draw(bg)
 def poly(pts,col):d.polygon(pts,col)
 shade(bg,(128,723,1300,944),64,95)
 for x,y in [(240,775),(949,920),(1182,749)]:d.rounded_rectangle((x,y,x+84,y+98),26,'#1c3553')
 poly([(92,427),(988,560),(988,971),(92,828)],'#dae5f4')
 poly([(988,560),(1335,371),(1335,785),(988,971)],'#859ab2')
 poly([(92,427),(445,250),(1335,371),(988,583)],'#f9fcff')
 poly([(92,487),(988,632),(1335,424),(1335,488),(988,689),(92,551)],'#94acc7')
 for i in range(12):
  y=589+16*i;d.line((143,y,462,y+51),'#506c8c',8)
 for i in range(14):
  x=1044+i*18;y=709-i*10;d.line((x,y,x,y+161),'#37546e',8)
 for x,y,r,c in [(750,741,194,'#6a8097'),(730,743,188,'#193351'),(709,748,179,'#4b617e'),(691,753,176,'#10233d'),(691,753,151,'#688bb2'),(691,753,143,'#091a37'),(691,753,115,'#154984'),(691,753,104,'#0c284e'),(691,753,71,'#101e3b'),(734,691,34,'#447ed3'),(751,679,13,'#a3dfff')]:
  d.ellipse((x-r,y-r,x+r,y+r),c)
 d.arc((566,628,816,878),107,169,'#38d0df',9)
 for i in range(7):d.line((370+i*24,420-i*12,661+i*24,463-i*12),'#cbd8e9',10)
 for i in range(3): d.ellipse((160+50*i,514+8*i,183+50*i,530+8*i),['#ff604b','#d7e2ed','#d7e2ed'][i])
 d.ellipse((1022,100,1262,340),'#ff684e');d.text((1142,215),'!',font=font(180,True),anchor='mm',fill='white')
 bg.save(G/'projectorArt.png')
def board():
 bg=Image.new('RGB',(2160,1440),'#f4f7fc');d=ImageDraw.Draw(bg)
 def txt(x,y,s,size=36,b=True,c='#122948'):d.text((x,y),s,font=font(size,b),fill=c)
 paste(bg,'logo',86,67,90);txt(202,73,'CampusFix',66);txt(1520,98,'VİZUAL ÜSLUB   /   AzTU',34)
 for i,c in enumerate(['#122948','#2263ED','#059681','#62758F','#DFE7F1','#FFFFFF']):
  x=86+i*335;d.rounded_rectangle((x,220,x+310,363),22,c);txt(x+24,301,c,32,True,'white' if i<4 else '#122948')
 paste(bg,"specimen",86,414,800)
 for i,s in enumerate(['layers','map-pin','user-round','send','projector','circle-check']):paste(bg,s,86+i*96,635,54)
 for s,x,w in [('newBadge',86,124),('workBadge',237,176),('doneBadge',435,190)]:paste(bg,s,x,751,w)
 paste(bg,'vote',86,868,542)
 paste(bg,'one',86,994,851)
 paste(bg,'model3',1165,365,747)
 paste(bg,'laptop02',963,776,1070)
 paste(bg,'account',86,1330,457)
 bg.save('CampusFix_Design_Board.png')
if __name__=='__main__':
 mock('02');mock('01');projector();board()
