/* ACL Agro Farm — shared site script */
/* ================= ACL SITE JS ================= */
(function(){
  const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
  const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const yr=$('#yr');if(yr)yr.textContent=new Date().getFullYear();

  /* preloader */
  const hero=$('#hero');
  const pre=$('#pre');
  function start(){ if(pre)pre.classList.add('out'); setTimeout(()=>hero&&hero.classList.add('go'),pre?250:60); }
  if(!pre) start(); else { if(document.readyState==='complete') setTimeout(start,900); else addEventListener('load',()=>setTimeout(start,600)); setTimeout(start,3500); }

  /* hero slider */
  const slides=$$('.slide'), dotsEl=$('#dots'); let si=0, timer;
  if(slides.length>1&&dotsEl){ slides.forEach((_,i)=>{const b=document.createElement('button');b.setAttribute('aria-label','Show image '+(i+1));b.onclick=()=>show(i);dotsEl.appendChild(b)});
  const dots=[...dotsEl.children];
  function show(i){slides[si].classList.remove('on');dots[si].classList.remove('on');si=(i+slides.length)%slides.length;
    void slides[si].offsetWidth;slides[si].classList.add('on');dots[si].classList.add('on');clearTimeout(timer);timer=setTimeout(()=>show(si+1),6500)}
  show(0); } else if(slides[0]) slides[0].classList.add('on');

  /* typed words */
  const words=['Modern Farms','Hydroponic Gardens','Rooftop Farms','Cold Stores','Farmer Partnerships','A Prosperous Nepal'];
  const tEl=$('#typed'); let wi=0,ci=words[0].length,del=true;
  if(tEl)(function type(){const w=words[wi];
    if(del){ci--; if(ci<=0){del=false;wi=(wi+1)%words.length}}
    else{ci++; if(ci>=words[wi].length){del=true;tEl.textContent=words[wi];return setTimeout(type,2000)}}
    tEl.textContent=words[wi].slice(0,Math.max(ci,0));setTimeout(type,del?45:85)})();

  /* keep the headline on one line on wide screens */
  const hh=$('#hh');
  function fitH(){if(!hh)return;hh.style.fontSize='';if(innerWidth<=960)return;const max=hh.parentElement.clientWidth;let f=parseFloat(getComputedStyle(hh).fontSize);while(hh.scrollWidth>max&&f>16){f-=1;hh.style.fontSize=f+'px'}}
  fitH();addEventListener('resize',fitH);document.fonts&&document.fonts.ready.then(fitH);

  /* falling leaves canvas */
  const cv=$('#leaves'), cx=cv&&cv.getContext('2d'); let W,H,leaves=[];
  if(cv&&hero){
  function size(){W=cv.width=hero.offsetWidth;H=cv.height=hero.offsetHeight}
  size(); addEventListener('resize',size);
  const N=RM?0:(innerWidth<700?8:14);
  for(let i=0;i<N;i++) leaves.push(newLeaf(true));
  function newLeaf(r){return{x:Math.random()*W,y:r?Math.random()*H:-30,s:6+Math.random()*10,vy:.4+Math.random()*.9,vx:-.3+Math.random()*.6,a:Math.random()*6.28,va:(Math.random()-.5)*.03,sw:Math.random()*6.28,c:Math.random()<.25?'rgba(246,180,23,':'rgba(120,210,140,',o:.35+Math.random()*.45}}
  function drawLeaf(l){cx.save();cx.translate(l.x,l.y);cx.rotate(l.a);cx.fillStyle=l.c+l.o+')';cx.beginPath();cx.moveTo(0,-l.s);cx.quadraticCurveTo(l.s*.8,0,0,l.s);cx.quadraticCurveTo(-l.s*.8,0,0,-l.s);cx.fill();cx.strokeStyle='rgba(255,255,255,'+l.o*.4+')';cx.lineWidth=.8;cx.beginPath();cx.moveTo(0,-l.s);cx.lineTo(0,l.s);cx.stroke();cx.restore()}
  let heroVis=true;
  new IntersectionObserver(e=>heroVis=e[0].isIntersecting).observe(hero);
  (function loop(){ if(heroVis&&N){cx.clearRect(0,0,W,H);
    leaves.forEach((l,i)=>{l.sw+=.02;l.x+=l.vx+Math.sin(l.sw)*.6;l.y+=l.vy;l.a+=l.va;if(l.y>H+30||l.x<-40||l.x>W+40)leaves[i]=newLeaf(false);drawLeaf(l)})}
    requestAnimationFrame(loop)})();
  }

  /* nav + progress + to top */
  const nav=$('#nav'), prog=$('#prog'), tt=$('#totop');
  function onScroll(){const y=scrollY,h=document.documentElement.scrollHeight-innerHeight;
    prog.style.width=(y/h*100)+'%';
    const sc=y>(hero?hero.offsetHeight*0.6:10); document.body.classList.toggle('navsc',sc); nav.classList.toggle('sc',sc);
    tt.classList.toggle('show',y>800)}
  addEventListener('scroll',onScroll,{passive:true}); onScroll();
  tt.onclick=()=>scrollTo({top:0,behavior:'smooth'});
  const bg=$('#burger'), menu=$('#menu');
  bg.onclick=()=>{const o=menu.classList.toggle('open');bg.classList.toggle('x',o);bg.setAttribute('aria-expanded',o)};
  $$('#menu a').forEach(a=>a.addEventListener('click',()=>{menu.classList.remove('open');bg.classList.remove('x')}));

  /* counters */
  function count(el){const end=+el.dataset.count,suf=el.dataset.suf??'+',d=1800,t0=performance.now();
    (function f(t){const p=Math.min((t-t0)/d,1),e=1-Math.pow(1-p,3);el.innerHTML=Math.round(end*e).toLocaleString('en-IN')+(p===1&&suf?'<sup>'+suf+'</sup>':'');if(p<1)requestAnimationFrame(f)})(t0)}

  /* reveal observer */
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const t=e.target;t.classList.add('in');
      t.querySelectorAll&&t.querySelectorAll('[data-count]').forEach(count);
      if(t.matches('[data-count]'))count(t);
      if(t.id==='donut'||t.querySelector&&t.querySelector('#donut'))donut();
      io.unobserve(t)}),{threshold:.18,rootMargin:'0px 0px -40px 0px'});
  $$('.rv,#steps,#rm,#map').forEach(el=>io.observe(el));
  $$('.nw-item [data-count]').forEach(el=>io.observe(el));

  /* donut */
  function donut(){if(!$('#donut'))return;const C=2*Math.PI*80;$('#donut .a').style.strokeDasharray=(C*.6-4)+' '+C;
    const b=$('#donut .b');b.style.strokeDashoffset=-(C*.6);b.style.strokeDasharray=(C*.4-4)+' '+C}

  /* 3D tilt */
  if(!RM&&matchMedia('(hover:hover)').matches) $$('[data-tilt]').forEach(c=>{
    c.addEventListener('mousemove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform=`perspective(900px) rotateY(${x*10}deg) rotateX(${-y*10}deg) translateY(-6px)`});
    c.addEventListener('mouseleave',()=>c.style.transform='')});

  /* network map nodes */
  const hubs=[[95,152,'Hub 1'],[195,184,'Hub 2'],[295,210,'Hub 3'],[395,234,'Hub 4'],[490,254,'Hub 5']];
  const NS='http://www.w3.org/2000/svg', L=$('#links'), G=$('#nodes');
  if(L&&G){
  function el(t,a){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);return e}
  let seed=7;const rnd=()=>(seed=(seed*9301+49297)%233280)/233280;
  let delay=0;
  hubs.forEach((h,hi)=>{
    if(hi<hubs.length-1){const n=hubs[hi+1];L.appendChild(el('path',{class:'lnk',d:`M${h[0]} ${h[1]} Q ${(h[0]+n[0])/2} ${Math.min(h[1],n[1])-40} ${n[0]} ${n[1]}`}))}
    const k=hi<1?7:6;
    for(let i=0;i<k;i++){const a=rnd()*6.28,r=26+rnd()*30,x=h[0]+Math.cos(a)*r,y=h[1]+Math.sin(a)*r*.75;
      L.appendChild(el('line',{class:'lnk',x1:h[0],y1:h[1],x2:x,y2:y,style:'stroke-width:1;opacity:.35'}));
      const c=el('circle',{class:'pop nd',cx:x,cy:y,r:4.5});c.style.transitionDelay=(.4+delay)+'s';delay+=.03;G.appendChild(c)}
  });
  const cs=[];for(let i=0;i<14;i++){const x=60+i*35+rnd()*12;cs.push([x,(x*.21+128)+(i%2?-22:24)*(.6+rnd()*.5)])}
  cs.forEach(p=>{const r=el('rect',{class:'pop cs',x:p[0]-5,y:p[1]-5,width:10,height:10,rx:2});r.style.transitionDelay=(.6+delay)+'s';delay+=.04;G.appendChild(r)});
  hubs.forEach((h,i)=>{G.appendChild(el('circle',{class:'hub-r',cx:h[0],cy:h[1],r:9,style:`animation-delay:${i*.4}s`}));
    const c=el('circle',{class:'pop hub',cx:h[0],cy:h[1],r:10});c.style.transitionDelay=(i*.15)+'s';G.appendChild(c);
    const t=el('text',{x:h[0],y:h[1]-18,'text-anchor':'middle',class:'pop'});t.textContent=h[2];t.style.transitionDelay=(i*.15+.2)+'s';G.appendChild(t)});
  }

  /* faq accordion */
  $$('.fq button').forEach(b=>b.addEventListener('click',()=>{const f=b.parentElement,o=!f.classList.contains('open');$$('.fq').forEach(x=>{x.classList.remove('open');x.querySelector('button').setAttribute('aria-expanded','false')});if(o){f.classList.add('open');b.setAttribute('aria-expanded','true')}}));

  /* contact form → existing /api/contact endpoint */
  const f=$('#cform'), m=$('#fmsg');
  if(f) f.addEventListener('submit',async e=>{e.preventDefault();m.className='f-msg';
    const d=Object.fromEntries(new FormData(f));
    if(d.name.trim().length<2||!d.phone.trim()||d.message.trim().length<10){m.textContent='Please enter your name, phone and a message (at least 10 characters).';m.className='f-msg err';return}
    const btn=f.querySelector('button');btn.disabled=true;btn.style.opacity=.7;
    try{const r=await fetch('/api/contact',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({branchType:'head',name:d.name,phone:d.phone,email:d.email,subject:d.subject,message:d.message})});
      if(!r.ok)throw 0; f.reset(); m.textContent='Thank you! Your message has been sent. Our team will contact you soon.'; m.className='f-msg ok';}
    catch(_){m.innerHTML='Could not send right now. Please call <a href="tel:+9779812093798"><b>+977-9812093798</b></a> or message us on WhatsApp.';m.className='f-msg err'}
    btn.disabled=false;btn.style.opacity=1});
})();

