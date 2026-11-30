#!/usr/bin/env python3
"""Black Creek Customs — RGWebD design preview generator. Writes the static site to ./docs"""
import json, os, shutil, html, re
from PIL import Image
from data import *
ROOT=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(ROOT,'docs')
BASE=os.environ.get('BASE','https://rgwebd.github.io/blackcreekcustoms/')
E=lambda s: html.escape(str(s),quote=True)
DESC_SITE=f'Black Creek Customs designs, prints and installs vehicle wraps, fleet graphics, boat wraps, signs, banners, window and wall graphics, decals and custom shirts from their shop at {ADDR}. Rated 5.0 from {COUNT} Google reviews.'
SZ={}
def isz(n):
    if n not in SZ: SZ[n]=Image.open(f'{ROOT}/img/{n}.webp').size
    return SZ[n]
def img(k,cls='',lazy=True,alt=None):
    p=PH[k]; n=p['f']; w,h=isz(n)
    return f'<img src="img/{n}.webp" alt="{E(alt or p["a"])}" width="{w}" height="{h}"{" loading=\"lazy\" decoding=\"async\"" if lazy else " fetchpriority=\"high\""}{f" class=\"{cls}\"" if cls else ""}>'
I={'phone':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 'msg':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
 'mail':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
 'pin':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 'arrow':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'star':'<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="m12 2 3 6.9 7.5.7-5.7 5 1.7 7.4L12 18.3 5.5 22l1.7-7.4-5.7-5 7.5-.7z"/></svg>'}
NAV=[('index.html','Home'),('services.html','Services'),('work.html','Our Work'),('reviews.html','Reviews'),('about.html','About &amp; Visit'),('faq.html','FAQ'),('contact.html','Contact')]
STARS5='<span class="stars" aria-label="5 out of 5 stars">'+I['star']*5+'</span>'
def chip(t,href=None):
    return f'<a class="src" href="{href}" target="_blank" rel="noopener">{t}</a>' if href else f'<span class="src">{t}</span>'
def btn_call(cls='',label=None): return f'<a class="btn call mag {cls}" href="{TEL}">{I["phone"]}<span>{label or "Call "+PHONE}</span></a>'
def btn_quote(cls='ghost',label='Get a quote'): return f'<a class="btn mag {cls}" href="contact.html#quote">{I["msg"]}<span>{label}</span></a>'
def status(cls=''): return f'<span class="status {cls}" role="status"><i></i><b>Checking hours…</b></span>'
# ---------- schema ----------
def hours_spec(): return [{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"09:00","closes":"17:00"}]
def schema_biz():
    return {"@context":"https://schema.org","@type":["ProfessionalService","LocalBusiness"],"@id":BASE+"#business","name":NAME,
     "description":DESC_SITE,"url":BASE,"telephone":"+1-904-351-8776","image":[BASE+"img/storefront-blanding-blvd.webp",BASE+"img/hex-wrap-pickup.webp"],
     "logo":BASE+"brand/mark-1024.png","foundingDate":"2015",
     "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
     "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"hasMap":GMAPS,
     "openingHoursSpecification":hours_spec(),
     "paymentAccepted":"Check, Credit Card, Debit Card",
     "amenityFeature":[{"@type":"LocationFeatureSpecification","name":"Wheelchair accessible entrance","value":True},{"@type":"LocationFeatureSpecification","name":"Wheelchair accessible parking lot","value":True},{"@type":"LocationFeatureSpecification","name":"In-store pickup","value":True}],
     "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":str(COUNT),"bestRating":"5","worstRating":"1"},
     "review":[dict({"@type":"Review","author":{"@type":"Person","name":r['n']},"reviewBody":r['t'],"publisher":{"@type":"Organization","name":"Google"}},**({"reviewRating":{"@type":"Rating","ratingValue":"5","bestRating":"5"}} if r['stars'] else {})) for r in REVIEWS],
     "hasOfferCatalog":{"@type":"OfferCatalog","name":"Wraps, graphics, signs and printing","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s['name'],"url":BASE+"services.html#"+s['id']}} for s in SERVICES]},
     "areaServed":{"@type":"City","name":"Middleburg, FL"},
     "sameAs":[GMAPS,FB,IG]}
