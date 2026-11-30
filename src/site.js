/* Black Creek Customs — RGWebD design preview */
(()=>{
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>[...c.querySelectorAll(s)];
const root=document.documentElement;
/* intro: CMYK print pass (home, once per session) */
const intro=$('.intro');let started=false;
function go(){if(started)return;started=true;document.body.classList.add('go');initPeel()}
if(intro){
  let seen=false;try{seen=sessionStorage.getItem('bcc-intro')}catch(e){}
  if(RM||seen){intro.remove();requestAnimationFrame(()=>setTimeout(go,60))}
  else{try{sessionStorage.setItem('bcc-intro','1')}catch(e){}
    const done=()=>{if(!intro.isConnected)return;intro.classList.add('out');setTimeout(go,200);setTimeout(()=>intro.remove(),700);removeEventListener('keydown',k)};
    const k=e=>{if(['Escape','Enter',' '].includes(e.key))done()};
    intro.addEventListener('click',done);addEventListener('keydown',k);setTimeout(done,1650);}
}else{requestAnimationFrame(()=>setTimeout(go,60))}
/* nav */
const nav=$('.nav'),bur=$('.burger'),mm=$('.mmenu'),mbar=$('.mbar'),prog=$('.prog');
bur&&bur.addEventListener('click',()=>{const o=bur.getAttribute('aria-expanded')!=='true';bur.setAttribute('aria-expanded',o);mm.classList.toggle('open',o);document.body.style.overflow=o?'hidden':'';if(o)$('a',mm).focus()});
mm&&mm.addEventListener('keydown',e=>{if(e.key==='Escape'){bur.click();bur.focus()}});
/* scroll-linked */
const pEls=$$('[data-p]');let tick=false;
function onScroll(){
  const y=scrollY,h=root.scrollHeight-innerHeight;
  prog&&(prog.style.transform=`scaleX(${h>0?y/h:0})`);
  nav&&nav.classList.toggle('scrolled',y>40);
  mbar&&mbar.classList.toggle('show',y>innerHeight*.6);
  if(!RM)pEls.forEach(el=>{const r=el.getBoundingClientRect();const p=Math.max(-1,Math.min(1,(r.top+r.height/2-innerHeight/2)/innerHeight));el.style.setProperty('--p',p.toFixed(3))});
  $$('.tl').forEach(tl=>{const r=tl.getBoundingClientRect();let p=Math.max(0,Math.min(1,(innerHeight*.6-r.top)/r.height));if(RM)p=1;
    const prev=+(tl.dataset.max||0);if(p>prev)tl.dataset.max=p;tl.style.setProperty('--tp',p.toFixed(3));
    const st=$$('.step',tl);st.forEach((s,i)=>{const sr=s.getBoundingClientRect();if(RM||sr.top<innerHeight*.75)s.classList.add('lit')})});
  tick=false;
}
addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(onScroll)}},{passive:true});addEventListener('resize',onScroll);onScroll();
/* split text */
$$('.split').forEach(el=>{
  const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t)){f.appendChild(document.createTextNode(t));return}const w=document.createElement('span');w.className='w';const i=document.createElement('span');i.textContent=t;w.appendChild(i);f.appendChild(w)});c.replaceWith(f)}else if(c.nodeType===1&&!c.classList.contains('w'))walk(c)})};
  walk(el);$$('.w>span',el).forEach((s,i)=>s.style.transitionDelay=(.06+i*.06)+'s');
});
/* reveal */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('.rv,.split').forEach(el=>RM?el.classList.add('in'):io.observe(el));
/* counters */
const cio=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;cio.unobserve(e.target);const el=e.target,to=+el.dataset.count,dec=+(el.dataset.dec||0),fmt=v=>dec?v.toFixed(dec):Math.round(v).toString();
  if(RM){el.textContent=fmt(to);return}const from=+(el.dataset.from||0),t0=performance.now(),D=1600;
  const f=t=>{const k=Math.min(1,(t-t0)/D),e2=1-Math.pow(1-k,3);el.textContent=fmt(from+(to-from)*e2);if(k<1)requestAnimationFrame(f);else el.textContent=fmt(to)};requestAnimationFrame(f)}),{threshold:.4});
