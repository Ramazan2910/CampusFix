from pptx import Presentation
from pptx.util import Pt
from lxml import etree as E
P=Presentation('CampusFix_Presentation_Static.pptx')
ns='http://schemas.openxmlformats.org/presentationml/2006/main'
p14='http://schemas.microsoft.com/office/powerpoint/2010/main'
media={1:'Intro',5:'Floor_Selection',15:'Outro'}
for i,s in enumerate(P.slides,1):
 root=s._element
 if i in media:
  name=media[i]
  m=s.shapes.add_movie('CampusFix_'+name+'.mp4',0,0,P.slide_width,P.slide_height,poster_frame_image=name+'_Final_Frame.png',mime_type='video/mp4')
  m.name='CampusFix • '+name
  mediaNode=root.find('.//{%s}cMediaNode'%ns)
  mediaNode.set('vol','0')
  node=mediaNode.find('{%s}cTn'%ns)
  node.attrib.pop('display',None)
  node.set('fill','hold')
  node.find('.//{%s}cond'%ns).set('delay','0')
 if i in [4,6,9,10]:
  targets={4:['Auditoriyanı','Problemi','Müraciəti','Təmirin'],6:['1 → 2','1 aktiv'],9:['accounts','campus','issues','dashboard'],10:['Given','When','Then']}[i]
  effects=''
  for j,key in enumerate(targets):
   target=next(t for t in s.shapes if t.has_text_frame and t.text.startswith(key))
   delay=200+j*260
   effects+=f'''<p:par><p:cTn id="{j*3+2}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" nodeType="withEffect"><p:stCondLst><p:cond delay="{delay}"/></p:stCondLst><p:childTnLst>
   <p:set><p:cBhvr><p:cTn id="{j*3+3}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{target.shape_id}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>
   <p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{j*3+4}" dur="450" fill="hold"/><p:tgtEl><p:spTgt spid="{target.shape_id}"/></p:tgtEl></p:cBhvr></p:animEffect>
   </p:childTnLst></p:cTn></p:par>'''
  root.append(E.fromstring(f'<p:timing xmlns:p="{ns}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>{effects}</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>'))
 fade=E.fromstring(f'<p:transition xmlns:p="{ns}" xmlns:p14="{p14}" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" mc:Ignorable="p14" spd="fast" p14:dur="550" advClick="1"><p:fade/></p:transition>')
 root.insert_element_before(fade,'p:timing','p:extLst')
P.save('CampusFix_Presentation.pptx')
