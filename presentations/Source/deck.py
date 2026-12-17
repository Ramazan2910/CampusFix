from pptx import Presentation
from pptx.util import Pt
from pptx.enum.shapes import MSO_SHAPE,MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN,MSO_ANCHOR,MSO_AUTO_SIZE
from pptx.dml.color import RGBColor
from pathlib import Path
from PIL import Image
import json
P=Presentation();P.slide_width=Pt(960);P.slide_height=Pt(540)
P.core_properties.author='Ramazan Quliyev'
P.core_properties.title='CampusFix | Azərbaycan Texniki Universiteti'
W='FFFFFF';N='122948';D='07182F';B='2263ED';A='64E4D2';M='536A86';L='EAF3FF';G='07806F';H='CFDFF2';BG='F4F7FC'
C=RGBColor.from_string
def txt(x,y,w,s,sz=19,c=N,b=False,align='l',lh=1.15):
 t=S.shapes.add_textbox(Pt(x),Pt(y),Pt(w),Pt((s.count('\n')+1)*sz*lh+5))
 f=t.text_frame;f.auto_size=MSO_AUTO_SIZE.NONE;f.word_wrap=False;f.vertical_anchor=MSO_ANCHOR.TOP
 f.margin_top=f.margin_bottom=f.margin_left=f.margin_right=0
 for i,line in enumerate(s.split('\n')):
  p=f.add_paragraph() if i else f.paragraphs[0];p.line_spacing=Pt(sz*lh);p.space_after=p.space_before=Pt(0)
  p.alignment={'l':PP_ALIGN.LEFT,'r':PP_ALIGN.RIGHT,'c':PP_ALIGN.CENTER}[align]
  r=p.add_run();r.text=line;r.font.name='Arial';r.font.size=Pt(sz);r.font.bold=b;r.font.color.rgb=C(c)
 return t
def box(x,y,w,h,c,kind=MSO_SHAPE.RECTANGLE):
 t=S.shapes.add_shape(kind,Pt(x),Pt(y),Pt(w),Pt(h));t.line.fill.background();t.fill.solid();t.fill.fore_color.rgb=C(c)
 if kind==MSO_SHAPE.ROUNDED_RECTANGLE:t.adjustments[0]=.13
 return t
def line(x,y,X,Y,c=H,width=1):
 t=S.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Pt(x),Pt(y),Pt(X),Pt(Y));t.line.color.rgb=C(c);t.line.width=Pt(width)
def pic(name,x,y,w):
 a=next(Path('Screenshots').glob(name+'*.png')) if name[:1].isdigit() else Path('Graphics',name+'.png')
 return S.shapes.add_picture(str(a),Pt(x),Pt(y),width=Pt(w))
def slide(label='',color=BG):
 global S
 S=P.slides.add_slide(P.slide_layouts[6]);bg=S.background.fill;bg.solid();bg.fore_color.rgb=C(color)
 if label:
  pic('logo',45,26,21);txt(75,27,740,label,14,A if color==D else B,True)
  txt(833,27,81,f'{len(P.slides):02} / 15',14,H if color==D else M,False,'r')
def head(s,sz=36,c=N):txt(44,69,870,s,sz,c,True)
def tag(x,y,w,s,col,ink):
 box(x,y,w,35,col,MSO_SHAPE.ROUNDED_RECTANGLE);txt(x,y+6,w,s,17,ink,True,'c')