def crumbs_ld(title,slug):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":title,"item":BASE+slug}]}
# ---------- services (all sourced) ----------
SITE='Their website'; BOARD='In-shop menu board'; SIGN='Shop signage'; REV='Customer review'
SERVICES=[
 dict(id='vehicle-wraps',name='Vehicle wraps &amp; fleet graphics',img='hex',img2='rushcare',
   lead='Full and partial wraps, spot graphics and die-cut lettering for cars, pickups, vans, box trucks and trailers. Their site calls a wrapped vehicle a mobile billboard, and their storefront banner reads “Fleet Vehicle Wrap Solutions.”',
   items=['Full wraps','Partial wraps','Spot graphics','Die-cut lettering','Window perf &amp; tailgate graphics','Commercial vehicle graphics: vans, trucks, trailers'],
   src=[(SITE,WAYBACK),(BOARD,None),(REV,'reviews.html')]),
 dict(id='dot-numbers',name='DOT numbers &amp; vehicle magnets',img='roof',
   lead='The compliance lettering working trucks need, plus removable options. These are listed as standard items on the menu board in their shop.',
   items=['FL numbers','USDOT numbers','MC numbers','VIN numbers','GVWR numbers','Car magnets &amp; removable decals'],
   src=[(BOARD,None)]),
 dict(id='boat-wraps',name='Boat wraps &amp; hull lettering',img='uncharted',img2='dc',
   lead='“Offshore, in-shore &amp; more,” as their site put it: full boat wraps, hull names and work-boat lettering. One customer wrote that his wrapped boat “definitely stands out in the crowd.”',
   items=['Boat wraps','Hull names &amp; graphics','Commercial work-boat lettering','Motor cowling graphics'],
   src=[(SITE,WAYBACK),(SIGN,None),(REV,'reviews.html')]),
 dict(id='signs',name='Signs, from the building to the yard',img='luke',img2='plaque',
   lead='Building signs and the sign out by the road, plus wayfinding, regulatory and yard signs. One customer noted that his shop signs “have held up to the harsh Florida sun.”',
   items=['Building signs','Monument &amp; free-standing signs','Wayfinding &amp; directional signs','Regulatory signs','Yard, lawn &amp; site signs (coroplast)','Metal signs','Acrylic lettering','Trade show displays &amp; magnetic signs'],
   src=[(SITE,WB_SIGNS),(BOARD,None),(REV,'reviews.html')]),
 dict(id='window-wall',name='Window &amp; wall graphics',img='dreamette',img2='mural',
   lead='Storefront windows, one-way window perf and big wall graphics. Their site listed brand awareness, sales and promotions, and privacy and UV protection as uses for window graphics.',
   items=['Storefront window graphics','One-way window graphics','Sale &amp; promo decals','Wall graphics &amp; murals','Indoor &amp; outdoor'],
   src=[(SITE,WB_WINDOW),(SIGN,None),(REV,'reviews.html')]),
 dict(id='banners-decals',name='Banners, decals &amp; large-format print',img='printer',img2='lam',
   lead='Vinyl banners, cut-vinyl lettering and printed decals, made on their own wide-format printer and laminator. Their storefront reads “Full Color Printing.”',
   items=['Vinyl banners','Custom decals &amp; stickers','Cut vinyl lettering','Short- &amp; long-term outdoor decals','Refrigerator magnets'],
   src=[(SITE,WB_SIGNS),(BOARD,None),(SIGN,None)]),
 dict(id='apparel',name='Custom shirts &amp; hats',img='lobby',
   lead='“Wraps ★ Signs ★ Shirts” is wrapped right across their front counter. Reviews mention custom shirts, hats and banners for local businesses, and an earlier shop sign listed screen print and embroidery.',
   items=['Custom T-shirts','Hats','Screen printing','Embroidery'],
   src=[(SIGN,None),(REV,'reviews.html')]),
 dict(id='print',name='Business cards &amp; print',img='swatch',
   lead='Business cards, letterhead and the rest of the paperwork that goes with a new logo. Reviews mention logo design and printing in bulk.',
   items=['Logo design','Business cards','Letterhead','NCR forms','Postcards &amp; brochures','Posters &amp; menus'],
   src=[(SITE,WB_PRINT),(BOARD,None),(REV,'reviews.html')]),
]
STEPS=[
 ('Call or request a quote','Call the shop or send the quote form. Their site invited customers to call for a free estimate.',[(SITE,WAYBACK)]),
 ('Design','An in-house designer lays it out. One customer wrote that “their graphic designer pretty much nailed it from the beginning.”',[(REV,'reviews.html')]),
 ('Print &amp; laminate','Full-color graphics come off the shop’s own wide-format printer and laminator.',[(SITE,WB_SIGNS),('Shop photos',None)]),
 ('Install','Professional installation, from wraps on trucks and boats to window lettering.',[(SITE,WB_SIGNS),(REV,'reviews.html')]),
 ('Pick up or roll out','Pick up in store on Blanding Blvd, or drive off wrapped.',[('Google listing',GMAPS)]),
]
FAQ=[
 ('Where is Black Creek Customs?',f'The shop is at {ADDR}, on Blanding Blvd in Middleburg. Google lists a wheelchair-accessible entrance and parking lot.'),
 ('What are their hours?','Monday to Friday, 9 AM to 5 PM. They are closed Saturday and Sunday. These are the hours on their Google listing.'),
 ('Do they wrap boats as well as vehicles?','Yes. Their site listed boat wraps and graphics (“offshore, in-shore &amp; more”), and their Google photos show hull lettering and boat graphics. One review describes a custom boat wrap they designed and installed.'),
 ('Can they design my logo or graphics?','Yes. Reviews mention logo design, and one customer said their graphic designer “pretty much nailed it from the beginning.” Their site listed graphic design and in-house printing.'),
 ('Do they do DOT numbers and fleet lettering?','Their in-shop menu board lists FL, USDOT, MC, VIN and GVWR numbers as standard items, along with fleet wraps and lettering.'),
 ('What vinyl do they use?','Their website listed premium vinyl from 3M, Avery Dennison and Oracal.'),
 ('Is there a free estimate?','Their website invited customers to call for a free estimate. Call the shop to confirm current details.'),
 ('Do they make shirts and hats?','Yes. Their front counter reads “Wraps ★ Signs ★ Shirts,” and reviews mention custom shirts and hats.'),
 ('How can I pay?','Google lists checks, credit cards and debit cards.'),
 ('Can I pick up my order at the shop?','Yes. Google lists in-store pickup and in-store shopping.'),
]
# ---------- chrome ----------
def head(title,desc,slug,lds,og='og.jpg'):
    can=BASE+('' if slug=='index.html' else slug)
    ld=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in lds)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{can}">
