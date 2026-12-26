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
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def device():
        g=b.new_context().new_page(); g.on('pageerror',lambda e:errs.append(str(e)))
        g.expose_function('dbAll',lambda:store); g.expose_function('dbSet',put); g.add_init_script(MOCK)
        g.route('http://t/',lambda r:r.fulfill(path=APP,content_type='text/html'))
        g.goto('http://t/'); g.wait_for_function("document.getElementById('sync').textContent.startsWith('Saved')"); return g
    a=device(); a.fill('#budget','1000'); a.fill('#amt','250'); a.click('#go'); a.wait_for_timeout(500)
    c=device(); assert c.locator('#list li').count()==1 and '750' in c.inner_text('#left')
    c.click('#list >> text=Delete'); c.click('#list >> text=Tap to confirm'); c.wait_for_timeout(500)
    a.reload(); a.wait_for_function("document.getElementById('sync').textContent.startsWith('Saved')"); assert 'No entries' in a.inner_text('#list')
    print('PASS',errs); b.close()