def dot(x,y,c,r=5):box(x-r,y-r,2*r,2*r,c,MSO_SHAPE.OVAL)
def action(obj):obj.click_action.hyperlink.address='http://127.0.0.1:8000/'
slide('',L)
pic('model3',462,110,486)
pic('logo',45,36,38);txt(97,44,570,'Azərbaycan Texniki Universiteti',18,N,True)
txt(43,129,520,'CampusFix',72,N,True)
txt(47,222,480,'Kampus problemlərinin qeydiyyatı\nvə izlənməsi sistemi',25,N,True)
txt(47,303,480,'Bir problem. Bir müraciət. Bir həll.',21,B,True)
line(47,387,908,387,'B6CDE5')
txt(47,410,400,'Ramazan Quliyev',22,N,True);txt(47,449,420,'Magistratura  /  M666a1  /  Sərbəst iş',17,M)
txt(453,411,455,'Müasir proqram təminatı mühəndisliyi',19,N,True,'r');txt(475,449,433,'İntellektual sistemlər',17,M,False,'r')
slide('TƏLƏBƏNİN SUALI',D)
txt(44,85,600,'204-cü auditoriyada\nproyektor işləmir.',40,W,True)
txt(44,201,550,'Bunu kimə\nbildirməliyəm?',46,A,True)
pic('projectorArt',504,63,436)
line(45,374,915,374,'304865')
for x,s in [(45,'Xəbər müxtəlif kanallarla\nyayıla bilər.'),(350,'Eyni nasazlıq üçün bir neçə\nmüraciət yarana bilər.'),(665,'Təmirin nəticəsini öyrənmək\nçətin ola bilər.')]:txt(x,411,274,s,17,H)
slide('HƏLLİMİZ',W)
txt(44,94,360,'CampusFix',44,B,True)
txt(44,161,355,'Problemi xəritədə\nseçin, həllini eyni\nyerdə izləyin.',28,N,True)
txt(45,308,345,'Tələbə mövcud müraciəti\ntəsdiqləyə bilər. Texniki\nəməkdaş bütün müraciətləri\nbir paneldə görür.',19,M)
pic('laptop02',329,96,611)
slide('MÜRACİƏTİN YOLU')
head('Sistem necə işləyir?')
line(86,212,862,212,'ADCAF8',2)
for j,(ic,who,verb) in enumerate([('map-pin','Murad','Auditoriyanı\nseçir'),('send','Murad','Problemi\nbildirir'),('hand','Leyla','Müraciəti\ntəsdiqləyir'),('circle-check','Hər iki tələbə','Təmirin nəticəsini\ngörür')]):
 x=49+j*222;box(x+19,181,62,62,W,MSO_SHAPE.OVAL);pic(ic,x+32,194,36)
 txt(x,262,215,f'0{j+1}   /   '+who,15,B,True);txt(x,296,218,verb,22,N,True)
box(0,403,960,137,N)
txt(46,452,306,'Texniki əməkdaş',22,W,True)
for x,s,col,ink in [(324,'Yeni','E0EBFF',B),(517,'İcradadır','FFF3DA','965707'),(711,'Həll edildi','D5FAEE',G)]:
 tag(x,448,149,s,col,ink)
 if x<700:txt(x+153,450,36,'→',21,W,True,'c')