<meta name="theme-color" content="#0C0C0D"><meta name="robots" content="index,follow">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{can}"><meta property="og:image" content="{BASE}{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}{og}">
<link rel="icon" href="brand/favicon.svg" type="image/svg+xml"><link rel="icon" href="brand/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="brand/favicon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&family=Saira+Condensed:wght@600;700;800;900&family=Saira+Stencil+One&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">{ld}</head>'''
def nav(cur):
    li=''.join(f'<li><a href="{u}"{" aria-current=\"page\"" if u==cur else ""}>{t}</a></li>' for u,t in NAV)
    ml=''.join(f'<a class="ml" href="{u}"{" aria-current=\"page\"" if u==cur else ""}>{t}</a>' for u,t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="prog" aria-hidden="true"></div>
<header class="nav"><a class="logo" href="index.html" aria-label="{NAME} home"><img src="brand/logo-horizontal-light.svg" alt="{NAME}" width="300" height="72"></a>
<nav aria-label="Main"><ul>{li}</ul></nav><div class="nbtns">{btn_call('sm','Call')}{btn_quote('sm yel','Quote')}</div>
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="mmenu"><span></span><span></span><span></span></button></header>
<div class="mmenu" id="mmenu">{ml}<div class="ctas">{btn_call()}{btn_quote('ghost')}</div></div>'''
def hours_table():
    return '<table class="hours"><caption class="sr">Opening hours</caption>'+''.join(f'<tr data-d="{(i+1)%7}"><th scope="row">{d}</th><td>{h}</td></tr>' for i,(d,h) in enumerate(HOURS))+'</table>'
def footer():
    pl=''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in NAV)
    return f'''<footer class="foot"><div class="cbar" aria-hidden="true"><i></i><i></i><i></i><i></i></div><div class="wrap fgrid">
<div><img src="brand/logo-stacked-light.svg" alt="{NAME}" width="220" height="110" loading="lazy" class="flogo"><p class="mut">Wraps, graphics, signs and full-color printing in Middleburg, Florida.</p>{status()}</div>
<div><h3>Pages</h3><ul class="fl">{pl}</ul></div>
<div><h3>Visit</h3><p><a href="{DIRS}" target="_blank" rel="noopener">{STREET}<br>{CITY}, {REGION} {ZIP}</a></p><p><a href="{TEL}" class="fphone">{PHONE}</a></p><p class="mut sm">On the web: <a href="{FB}" target="_blank" rel="noopener">Facebook</a> · <a href="{IG}" target="_blank" rel="noopener">Instagram</a> (as linked from their former site)</p></div>
<div><h3>Hours</h3>{hours_table()}<p class="mut sm">Hours as listed on Google.</p></div></div>
<div class="wrap legal"><span>© <span class="yr">2026</span> {NAME}</span><span>Design preview by <a href="https://github.com/RGWebD" target="_blank" rel="noopener">RGWebD</a>. Real photos from the business’s Google listing and former website.</span></div></footer>
<div class="mbar">{btn_call('','Call')}{btn_quote('yel','Quote')}</div>
<div class="demo" role="note"><span>Design preview by <b>RGWebD</b></span><button aria-label="Dismiss design preview note">×</button></div>
<script src="site.js" defer></script></body></html>'''
def page(slug,title,desc,body,lds,cls=''):
    return head(title,desc,slug,lds)+f'<body class="{cls}">'+nav(slug)+f'<main id="main">{body}</main>'+footer()
def phero(eyebrow,h1,lead,k,crumb):
    return f'''<section class="phero"><div class="wrap phgrid"><div class="phcopy"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span aria-current="page">{crumb}</span></nav>
<div class="eyebrow">{eyebrow}</div><h1 class="split">{h1}</h1><p class="lead">{lead}</p><div class="ctas">{btn_call()}{btn_quote()}</div></div>
<figure class="phph crop">{img(k,lazy=False)}<span class="reg" aria-hidden="true"></span></figure></div></section>'''
def cta_band(k=None,title='Got something that needs to <em>stand out?</em>',txt='Trucks, trailers, boats, storefronts, shirts. Call the shop or send a quick quote request.'):
    bg=f'<div class="ctabg">{img(k,alt="")}</div>' if k else '<div class="ctabg words" aria-hidden="true"><span>WRAPS</span><span>SIGNS</span><span>SHIRTS</span></div>'
    return f'''<section class="ctaband">{bg}<div class="wrap ctain rv"><h2 class="split">{title}</h2><p>{txt}</p><div class="ctas">{btn_call('xl')}{btn_quote('ghost xl')}</div>{status('lt')}</div></section>'''
def rcard(r,cls='rq'):
    st=STARS5 if r['stars'] else '<span class="gr">Google review</span>'
    rep=f'<div class="reply"><b>Reply from the owner</b><p>{E(r["reply"])}</p></div>' if r.get('reply') else ''
    return f'<figure class="rcard"><div class="rtop">{st}<span class="age">{r["age"]}</span></div><blockquote class="{cls}"><p>{E(r["t"])}</p></blockquote><figcaption>{E(r["n"])}{" · Local Guide" if r.get("lg") else ""}</figcaption>{rep}</figure>'
# ---------- pages ----------
SWATCHES=[('chrome','Color-shift','#b8892c','#5d6066','Gold-to-chrome color-shift film on a luxury sedan hood.'),
 ('trailer','Printed trailer','#2b2b2e','#c8102e','A printed wrap on an enclosed trailer for a mobile detailing business.'),
 ('flagtruck','Stars &amp; stripes','#b3202a','#1d2a5c','A flatbed in stars and stripes, parked out front on Blanding Blvd.'),
 ('dc','Hull lettering','#2fd6c9','#141414','Custom “Debt Collector” lettering with a matching DC cowling on a bay boat.'),
 ('van','Full print','#e0267d','#3e8f2f','A full-color printed wrap on an animal shelter cargo van.'),
 ('early','Splatter graphics','#d0202a','#f3f3f3','A lifted SUV in red, black and white splatter graphics.')]
def swatch_board():
    tabs=''.join(f'<button role="tab" id="sw-{k}" aria-controls="sp-{k}" aria-selected="{str(i==0).lower()}" tabindex="{0 if i==0 else -1}" style="--a:{a};--b:{b}"><i aria-hidden="true"></i><span>{n}</span></button>' for i,(k,n,a,b,c) in enumerate(SWATCHES))
    figs=''.join(f'<figure role="tabpanel" id="sp-{k}" aria-labelledby="sw-{k}" class="{"on" if i==0 else ""}">{img(k)}<figcaption><span class="mono">JOB {i+1:02d}/{len(SWATCHES):02d}</span>{c}</figcaption></figure>' for i,(k,n,a,b,c) in enumerate(SWATCHES))
    return f'<div class="swboard"><div class="swtabs" role="tablist" aria-label="Pick a finish">{tabs}</div><div class="swstage crop">{figs}<span class="reg" aria-hidden="true"></span></div></div>'
def home():
    ld=[schema_biz(),{"@context":"https://schema.org","@type":"WebSite","name":NAME,"url":BASE}]
    rv=[REVIEWS[i] for i in (1,2,4)]
    body=f'''<div class="intro" aria-hidden="true"><div class="ipass"><i class="c"></i><i class="m"></i><i class="y"></i><i class="k"></i></div><img src="brand/mark.svg" alt="" width="360" height="268"><span class="mono">PRINTING · PASS 4/4</span></div>
<section class="hero">
<div class="hcopy"><div class="eyebrow">Middleburg, FL · Est. 2015</div>
<h1 class="htitle"><span class="l1">Wraps.</span><span class="l2">Signs.</span><span class="l3">Shirts.</span></h1>
<p class="lead">Vehicle and boat wraps, fleet graphics, signs, banners and custom apparel, designed, printed and installed from their shop on Blanding Blvd.</p>
<div class="ctas">{btn_call('xl')}{btn_quote('ghost xl')}</div>
<div class="trust"><a class="rating" href="reviews.html"><b>{RATING}</b>{STARS5}<span>{COUNT} Google reviews</span></a>{status()}</div></div>
<div class="hstage crop" data-peel><div class="hph">{img('hex',lazy=False)}</div>
<div class="liner" aria-hidden="true"><div class="lprint"><span>BLACK CREEK CUSTOMS</span><span>WRAPS ★ SIGNS ★ SHIRTS</span><span>BLACK CREEK CUSTOMS</span><span>MIDDLEBURG · FL</span><span>BLACK CREEK CUSTOMS</span><span>WRAPS ★ SIGNS ★ SHIRTS</span><span>BLACK CREEK CUSTOMS</span><span>MIDDLEBURG · FL</span></div></div>
<div class="flapw" aria-hidden="true"><div class="flap"></div></div>
<button class="peeltab" aria-label="Peel back the liner to reveal the wrap">PEEL ↖</button>
<span class="reg" aria-hidden="true"></span><span class="hcap mono">Real job · shot in the shop</span></div>
</section>
<div class="mq" aria-hidden="true"><div class="mqt"><span>Vehicle wraps ★ Fleet graphics ★ Boat wraps ★ DOT numbers ★ Window graphics ★ Wall graphics ★ Yard signs ★ Banners ★ Decals ★ Acrylic lettering ★ Business cards ★ Custom shirts ★ </span><span>Vehicle wraps ★ Fleet graphics ★ Boat wraps ★ DOT numbers ★ Window graphics ★ Wall graphics ★ Yard signs ★ Banners ★ Decals ★ Acrylic lettering ★ Business cards ★ Custom shirts ★ </span></div></div>
<section class="sec ink grain"><div class="bigword" data-p aria-hidden="true">FINISH</div><div class="wrap swgrid"><div class="swcopy"><div class="eyebrow">Pick a finish</div><h2 class="split">Every chip is a <em>real job.</em></h2><p class="lead mut">Tap a swatch to pull up a wrap from their Google photos. No mockups and no stock, just vinyl on vehicles they finished.</p><a class="tlink" href="work.html">See the whole portfolio {I['arrow']}</a></div>{swatch_board()}</div></section>
<section class="sec paper"><div class="wrap"><div class="eyebrow">Why Black Creek</div><h2 class="split">Design, print and install. <em>One shop.</em></h2>
<div class="why">
<article class="wcard tcard rv"><span class="num mono">01</span><h3>Designed in-house</h3><p>Logos, layouts and full wrap designs. One customer said their designer “pretty much nailed it from the beginning.”</p>{chip(REV,'reviews.html')}{chip(SITE,WB_SIGNS)}</article>
<article class="wcard tcard rv"><span class="num mono">02</span><h3>Printed on site</h3><p>A wide-format printer and laminator in the back room turn the design into finished, full-color vinyl.</p>{chip(SITE,WB_SIGNS)}{chip('Shop photos','about.html#shop')}</article>
<article class="wcard tcard rv"><span class="num mono">03</span><h3>Name-brand vinyl</h3><p>Their site listed premium vinyl from 3M, Avery Dennison and Oracal.</p>{chip(SITE,WB_SIGNS)}</article>
<article class="wcard tcard rv"><span class="num mono">04</span><h3>Installed right</h3><p>“The entire process from design to installation was a very fun experience,” wrote one boat owner.</p>{chip(REV,'reviews.html')}</article>
</div></div></section>
<section class="sec ink stats"><div class="wrap sgrid">
<div class="stat"><div class="sv"><span data-count="5" data-dec="1">5.0</span></div><div class="sl">Google rating</div></div>
<div class="stat"><div class="sv"><span data-count="{COUNT}">{COUNT}</span></div><div class="sl">Google reviews</div></div>
<div class="stat"><div class="sv"><span data-count="2015" data-from="1990">2015</span></div><div class="sl">Established, per their logo &amp; state records</div></div>
<div class="stat"><div class="sv"><span data-count="12">12</span></div><div class="sl">Review mentions of “design” on Google</div></div>
</div></section>
<section class="sec paper revband"><div class="wrap"><div class="rbhead"><div><div class="eyebrow">Straight from Google</div><h2 class="split">{RATING} stars. <em>{COUNT} reviews.</em></h2></div><a class="tlink" href="reviews.html">Read the reviews {I['arrow']}</a></div>
<div class="rgrid3">{''.join(f'<div class="rv">{rcard(r)}</div>' for r in rv)}</div></div></section>
<section class="sec ink"><div class="wrap"><div class="eyebrow">Keep going</div><h2 class="split">The rest of <em>the shop.</em></h2><div class="teasers">
<a class="teaser tcard rv" href="services.html">{img('rushcare')}<span class="tt"><b>Services</b><i>Wraps, DOT numbers, boats, signs, shirts</i></span></a>
<a class="teaser tcard rv" href="work.html">{img('uncharted')}<span class="tt"><b>Our Work</b><i>Filter the portfolio by type</i></span></a>
<a class="teaser tcard rv" href="about.html">{img('store')}<span class="tt"><b>About &amp; Visit</b><i>The shop on Blanding Blvd</i></span></a>
</div></div></section>
{cta_band('roof')}'''
    return page('index.html',f'{NAME} | Vehicle Wraps, Boat Wraps, Signs & Shirts in Middleburg, FL','Vehicle and boat wraps, fleet graphics and DOT numbers, signs, banners, window graphics and custom shirts from Black Creek Customs in Middleburg, FL. Rated 5.0 from 60 Google reviews.',body,ld,'home')
def services():
    secs=''
    for i,s in enumerate(SERVICES):
        lis=''.join(f'<li>{x}</li>' for x in s['items']); chips=''.join(chip(t,h) for t,h in s['src'])
        ph2=f'<figure class="sv2 crop rv">{img(s["img2"])}</figure>' if s.get('img2') else ''
        secs+=f'''<section class="svc {"flip" if i%2 else ""}" id="{s["id"]}"><div class="wrap svgrid"><div class="svph"><figure class="sv1 crop rv">{img(s["img"])}<span class="reg" aria-hidden="true"></span></figure>{ph2}</div>
<div class="svcopy rv"><span class="mono idx">{i+1:02d} / {len(SERVICES):02d}</span><h2>{s["name"]}</h2><p>{s["lead"]}</p><ul class="ticks">{lis}</ul><div class="chips"><span class="mono">Source:</span>{chips}</div></div></div></section>'''
    steps=''.join(f'<li class="step"><span class="sq mono">{i+1:02d}</span><div><h3>{t}</h3><p>{d}</p><div class="chips">{"".join(chip(a,b) for a,b in c)}</div></div></li>' for i,(t,d,c) in enumerate(STEPS))
    jump=''.join(f'<a href="#{s["id"]}">{s["name"]}</a>' for s in SERVICES)
    ld=[schema_biz(),crumbs_ld('Services','services.html')]+[{"@context":"https://schema.org","@type":"Service","name":re.sub('&amp;','&',s['name']),"serviceType":re.sub('&amp;','&',s['name']),"description":re.sub(r'&amp;','&',re.sub('<[^>]+>','',s['lead'])),"provider":{"@id":BASE+"#business"},"areaServed":{"@type":"City","name":"Middleburg, FL"},"url":BASE+"services.html#"+s['id']} for s in SERVICES]
    body=phero('Services','Wrapped, lettered, <em>printed.</em>','Everything listed here comes from their own website, the menu board in their shop, their shop signs or their customers’ reviews, and each section names its source. Call for pricing.','rush','Services')
    body+=f'<nav class="jump wrap" aria-label="Services on this page">{jump}</nav>{secs}'
    body+=f'''<section class="sec ink grain" id="process"><div class="wrap tlwrap"><div><div class="eyebrow">How a job runs</div><h2 class="split">From quote to <em>squeegee.</em></h2><p class="lead mut">Scroll the line. The squeegee smooths it out as it goes.</p></div>
<div class="tl"><div class="rail" aria-hidden="true"><svg class="wrinkle" viewBox="0 0 40 1000" preserveAspectRatio="none"><path d="M20 0 C 30 40, 10 80, 20 120 S 30 200, 20 240 S 8 320, 20 360 S 32 440, 20 480 S 10 560, 20 600 S 30 680, 20 720 S 8 800, 20 840 S 30 920, 20 1000"/></svg><div class="smooth"></div><div class="squeegee"><svg viewBox="0 0 60 36"><rect x="2" y="8" width="56" height="20" rx="4"/><rect x="2" y="24" width="56" height="6" rx="2" class="edge"/></svg></div></div><ol class="steps">{steps}</ol></div></div></section>'''
    body+=cta_band('flagtruck')
    return page('services.html',f'Services: Vehicle & Boat Wraps, DOT Numbers, Signs, Banners, Shirts | {NAME}','Vehicle wraps and fleet graphics, DOT numbers, boat wraps, building and yard signs, window and wall graphics, banners and decals, custom shirts and business cards from Black Creek Customs in Middleburg, FL.',body,ld)
GALLERY=[('hex','vehicles'),('chrome','vehicles'),('early','vehicles'),('shoptruck','vehicles'),('flagtruck','fleet'),('rush','fleet'),('rushcare','fleet'),('roof','fleet'),('vanrear','fleet'),('trailer','fleet'),('icecream','fleet'),('wholesale','fleet'),('hvac','fleet'),('bbq','fleet'),('grocery','fleet'),('uncharted','boats'),('dc','boats'),('barge','boats'),('bargeyard','boats'),('dreamette','storefronts'),('mural','storefronts'),('luke','signs'),('plaque','signs'),('showroom','signs'),('printer','shop'),('lam','shop')]
def work():
    fl=''.join(f'<button data-f="{f}" aria-pressed="{str(f=="all").lower()}">{l}</button>' for f,l in [('all','All'),('vehicles','Cars &amp; trucks'),('fleet','Fleet &amp; trailers'),('boats','Boats'),('storefronts','Windows &amp; walls'),('signs','Signs'),('shop','In the shop')])
    gi=''.join(f'<button class="gi" data-tags="{t}" data-full="img/{PH[k]["f"]}.webp">{img(k)}<span>{E(PH[k]["a"])}</span></button>' for k,t in GALLERY)
    ld=[schema_biz(),crumbs_ld('Our Work','work.html'),{"@context":"https://schema.org","@type":"ImageGallery","name":f"{NAME} portfolio","image":[BASE+f"img/{PH[k]['f']}.webp" for k,_ in GALLERY]}]
    body=phero('Our work','Vinyl on <em>everything.</em>','Trucks, vans, trailers, boats, storefronts and signs. Every photo here comes from the shop’s Google listing or their original website.','van','Our Work')
    body+=f'''<section class="sec paper"><div class="wrap"><div class="gtop"><div><div class="eyebrow">Portfolio</div><h2 class="split">Filter by <em>what it’s on.</em></h2></div><div class="filters" data-for="gal" role="group" aria-label="Filter photos">{fl}</div></div>
<div class="gal" id="gal">{gi}</div><p class="mut sm note">Customer businesses’ names appear on finished wraps because the wraps are the shop’s portfolio work. License plates, unit and USDOT numbers, a neighboring business’s sign, a couple’s names and bystanders’ faces have been blurred.</p></div></section>
<div class="tlb" role="dialog" aria-modal="true" aria-label="Photo viewer" aria-hidden="true"><button class="tx" aria-label="Close">×</button><button class="tp" aria-label="Previous photo">‹</button><figure><img alt=""><p></p></figure><button class="tn" aria-label="Next photo">›</button></div>'''
    body+=cta_band()
    return page('work.html',f'Our Work: Vehicle Wraps, Boat Lettering, Window Graphics & Signs | {NAME}','A filterable portfolio of real Black Creek Customs jobs: printed vehicle wraps, fleet graphics, boat lettering, storefront window graphics, wall murals and signs.',body,ld)
def reviews():
    cards=''.join(f'<div class="rv">{rcard(r)}</div>' for r in REVIEWS)
    tops=''.join(f'<li><b>{t}</b><span>{n}</span></li>' for t,n in TOPICS)
    st=''.join(f'<figure class="rcard site"><div class="rtop"><span class="gr">From their original website</span></div><blockquote class="rq"><p>{E(t)}</p></blockquote><figcaption>{E(n)}</figcaption></figure>' for n,t in SITE_TESTIMONIALS)
    ld=[schema_biz(),crumbs_ld('Reviews','reviews.html')]
    body=phero('Reviews',f'{RATING} stars from <em>{COUNT} reviews.</em>','Eight Google reviews, quoted word for word, plus the testimonials from the shop’s own website.','dc','Reviews')
    body+=f'''<section class="sec paper"><div class="wrap"><div class="rsum rv"><div class="big"><b>{RATING}</b>{STARS5}<span>{COUNT} reviews on Google</span><a class="tlink" href="{GMAPS}" target="_blank" rel="noopener">Read them all on Google {I['arrow']}</a></div>
<div><h2>What people mention most</h2><ul class="topics">{tops}</ul><p class="mut sm">Topic counts from the Google listing.</p></div></div>
<div class="rmas">{cards}</div>
<p class="mut sm note">Stars are shown where a review’s individual rating could be confirmed. The others are labeled “Google review.” The listing averages {RATING}.</p></div></section>
<section class="sec ink"><div class="wrap"><div class="eyebrow">From their original website</div><h2 class="split">What customers <em>told the shop.</em></h2><div class="rgrid3">{st}</div>{chip('Their website (archived)',WAYBACK)}</div></section>'''
    body+=cta_band('chrome')
    return page('reviews.html',f'Reviews: {RATING} Stars from {COUNT} Google Reviews | {NAME}',f'Read what customers say about Black Creek Customs in Middleburg, FL: rated {RATING} from {COUNT} Google reviews for vehicle wraps, boat wraps, signs, shirts and design.',body,ld)
def about():
    ld=[schema_biz(),crumbs_ld('About & Visit','about.html')]
    shop=''.join(f'<figure class="shopph crop rv">{img(k)}<figcaption>{c}</figcaption></figure>' for k,c in [('prod','Production room: a graphic on the bench, vinyl on the rack'),('printer','The wide-format printer mid-job'),('lam','Laminator and vinyl rolls'),('showroom','The showroom wall, with prices blurred'),('plaque','A printed acrylic piece photographed in the shop. It reads: “Centerpoint Baptist Church hereby honors Clay County Sheriff’s Department.”'),('swatch','Picking colors from the swatch fan')])
    mapsrc=f'https://maps.google.com/maps?q={LAT},{LNG}&z=16&output=embed'
    attrs=''.join(f'<li>{a}</li>' for a in ['Wheelchair-accessible entrance','Wheelchair-accessible parking lot','In-store shopping','In-store pickup','Checks, credit and debit cards'])
    body=phero('About &amp; visit','Locally owned. <em>Est. 2015.</em>','“Locally Owned &amp; Operated · Est. 2015” is printed right in the header of their old website. Today the shop is on Blanding Blvd in Middleburg.','lobby','About &amp; Visit')
    body+=f'''<section class="sec paper"><div class="wrap story">
<div class="stxt rv"><div class="eyebrow">The story, from the record</div><h2>The shop, <em>over the years.</em></h2>
<p>Black Creek Customs’ header logo read “Commercial Vehicles | Signage | Boats · Locally Owned &amp; Operated · Est. 2015,” and Florida’s business records show the LLC was filed in September 2015.</p>
<p>Two photos on their Google listing show other Black Creek Customs shop fronts. One, with an older logo, has a sign reading “Graphics · Tint · Wraps · Screen Print · Embroidery · Banners.” The other is a metal building signed “Vehicle Wraps · T-Shirts · Signs/Banners,” with the shop’s own BC Customs truck out front.</p>
<p>Their site described the team as having been “in the vinyl wrap &amp; sign industry for over 11 years.”</p>
<div class="chips">{chip('Their website (archived)',WB_SIGNS)}{chip('State business records',None)}{chip('Google photos',GMAPS)}</div></div>
<div class="sphotos"><figure class="crop rv">{img('early')}<figcaption>A Black Creek Customs shop front with an older logo (date not published)</figcaption></figure><figure class="crop rv">{img('shoptruck')}<figcaption>The BC Customs shop truck outside a metal-building shop</figcaption></figure></div></div></section>
<section class="sec ink" id="shop"><div class="wrap"><div class="eyebrow">Inside the shop</div><h2 class="split">Where the vinyl <em>gets made.</em></h2><div class="shopgrid">{shop}</div></div></section>
<section class="sec paper" id="visit"><div class="wrap visit"><div class="vcopy rv"><div class="eyebrow">Visit</div><h2>2747 Blanding Blvd <em>#103</em></h2><p class="lead">{CITY}, {REGION} {ZIP}</p>{status('lt')}{hours_table()}<ul class="ticks">{attrs}</ul><div class="ctas">{btn_call()}<a class="btn ghost dk mag" href="{DIRS}" target="_blank" rel="noopener">{I['pin']}<span>Directions</span></a></div></div>
<div class="vside"><figure class="crop rv">{img('store')}<figcaption>Look for the yellow Wraps · Graphics · Signs banner.</figcaption></figure><div class="map rv"><iframe title="Map to Black Creek Customs" src="{mapsrc}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></div></section>'''
    body+=cta_band()
    return page('about.html',f'About & Visit: Blanding Blvd, Middleburg, FL | {NAME}',f'Black Creek Customs is a locally owned wrap, sign and print shop, established in 2015, at {ADDR}. Open Monday to Friday, 9 AM to 5 PM.',body,ld)
def faq():
    items=''.join(f'<details class="qa rv"{" open" if i==0 else ""}><summary><span>{q}</span><i aria-hidden="true"></i></summary><div><p>{a}</p></div></details>' for i,(q,a) in enumerate(FAQ))
    ld=[schema_biz(),crumbs_ld('FAQ','faq.html'),{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('&amp;','&',a)}} for q,a in FAQ]}]
    body=phero('FAQ','Quick <em>answers.</em>','Hours, location, boats, DOT numbers, vinyl brands and payment, answered from their listing and their own website.','swatch','FAQ')
    body+=f'<section class="sec paper"><div class="wrap faqw">{items}</div></section>'+cta_band('uncharted')
    return page('faq.html',f'FAQ: Hours, Boat Wraps, DOT Numbers, Vinyl | {NAME}','Answers about Black Creek Customs: hours, location in Middleburg, boat wraps, DOT numbers, design, vinyl brands, shirts, payment and in-store pickup.',body,ld)
