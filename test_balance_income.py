from pathlib import Path
APP=str(Path(__file__).resolve().parent.parent/'jarful.html')
import helpers
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); errs=[]
    g.on('pageerror',lambda e:errs.append(str(e)))
    g.route('http://t/**',lambda r:r.fulfill(path=APP,content_type='text/html'))
    g.goto('http://t/'); g.fill('#budget','10000'); g.fill('#amt','2000'); g.click('#go')
    g.fill('#amt','5000'); g.select_option('#type','in'); g.click('#go')
    assert '13,000.00 left' in g.inner_text('#left'), g.inner_text('#left')
    assert 'income' in g.inner_text('#note')
    print('PASS',errs); b.close()
