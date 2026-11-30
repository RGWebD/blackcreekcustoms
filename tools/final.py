import asyncio
from playwright.async_api import async_playwright
B='https://rgwebd.github.io/blackcreekcustoms/';O='/workspace/lead6/qa/shots/final_'
async def scrollall(pg):
  H=await pg.evaluate('document.documentElement.scrollHeight');y=0
  while y<H: await pg.evaluate(f'scrollTo(0,{y})');await pg.wait_for_timeout(90);y+=500
  await pg.wait_for_timeout(1000)
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=await b.new_context(viewport={'width':1440,'height':900});pg=await c.new_page()
    await pg.goto(B,wait_until='load');await pg.wait_for_timeout(3250);await pg.screenshot(path=O+'peel_mid_1440.png')
    await pg.wait_for_timeout(3000);await pg.screenshot(path=O+'home_hero_1440.png')
    await scrollall(pg)
    await pg.evaluate('document.querySelector(".swboard").scrollIntoView({block:"center"})');await pg.wait_for_timeout(300)
    await pg.click('.swtabs button:nth-child(4)');await pg.wait_for_timeout(1200);await pg.screenshot(path=O+'swatch_1440.png')
    await pg.goto(B+'services.html',wait_until='load');await pg.wait_for_timeout(1500);await scrollall(pg)
    await pg.evaluate('document.querySelector("#process").scrollIntoView({block:"start"})');await pg.wait_for_timeout(1200);await pg.screenshot(path=O+'squeegee_1440.png')
    await pg.goto(B+'about.html',wait_until='domcontentloaded');await pg.wait_for_timeout(1500);await scrollall(pg)
    await pg.evaluate('document.querySelector("#visit").scrollIntoView({block:"start"})');await pg.wait_for_timeout(3000);await pg.screenshot(path=O+'visit_1440.png')
    m=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);q=await m.new_page()
    await q.goto(B,wait_until='load');await q.wait_for_timeout(6000);await q.screenshot(path=O+'home_hero_390.png')
    await scrollall(q);await q.evaluate('scrollTo(0,0)');await q.wait_for_timeout(600);await q.screenshot(path=O+'home_390_full.png',full_page=True)
    await b.close()
asyncio.run(run())
