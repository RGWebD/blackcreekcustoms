import asyncio,sys
from playwright.async_api import async_playwright
BASE=sys.argv[1];TAG=sys.argv[2]
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in [(1440,900),(390,844)]:
      ctx=await b.new_context(viewport={'width':w,'height':h});page=await ctx.new_page()
      await page.goto(BASE,wait_until='load');
      for i,t in enumerate([2300,700,700]):
        await page.wait_for_timeout(t);await page.screenshot(path=f'/workspace/lead6/qa/shots/{TAG}_peel{i}_{w}.png')
      await ctx.close()
    await b.close()
asyncio.run(run())
