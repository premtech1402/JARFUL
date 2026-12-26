from pathlib import Path
APP=str(Path(__file__).resolve().parent.parent/'jarful.html')
import helpers
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)))
    g.route('http://t/',lambda r:r.fulfill(path=APP,content_type='text/html'))
    g.goto('http://t/')
    g.select_option('#cat',''); g.fill('#newcat','Pets'); g.click('#addcat')
    g.fill('#amt','50'); g.click('#go'); assert 'Pets' in g.inner_text('#cats')
    data=g.evaluate('csv()'); g.reload(); assert g.locator('#cat option[value=Pets]').count()==1
    g.evaluate('localStorage.clear()'); g.reload()
    g.set_input_files('#file',{'name':'a.csv','mimeType':'text/csv','buffer':data.encode()})
    g.wait_for_function("document.getElementById('msg').textContent.includes('Imported 1')")
    assert 'Pets' in g.inner_text('#cats')
    print('PASS',errs); b.close()
