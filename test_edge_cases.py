from pathlib import Path
APP=str(Path(__file__).resolve().parent.parent/'jarful.html')
import helpers
from playwright.sync_api import sync_playwright
MOCK="""window.claude={use:async n=>n==='user'?{id:async()=>'u1'}:n==='db'?{collection:()=>({
get:async()=>({metadata:{fromCache:false},docs:Object.entries(await dbAll()).map(([id,v])=>({id,data:()=>v}))}),
doc:k=>({get:async()=>({exists:k in await dbAll()}),set:v=>dbSet(k,v,false),update:v=>dbSet(k,v,true)})})}:null};"""
store={}
def put(k,v,merge):
    if merge: store[k]['r'].update(v['r'])
    else: store[k]=v

fail=[False]
def dbset(k,v,m):
    if fail[0]: raise Exception('offline')
    put(k,v,m)
def res(n,ok,info=''): print(('PASS' if ok else 'FAIL'),n,info)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(ctx=None,mock=False,w=390):
        ctx=ctx or b.new_context(viewport={'width':w,'height':800}); g=ctx.new_page()
        g.on('pageerror',lambda e:errs.append(str(e)))
        g.on('console',lambda m:m.type=='error' and errs.append(m.text))
        if mock: g.expose_function('dbAll',lambda:store); g.expose_function('dbSet',dbset); g.add_init_script(MOCK)
        g.route('http://t/',lambda r:r.fulfill(path=APP,content_type='text/html'))
        g.goto('http://t/'); g.wait_for_timeout(400); return g
    def add(g,a,memo=''): g.fill('#amt',a); g.fill('#memo',memo); g.click('#go'); g.wait_for_timeout(200)
    n=lambda g:g.locator('#list li .del').count()
    g=page(); g.click('#go'); res('empty amount blocked',n(g)==0)
    g.fill('#amt','-5'); g.click('#go'); res('negative blocked',n(g)==0)
    g.fill('#amt','10'); g.dblclick('#go'); res('double click adds once',n(g)==1)
    add(g,'0.1'); add(g,'0.2'); res('decimals',  '10.30' in g.inner_text('#left'))
    add(g,'1','é 🎉 <b>x</b>'); res('emoji/html shown as text','<b>x</b>' in g.inner_text('#list'))
    add(g,'1','x'*60); w=g.evaluate('document.body.scrollWidth'); res('long note fits phone',w<=390,w)
    g=page(w=320); add(g,'999999999999'); w=g.evaluate('document.body.scrollWidth'); res('huge amount fits 320px',w<=320,w)
    for name in ['constructor','__proto__']:
        g=page(); g.select_option('#bcat',''); g.fill('#bname',name); g.fill('#bamt','100'); g.click('#bform button'); g.reload(); g.wait_for_timeout(300)
        res(f'budget for category named {name} persists',name in g.inner_text('#budgets'))
    c=b.new_context(); x=page(c); y=page(c); add(x,'1'); add(y,'2'); x.reload(); x.wait_for_timeout(300); res('two tabs keep both entries',n(x)==2,n(x))
    store.clear(); a=page(mock=True); add(a,'11'); d=page(mock=True); a.click('#list >> text=Delete'); a.click('#list >> text=Tap to confirm'); a.wait_for_timeout(300)
    add(d,'22'); e=page(mock=True); res('stale device does not restore a deleted entry',n(e)==1,n(e))
    store.clear(); a=page(mock=True); add(a,'11'); d=page(mock=True); add(a,'22'); add(d,'33'); e=page(mock=True); res('two devices keep all entries',n(e)==3,n(e))
    store.clear(); a=page(mock=True); add(a,'11'); fail[0]=True; a.click('#list >> text=Delete'); a.click('#list >> text=Tap to confirm'); a.wait_for_timeout(300); fail[0]=False; a.reload(); a.wait_for_timeout(500); res('offline delete stays deleted after reopen',n(a)==0,n(a))
    print('errors',errs)
