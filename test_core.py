from pathlib import Path
APP=str(Path(__file__).resolve().parent.parent/'jarful.html')
import helpers
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':390,'height':844}); errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)))
    g.route('http://t/',lambda r:r.fulfill(path=APP,content_type='text/html'))
    g.goto('http://t/')
    g.fill('#budget','1000'); g.fill('#amt','250'); g.click('#go')
    assert '750' in g.inner_text('#left')
    g.click('#list >> text=Edit'); g.fill('#amt','400'); g.click('#go')
    assert '600' in g.inner_text('#left') and g.locator('#list li').count()==1
    g.click('#cats li'); assert g.is_visible('#clear')
    for v in ['day','week','quarter','year','all','custom']: g.select_option('#range',v); assert g.locator('#list li').count()==1,v
    g.reload(); assert '600' in g.inner_text('#left')
    g.click('#csv'); assert 'not available' in g.inner_text('#msg')
    assert g.evaluate('document.body.scrollWidth')<=390
    g.click('#list >> text=Delete'); g.click('#list >> text=Tap to confirm'); assert 'No entries' in g.inner_text('#list')
    print('PASS', errs); b.close()