/* FAQ search + filter */
(function(){
  const q=document.getElementById('faqSearch'), chips=document.getElementById('faqChips'), cnt=document.getElementById('faqCount'), empty=document.getElementById('faqEmpty');
  if(!q||!chips)return;
  const items=[...document.querySelectorAll('.fqlist .fq')]; let cat='all';
  function run(){const t=q.value.trim().toLowerCase();let n=0;
    items.forEach(it=>{const ok=(cat==='all'||it.dataset.cat===cat)&&(!t||it.textContent.toLowerCase().includes(t));it.hidden=!ok;if(ok)n++});
    cnt.textContent=n+(n===1?' answer':' answers');empty.hidden=n>0}
  q.addEventListener('input',run);
  chips.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;cat=b.dataset.cat;chips.querySelectorAll('button').forEach(x=>{x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b)});run()});
  run();
})();
/* services slider */
(function(){
  const tr=document.getElementById('svTrack');if(!tr)return;
  const cards=[...tr.children],dots=document.getElementById('svDots');
  const per=()=>Math.max(1,Math.round(tr.clientWidth/cards[0].getBoundingClientRect().width));
  const pages=()=>Math.max(1,cards.length-per()+1);
  function draw(){dots.innerHTML='';for(let i=0;i<pages();i++){const b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Go to slide '+(i+1));b.onclick=()=>go(i);dots.appendChild(b)}mark()}
  function idx(){return Math.round(tr.scrollLeft/(cards[1].offsetLeft-cards[0].offsetLeft))}
  function mark(){const i=Math.min(idx(),pages()-1);[...dots.children].forEach((d,k)=>d.classList.toggle('on',k===i))}
  function go(i){const n=pages();i=(i+n)%n;tr.scrollTo({left:cards[i].offsetLeft-cards[0].offsetLeft,behavior:'smooth'})}
  document.getElementById('svPrev').onclick=()=>go(idx()-1);
  document.getElementById('svNext').onclick=()=>go(idx()+1);
  tr.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){e.preventDefault();go(idx()+1)}if(e.key==='ArrowLeft'){e.preventDefault();go(idx()-1)}});
  let t;tr.addEventListener('scroll',()=>{clearTimeout(t);t=setTimeout(mark,80)},{passive:true});
  addEventListener('resize',draw);draw();
  if(!matchMedia('(prefers-reduced-motion: reduce)').matches){let hold=false;tr.addEventListener('pointerenter',()=>hold=true);tr.addEventListener('pointerleave',()=>hold=false);tr.addEventListener('focusin',()=>hold=true);tr.addEventListener('focusout',()=>hold=false);
    setInterval(()=>{if(!hold&&!document.hidden)go(idx()+1)},4500)}
})();