$$('[data-count]').forEach(el=>cio.observe(el));
/* live badge: Mon–Fri 9 AM–5 PM, closed Sat/Sun (America/New_York, per Google listing) */
function ny(){const p=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hourCycle:'h23'}).formatToParts(new Date());const g=t=>p.find(x=>x.type===t).value;
  return{d:['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(g('weekday')),m:(+g('hour'))*60+(+g('minute'))}}
const now=ny(),wk=now.d>=1&&now.d<=5,open=wk&&now.m>=540&&now.m<1020;
let msg;
if(open){const left=1020-now.m;msg=left<=60?`Open now · closes at 5 PM`:'Open now · until 5 PM'}
else{let nd;if(wk&&now.m<540)nd='today at 9 AM';else{const n=(now.d===5||now.d===6)?'Monday':(now.d===0?'tomorrow':'tomorrow');nd=`${n} at 9 AM`}msg=`Closed · opens ${nd}`}
$$('.status').forEach(el=>{el.classList.add(open?'open':'closed');$('b',el).textContent=msg});
$$('.hours tr[data-d]').forEach(tr=>{if(+tr.dataset.d===now.d)tr.classList.add('today')});
/* PEEL: the liner peels back from the bottom-right corner along a 45° fold */
function initPeel(){
  const st=$('[data-peel]');if(!st)return;
  if(RM){st.classList.add('no-peel','revealed');return}
  const liner=$('.liner',st),flap=$('.flap',st),tab=$('.peeltab',st);let W,H,t=0,raf,done=false;
  const clipHalf=(poly,c,keepBelow)=>{const out=[];const inside=p=>keepBelow?(p[0]+p[1]<=c):(p[0]+p[1]>=c);
    for(let i=0;i<poly.length;i++){const a=poly[i],b=poly[(i+1)%poly.length],ia=inside(a),ib=inside(b);
      if(ia)out.push(a);if(ia!==ib){const fa=a[0]+a[1]-c,fb=b[0]+b[1]-c,k=fa/(fa-fb);out.push([a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k])}}return out};
  const pp=a=>a.length?'polygon('+a.map(p=>`${p[0].toFixed(1)}px ${p[1].toFixed(1)}px`).join(',')+')':'polygon(0 0,0 0,0 0)';
  function draw(){W=st.clientWidth;H=st.clientHeight;const S=W+H,c=S*(1-t);const rect=[[0,0],[W,0],[W,H],[0,H]];
    const keep=clipHalf(rect,c,true),gone=clipHalf(rect,c,false);
    const fl=gone.map(p=>[c-p[1],c-p[0]]);
    liner.style.clipPath=pp(keep);flap.style.clipPath=pp(fl);
    const f0=c/S*100,lo=Math.max(0,(2*c-S)/S*100);
    flap.style.background=`linear-gradient(135deg,#fdfcf9 ${lo}%,#e9e4d8 ${(lo+f0)/2}%,#c8c1b1 ${f0-0.5}%,#9d968a ${f0}%)`;
    if(t>=1&&!done){done=true;st.classList.add('revealed');liner.style.display='none';flap.style.display='none'}}
  const anim=(to,dur)=>{cancelAnimationFrame(raf);const from=t,t0=performance.now();const f=n=>{const k=Math.min(1,(n-t0)/dur),e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;t=from+(to-from)*e;draw();if(k<1)raf=requestAnimationFrame(f)};raf=requestAnimationFrame(f)};
  draw();
  // start with a little lifted corner, then peel
  t=.06;draw();
  const vio=new IntersectionObserver(es=>{if(es[0].isIntersecting){vio.disconnect();setTimeout(()=>{if(!dragging&&!done)anim(1,2100)},650)}},{threshold:.35});vio.observe(st);
  let dragging=false;
  const pt=e=>{const r=st.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]};
  tab.addEventListener('pointerdown',e=>{dragging=true;cancelAnimationFrame(raf);tab.setPointerCapture(e.pointerId)});
  tab.addEventListener('pointermove',e=>{if(!dragging)return;const[x,y]=pt(e);t=Math.max(.04,Math.min(1,1-(x+y)/(W+H)));draw()});
  const up=()=>{if(!dragging)return;dragging=false;anim(1,900)};
  tab.addEventListener('pointerup',up);tab.addEventListener('pointercancel',up);
  tab.addEventListener('click',()=>{if(!dragging&&!done)anim(1,900)});
  addEventListener('resize',()=>{if(!done)draw()});
}
/* swatch tabs */
$$('.swboard').forEach(b=>{const tabs=$$('[role=tab]',b),figs=$$('figure',b);let auto=null,i0=0;
  const sel=(i,focus)=>{i0=i;tabs.forEach((t,j)=>{t.setAttribute('aria-selected',j===i);t.tabIndex=j===i?0:-1});figs.forEach((f,j)=>f.classList.toggle('on',j===i));if(focus)tabs[i].focus()};
  const stop=()=>{clearInterval(auto);auto=null};
  tabs.forEach((t,i)=>{t.addEventListener('click',()=>{stop();sel(i)});t.addEventListener('keydown',e=>{const k={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];if(k){e.preventDefault();stop();sel((i+k+tabs.length)%tabs.length,true)}else if(e.key==='Home'){e.preventDefault();stop();sel(0,true)}else if(e.key==='End'){e.preventDefault();stop();sel(tabs.length-1,true)}})});
  if(!RM){const w=new IntersectionObserver(es=>{if(es[0].isIntersecting&&auto===null&&!b.dataset.touched){auto=setInterval(()=>sel((i0+1)%tabs.length),3800)}else if(!es[0].isIntersecting)stop()},{threshold:.4});w.observe(b);
    b.addEventListener('pointerdown',()=>{b.dataset.touched=1;stop()});b.addEventListener('focusin',()=>{b.dataset.touched=1;stop()})}
});
/* gallery filters + lightbox */
$$('.filters').forEach(fl=>{const gal=document.getElementById(fl.dataset.for);$$('button',fl).forEach(b=>b.addEventListener('click',()=>{$$('button',fl).forEach(x=>x.setAttribute('aria-pressed',x===b));const f=b.dataset.f;$$('.gi',gal).forEach(g=>g.hidden=!(f==='all'||g.dataset.tags.split(' ').includes(f)))}))});
const lb=$('.tlb');
if(lb){const im=$('img',lb),cap=$('p',lb);let list=[],idx=0,last=null;
  const show=n=>{idx=(n+list.length)%list.length;const g=list[idx];im.src=g.dataset.full;im.alt=$('img',g).alt;cap.textContent=$('img',g).alt};
  const open=g=>{list=$$('.gi',g.closest('.gal')).filter(x=>!x.hidden);last=g;show(list.indexOf(g));lb.classList.add('open');lb.setAttribute('aria-hidden','false');document.body.style.overflow='hidden';requestAnimationFrame(()=>requestAnimationFrame(()=>$('.tx',lb).focus()))};
  const close=()=>{lb.classList.remove('open');lb.setAttribute('aria-hidden','true');document.body.style.overflow='';im.removeAttribute('src');last&&last.focus()};
  $$('.gal .gi').forEach(g=>g.addEventListener('click',()=>open(g)));
  $('.tx',lb).addEventListener('click',close);$('.tp',lb).addEventListener('click',()=>show(idx-1));$('.tn',lb).addEventListener('click',()=>show(idx+1));
  lb.addEventListener('click',e=>{if(e.target===lb)close()});
  document.addEventListener('keydown',e=>{if(!lb.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(idx-1);if(e.key==='ArrowRight')show(idx+1);
    if(e.key==='Tab'){const f=$$('button',lb);const a=f.indexOf(document.activeElement);if(e.shiftKey&&a<=0){e.preventDefault();f[f.length-1].focus()}else if(!e.shiftKey&&a===f.length-1){e.preventDefault();f[0].focus()}}});
  let sx=null;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{if(sx==null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>50)show(idx+(dx<0?1:-1));sx=null});
}
/* tilt + magnetic (fine pointers only) */
if(!RM&&matchMedia('(pointer:fine)').matches){
  $$('.tcard').forEach(c=>{c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform=`rotateY(${x*9}deg) rotateX(${-y*9}deg) translateY(-5px)`});c.addEventListener('pointerleave',()=>c.style.transform='')});
  $$('.mag').forEach(b=>{b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();b.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.16}px,${(e.clientY-r.top-r.height/2)*.26}px)`});b.addEventListener('pointerleave',()=>b.style.transform='')});
}
/* quote form → pre-filled text / email */
const form=$('#quote');
if(form){const pv=$('.preview',form);
  const build=()=>{const v=n=>(form.elements[n]&&form.elements[n].value||'').trim();const types=$$('input[name=ptype]:checked',form).map(x=>x.value);
    const L=['Hi Black Creek Customs, I would like a quote.'];
    if(v('fname'))L.push('Name: '+v('fname'));if(v('fphone'))L.push('Phone: '+v('fphone'));if(types.length)L.push('Project: '+types.join(', '));
    if(v('fwhat'))L.push('Vehicle / size: '+v('fwhat'));if(v('fart'))L.push('Artwork: '+v('fart'));if(v('fwhen'))L.push('Timing: '+v('fwhen'));if(v('fmsg'))L.push('Details: '+v('fmsg'));
    return L.join('\n')};
  form._build=build;
  const upd=()=>{const t=build();pv.textContent=t;const enc=encodeURIComponent(t);const ios=/iP(hone|ad|od)/.test(navigator.userAgent);
    $('#f-sms').href=`sms:+19043518776${ios?'&':'?'}body=${enc}`;$('#f-mail').href=`mailto:art@blackcreekcustoms.com?subject=${encodeURIComponent('Quote request')}&body=${enc}`};
  form.addEventListener('input',upd);form.addEventListener('change',upd);form.addEventListener('submit',e=>{e.preventDefault();upd();location.href=$('#f-sms').href});upd();
}
/* demo pill */
const demo=$('.demo');demo&&$('button',demo).addEventListener('click',()=>demo.remove());
$$('.yr').forEach(e=>e.textContent=new Date().getFullYear());
})();
