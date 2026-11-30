import asyncio,sys
from playwright.async_api import async_playwright
BASE=sys.argv[1];TAG=sys.argv[2];PAGES=sys.argv[3].split(',');OUT='/workspace/lead6/qa/shots'
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in [(1440,900),(390,844)]:
      ctx=await b.new_context(viewport={'width':w,'height':h})
      for pg in PAGES:
        page=await ctx.new_page();errs=[]
        page.on('console',lambda m: errs.append(m.text) if m.type=='error' else None);page.on('pageerror',lambda e: errs.append(str(e)))
        await page.goto(BASE+pg,wait_until='domcontentloaded',timeout=60000);await page.wait_for_timeout(1200)
        if pg=='index.html': await page.screenshot(path=f'{OUT}/{TAG}_hero_early_{w}.png'); await page.wait_for_timeout(3800); await page.screenshot(path=f'{OUT}/{TAG}_hero_{w}.png')
        H=await page.evaluate('document.documentElement.scrollHeight');y=0
        while y<H: await page.evaluate(f'scrollTo(0,{y})');await page.wait_for_timeout(110);y+=500
        await page.wait_for_timeout(1500)
        await page.screenshot(path=f'{OUT}/{TAG}_{pg[:-5]}_{w}_full.png',full_page=True)
        print(pg,w,'errs',errs[:3])
        await page.close()
      await ctx.close()
    await b.close()
asyncio.run(run())
