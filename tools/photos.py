"""Process Google photos -> curated WebP set with privacy blurs."""
from PIL import Image,ImageFilter,ImageDraw,ImageEnhance
import os
SRC='/workspace/lead6/img';OUT='/workspace/lead6/site-src/img'
def blur(im,box,r=22,feather=14,ellipse=False):
  x0,y0,x1,y1=box
  b=im.filter(ImageFilter.GaussianBlur(r))
  m=Image.new('L',im.size,0);d=ImageDraw.Draw(m)
  (d.ellipse if ellipse else d.rectangle)([x0,y0,x1,y1],fill=255)
  m=m.filter(ImageFilter.GaussianBlur(feather))
  return Image.composite(b,im,m)
# id, outname, blurs[(box,r,feather,ellipse)], crop, maxw
P=[
 (33,'hex-wrap-pickup',[],None),
 (12,'color-shift-chrome-wrap',[],None),
 (2,'storefront-blanding-blvd',[],None),
 (19,'lobby-bc-customs-counter',[],None),
 (11,'shop-graphic-production',[],None),
 (14,'laminator-vinyl-rolls',[],None),
 (16,'wide-format-printer',[],None),
 (18,'vinyl-color-swatch-fan',[],None),
 (13,'acrylic-recognition-piece',[],None),
 (17,'showroom-sample-wall',[((0,300,770,1010),24,16,False),((745,860,970,1290),22,12,False)],(0,120,1500,1420)),
 (15,'early-shop-total-body-wrap',[((1622,700,1724,778),14,8,False)],None),
 (24,'bc-customs-shop-truck',[((990,538,1206,690),26,12,False)],None),
 (5,'stars-and-stripes-fleet-truck',[((518,303,580,338),8,5,False)],None),
 (4,'rush-truck-centers-hood-wrap',[((1640,0,2000,170),28,16,False)],None),
 (22,'rushcare-mobile-service-truck',[((455,1010,700,1090),16,10,False),((1190,650,1320,710),14,8,False)],None),
 (6,'rooftop-restorations-pickup',[],None),
 (7,'shelter-van-wrap-side',[],None),
 (25,'shelter-van-wrap-rear',[((180,670,270,790),14,8,False)],None),
 (8,'detailing-trailer-wrap',[],None),
 (9,'marine-construction-barge',[((770,290,1020,480),18,16,True)],None),
 (27,'marine-construction-barge-yard',[],None),
 (10,'uncharted-boat-lettering',[((1015,682,1180,732),12,8,False)],None),
 (28,'debt-collector-bay-boat',[],None),
 (26,'ice-cream-trailer-wrap',[],None),
 (29,'wholesale-parts-van-wrap',[((150,312,212,372),10,6,False)],None),
 (20,'dreamette-window-graphics',[],None),
 (31,'gift-shop-dimensional-letters',[],None),
 (32,'flag-wall-mural',[],None),
]
os.makedirs(OUT,exist_ok=True)
WB='/workspace/lead6/wb'
for f,name in [('s20201123.jpg','hvac-van-wrap'),('s20220113.jpg','bbq-catering-van-wrap'),('s2020b.jpg','grocery-delivery-van-wrap')]:
  im=Image.open(f'{WB}/{f}').convert('RGB'); im=im.resize((1600,round(im.height*1600/im.width)),Image.LANCZOS); im.save(f'{OUT}/{name}.webp','WEBP',quality=74,method=6); print(name,im.size)

for i,name,bl,crop in P:
  im=Image.open(f'{SRC}/{i}.jpg').convert('RGB')
  for box,r,f,el in bl: im=blur(im,box,r,f,el)
  if crop: im=im.crop(crop)
  if im.width>1600: im=im.resize((1600,round(im.height*1600/im.width)),Image.LANCZOS)
  if im.width<1000: im=im.resize((im.width*2,im.height*2),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,60,2))
  im.save(f'{OUT}/{name}.webp','WEBP',quality=72,method=6)
  print(name,im.size,os.path.getsize(f'{OUT}/{name}.webp')//1024,'KB')
