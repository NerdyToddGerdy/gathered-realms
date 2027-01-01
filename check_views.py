# Usage: python3 check_views.py path/to/gathered-realms   (needs: pip install playwright; playwright install chromium)
# Prints ERR lines on page errors. Every "bad" count should be 0, and "ov" should equal the window width.
from playwright.sync_api import sync_playwright as P
import sys,pathlib,tempfile
U=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve().as_uri()+'/'
OUT=tempfile.mkdtemp(prefix='realms-');print('screenshots in',OUT)
# note where each name is drawn on the map, then count names that overlap each other, a control or the window's edge
DRAWN="""{const P=CanvasRenderingContext2D.prototype,f=P.fillText,r=P.fillRect;window.names=[];
P.fillRect=function(x,y,w){if(this.canvas.id==='map'&&!x&&!y&&w===innerWidth)names.length=0;return r.apply(this,arguments)};
P.fillText=function(t,x,y){if(this.canvas.id==='map'&&!/^[✓ \\d–,]+$/.test(t)){const w=this.measureText(t).width/2,h=parseFloat(this.font.match(/([\\d.]+)px/)[1])/2;names.push([x-w,y-h,x+w,y+h])}return f.apply(this,arguments)}}"""
CLASH="""()=>{const hit=(a,b)=>a[0]<b[2]&&a[2]>b[0]&&a[1]<b[3]&&a[3]>b[1];
const ui=[...document.querySelectorAll('#brand,#listBtn,#ctl>*,#zoom,#scale,#hint,#clr,#mini,#panel')].map(e=>e.getBoundingClientRect()).filter(b=>b.width).map(b=>[b.left,b.top,b.right,b.bottom]);
return{n:names.length,bad:names.filter((a,i)=>a[0]<0||a[1]<0||a[2]>innerWidth||a[3]>innerHeight||names.slice(i+1).some(b=>hit(a,b))||ui.some(u=>hit(a,u))).length}}"""
with P() as p:
    b=p.chromium.launch()
    for w,h in((360,760),(390,844),(1280,800)):
        c=b.new_context(viewport={'width':w,'height':h});c.add_init_script(DRAWN);g=c.new_page();g.on('pageerror',lambda e:print('ERR',w,e))
        def shot(n):g.wait_for_timeout(450);g.screenshot(path=f'{OUT}/{n}{w}.png')
        info=lambda:g.evaluate("()=>({gm:document.querySelectorAll('.gm').length,src:document.querySelectorAll('.src').length,thr:/Threads/.test(body.innerText),lev:/[Ll]evel|Tier/.test(body.innerText),jobs:document.querySelectorAll('.jobgo').length,ov:document.documentElement.scrollWidth})")
        g.goto(U+'gm.html#halfstead');print('opens in GM view',g.input_value('#vw')=='1',g.locator('.src').count());g.select_option('#vw','');shot('a');print(w,'player',info())
        g.select_option('#vw','1');g.select_option('#pl','3');shot('b');print('gm3',info())
        g.select_option('#lv','5');print('gm3 deadly',info(),g.locator('.jobs').count(),g.inner_text('#body')[-420:-180].replace('\n',' '))
        g.select_option('#lv','2');g.evaluate("jobs.scrollIntoView()");shot('c')
        g.locator('.ck').first.click();g.click('#listBtn');print(g.inner_text('#cnt'),g.locator('#bk').count());shot('e')
        g.select_option('#vw','');print(g.inner_text('#cnt'),g.locator('#bk').count(),'pl hidden',g.locator('#pl').is_hidden())
        g.goto(U+'index.html#halfstead');shot('d');print('players',info(),g.locator('#vw,#pl,#cpBtn').count(),'done',g.locator('.done').count(),g.input_value('#lv'))
        # names on the map, from the opening zoom in to close up and out to the whole world
        g.goto(U+'index.html');g.reload();g.wait_for_timeout(600);seen=[]
        for z in['#zin']*3+['#zout']*10:
            seen.append(g.evaluate(CLASH));g.click(z);g.wait_for_timeout(120)
        print(w,'names drawn',sum(x['n'] for x in seen),'bad',sum(x['bad'] for x in seen))
        # campaigns: open each one, finish its first stop, and check the lists, the map button and the reload
        g.goto(U+'gm.html');g.click('#cpBtn');ids=g.evaluate("[...document.querySelectorAll('[data-camp]')].map(x=>x.dataset.camp)");bad=0
        for i in ids:
            g.click(f'[data-camp={i}]');n=g.locator('.job').count();first=g.locator('.ck').first
            if first.get_attribute('aria-checked')=='false':first.click()
            if n<3 or not g.locator('.job.done').count() or g.locator('.next').count()<1 or g.evaluate("/undefined|NaN|null/.test(body.innerText)"):bad+=1
            if i=='sg':shot('f')
            g.click('[data-camps]')
        g.click('[data-camp=dp]')
        while g.locator('.ck[aria-checked=false]').count():g.locator('.ck[aria-checked=false]').first.click()
        g.click('[data-camps]');fin=g.inner_text('#body');g.click('#x');g.reload();g.wait_for_timeout(300);kept=g.inner_text('#clr');shot('g');g.click('#clr')
        print('campaigns',len(ids),'bad',bad,'finished group','Finished\n' in fin,kept,'hidden',g.locator('#clr').is_hidden(),'ov',info()['ov'])
        for f in('gm.html','index.html'):
            for v in(('1','') if f[0]=='g' else ('',)):
                g.goto(U+f);
                if f[0]=='g':g.select_option('#vw',v)
                if v:g.select_option('#pl','')
                g.select_option('#lv','');g.click('#listBtn')
                ids=g.evaluate("[...document.querySelectorAll('#rows button')].map(x=>x.dataset.go)");bad=0
                for i in ids:
                    g.evaluate("i=>{location.hash=i}",i);g.wait_for_timeout(4)
                    if g.evaluate("/undefined|NaN|null/.test(body.innerText)"):bad+=1
                g.evaluate("map.focus()")
                for k in('ArrowUp','ArrowLeft'):g.keyboard.press(k)
                print(f,v,len(ids),'bad',bad,'gm blocks now',g.locator('.gm').count(),g.inner_text('#body')[:150].replace('\n',' '))
    b.close()
