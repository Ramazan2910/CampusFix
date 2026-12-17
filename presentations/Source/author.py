from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-webgl'])
 p=b.new_page(viewport={'width':1440,'height':810},device_scale_factor=1.5)
 p.goto('http://127.0.0.1:8791/login/')
 p.click('[value="student1"]')
 p.goto('http://127.0.0.1:8791/mine/')
 p.wait_for_timeout(500)
 print(p.locator('.card').first.inner_text())
 p.screenshot(path='Screenshots/11_My_Issues.png')
 p.locator('.card').first.screenshot(path='Graphics/two.png')
 b.close()
