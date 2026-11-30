import asyncio, json, sys, re
from playwright.async_api import async_playwright
BASE = sys.argv[1]; TAG = sys.argv[2] if len(sys.argv) > 2 else 'q1'
OUT = '/workspace/lead6/qa/shots'
PAGES = ['index.html','services.html','work.html','reviews.html','about.html','faq.html','contact.html','404.html','nope.html']
async def run():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        report = []
        for w, h in [(1440, 900), (390, 844)]:
            for rm in ['no-preference', 'reduce']:
                ctx = await b.new_context(viewport={'width': w, 'height': h}, reduced_motion=rm)
                for pg in PAGES:
                    page = await ctx.new_page(); errs = []
                    page.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'maps' not in m.text.lower() and 'google' not in m.text.lower() else None)
                    page.on('pageerror', lambda e: errs.append(str(e)))
                    await page.goto(BASE + pg, wait_until='domcontentloaded', timeout=60000)
                    await page.wait_for_timeout(3000 if pg=='index.html' else 1500)
                    H = await page.evaluate('document.documentElement.scrollHeight'); y = 0
                    while y < H:
                        await page.evaluate(f'window.scrollTo(0,{y})'); await page.wait_for_timeout(110); y += 500
                    await page.wait_for_timeout(2600)
                    r = await page.evaluate(r'''() => {
                      const o = document.documentElement.scrollWidth - window.innerWidth;
                      const imgs=[...document.images]; const broken = imgs.filter(i=>i.getAttribute('src') && i.complete && i.naturalWidth===0).map(i=>i.src);
                      const srcs = imgs.map(i=>i.getAttribute('src')).filter(s=>s && s.startsWith('img/'));
                      const dup = srcs.filter((s,i)=>srcs.indexOf(s)!==i);
                      const hidden=[...document.querySelectorAll('.rv,.split .w>span,.htitle span')].filter(e=>parseFloat(getComputedStyle(e).opacity)<0.99).length;
                      const counters=[...document.querySelectorAll('[data-count]')].map(e=>[e.textContent, (+e.dataset.count).toFixed(e.dataset.dec|0)]);
                      let ld=[];for(const s of document.querySelectorAll('script[type="application/ld+json"]')){try{const j=JSON.parse(s.textContent);ld.push([].concat(j['@type']).join('+'))}catch(e){ld.push('INVALID')}}
                      const txt=document.body.innerText; const ph=/\{[A-Z_]+\}/.test(txt);
                      const peel=document.querySelector('[data-peel]'); const peelState=peel?peel.classList.contains('revealed'):null;
                      const st=[...document.querySelectorAll('.status b')].map(b=>b.textContent); const stBad=st.some(t=>/Checking/.test(t));
                      const offBtns=[...document.querySelectorAll('.btn')].filter(b=>{const r=b.getBoundingClientRect();return r.width>0 && (r.right>innerWidth+1)}).length;
                      return {overflow:o, broken, dup, hidden, counters, ld, ph, peelState, stBad, offBtns, h:document.documentElement.scrollHeight};
                    }''')
                    if w == 390 and rm == 'no-preference' and pg == 'index.html':
                        await page.evaluate('window.scrollTo(0,0)'); await page.wait_for_timeout(300)
                        await page.click('.burger'); await page.wait_for_timeout(500)
                        r['menu_open'] = await page.evaluate('getComputedStyle(document.querySelector(".mmenu")).visibility')
                        await page.screenshot(path=f'{OUT}/{TAG}_menu_390.png')
                        await page.click('.burger'); await page.wait_for_timeout(400)
                    if pg=='index.html' and rm=='no-preference':
                        # swatch interaction
                        await page.evaluate('document.querySelector(".swboard").scrollIntoView({block:"center"})'); await page.wait_for_timeout(400)
                        await page.click('.swtabs button:nth-child(4)'); await page.wait_for_timeout(900)
                        r['swatch'] = await page.evaluate('[...document.querySelectorAll(".swstage figure")].findIndex(f=>f.classList.contains("on"))')
                    if pg=='work.html' and rm=='no-preference':
                        await page.click('.filters button[data-f=boats]'); await page.wait_for_timeout(300)
                        vis = await page.evaluate('[...document.querySelectorAll(".gi")].filter(g=>!g.hidden).length')
                        await page.click('.gi:not([hidden])'); await page.wait_for_timeout(700)
                        lbok = await page.evaluate('document.querySelector(".tlb").classList.contains("open") && document.querySelector(".tlb img").naturalWidth>0')
                        await page.keyboard.press('Escape'); r['gal']=(vis,lbok)
                    if pg=='contact.html' and rm=='no-preference':
                        await page.fill('input[name=fname]','Test'); await page.check('input[value="Boat wrap or lettering"]',force=True)
                        r['form'] = await page.evaluate('document.querySelector("#f-sms").href.includes("Boat%20wrap") && document.querySelector("#f-mail").href.startsWith("mailto:art@")')
                    r.update(page=pg, w=w, rm=rm, errs=errs); report.append(r)
                    if rm == 'no-preference' and pg!='nope.html':
                        await page.evaluate('window.scrollTo(0,0)'); await page.wait_for_timeout(500)
                        await page.screenshot(path=f'{OUT}/{TAG}_{pg[:-5]}_{w}_full.png', full_page=True)
                    await page.close()
                await ctx.close()
        await b.close()
        bad = 0
        for r in report:
            issues = []
            if r['overflow'] > 0: issues.append(f"overflow {r['overflow']}")
            if r['broken']: issues.append(f"broken {r['broken']}")
            if r['dup']: issues.append(f"dup {r['dup']}")
            if r['hidden']: issues.append(f"hidden {r['hidden']}")
            if any(a != b for a, b in r['counters']): issues.append(f"counters {r['counters']}")
            if 'INVALID' in r['ld']: issues.append('ld invalid')
            if r['ph']: issues.append('placeholder leak')
            if r['stBad']: issues.append('status not set')
            if r['offBtns']: issues.append(f"btn offscreen {r['offBtns']}")
            if r['peelState'] is False: issues.append('peel not revealed')
            if r['errs']: issues.append(f"errs {r['errs'][:3]}")
            if 'menu_open' in r and r['menu_open'] != 'visible': issues.append('menu fail')
            if 'swatch' in r and r['swatch'] != 3: issues.append(f"swatch {r['swatch']}")
            if 'gal' in r and not (r['gal'][0]==4 and r['gal'][1]): issues.append(f"gal {r['gal']}")
            if 'form' in r and not r['form']: issues.append('form fail')
            bad += bool(issues)
            print(f"{r['page']:14} {r['w']} {r['rm']:13} h={r['h']:6} ld={r['ld']} {'OK' if not issues else issues}")
        print('ISSUES' if bad else 'ALL CLEAN')
asyncio.run(run())