slide('KAMPUS XƏRİTƏSİ',W)
head('Əsas korpusdan 204-cü auditoriyaya',35)
pic('model5',14,152,480);pic('planOnly',521,151,393)
txt(454,241,66,'→',42,B,True,'c')
txt(45,428,400,'2-ci mərtəbəni seçin',21,B,True)
txt(45,465,410,'Modeli döndərmək və böyütmək olur.',16,M)
txt(518,428,400,'Aktiv problemləri müqayisə edin',20,N,True)
txt(518,465,430,'Plan nümayiş üçün sadələşdirilib.',16,M)
slide('TƏKRAR MÜRACİƏTLƏR',BG)
head('Bir problem, bir müraciət')
txt(45,127,860,'Sistem auditoriyanı, konkret avadanlığı və nasazlıq növünü yoxlayır.',19,M)
pic('duplicate',39,192,473)
txt(558,196,356,'Muradın müraciətini Leyla da\ntəsdiqləyir.',21,N,True)
txt(555,262,353,'1 → 2',67,B,True)
txt(559,351,345,'nəfər bildirib',22,M)
line(557,408,909,408)
txt(558,430,355,'1 aktiv müraciət',30,G,True)
slide('İSTİFADƏÇİ ROLLARI',W)
head('Kim nə edə bilər?')
line(471,148,471,450)
txt(46,149,414,'Tələbə',25,B,True);txt(503,149,424,'Texniki əməkdaş',25,G,True)
txt(46,198,408,'Problemi bildirir, başqa tələbənin\nmüraciətini təsdiqləyir və nəticəni görür.',17,N)
txt(503,198,427,'Müraciətləri süzgəcdən keçirir, işi üzərinə\ngötürür və təmirin nəticəsini qeyd edir.',17,N)
pic('confirmed',46,262,382)
t=pic('stats',501,273,824);t.crop_right=.5;t.width=Pt(412)
t=pic('line',501,352,812);t.crop_right=.5;t.width=Pt(406)
txt(502,410,420,'Statusu yalnız əməkdaş dəyişə bilər.',17,G,True)
box(0,472,960,68,L);txt(45,491,890,'Rol əsaslı girişə nəzarət (RBAC) üçün server hər əməliyyatda icazəni yoxlayır.',17,N,True)
slide('TEXNOLOGİYALAR',W)
head('CampusFix necə qurulub?')
for j,(name,icons,tech,desc) in enumerate([
 ('Server',['python','django'],'Python, Django və Django ORM','Giriş, formalar və müraciət qaydaları'),
 ('İnterfeys',['html5','css3','javascript'],'HTML5, CSS3 və JavaScript','Səhifələr, üslub və dinamik seçimlər'),
 ('Verilənlər bazası',['sqlite'],'SQLite','Müraciətlər, təsdiqlər və status tarixçəsi'),
 ('Vizuallaşdırma',['threejs'],'Three.js, WebGL və SVG','3D bina, interaktiv plan və ehtiyat görünüş')]):
 x=48+(j%2)*446;y=151+(j//2)*184
 txt(x+58*len(icons),y+8,235,name,21,N,True)
 for k,ic in enumerate(icons):pic(ic,x+k*54,y,40)
 txt(x,y+57,435,tech,21,B,True);txt(x,y+93,440,desc,17,M)
slide('ARXİTEKTURA',D)
head('Bir Django tətbiqi, dörd modul',37,W)
txt(45,130,880,'Modul monolit  /  Django MVT  /  C4 modelinin sadələşdirilmiş görünüşü',17,H)
for x,ic,name in [(48,'user-round','İstifadəçi'),(224,'monitor','Brauzer'),(792,'database','SQLite')]:
 box(x+14,231,81,81,L,MSO_SHAPE.OVAL);pic(ic,x+32,249,45);txt(x-17,338,143,name,19,W,True,'c')
for x in (158,331,724):txt(x,249,65,'→',33,A,True,'c')
box(405,194,315,215,'113158',MSO_SHAPE.ROUNDED_RECTANGLE);pic('logo',430,215,32)
txt(476,217,215,'Django tətbiqi',20,W,True)
for j,s in enumerate(['accounts','campus','issues','dashboard']):
 tag(425+139*(j%2),271+52*(j//2),132,s,L,N)
txt(45,443,870,'Clean Code  /  Hər hissənin öz vəzifəsi var.',19,A,True)
txt(45,477,870,'Forma məlumatları yoxlayır, xidmət qatı müraciəti yaradır, şablon nəticəni göstərir.',17,H)
slide('PROQRAM MÜHƏNDİSLİYİ',W)
head('Mərhələli inkişaf və qəbul meyarları',34)
txt(46,125,800,'İnkremental model üzrə funksional bölgü',17,M)
line(60,185,879,185,H,2)
for j,s in enumerate(['Sistemə giriş','Xəritə','Müraciətlər','İdarəetmə\npaneli','Sınaq və\ntəkmilləşdirmə']):
 x=46+177*j;dot(x+13,185,B,14);txt(x-1,175,28,str(j+1),15,W,True,'c');txt(x,215,179,s,17,N,True)
box(0,295,960,245,L)
txt(46,321,385,'İstifadəçi hekayəsi',21,B,True)
txt(46,370,385,'«Tələbə kimi mövcud problemi\ntəsdiqləmək istəyirəm ki, eyni\nnasazlıq üçün ikinci müraciət\nyaranmasın.»',19,N)
for j,(k,v) in enumerate([('Given','Aktiv müraciət var.'),('When','İkinci tələbə “Məndə də var” seçir.'),('Then','Bir müraciət qalır, onu bildirənlərin\nsayı ikiyə çatır.')]):
 y=326+j*58;txt(467,y,90,k,18,B,True);txt(550,y,402,v,17,N)
slide('TƏHLÜKƏSİZLİK VƏ TESTLƏŞDİRMƏ',D)
head('Hansı qaydaları yoxladım?',36,W)
txt(40,159,455,'23 / 23',88,A,True)
txt(46,278,396,'Django testlərinin hamısı\nuğurla tamamlandı.',23,W,True)
txt(46,386,400,'Brauzerdə tam ssenarini\nəlavə olaraq yoxladım.',18,H)
for j,v in enumerate(['Açıq müraciətin təkrarı yaranmır.','Bir tələbə yalnız bir dəfə təsdiqləyir.','Tələbə müraciəti bağlaya bilmir.','Təmirdən sonra eyni nasazlığı\nyenidən bildirmək olur.']):
 y=170+j*66;dot(477,y+12,A,5);txt(495,y,431,v,18,W,True)
line(45,458,915,458,'345173');txt(46,478,884,'Giriş yoxlaması, serverdə məlumatların yoxlanması və bazada unikallıq məhdudiyyətləri',16,H)
slide('UNİVERSİTET ÜÇÜN FAYDA',W)
head('Bir müraciət, ortaq təmir tarixçəsi',36)
txt(46,154,390,'Ayrı-ayrı bildirişlər',22,M,True)
txt(46,203,380,'Məlumat müxtəlif kanallara\nyayılanda əməkdaş eyni işi\nbir neçə dəfə yoxlaya bilər.',20,N)
txt(480,150,430,'CampusFix ilə',25,B,True)
txt(480,203,450,'Əməkdaş eyni problemə aid təsdiqləri\nbir yerdə görür. Tələbələr təmirin\nnəticəsini həmin müraciətdə oxuyurlar.',19,N)
pic('result',46,311,865)
txt(46,460,875,'Bu yanaşma vaxta qənaət etməyə və iş bölgüsünü yaxşılaşdırmağa kömək edə bilər.',17,G,True)
slide('GƏLƏCƏK İMKANLAR',L)
txt(44,83,540,'Kampus üçün\ninteraktiv bələdçi',41,N,True)
txt(46,216,500,'Növbəti addım tələbəyə girişdən\nauditoriyaya qədər yol göstərməkdir.',19,M)
pic('model3',447,102,505)
for j,(x,y) in enumerate([(589,342),(648,351),(716,320),(750,286)]):
 if j:line(px,py,x,y,B,4)
 dot(x,y,W,7);dot(x,y,B,4);px,py=x,y
pic('map-pin',733,246,35)
line(45,397,913,397,'B1C8E4')
txt(46,419,888,'Planlar',18,B,True)
txt(46,454,895,'Digər korpuslar, mobil tətbiq, geniş analitika və süni intellektlə təsnifat və prioritetləşdirmə.',17,N)
slide('CAMPUSFIX',D)
txt(44,115,470,'Canlı\nnümayiş',56,W,True)
txt(46,289,390,'204-cü auditoriyada proyektor\nişə düşmür. Müraciəti birlikdə\nizləyək.',20,H)
pic('laptop01',383,93,553)
action(box(46,409,269,53,B,MSO_SHAPE.ROUNDED_RECTANGLE));action(txt(46,424,269,'CampusFix-i aç   →',19,W,True,'c'))
slide('',D)
pic('model6',65,212,830)
pic('logo',366,54,43);txt(422,59,300,'CampusFix',29,W,True)
txt(0,125,960,'Diqqətinizə görə təşəkkür edirəm!',42,W,True,'c')
txt(0,204,960,'Bir problem. Bir müraciət. Bir həll.',22,A,True,'c')
if Path('Source/talk.json').exists():
 for slide,item in zip(P.slides,json.load(open('Source/talk.json'))):
  slide.notes_slide.notes_text_frame.text=item[2]+'\n\n'+item[5]
from pptx.oxml.ns import qn
for slide in P.slides:
 for e in slide._element.iter(qn('a:effectRef')):e.set('idx','0')
P.save('CampusFix_Presentation_Static.pptx')
