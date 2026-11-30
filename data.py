# -*- coding: utf-8 -*-
"""All sourced facts for the Black Creek Customs demo. See notes.md for sources."""
NAME='Black Creek Customs'
PHONE='(904) 351-8776'; TEL='tel:+19043518776'; SMS='+19043518776'
EMAIL='art@blackcreekcustoms.com'  # as published on YellowPages / directory listings — please confirm
STREET='2747 Blanding Blvd #103'; CITY='Middleburg'; REGION='FL'; ZIP='32068'
ADDR=f'{STREET}, {CITY}, {REGION} {ZIP}'
LAT,LNG=30.0589526,-81.8780179
GMAPS='https://www.google.com/maps/place/Black+Creek+Customs/@30.0589526,-81.8780179,17z/data=!4m6!3m5!1s0x88e5dd5f1bf706fb:0xa80f9405febd19e9!8m2!3d30.0589526!4d-81.8780179!16s%2Fg%2F1ptw924sp'
DIRS='https://www.google.com/maps/dir/?api=1&destination=Black+Creek+Customs,+2747+Blanding+Blvd+%23103,+Middleburg,+FL+32068'
FB='https://www.facebook.com/blackcreekcustoms/'; IG='https://www.instagram.com/blackcreek.customs/'
RATING='5.0'; COUNT=60
HOURS=[('Monday','9 AM – 5 PM'),('Tuesday','9 AM – 5 PM'),('Wednesday','9 AM – 5 PM'),('Thursday','9 AM – 5 PM'),('Friday','9 AM – 5 PM'),('Saturday','Closed'),('Sunday','Closed')]
WAYBACK='https://web.archive.org/web/20250424195845/https://blackcreekcustoms.com/'
WB_SIGNS='https://web.archive.org/web/20250519102759/https://blackcreekcustoms.com/pages/signs-graphics-banners'
WB_WINDOW='https://web.archive.org/web/20250424201355/https://blackcreekcustoms.com/pages/window-wall-graphics'
WB_PRINT='https://web.archive.org/web/20210125133522/https://blackcreekcustoms.com/pages/mailing-printing'

# Google reviews, word for word (Maps Reviews tab, 2026-11-30). stars=5 only where a mirror (904biz.com) shows the individual 5.
REVIEWS=[
 dict(n='Daniel Buchanan',age='6 years ago',stars=5,t="Black Creek Customs is the place to go if you need any custom shirts, banners, signs, or vehicle wraps. I personally had four large signs made by them but I've seen their other project/jobs and they look great as well. A++. The quality of materials and workmanship put into their projects sets the standard and are designed to last. You will not be disappointed trusting Black Creek Customs with your printing and vinyl needs. Give them a call today.",reply="Thank you for the awesome review Daniel! It was great working with you! Looking forward to future projects.",tag='signs'),
 dict(n='Ryan Allen',age='8 years ago',stars=None,t="Black Creek Customs designed and installed a custom wrap for my boat. Words can't express how AWESOME this wrap is! The boat definitely stands out in the crowd and draws a lot of attention now. The entire process from design to installation was a very fun experience. The price was extremely competitive. The material and printing is superb. The colors are really bright. If you are in the market for a wrap on your boat, car or trailer I would take it to Black Creek Customs.",tag='boats'),
 dict(n='Austin Brown',age='3 years ago',stars=None,lg=True,t="These guys wrapped my pressure washing truck and trailer. I'm pretty picky about what I want, and it started with a pretty daunting email from me to them with all the details of what I want. Their graphic designer pretty much nailed it from the beginning, and then they did well on the installation. People were responsive, friendly, and professional. The price was reasonable. I'm happy.",tag='wraps'),
 dict(n='Kelli Klenk',age='2 years ago',stars=5,t="We are so happy with the work done by Cade at Black Creek Customs! Our window came out better than I imagined & he was super kind & helpful throughout the process. Highly recommend using them for all your signage needs!",tag='windows'),
 dict(n='Brian Silvers',age='8 years ago',stars=5,t="Black Creek Customs does amazing work! Professional and timely service it's my go to shop always. I've had Nelson wrap 3 different vehicles for me and they have come out flawless every time. Not to mention pricing is on point as well. I highly recommend them to anyone who wants clean, quality work done!",tag='wraps'),
 dict(n='Billy Price',age='6 years ago',stars=5,t="Nelson provides amazing service and great products! We had him make our shop signage for the front of our building and out by the road. They have held up to the harsh Florida sun. He is our go-to for all of our signage needs and we highly recommend him!",tag='signs'),
 dict(n='Neal Torley',age='6 years ago',stars=5,t="I have placed multiple orders with Black Creek Customs. I'm always last minute and always needing the products ASAP. Nelson has went above and beyond every time and not only met my expectations but exceeded them with the awesome design work he has done for me. Creating logos, printing in bulk, even working with other vendors to finish a job when he did not have the machinery for what I was requesting done. If you're looking for quality work, wholesome service, and divine products Black Creek Customs is the place!",tag='design'),
 dict(n='Matthew Shipman',age='6 years ago',stars=None,t="Black Creek Customs does an amazing job!! They have helped us out so much with fulfilling our business needs! They help us out from yard signs, hats, shirts, decals, and soon to be re-lettering our trailer. We will always use Nelson and his team!",tag='apparel'),
]
# Testimonials printed on their own website (Wayback 2025-04-24)
SITE_TESTIMONIALS=[
 ('Matt M.','These guys are incredible! Everything they did for us has been excellent, exactly what we wanted, and completed on time.'),
 ('Alex R.','Really helped us create and get our image out there. We use them for everything from vehicle wraps to shirts and hats. They are always professional yet still have that family next door feel. BCC always comes through for our company. Wouldn\'t use anyone else.'),
 ('Eva M.','Top quality service with quick turn around. Very helpful and will gladly recommend. The work was expertly done on my custom T-shirts.'),
]
# Review topic chips shown on the Google listing
TOPICS=[('design',12),('logos',6),('vehicle wraps',5),('decals',5),('banners',3),('on-time work',3),('custom shirts',2),('yard signs',2),('vinyl needs',2),('letterhead & business cards',2)]