def contact():
    types=['Vehicle wrap','Fleet lettering / DOT numbers','Boat wrap or lettering','Sign','Banner','Window or wall graphics','Decals / stickers','Shirts or hats','Business cards / print','Logo design']
    chk=''.join(f'<label class="ck"><input type="checkbox" name="ptype" value="{t}"><span>{t}</span></label>' for t in types)
    ld=[schema_biz(),crumbs_ld('Contact','contact.html')]
    body=phero('Contact','Let’s get it <em>printed.</em>',f'Call {PHONE} Monday to Friday, 9 to 5, or fill in the form. It writes a ready-to-send text or email for you.','store','Contact')
    body+=f'''<section class="sec paper"><div class="wrap cgrid">
<div class="callcard rv"><div class="eyebrow">Fastest</div><h2>Call the shop</h2><a class="bigphone" href="{TEL}">{PHONE}</a>{status('lt')}{hours_table()}<p class="mut sm">{ADDR}<br><a href="{DIRS}" target="_blank" rel="noopener">Get directions</a></p></div>
<form id="quote" class="qform rv" novalidate><div class="eyebrow">Quote request</div><h2>Tell them about the job</h2>
<div class="row2"><label>Name<input name="fname" autocomplete="name"></label><label>Phone<input name="fphone" type="tel" autocomplete="tel"></label></div>
<fieldset><legend>What do you need?</legend><div class="cks">{chk}</div></fieldset>
<label>Vehicle, boat or size <span class="mut">(e.g. 2019 F-150, 22ft bay boat, 3×6 banner)</span><input name="fwhat"></label>
<div class="row2"><label>Have artwork or a logo?<select name="fart"><option value="">Choose…</option><option>Yes, I have artwork</option><option>I need design help</option><option>Not sure</option></select></label><label>Timing<input name="fwhen" placeholder="e.g. before March"></label></div>
<label>Details<textarea name="fmsg" rows="4"></textarea></label>
<div class="pvw"><span class="mono">Your message</span><pre class="preview" aria-live="polite"></pre></div>
<div class="fbtns"><a id="f-sms" class="btn yel mag" href="sms:{SMS}">{I['msg']}<span>Send as text</span></a><a id="f-mail" class="btn ghost dk mag" href="mailto:{EMAIL}">{I['mail']}<span>Send as email</span></a>{btn_call('','Or call')}</div>
<p class="mut sm">Nothing is sent from this page. Your phone opens a text or email with the message filled in. Texting this number and the email address {EMAIL} (from directory listings) still need to be confirmed with the shop.</p></form></div></section>'''
    return page('contact.html',f'Contact & Quote: Call {PHONE} | {NAME}',f'Call Black Creek Customs at {PHONE} (Mon–Fri 9–5) or build a quote request for a wrap, sign, banner, decals or shirts. {ADDR}.',body,ld)
