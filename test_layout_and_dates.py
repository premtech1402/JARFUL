from pathlib import Path
APP=str(Path(__file__).resolve().parent.parent/'jarful.html')
from playwright.sync_api import sync_playwright

def res(n,ok,i=''): print(('PASS' if ok else 'FAIL'),n,i)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(w=390,h=780):
        g=b.new_context(viewport={'width':w,'height':h}).new_page(); g.on('pageerror',lambda e:errs.append(str(e)))
        g.route('http://t/**',lambda r:r.fulfill(path=APP,content_type='text/html')); g.goto('http://t/'); return g
    W=lambda g:g.evaluate('document.body.scrollWidth')
    def add(g,a,memo=''): g.click('#fab'); g.fill('#amt',a); g.fill('#memo',memo); g.click('#go')
    g=page(); add(g,'10','a'); g.click('#list >> text=Edit'); g.keyboard.press('Escape'); add(g,'20','b'); res('Escape on edit then add keeps both',g.evaluate('S.items.length')==2)
    g.click('[data-go=calendar]')
    res('no future months',g.locator('#next').is_disabled())
    res('future day blocked',g.locator('#cal [data-date="2026-12-27"]').is_disabled())
    for _ in range(12): g.click('#prev')
    res('calendar crosses year',g.inner_text('#month')=='December 2025',g.inner_text('#month'))
    g.click('#cal [data-date="2025-12-05"]'); g.click('#fab'); res('plus uses tapped day',g.input_value('#date')=='2025-12-05'); g.fill('#amt','7'); g.click('#go'); res('entry shows on that day','7.00' in g.inner_text('#daylist'))
    g.click('#fab'); g.fill('#amt','9'); g.fill('#date','2027-01-01'); g.click('#go'); res('future expense rejected',g.evaluate('S.items.length')==3 and 'not come' in g.inner_text('#err'))
    g.click('#cancel'); n=g.evaluate("load('date,type,category,amount,currency,note\\n2027-01-01,expense,Food,5,INR,x')"); res('future CSV row rejected','Imported 0' in n,n)
    g.reload(); res('reload keeps screen',g.is_visible('#s-calendar'))
    g=page(w=320); add(g,'999999999999'); res('huge amount home 320px',W(g)<=320,W(g)); g.click('[data-go=calendar]'); res('huge amount calendar 320px',W(g)<=320,W(g))
    g.click('[data-go=profile]'); g.fill('#name','x'*30); g.click('[data-go=home]'); res('long name fits',W(g)<=320,W(g))
    g=page(); [add(g,'1',str(i)) for i in range(8)]; g.evaluate('scrollTo(0,9999)'); g.wait_for_timeout(300)
    res('plus does not cover last Delete',g.evaluate("(()=>{const b=[...document.querySelectorAll('#list .del')].pop().getBoundingClientRect();return document.elementFromPoint(b.x+b.width/2,b.y+b.height/2).className==='del'})()"))
    g=page(w=700,h=340); g.click('#fab'); g.click('#cancel'); res('sheet usable in landscape',not g.is_visible('#amt'))
    g=page(); g.click('#fab'); g.select_option('#cat',''); g.fill('#newcat','Trip'); g.evaluate('redraw()'); res('new category typing survives refresh',g.is_visible('#newcat'))
    g=page(); g.click('#fab'); g.select_option('#cat','Bills'); g.evaluate('redraw()'); res('chosen category survives refresh',g.input_value('#cat')=='Bills')
    g=page(); add(g,'5'); g.click('[data-go=insights]'); g.click('#cats li'); g.click('#drill >> text=Edit'); g.fill('#amt','9'); g.click('#go'); res('edit from activity','9.00' in g.inner_text('#drill'))
    g=page(); g.click('[data-go=profile]'); g.click('#motion'); g.reload(); res('animations off persists',g.evaluate("document.documentElement.classList.contains('still')"))
    g=page(); g.click('#fab'); g.select_option('#cat',''); g.fill('#newcat','Pets'); g.fill('#newcol','#ff0000'); g.click('#addcat'); g.select_option('#cat',''); g.fill('#newcat','pets'); g.click('#addcat'); res('duplicate name keeps colour',g.evaluate("S.style.Pets.color")=='#ff0000')
    g=page(); add(g,'5'); g.click('[data-go=insights]'); g.select_option('#range','custom'); g.fill('#from','2026-12-31'); g.fill('#to','2026-12-01'); res('reversed date range works','5.00' in g.inner_text('#compare'))
    print('errors',errs)