# Photo set: (file, alt/caption, tags)
G=lambda f,a,t: dict(f=f,a=a,t=t)
PH={
 'hex':G('hex-wrap-pickup','Blue hexagon-pattern printed wrap on a pickup truck inside the shop','vehicles'),
 'chrome':G('color-shift-chrome-wrap','Gold-to-chrome color-shift wrap on the hood of a grey luxury sedan','vehicles'),
 'store':G('storefront-blanding-blvd','Black Creek Customs storefront on Blanding Blvd with Wraps, Graphics, Signs signage','shop'),
 'lobby':G('lobby-bc-customs-counter','Front counter wrapped in the BC Customs logo reading Wraps, Signs, Shirts','shop'),
 'prod':G('shop-graphic-production','A team member working on a printed graphic in front of the vinyl roll rack','shop'),
 'lam':G('laminator-vinyl-rolls','Large-format laminator and vinyl rolls in the production room','shop'),
 'printer':G('wide-format-printer','Wide-format printer running a full-color graphic','shop'),
 'swatch':G('vinyl-color-swatch-fan','A color swatch fan held open in the shop','shop'),
 'plaque':G('acrylic-recognition-piece','Printed acrylic recognition piece reading: Centerpoint Baptist Church hereby honors Clay County Sheriff\'s Department','signs'),
 'showroom':G('showroom-sample-wall','Showroom wall with sample signs: Ask about acrylic lettering, Ask us about one-way window graphics','shop'),
 'early':G('early-shop-total-body-wrap','Red, black and white wrap on a lifted SUV outside an earlier Black Creek Customs shop front','vehicles'),
 'shoptruck':G('bc-customs-shop-truck','The shop\'s own black and yellow BC Customs truck parked outside an earlier metal-building shop','vehicles'),
 'flagtruck':G('stars-and-stripes-fleet-truck','Stars-and-stripes wrap on a flatbed truck in front of the Blanding Blvd storefront','fleet'),
 'rush':G('rush-truck-centers-hood-wrap','Black, yellow and red fleet graphics on a service truck hood','fleet'),
 'rushcare':G('rushcare-mobile-service-truck','Full fleet graphics on a mobile service truck and utility body','fleet'),
 'roof':G('rooftop-restorations-pickup','Lettering and logo graphics on a white contractor pickup','fleet'),
 'van':G('shelter-van-wrap-side','Full-color printed wrap on an animal shelter cargo van','fleet'),
 'vanrear':G('shelter-van-wrap-rear','Rear three-quarter view of the printed animal shelter van wrap','fleet'),
 'trailer':G('detailing-trailer-wrap','Printed wrap on an enclosed trailer for a mobile detailing business','fleet'),
 'barge':G('marine-construction-barge','Hull lettering and logo on a marine construction work barge at the dock','boats'),
 'bargeyard':G('marine-construction-barge-yard','Marine construction barge lettering, seen from the boat yard','boats'),
 'uncharted':G('uncharted-boat-lettering','Custom "Uncharted" hull lettering on a grey center-console boat','boats'),
 'dc':G('debt-collector-bay-boat','Teal bay boat with custom "Debt Collector" hull lettering and matching DC motor cowling','boats'),
 'icecream':G('ice-cream-trailer-wrap','Cow-print wrap on an ice cream concession trailer','fleet'),
 'wholesale':G('wholesale-parts-van-wrap','Window-perf photo graphics and lettering on a parts delivery van','fleet'),
 'dreamette':G('dreamette-window-graphics','Full storefront window graphics for an ice cream shop','storefronts'),
 'luke':G('gift-shop-dimensional-letters','Raised lettering on an arched entrance for a gift shop','signs'),
 'hvac':G('hvac-van-wrap','Full printed wrap on a heating and air conditioning service van (from their original website)','fleet'),
 'bbq':G('bbq-catering-van-wrap','Photo-printed wrap on a BBQ catering van outside the Blanding Blvd shop (from their original website)','fleet'),
 'grocery':G('grocery-delivery-van-wrap','Bright green wrap on a grocery delivery van (from their original website)','fleet'),
 'mural':G('flag-wall-mural','Large distressed-flag wall graphic installed in a commercial interior','storefronts'),
}