def e404():
    b=BASE.replace('https://rgwebd.github.io','')
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found | {NAME}</title><meta name="robots" content="noindex"><link rel="icon" href="{b}brand/favicon.svg"><link href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;600&family=JetBrains+Mono:wght@500&family=Saira+Condensed:wght@800;900&display=swap" rel="stylesheet"><link rel="stylesheet" href="{b}site.css"></head>
<body class="e404"><main id="main" class="nf"><img src="{b}brand/mark.svg" alt="{NAME}" width="300" height="223"><div class="mono">ERROR 404 · MISPRINT</div><h1>This page peeled off.</h1><p>Try the homepage, or call the shop at <a href="{TEL}">{PHONE}</a>.</p><div class="ctas"><a class="btn yel" href="{b}">Back to the homepage</a><a class="btn ghost" href="{b}work.html">See the work</a></div></main></body></html>'''
def llms():
    s=f'''# {NAME}
> Wrap, sign and print shop in Middleburg, Florida. Vehicle wraps and fleet graphics, DOT numbers, boat wraps and hull lettering, signs, banners, window and wall graphics, decals, custom shirts and hats, business cards and print. Locally owned, est. 2015. Rated {RATING} from {COUNT} Google reviews.

- Address: {ADDR}
- Phone: {PHONE}
- Hours: Monday–Friday 9 AM–5 PM; closed Saturday and Sunday (per Google listing)
- Payments: checks, credit cards, debit cards. In-store shopping and in-store pickup. Wheelchair-accessible entrance and parking.
- Google Maps: {GMAPS}
- Facebook (as linked from their former website): {FB}
- Instagram (as linked from their former website): {IG}

