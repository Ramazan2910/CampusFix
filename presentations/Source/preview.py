import fitz
from PIL import Image
doc=fitz.open('CampusFix_Presentation.pdf')
board=Image.new('RGB',(2944,2864),'#CBD9EB')
for i,p in enumerate(doc):
 pix=p.get_pixmap(matrix=fitz.Matrix(2,2))
 img=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
 if i in [0,4,14]:img.save(f'Graphics/slide{i+1}.png')
 board.paste(img.resize((960,540),Image.Resampling.LANCZOS),(16+(i%3)*976,16+(i//3)*566))
board.save('CampusFix_Preview.png')
