from pathlib import Path
APP=str(Path(__file__).resolve().parent.parent/'jarful.html')
import helpers
import json
from playwright.sync_api import sync_playwright
MOCK="""window.claude={use:async n=>n==='user'?{id:async()=>'u1'}:n==='db'?{collection:()=>({
get:async()=>({metadata:{fromCache:false},docs:Object.entries(await dbAll()).map(([id,v])=>({id,data:()=>v}))}),
doc:k=>({get:async()=>({exists:k in await dbAll()}),set:v=>dbSet(k,v,false),update:v=>dbSet(k,v,true)})})}:null};"""
store={}
def put(k,v,merge):
    if merge: store[k]['r'].update(v['r'])
    else: store[k]=v
old={'items':[{'id':1798000000000,'type':'out','amt':40,'cat':'Food','date':'2026-12-20','memo':'old'}],'budget':'900','period':'month','cur':'INR','custom':{'out':['Pets'],'in':[]},'limits':{},'style':{},'hidden':{'out':[],'in':[]}}
store.update({'settings':{'json':json.dumps({k:v for k,v in old.items() if k!='items'})},'m2026-12':{'json':json.dumps(old['items'])}})
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)))
    g.expose_function('dbAll',lambda:store); g.expose_function('dbSet',put); g.add_init_script(MOCK)
    g.route('http://t/',lambda r:r.fulfill(path=APP,content_type='text/html'))
    g.goto('http://t/'); g.wait_for_function("document.getElementById('sync').textContent.startsWith('Saved')")
    assert g.locator('#list li .del').count()==1 and g.input_value('#budget')=='900' and g.locator('#cat option[value=Pets]').count()==1
    assert 'prefs' in store and any(k.startswith('e20') for k in store)
    print('PASS migration',errs); b.close()
