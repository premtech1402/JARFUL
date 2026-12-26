from pathlib import Path
APP=str(Path(__file__).resolve().parent.parent/'jarful.html')
import helpers
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)))
    g.route('http://t/',lambda r:r.fulfill(path=APP,content_type='text/html'))
    g.goto('http://t/')
    g.fill('#amt','90'); g.click('#go')
    g.select_option('#bcat','Food'); g.fill('#bamt','500'); g.click('#bform button')
    g.click('summary'); row=g.locator('#manage li').filter(has_text='Food'); row.locator('button').click(); row.locator('button').click()
    opts=g.eval_on_selector_all('#cat option','e=>e.map(o=>o.value)'); assert 'Food' not in opts
    assert g.inner_text('#budgets').strip()=='' and 'Food' in g.inner_text('#cats') and 'Food' in g.inner_text('#list')
    g.reload(); assert g.locator('#cat option[value=Food]').count()==0
    g.click('#list >> text=Edit'); g.fill('#amt','95'); g.click('#go'); assert g.evaluate('S.items[0].cat')=='Food'
    print('PASS',errs); b.close()
