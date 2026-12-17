from playwright.sync_api import sync_playwright
from pathlib import Path
from base64 import b64encode
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page()
 for svg in Path('Graphics').glob('*.svg'):
  if svg.stem=='logo':continue
  page.set_content('<img style="width:300px" src="data:image/svg+xml;base64,'+b64encode(svg.read_bytes()).decode()+'">')
  page.locator('img').screenshot(path=str(svg.with_suffix('.png')),omit_background=True)
 page.goto('http://127.0.0.1:8791/login/')
 page.evaluate("""()=>{document.body.style.background='transparent';document.body.innerHTML='<section style="width:800px;height:180px"><b style="font-size:67px">Inter</b><div style="font-size:46px">Əə  Ğğ  İı  Öö  Şş  Çç  Üü</div></section>'}""")
 page.evaluate('document.fonts.ready')
 page.locator('section').screenshot(path='Graphics/specimen.png',omit_background=True)
 b.close()
