import vtracer,re,json,numpy as np
from PIL import Image
from scipy import ndimage as ndi
src=Image.open('/workspace/lead6/wb/logo_a.png').convert('RGBA')
A=np.array(src).astype(int)
yel=(A[...,3]>200)&(A[...,0]>150)&(A[...,2]<140)
print('yellow mean',A[yel][:,:3].mean(0).round())
S=6
big=src.resize((src.width*S,src.height*S),Image.LANCZOS)
a=np.array(big).astype(int)
r,g,b,al=a[...,0],a[...,1],a[...,2],a[...,3]
def disk(n):
  y,x=np.ogrid[-n:n+1,-n:n+1];return x*x+y*y<=n*n
def clean(m,o=5,c=5,minarea=1500,fill=False):
  m=ndi.binary_opening(m,disk(o));m=ndi.binary_closing(m,disk(c))
  lab,n=ndi.label(m);sz=ndi.sum(m,lab,range(1,n+1))
  keep=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>=minarea])
  if fill: keep=ndi.binary_fill_holes(keep)
  # remove tiny holes
  holes=ndi.binary_fill_holes(keep)&~keep
  hl,hn=ndi.label(holes);hs=ndi.sum(holes,hl,range(1,hn+1))
  small=np.isin(hl,[i+1 for i,s in enumerate(hs) if s<1200])
  return keep|small
masks={
 'sil': clean(al>128,o=7,c=4,fill=True),
 'yel': clean((al>110)&(r>150)&(g>130)&(b<140)&(r-b>70),o=4,c=4),
 'wht': clean((al>110)&(r>175)&(g>175)&(b>175),o=3,c=3,minarea=600),
}
paths={}
for k,m in masks.items():
  Image.fromarray(np.where(m,0,255).astype('uint8')).convert('RGB').save(f'/tmp/m_{k}.png')
  vtracer.convert_image_to_svg_py(f'/tmp/m_{k}.png',f'/tmp/t_{k}.svg',colormode='binary',filter_speckle=30,corner_threshold=80,length_threshold=6.0,splice_threshold=45,path_precision=1,mode='spline')
  s=open(f'/tmp/t_{k}.svg').read()
  ds=re.findall(r'<path d="([^"]+)"[^>]*transform="translate\(([-\d.]+),([-\d.]+)\)"',s)
  paths[k]=''.join(f'<path d="{d}" transform="translate({tx},{ty})"/>' for d,tx,ty in ds)
  print(k,len(ds),len(paths[k]))
W,H=src.width*S,src.height*S
json.dump({'W':W,'H':H,'paths':paths},open('/workspace/lead6/site-src/brand/_trace.json','w'))
def svg(cols,bg=None):
  bgr=f'<rect width="{W}" height="{H}" fill="{bg}"/>' if bg else ''
  return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{bgr}<g fill="{cols[0]}">{paths["sil"]}</g><g fill="{cols[1]}">{paths["yel"]}</g><g fill="{cols[2]}">{paths["wht"]}</g></svg>'
open('/tmp/logo_test.svg','w').write(svg(('#0b0b0b','#FFE01B','#ffffff'),'#7a7a7a'))
import cairosvg;cairosvg.svg2png(url='/tmp/logo_test.svg',write_to='/workspace/lead6/work/logo_t2.png',output_width=900)
