"""Brand assets for Black Creek Customs: vector redraw of their real BC Customs mark + lockups, favicons, sheet."""
import json,os,io,cairosvg
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from PIL import Image,ImageDraw,ImageFont
B='/workspace/lead6/site-src/brand';F='/workspace/lead6/fonts'
T=json.load(open(f'{B}/_trace.json'));W,H=T['W'],T['H'];P=T['paths']
INK='#0C0C0D';YEL='#FDED2A';WHT='#FFFFFF';PAPER='#F4F1EA';CYAN='#00AEEF';MAG='#E6007E';ASPH='#1A1B1E';STEEL='#8A8F98'
def mark_g(cols=(INK,YEL,WHT)):
  if cols=='white': return f'<g fill="#fff">{P["yel"]}{P["wht"]}</g>'
  if cols=='ink': return f'<g fill="{INK}">{P["yel"]}{P["wht"]}</g>'
  if cols=='knock':  # one-colour: ink silhouette with yellow/white as knock-outs not possible simply -> two-tone
    return f'<g fill="{INK}">{P["sil"]}</g><g fill="#fff">{P["yel"]}{P["wht"]}</g>'
  return f'<g fill="{cols[0]}">{P["sil"]}</g><g fill="{cols[1]}">{P["yel"]}</g><g fill="{cols[2]}">{P["wht"]}</g>'
def text_path(txt,font,size,x,y,skew=0.0,track=0):
  f=TTFont(font);gs=f.getGlyphSet();cmap=f.getBestCmap();upm=f['head'].unitsPerEm;sc=size/upm
  d=[];cx=x
  for ch in txt:
    gn=cmap.get(ord(ch));
    if gn is None: continue
    pen=SVGPathPen(gs);tp=TransformPen(pen,(sc,0,-skew*sc,-sc,cx,y));gs[gn].draw(tp);d.append(pen.getCommands())
    cx+=gs[gn].width*sc+track
  return ' '.join(d),cx-x-track
def svgdoc(w,h,inner,bg=None):
  b=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
  return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{b}{inner}</svg>'
def save(name,svg,pngw=None):
  open(f'{B}/{name}.svg','w').write(svg)
  if pngw: cairosvg.svg2png(bytestring=svg.encode(),write_to=f'{B}/{name}-{pngw}.png',output_width=pngw)
# mark only
for nm,c in [('mark',(INK,YEL,WHT)),('mark-white','white'),('mark-ink','ink'),('mark-twotone','knock')]:
  save(nm,svgdoc(W,H,mark_g(c)),1024 if nm=='mark' else None)
# horizontal lockup: mark height 200 → scale
def lockup(dark_bg=True,stacked=False):
  tc=WHT if dark_bg else INK;sub=YEL if dark_bg else INK
  ms=200/H;mw=W*ms
  if not stacked:
    d1,w1=text_path('BLACK CREEK',f'{F}/SairaCondensed-Black.ttf',96,0,0,skew=0.18,track=2)
    d2,w2=text_path('CUSTOMS',f'{F}/SairaStencilOne-Regular.ttf',70,0,0,skew=0.18,track=10)
    d3,w3=text_path('WRAPS · SIGNS · SHIRTS',f'{F}/SairaCondensed-Bold.ttf',26,0,0,skew=0.18,track=5)
    tx=mw+28;wt=max(w1,w2+0,w3)
    inner=f'<g transform="translate(0,0) scale({ms})">{mark_g((INK,YEL,WHT))}</g>'
    inner+=f'<path d="{d1}" fill="{tc}" transform="translate({tx},96)"/>'
    inner+=f'<path d="{d2}" fill="{sub}" transform="translate({tx+4},160)"/>'
    inner+=f'<rect x="{tx+w2+18}" y="128" width="{max(10,wt-w2-14)}" height="8" fill="{sub}" transform="skewX(-10)" transform-origin="{tx} 132"/>'
    inner+=f'<path d="{d3}" fill="{tc}" opacity=".72" transform="translate({tx+2},196)"/>'
    return svgdoc(int(tx+wt+8),200,inner)
  else:
    ms=300/H;mw=W*ms
    d1,w1=text_path('BLACK CREEK CUSTOMS',f'{F}/SairaCondensed-Black.ttf',64,0,0,skew=0.18,track=2)
    tw=max(mw,w1)+20
    inner=f'<g transform="translate({(tw-mw)/2},0) scale({ms})">{mark_g((INK,YEL,WHT))}</g><path d="{d1}" fill="{tc}" transform="translate({(tw-w1)/2},372)"/>'
    return svgdoc(int(tw),390,inner)
for nm,dk,st in [('logo-horizontal-light',True,False),('logo-horizontal-dark',False,False),('logo-stacked-light',True,True),('logo-stacked-dark',False,True)]:
  save(nm,lockup(dk,st),1200)
