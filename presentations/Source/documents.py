from docx import Document
from docx.shared import Pt,RGBColor
from pathlib import Path
import json,fitz
from PIL import Image
N='122948';M='465F7C';B='2263ED';G='007B69'
def run(p,s,size=13,c=N,bold=False):
 r=p.add_run(s);r.font.name='Arial';r.font.size=Pt(size);r.font.color.rgb=RGBColor.from_string(c);r.bold=bold
def doc(title):
 global d
 d=Document();d.core_properties.author='Ramazan Quliyev'
 s=d.sections[0];s.page_width=Pt(595);s.page_height=Pt(842)
 s.left_margin=s.right_margin=Pt(43);s.top_margin=Pt(58);s.bottom_margin=Pt(50)
 s.header_distance=s.footer_distance=Pt(24)
 run(s.header.paragraphs[0],'CampusFix     /     '+title,11,B,True)
 run(s.footer.paragraphs[0],'Ramazan Quliyev     ·     M666a1     /     Azərbaycan Texniki Universiteti',10,M)
def par(s,size=13,c=N,b=False,gap=7,pre=0,new=False):
 p=d.add_paragraph();f=p.paragraph_format;f.line_spacing=1.12;f.space_before=Pt(pre);f.space_after=Pt(gap);f.page_break_before=new;run(p,s,size,c,b)
def label(s):par(s,11,B,True,5,10)
doc('Çıxış mətni     /     8 dəq. 25 san. + canlı nümayiş')
for i,(name,t,s,ru,term,transition) in enumerate(json.load(open('Source/talk.json'))):
 par(f'{i+1:02}    /    {t} san.',13,G,True,6,new=i>0)
 par(name,24,N,True,8)
 label('ÇIXIŞ');par(s,15)
 label('ИЗЛОЖЕНИЕ И АКЦЕНТЫ');par(ru,13,M)
 label('ТЕРМИНЫ И ПОЯСНЕНИЯ');par(term,13,M)
 label('KEÇİD' if i!=14 else 'YEKUN');par(transition,14,G,True)
d.save('CampusFix_Speaker_Notes.docx')
doc('Müdafiə sualları     /     20 sual')
qa=Path('Source/qa.txt').read_text().splitlines()
for j in range(20):
 q,a,r=qa[j*3:j*3+3]
 if j%4==0:par(['Məqsəd və texnologiyalar','Tətbiqin quruluşu','İnkişaf prosesi','Tələblər və icazələr','Sınaqlar və perspektivlər'][j//4],23,N,True,15,new=j>0)
 par(f'{j+1:02}   {q}',15,B,True,5,8);par(a,13,N,False,4);par(r,11.5,M,False,11)
d.save('../work/CampusFix_Defense_QA.docx')
doc('Canlı nümayiş     /     3–5 dəqiqə')
for j,row in enumerate(Path('Source/demo.txt').read_text().splitlines()):
 if j%5==0:
  par(['01    Карта    /    0:00–1:00','02    Заявка    /    1:00–2:30','03    Ремонт    /    2:30–4:30'][j//5],22,N,True,14,new=j>0)
 a,r,s=row.split('|');par(f'{j+1:02}   {a}',12.5,N,True,4,7);par(r,11.5,M,False,4);par(s,13,G,False,8)
 if j==4:
  label('ДО НАЧАЛА')
  par('Запустите start.bat. Проверьте http://127.0.0.1:8000/ и выйдите из аккаунта. При сбое откройте CampusFix_Demo_Backup.pdf. Номер CF зависит от состояния базы.',12,M)
 if j==9:
  label('BAŞLIQ  /  TƏSVİR')
  par('Proyektor işə düşmür\nProyektor elektrik şəbəkəsinə qoşulsa da işə düşmür.',13,B)
 if j==14:
  label('HƏLL QEYDİ')
  par('Nasaz elektrik kabeli yenisi ilə əvəz edildi. Proyektor yoxlanıldı və işlək vəziyyətdədir.',13,B)
d.save('../work/CampusFix_Demo_Guide.docx')
pdf=fitz.open()
for j in (1,2,3,4,5,6,8,7,9,10,12,13,14,15,11):
 p=pdf.new_page(width=960,height=540);pic=next(Path('Screenshots').glob('%02d*'%j));assert Image.open(pic).size==(2160,1215)
 p.insert_image(p.rect,filename=str(pic))
pdf.save('CampusFix_Demo_Backup.pdf',deflate=True)
