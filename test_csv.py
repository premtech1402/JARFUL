from pathlib import Path
APP=str(Path(__file__).resolve().parent.parent/'jarful.html')
import helpers
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)))
    g.route('http://t/',lambda r:r.fulfill(path=APP,content_type='text/html'))
    g.goto('http://t/')
    for amt,memo in [('250','=tea, "large"'),('250','=tea, "large"'),('99.5','')]:
        g.fill('#amt',amt); g.fill('#memo',memo); g.click('#go')
    before=g.evaluate('S.items.map(x=>[x.amt,x.memo,x.date,x.cat])'); data=g.evaluate('csv()')
    g.evaluate('localStorage.clear()'); g.reload()
    f={'name':'a.csv','mimeType':'text/csv','buffer':data.encode()}
    g.set_input_files('#file',f); g.wait_for_function("document.getElementById('msg').textContent.includes('Imported 3')")
    assert sorted(g.evaluate('S.items.map(x=>[x.amt,x.memo,x.date,x.cat])'))==sorted(before)
    g.set_input_files('#file',f); g.wait_for_function("document.getElementById('msg').textContent.includes('Imported 0')")
    g.set_input_files('#file',{'name':'b.csv','mimeType':'text/csv','buffer':b'x,y\n1,2'}); g.wait_for_function("document.getElementById('msg').textContent.includes('not a Jarful')")
    print('PASS',errs); b.close()