# favicons: mark on ink rounded square
def fav(sz,pad=0.06):
  s=512;ms=(s*(1-2*pad))/max(W,H);mw,mh=W*ms,H*ms
  inner=f'<rect width="{s}" height="{s}" rx="{s*0.18}" fill="{INK}"/><g transform="translate({(s-mw)/2},{(s-mh)/2}) scale({ms})">{mark_g((INK,YEL,WHT))}</g>'
  return svgdoc(s,s,inner)
fs=fav(512);open(f'{B}/favicon.svg','w').write(fs)
for z in (16,32,48,180,192,512): cairosvg.svg2png(bytestring=fs.encode(),write_to=f'{B}/favicon-{z}.png',output_width=z,output_height=z)
Image.open(f'{B}/favicon-48.png').save(f'{B}/favicon.ico',sizes=[(16,16),(32,32),(48,48)])
# presentation sheet
def png(svg,w):
  return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(),output_width=w))).convert('RGBA')
S=Image.new('RGB',(2400,1500),PAPER);d=ImageDraw.Draw(S)
fb=ImageFont.truetype(f'{F}/SairaCondensed-Black.ttf',64);fm=ImageFont.truetype(f'{F}/JetBrainsMono[wght].ttf',22);fs2=ImageFont.truetype(f'{F}/SairaCondensed-Bold.ttf',30)
d.rectangle([0,0,2400,120],fill=INK);d.text((60,22),'BLACK CREEK CUSTOMS — BRAND SHEET',font=fb,fill=YEL)
d.text((1500,48),'Vector redraw of their own BC Customs mark · RGWebD design preview',font=fm,fill='#cfcfcf')
# panels
d.rectangle([60,170,1180,820],fill=ASPH);S.paste(m:=png(open(f'{B}/mark.svg').read(),760),(240,210),m)
d.text((80,780),'PRIMARY MARK · full colour (sticker outline works on any background)',font=fm,fill='#ddd')
d.rectangle([1220,170,2340,480],fill=INK);L=png(open(f'{B}/logo-horizontal-light.svg').read(),1000);S.paste(L,(1280,205),L)
d.text((1240,140+312),'HORIZONTAL · on dark',font=fm,fill='#bbb')
d.rectangle([1220,510,2340,820],fill='#ffffff');L=png(open(f'{B}/logo-horizontal-dark.svg').read(),1000);S.paste(L,(1280,540),L)
d.text((1240,792),'HORIZONTAL · on light',font=fm,fill='#444')
# one colour + favicons
d.rectangle([60,860,560,1180],fill=YEL);m=png(open(f'{B}/mark-ink.svg').read(),380);S.paste(m,(120,890),m);d.text((80,1145),'ONE-COLOUR INK',font=fm,fill=INK)
d.rectangle([600,860,1100,1180],fill=CYAN);m=png(open(f'{B}/mark-white.svg').read(),380);S.paste(m,(660,890),m);d.text((620,1145),'ONE-COLOUR WHITE',font=fm,fill='#fff')
x=1150
for z in (180,64,32,16):
  f=Image.open(f'{B}/favicon-512.png').resize((z,z),Image.LANCZOS);S.paste(f,(x,1000-z//2+20),f);x+=z+40
d.text((1150,1145),'FAVICONS 180 / 64 / 32 / 16',font=fm,fill=INK)
# palette
cols=[('INK','#0C0C0D'),('ASPHALT','#1A1B1E'),('BC YELLOW','#FDED2A'),('PAPER','#F4F1EA'),('PROCESS CYAN','#00AEEF'),('PROCESS MAGENTA','#E6007E'),('STEEL','#8A8F98')]
x=60
for n,c in cols:
  d.rectangle([x,1230,x+300,1380],fill=c,outline='#00000033');d.text((x,1392),n,font=fs2,fill=INK);d.text((x,1430),c,font=fm,fill='#333');x+=325
d.text((1660,880),'TYPE',font=fs2,fill=INK)
d.text((1660,920),'Saira Condensed Black — headlines',font=ImageFont.truetype(f'{F}/SairaCondensed-Black.ttf',40),fill=INK)
d.text((1660,975),'SAIRA STENCIL — ACCENTS',font=ImageFont.truetype(f'{F}/SairaStencilOne-Regular.ttf',40),fill=INK)
d.text((1660,1030),'JetBrains Mono — spec labels',font=ImageFont.truetype(f'{F}/JetBrainsMono[wght].ttf',30),fill=INK)
d.text((1660,1080),'Barlow — body copy (web)',font=fs2,fill=INK)
S.save(f'{B}/brand-sheet.png');S.save('/workspace/lead6/brand-sheet.png')
print('ok')
