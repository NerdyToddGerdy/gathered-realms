# Usage: python3 check_views.py path/to/gathered-realms   (needs: pip install playwright; playwright install chromium)
# Prints ERR lines on page errors. Every "bad" count should be 0, and "ov" should equal the window width.
from playwright.sync_api import sync_playwright as P
import sys,pathlib,tempfile
U=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve().as_uri()+'/'
OUT=tempfile.mkdtemp(prefix='realms-');print('screenshots in',OUT)
with P() as p:
    b=p.chromium.launch()
    for w,h in((360,760),(390,844),(1280,800)):
        c=b.new_context(viewport={'width':w,'height':h});g=c.new_page();g.on('pageerror',lambda e:print('ERR',w,e))
        def shot(n):g.wait_for_timeout(450);g.screenshot(path=f'{OUT}/{n}{w}.png')
        info=lambda:g.evaluate("()=>({gm:document.querySelectorAll('.gm').length,src:document.querySelectorAll('.src').length,thr:/Threads/.test(body.innerText),lev:/[Ll]evel|Tier/.test(body.innerText),jobs:document.querySelectorAll('.jobgo').length,ov:document.documentElement.scrollWidth})")
        g.goto(U+'gm.html#halfstead');print('opens in GM view',g.input_value('#vw')=='1',g.locator('.src').count());g.select_option('#vw','');shot('a');print(w,'player',info())
        g.select_option('#vw','1');g.select_option('#pl','3');shot('b');print('gm3',info())
        g.select_option('#lv','5');print('gm3 deadly',info(),g.locator('.jobs').count(),g.inner_text('#body')[-420:-180].replace('\n',' '))
        g.select_option('#lv','2');g.evaluate("jobs.scrollIntoView()");shot('c')
        g.locator('.ck').first.click();g.click('#listBtn');print(g.inner_text('#cnt'),g.locator('#bk').count());shot('e')
        g.select_option('#vw','');print(g.inner_text('#cnt'),g.locator('#bk').count(),'pl hidden',g.locator('#pl').is_hidden())
        g.goto(U+'index.html#halfstead');shot('d');print('players',info(),g.locator('#vw,#pl,#cpBtn').count(),'done',g.locator('.done').count(),g.input_value('#lv'))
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
