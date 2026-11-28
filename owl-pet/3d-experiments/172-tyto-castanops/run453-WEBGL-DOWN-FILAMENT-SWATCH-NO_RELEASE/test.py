from playwright.sync_api import sync_playwright
import json
from pathlib import Path
p=Path(__file__).parent
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=False,args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader'])
 page=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
 page.on("pageerror",lambda e:print("PAGEERROR",e,flush=True))
 page.on("console",lambda m:print("CONSOLE",m.text,flush=True))
 page.set_content((p/'probe.html').read_text())
 page.wait_for_function('typeof window.bench === "function"',timeout=5000)
 for n in [0,4500,9000,18000]:
  print(json.dumps(page.evaluate('(n)=>bench(n)',n)),flush=True)
 for n in [4500,18000]:
  for angle in [0,1.57,3.14]:
   page.evaluate('([a,n])=>render(a,n)',[angle,n]);page.locator('canvas').screenshot(path=str(p/f'{n}-{angle}.png'))
 b.close()
