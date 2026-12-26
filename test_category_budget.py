from pathlib import Path
APP=str(Path(__file__).resolve().parent.parent/'jarful.html')
import helpers
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':390,'height':844}); errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)))
    g.route('http://t/',lambda r:r.fulfill(path=APP,content_type='text/html'))
    g.goto('http://t/')
    g.select_option('#bcat',''); g.fill('#bname','Pets'); g.fill('#bamt','500'); g.fill('#bcol','#ff8800'); g.select_option('#bico','🐾'); g.click('#bform button')
    assert '500' in g.inner_text('#budgets')
    g.select_option('#cat','Pets'); g.fill('#amt','200'); g.click('#go')
    assert '300' in g.inner_text('#budgets'), g.inner_text('#budgets')
    g.reload(); assert '🐾 Pets' in g.inner_text('#budgets')
    assert g.evaluate('document.body.scrollWidth')<=390
    g.wait_for_timeout(1200); g.wait_for_timeout(0)
    g.click('#budgets button'); assert g.inner_text('#budgets').strip()==''
    print('PASS',errs); b.close()
