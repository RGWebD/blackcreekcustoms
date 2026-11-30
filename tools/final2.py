import asyncio
from playwright.async_api import async_playwright
B='https://rgwebd.github.io/blackcreekcustoms/';O='/workspace/lead6/qa/shots/final_'
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=await b.new_context(viewport={'width':1440,'height':900});pg=await c.new_page()
    await pg.goto(B,wait_until='load');await pg.wait_for_timeout(2500)
    await pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    H=await pg.evaluate('document.documentElement.scrollHeight');y=0
    while y<H: await pg.evaluate(f'scrollTo(0,{y})');await pg.wait_for_timeout(90);y+=500
    await pg.evaluate('document.querySelector(".swboard").scrollIntoView({block:"center",behavior:"instant"})');await pg.wait_for_timeout(500)
    await pg.click('.swtabs button:nth-child(4)');await pg.wait_for_timeout(1300);await pg.screenshot(path=O+'swatch2_1440.png')
    await b.close()
asyncio.run(run())