## Pages
- [Home]({BASE}): overview, finish selector of real jobs, reviews
- [Services]({BASE}services.html): vehicle wraps & fleet graphics; DOT numbers & magnets; boat wraps; signs; window & wall graphics; banners, decals & large-format print; shirts & hats; business cards & print. Each with its source.
- [Our Work]({BASE}work.html): filterable photo portfolio
- [Reviews]({BASE}reviews.html): 8 Google reviews quoted verbatim plus testimonials from their former website
- [About & Visit]({BASE}about.html): history from their site and state records, shop photos, map, hours
- [FAQ]({BASE}faq.html)
- [Contact]({BASE}contact.html): call, or build a quote request as a text or email

## Notes
- Their former website (blackcreekcustoms.com) is offline; facts quoted from it come from Internet Archive snapshots (2021–2025).
- Vinyl brands listed on their former website: 3M, Avery Dennison, Oracal.
- Some directories list an older address (2070 Palmetto St Ste 1, Middleburg) and Saturday hours; the Google listing above is current.
- This is a design preview built by RGWebD.
'''
    return s
def og():
    from PIL import ImageDraw
    import cairosvg, io
    W,H=1200,630
    bg=Image.open(f'{ROOT}/img/hex-wrap-pickup.webp').convert('RGB')
    s=max(W/bg.width,H/bg.height); bg=bg.resize((int(bg.width*s)+1,int(bg.height*s)+1)); bg=bg.crop((bg.width-W,(bg.height-H)//2,bg.width,(bg.height-H)//2+H))
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    for x in range(W):
        a=int(max(0,min(235,(1-(x/W)*1.25)*300))); d.line([(x,0),(x,H)],fill=(12,12,13,a))
    im=bg.convert('RGBA'); im.alpha_composite(ov)
    lg=Image.open(io.BytesIO(cairosvg.svg2png(url=f'{ROOT}/brand/logo-stacked-light.svg',output_width=520))).convert('RGBA')
    im.alpha_composite(lg,(60,(H-lg.height)//2))
    d=ImageDraw.Draw(im); 
    for i,c in enumerate(['#00AEEF','#E6007E','#FDED2A','#0C0C0D']): d.rectangle([i*W//4,H-12,(i+1)*W//4,H],fill=c)
    im.convert('RGB').save(f'{OUT}/og.jpg',quality=86)
def main():
    if os.path.exists(OUT):
        for f in os.listdir(OUT):
            p=os.path.join(OUT,f); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    os.makedirs(OUT,exist_ok=True)
    shutil.copytree(f'{ROOT}/img',f'{OUT}/img'); os.makedirs(f'{OUT}/brand')
    for f in os.listdir(f'{ROOT}/brand'):
        if f.endswith(('.svg','.png','.ico')): shutil.copy(f'{ROOT}/brand/{f}',f'{OUT}/brand/{f}')
    shutil.copy(f'{ROOT}/brand/favicon.ico',f'{OUT}/favicon.ico')
    shutil.copy(f'{ROOT}/src/site.css',f'{OUT}/site.css'); shutil.copy(f'{ROOT}/src/site.js',f'{OUT}/site.js')
    pages={'index.html':home(),'services.html':services(),'work.html':work(),'reviews.html':reviews(),'about.html':about(),'faq.html':faq(),'contact.html':contact(),'404.html':e404()}
    for k,v in pages.items():
        if re.search(r'\{[A-Z_]+\}',re.sub(r'<script.*?</script>','',v,flags=re.S)): raise SystemExit(f'placeholder leak in {k}')
        open(f'{OUT}/{k}','w').write(v)
    open(f'{OUT}/llms.txt','w').write(llms())
    open(f'{OUT}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
    urls=''.join(f'<url><loc>{BASE}{"" if k=="index.html" else k}</loc><lastmod>2026-11-30</lastmod><priority>{"1.0" if k=="index.html" else "0.8"}</priority></url>' for k in pages if k!='404.html')
    open(f'{OUT}/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    open(f'{OUT}/.nojekyll','w').write('')
    og(); print('built',len(pages),'pages ->',OUT)
if __name__=='__main__': main()
