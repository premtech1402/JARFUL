from pathlib import Path
APP=str(Path(__file__).resolve().parent.parent/'jarful.html')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':390,'height':780}); errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)))
    g.route('http://t/**',lambda r:r.fulfill(path=APP,content_type='text/html'))
    g.goto('http://t/')
    assert not g.is_visible('#amt') and g.is_visible('#fab') and not g.is_visible('#budgets')
    g.click('#fab'); g.fill('#amt','120'); g.click('#go'); assert not g.is_visible('#amt') and '120' in g.inner_text('#list')
    for n in ['insights','budget','calendar','profile']:
        g.click(f'[data-go={n}]'); assert g.is_visible('#s-'+n) and not g.is_visible('#s-home'); assert g.evaluate('document.body.scrollWidth')<=390,n
    g.fill('#name','Sam'); g.click('[aria-label="Theme #22d3ee"]')
    g.click('[data-go=calendar]'); assert '120' in g.inner_text('#cal') and '120' in g.inner_text('#daylist')
    g.wait_for_timeout(0); g.reload(); assert 'Sam' in g.inner_text('#hello')
    g.click('[data-go=home]'); g.wait_for_timeout(0); g.click('#fab'); g.wait_for_timeout(500); g.wait_for_timeout(0)
    print('PASS',errs); b.close()
