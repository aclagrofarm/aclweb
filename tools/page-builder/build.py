#!/usr/bin/env python3
"""Builds ACL Agro Farm inner pages from shared pieces (run: python3 build.py <site dir>)."""
import sys, os, html
SITE = sys.argv[1]
B = os.path.dirname(os.path.abspath(__file__))
SPRITE = open(f'{B}/sprite.html').read()
TOP = open(f'{B}/top.html').read().replace('href="#faq"', 'href="faq.html"').replace('href="#contact" class="cta"', 'href="contact.html" class="cta"')
FOOT = open(f'{B}/foot.html').read()
IMG = 'assets/images/home/'

def ico(n): return f'<span class="ico"><svg><use href="#i-{n}"/></svg></span>'
ARROW = '<svg><use href="#i-arrow"/></svg>'

def page(fname, title, desc, search, active, hero, body, extra_js=''):
    top = TOP.replace('<a href="index.html" class="on">Home</a>', '<a href="index.html">Home</a>')
    if active:
        top = top.replace(f'<a href="{active}">', f'<a href="{active}" class="on">', 1)
    out = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{title}</title>
<meta name="claude:search" content="{search}" />
<meta name="description" content="{desc}" />
<meta name="theme-color" content="#0b6b3a" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{desc}" />
<meta property="og:image" content="https://aclagrofarm.com/assets/images/og-default.jpg" />
<link rel="icon" type="image/png" href="assets/images/logo3.png" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="css/acl.css" />
</head>
<body>
<div id="prog"></div>
{SPRITE}

{top}<main>
{hero}
{body}
</main>

{FOOT}<script src="js/acl.js"></script>
{extra_js}
</body>
</html>
'''
    open(os.path.join(SITE, fname), 'w').write(out)

def phero(img, crumb, title_lines, sub, badge=None, extra='', wave='#ffffff'):
    lines = ''.join(f'<span class="ln"><span{" class=\"gold\"" if i == len(title_lines)-1 and len(title_lines) > 1 else ""}>{t}</span></span>' for i, t in enumerate(title_lines))
    b = f'<span class="badge fade-up fu1"><i>ACL</i>{badge}</span>' if badge else ''
    return f'''<section class="hero phero" id="hero">
  <div class="slides" aria-hidden="true"><div class="slide on" style="background-image:url('{IMG}{img}')"></div></div>
  <div class="hero-sun" aria-hidden="true"><div class="rays"></div><div class="core"></div></div>
  <canvas id="leaves" aria-hidden="true"></canvas>
  <div class="w">
    <nav class="crumb fade-up fu1" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span>{crumb}</nav>
    {b}
    <h1>{lines}</h1>
    <p class="sub fade-up fu3">{sub}</p>
    {extra}
  </div>
  <div class="wave"><svg viewBox="0 0 1440 80" preserveAspectRatio="none"><path d="M0 40c240 40 480 40 720 10s480-40 720 0v30H0z" fill="{wave}"/></svg></div>
</section>'''

def head(eyebrow, h2, lead='', center=True, cls='rv'):
    l = f'<p class="lead">{lead}</p>' if lead else ''
    return f'<div class="{"center " if center else ""}{cls}"><span class="eyebrow">{eyebrow}</span><h2 class="h2">{h2}</h2>{l}</div>'

def cards(items, cols=3, kind='plain'):
    out = []
    for i, it in enumerate(items):
        d = f' d{i % 4 + 1}'
        ul = ''.join(f'<li>{x}</li>' for x in it.get('ul', []))
        ul = f'<ul>{ul}</ul>' if ul else ''
        tag = f'<span class="tagline">{it["tag"]}</span>' if it.get('tag') else ''
        note = f'<p class="note">{it["note"]}</p>' if it.get('note') else ''
        more = f'<a class="more" href="{it["href"]}">{it.get("cta", "Learn more")} {ARROW}</a>' if it.get('href') else ''
        icon = ico(it['icon']) if it.get('icon') else ''
        out.append(f'<div class="card rv{d}">{icon}{tag}<h3>{it["t"]}</h3><p>{it["p"]}</p>{ul}{note}{more}</div>')
    return f'<div class="cards c{cols}">{"".join(out)}</div>'

def flow(steps, n=None):
    n = n or len(steps)
    s = ''.join(f'<div class="fs rv d{i % 5 + 1}"><h4>{t}</h4><p>{p}</p></div>' for i, (t, p) in enumerate(steps))
    return f'<div class="flow" style="--n:{n}">{s}</div>'

CTA = '''<div class="cta-band"><div class="w">
  <div><h3>Your land, our investment. Together, let's build a prosperous Nepal.</h3><p>Talk to our team today. Free consultation for landowners and farmers.</p></div>
  <a class="btn btn-green" href="tel:+9779812093798"><svg><use href="#i-phone"/></svg> +977-9812093798</a>
</div></div>'''

RISK = 'Agricultural investment carries risk; returns are not guaranteed. Terms and agreement apply. ACL Agro Farm Ltd., Kathmandu'

def fq_items(qs, cats=False):
    out = []
    for i, q in enumerate(qs):
        c = q[2] if cats else ''
        catlab = f'<span class="cat">{CATS[c]}</span>' if cats else ''
        da = f' data-cat="{c}"' if cats else ''
        out.append(f'<div class="fq"{da}><button type="button" aria-expanded="false"><span>{catlab}{q[0]}</span><i>+</i></button><div class="ans"><div><p>{q[1]}</p></div></div></div>')
    return ''.join(out)

# ------------------------------------------------------------------ ABOUT
VALUES = '''<div class="why-grid">
    <div class="wc rv d1"><span class="bn">01</span><span class="ico"><svg><use href="#i-shield"/></svg></span><h4>Integrity</h4><p>Honest communication, written agreements and responsible business conduct.</p></div>
    <div class="wc rv d2"><span class="bn">02</span><span class="ico"><svg><use href="#i-check"/></svg></span><h4>Quality</h4><p>A professional approach to every farm, every harvest and every partner.</p></div>
    <div class="wc rv d3"><span class="bn">03</span><span class="ico"><svg><use href="#i-chip"/></svg></span><h4>Innovation</h4><p>Open to the right technology, new ideas and better farming methods.</p></div>
    <div class="wc rv d1"><span class="bn">04</span><span class="ico"><svg><use href="#i-drop"/></svg></span><h4>Sustainability</h4><p>Responsible use of land, water and energy for long-term farming.</p></div>
    <div class="wc rv d2"><span class="bn">05</span><span class="ico"><svg><use href="#i-chart"/></svg></span><h4>Growth</h4><p>Progress through learning, adapting and building on real experience.</p></div>
    <div class="wc rv d3"><span class="bn">06</span><span class="ico"><svg><use href="#i-users"/></svg></span><h4>Collaboration</h4><p>Strong partnerships with farmers, communities and businesses.</p></div>
  </div>'''

ROADMAP = '''<div class="rm" id="rm"><span class="fill"></span>
    <div class="rm-i rv d1"><div class="yr">2027</div><div class="card"><h5>Foundation</h5><ul><li>Flagship integrated farm</li><li>First partner farms</li><li>ACL AGRO ERP live</li></ul></div></div>
    <div class="rm-i rv d2"><div class="yr">2029</div><div class="card"><h5>Expansion</h5><ul><li>5 provinces, 31 districts</li><li>City rooftop farming</li><li>Cold store network</li></ul></div></div>
    <div class="rm-i rv d3"><div class="yr">2032</div><div class="card"><h5>National Brand</h5><ul><li>All 7 provinces</li><li>ACL produce in markets</li><li>First export shipments</li></ul></div></div>
    <div class="rm-i rv d4"><div class="yr">2035</div><div class="card"><h5>No. 1 Network</h5><ul><li>100 partner farms in every district</li><li>Thousands of self-employed farmers</li><li>Nepal's leading agri network</li></ul></div></div>
  </div>'''

about_body = f'''
<section class="sec white"><div class="w split2">
  <div class="rv l"><div class="pic"><img src="{IMG}a1-sq.webp" alt="ACL integrated farm with greenhouse and fish pond" loading="lazy"/><span class="chip">Integrated farm model</span></div></div>
  <div class="rv r txt">
    <span class="eyebrow">Who We Are</span>
    <h2 class="h2">An agriculture company built for <em>Nepal's farmers</em></h2>
    <p>ACL Agro Farm Ltd. is a Kathmandu-based agriculture company working to modernize Nepal's farming sector. We plan, finance and build modern farms together with local farmers, then collect, store and sell what they grow.</p>
    <p>We see agriculture as more than a traditional occupation. It is a way to create jobs at home, strengthen rural communities and build a self-reliant economy, so that young Nepalis do not have to leave the country to earn a living.</p>
    <p><strong>Our goal is clear: to make ACL Nepal's No. 1 integrated agriculture network.</strong></p>
    <div class="figs" style="--n:4">
      <div class="fig"><b data-count="5" data-suf="">0</b><span>Provinces</span></div>
      <div class="fig"><b data-count="31">0</b><span>Districts</span></div>
      <div class="fig"><b data-count="14">0</b><span>Cold stores</span></div>
      <div class="fig"><b data-count="100" data-suf="">0</b><span>Farms / district target</span></div>
    </div>
  </div>
</div></section>

<section class="sec alt"><div class="w">
  {head("Purpose", "Vision, mission and <em>commitment</em>")}
  <div class="vm">
    <div class="card rv d1">{ico("globe")}<h3>Our Vision</h3><p>To become Nepal's most trusted integrated agriculture network, where every farmer has access to investment, technology and a fair market.</p></div>
    <div class="card rv d2">{ico("sprout")}<h3>Our Mission</h3><p>To build modern, profitable farms with local partners, support them with training and technology, and connect their produce to markets in Nepal and abroad.</p></div>
    <div class="card rv d3">{ico("shield")}<h3>Our Commitment</h3><p>To grow responsibly, communicate transparently and let our work, not our promises, build the trust of farmers and partners.</p></div>
  </div>
</div></section>

<section class="sec white"><div class="w">
  <div class="md rv z">
    <div class="pic"><img src="{IMG}q8.webp" alt="ACL team working with farmers in the field" loading="lazy"/></div>
    <div>
      <span class="eyebrow">Message from the Managing Director</span>
      <blockquote>Not abroad, but on our own soil. We bring the investment, the technology and the market; you bring the farming. Together we can build a prosperous Nepal.</blockquote>
      <p class="lead" style="margin-bottom:16px">ACL Agro Farm began with a simple belief: Nepal's agriculture grows stronger when experience, science and responsible technology work together. Our job is to remove the biggest barriers farmers face, which are capital, know-how and a reliable buyer, so they can focus on growing.</p>
      <cite>Managing Director<small>ACL Agro Farm Ltd., Kathmandu</small></cite>
    </div>
  </div>
</div></section>

<section class="sec alt"><div class="w">
  {head("Our Approach", "Better systems. <em>Stronger harvests.</em>", "Proven methods, adapted to Nepal's land, climate and farmers.")}
  {cards([
    dict(icon="chip", t="Smart & Precision Farming", p="Data, sensors, efficient irrigation and modern equipment to manage farms better and use resources wisely."),
    dict(icon="drop", t="Hydroponic & Vertical Farming", p="Soil-free growing that makes the most of limited space and water, with clean, pesticide-free produce."),
    dict(icon="cow", t="Scientific Livestock Management", p="Better nutrition, hygiene, housing and health care for buffalo, goats, poultry and ducks."),
    dict(icon="home", t="Greenhouse & Climate-Smart Farming", p="Protected cultivation that reduces weather risk and keeps production steady year-round."),
    dict(icon="leaf", t="Integrated Farm Systems", p="Livestock, fodder, vegetables and fish working together, so waste from one becomes input for another."),
    dict(icon="truck", t="Cold Chain & Market Linkage", p="Collection, cold storage, grading and sales that protect quality and get farmers a fair price."),
  ])}
</div></section>

<section class="sec dark"><div class="w split2">
  <div class="rv l">
    <span class="eyebrow">Flagship Model</span>
    <h2 class="h2" style="color:#fff">One integrated farm, <em>many income streams</em></h2>
    <p class="lead">Our flagship integrated farm brings crops, livestock and modern growing together on a minimum of 5 kattha of land. It is the model every ACL partner farm is built on.</p>
    <div class="figs" style="--n:4">
      <div class="fig"><b data-count="5" data-suf="">0</b><span>Buffaloes</span></div>
      <div class="fig"><b data-count="20" data-suf="">0</b><span>Goats</span></div>
      <div class="fig"><b data-count="50" data-suf="">0</b><span>Ducks</span></div>
      <div class="fig"><b data-count="5" data-suf="+">0</b><span>Kattha land</span></div>
    </div>
    <a class="btn btn-sun" href="projects.html">See Our Projects {ARROW}</a>
  </div>
  <div class="rv r"><div class="pic" style="aspect-ratio:1"><img src="{IMG}s1.webp" alt="Integrated farm with livestock sheds and greenhouses" loading="lazy"/><span class="chip">Soil-free farming · Fodder · Livestock · Fish</span></div></div>
</div></section>

<section class="sec white"><div class="w">
  {head("Core Values", "What we <em>stand for</em>")}
  {VALUES}
</div></section>

<section class="sec roadmap"><div class="w">
  {head("Roadmap 2027 – 2035", "Our path to becoming <em>Nepal's No. 1</em>", "A step-by-step plan, growing only as fast as quality and trust allow.")}
  {ROADMAP}
</div></section>
{CTA}
'''
page('about.html', 'About Us | ACL Agro Farm Ltd.', "Learn about ACL Agro Farm Ltd., a Kathmandu-based agriculture company building Nepal's integrated farming network with local farmers.",
     'About page for an agriculture company in Nepal, with its story, vision and mission, a message from the managing director, farming approach, values and roadmap. Green and gold animated company profile page.',
     'about.html',
     phero('s5.webp', '<b>About Us</b>', ['Rooted in Nepal.', 'Growing the future of farming.'], "We combine farming experience with modern technology to build profitable farms, create jobs at home and make agriculture a business Nepal can be proud of."),
     about_body)

# ------------------------------------------------------------------ SERVICES
services12 = [
    dict(icon="drop", tag="SMART FARMING", t="Smart Farming & Hydroponics", p="Modern growing systems for high-value crops.", ul=["Greenhouse, polyhouse and net-house setup", "Hydroponic and aeroponic cultivation", "Drip irrigation and automated watering", "High-value vegetable and crop planning"], href="hydroponic-farming.html"),
    dict(icon="cow", tag="LIVESTOCK", t="Modern Livestock Farming", p="Productive, healthy and well-managed animals.", ul=["Buffalo, cattle, goat, poultry and duck projects", "Modern housing, hygiene and biosecurity", "Feed management and production records", "Veterinary, health and vaccination planning"], href="dairy-farming.html"),
    dict(icon="book", tag="CONSULTANCY", t="Farm Consultancy & Planning", p="Plan right before you invest.", ul=["Land and soil suitability assessment", "Farm layout and business planning", "Crop selection, cost and market feasibility", "Project budget and risk analysis"], href="contact.html", cta="Request consultation"),
    dict(icon="drop", tag="WATER", t="Smart Irrigation & Water Management", p="More crop per drop.", ul=["Drip and sprinkler irrigation", "Timer and sensor-based irrigation", "Water collection and efficient use", "Fertigation and nutrient management"], note="System choice depends on local water, land and budget.", href="contact.html", cta="Discuss water solutions"),
    dict(icon="leaf", tag="ANIMAL NUTRITION", t="Fodder & Feed Production", p="Year-round nutrition at lower cost.", ul=["Green fodder and improved feed", "Year-round fodder planning", "Silage and hay production training", "Animal feed cost management"], href="fodder-production.html"),
    dict(icon="truck", tag="EQUIPMENT", t="Agricultural Machinery & Equipment", p="The right tools for the job.", ul=["Selection support for tools and machines", "Power tiller, sprayer, chaff cutter and more", "Rental models according to need", "Operation and maintenance training"], href="contact.html", cta="Ask about equipment"),
    dict(icon="sprout", tag="SUSTAINABILITY", t="Organic & Sustainable Agriculture", p="Healthy soil, healthy food.", ul=["Compost and vermicompost production", "Integrated Pest Management (IPM)", "Soil fertility improvement", "Farm-waste reuse"], href="contact.html", cta="Explore sustainable farming"),
    dict(icon="users", tag="TRAINING", t="Farmer Training & Skill Development", p="Practical skills that farmers use every day.", ul=["Hands-on modern farming training", "Livestock and farm management", "Youth and women agri-entrepreneurship", "Digital agriculture tools"], href="contact.html", cta="Plan a training"),
    dict(icon="chart", tag="MARKET LINKAGE", t="Agro Products Collection & Marketing", p="From farm gate to market shelf.", ul=["Collection of produce from farmers", "Sorting, grading and packaging", "Links with hotels, shops and wholesalers", "Price and demand information"], href="contact.html", cta="Discuss market access"),
    dict(icon="sprout", tag="NURSERY", t="Mushroom & Nursery Development", p="Small spaces, steady income.", ul=["Mushroom farming projects", "Plant nursery and seedling production", "Fruit and vegetable saplings", "Small-space feasibility"], href="contact.html", cta="Plan a project"),
    dict(icon="globe", tag="DIGITAL", t="Climate-Smart & Digital Agriculture", p="Technology that makes farms resilient.", ul=["Solar irrigation feasibility", "Weather and market information", "Digital farm records (ACL AGRO ERP)", "Resource monitoring"], href="contact.html", cta="Explore solutions"),
    dict(icon="home", tag="INTEGRATED", t="Integrated Farm Development", p="Complete farms, built and managed.", ul=["Livestock, vegetables, fodder and fish together", "Manure and waste management", "Setup, records and operations", "Expansion planning"], href="projects.html", cta="See projects"),
]
core = '''<div class="sv-grid">
    <a class="sv rv d1" href="contact.html" data-tilt><img src="%sa1.webp" alt="Modern integrated farm" loading="lazy" /><span class="num">01</span><div class="in"><h3>Modern Farming</h3><div class="np-t">Farm partnership</div><p>We prepare the farm and bring the technology and investment; you run it, with year-round income from crops, livestock and fish.</p><span class="go">Learn more %s</span></div></a>
    <a class="sv rv d2" href="hydroponic-farming.html" data-tilt><img src="%ss4.webp" alt="Hydroponic greenhouse" loading="lazy" /><span class="num">02</span><div class="in"><h3>Hydroponic Farming</h3><div class="np-t">Soil-free growing</div><p>Clean, pesticide-free greens grown in controlled greenhouses with far less water and several harvests a year.</p><span class="go">Learn more %s</span></div></a>
    <a class="sv rv d3" href="contact.html" data-tilt><img src="%ss5.webp" alt="Fresh vegetables" loading="lazy" /><span class="num">03</span><div class="in"><h3>City Rooftop Farming</h3><div class="np-t">Urban gardens</div><p>Turn empty rooftops in Kathmandu, Pokhara and other cities into fresh vegetable gardens for your family.</p><span class="go">Learn more %s</span></div></a>
    <a class="sv rv d4" href="cold-storage.html" data-tilt><img src="%sq10.webp" alt="Cold storage room" loading="lazy" /><span class="num">04</span><div class="in"><h3>Cold Storage</h3><div class="np-t">Post-harvest care</div><p>District cold stores that cut losses, hold produce until prices are fair and connect farms to markets.</p><span class="go">Learn more %s</span></div></a>
  </div>''' % (IMG, ARROW, IMG, ARROW, IMG, ARROW, IMG, ARROW)

services_body = f'''
<section class="sec white"><div class="w">
  <div class="sv-head"><div class="rv"><span class="eyebrow">Core Services</span><h2 class="h2">Four ways we <em>grow with you</em></h2></div>
  <p class="lead rv d2">Our main services, built around the ACL partner farm model and our national cold-chain network.</p></div>
  {core}
</div></section>

<section class="sec alt"><div class="w">
  {head("All Services", "Practical expertise for <em>every stage of the farm</em>", "From the first soil test to the final sale, our team supports farmers, landowners and agri-businesses.")}
  {cards(services12, 3)}
</div></section>

<section class="sec white"><div class="w">
  {head("How We Work", "A simple process, <em>start to finish</em>")}
  {flow([("Consultation", "Tell us about your land, goals and budget."), ("Site Assessment", "We check soil, water, access and market."), ("Plan & Agreement", "A clear plan, budget and written agreement."), ("Setup", "We build the farm and install the systems."), ("Support & Market", "Training, follow-up and a buyer for your produce.")])}
</div></section>

<section class="sec dark"><div class="w split2">
  <div class="rv l"><span class="eyebrow">For Every Farm</span><h2 class="h2" style="color:#fff">Not sure where to start? <em>Talk to our experts.</em></h2>
    <p class="lead">Whether you have 5 kattha of land, an empty rooftop or a livestock farm that needs to grow, our team will recommend the right system for your site and budget.</p>
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:22px"><a class="btn btn-sun" href="contact.html">Book a Free Consultation {ARROW}</a><a class="btn btn-glass" href="investment.html">Partner Farmer Model</a></div></div>
  <div class="rv r"><div class="pic"><img src="{IMG}q3.webp" alt="Farm consultancy and planning with farmers" loading="lazy"/></div></div>
</div></section>
{CTA}
'''
page('services.html', 'Our Services | ACL Agro Farm Ltd.', 'Modern farming, hydroponics, rooftop farming, cold storage, livestock, fodder, consultancy, training and market linkage services across Nepal.',
     'Services page for an agriculture company in Nepal, listing four core services and twelve farming services with bullet points, plus a five-step process. Animated green service cards.',
     'services.html',
     phero('s4.webp', '<b>Services</b>', ['Services that move', 'agriculture forward.'], "From smart cultivation and livestock to cold storage and market access, we support every system that makes farming productive and profitable."),
     services_body)

# ------------------------------------------------------------------ PROJECTS
projects = [
    ("s1.webp", "Nepal", "Planning", "Integrated Agriculture & Modern Farming", "A partnership-based integrated farm that brings livestock, soil-free farming, fodder and farm management together in one sustainable model.", ["Minimum 5 kattha of land", "Agriculture, livestock and modern farming", "The flagship model for partner farms"]),
    ("q2.webp", "Nepal", "Planning", "Livestock Development", "Clean housing, balanced feed, health checks and records to build productive livestock and local jobs.", ["Buffalo: 5 to start", "Goats: 20 to start", "Ducks: 50 to start"]),
    ("q10.webp", "Nepal", "Planning", "Cold Storage & Market Network", "Storage, collection, grading and distribution to protect quality, reduce losses and improve market access.", ["14 cold stores planned", "Collection, storage and distribution", "Local and new markets"]),
    ("q5.webp", "Nepal", "Planning", "Fodder Production", "A support project for reliable fodder supply, storage and lower feed costs for livestock farms.", ["Fodder selection, production and storage", "Based on land, irrigation and soil tests", "Lower animal feed costs"]),
    ("q12.webp", "Nepal", "Planning", "Agricultural Infrastructure & Development", "Phased development of animal housing, growing areas, water, power, irrigation, storage and waste management.", ["Phase one: land, market and technical feasibility", "Housing, growing area and storage", "Local permits and environmental standards"]),
    ("s6.webp", "Gulmi, Nepal", "Planning", "Modern Greenhouse Initiative", "Protected cultivation for quality vegetables, efficient water use and farmer-friendly technology.", ["Vegetables and suitable crops", "Protected environment and smart irrigation", "Location: Gulmi, Nepal"]),
]
pcards = ''.join(f'''<div class="card img rv d{i % 3 + 1}"><div class="ph"><img src="{IMG}{im}" alt="{t}" loading="lazy"/><div class="badge2"><span>{loc}</span><span class="st">{st}</span></div></div>
  <div class="bd"><h3>{t}</h3><p>{p}</p><ul>{"".join(f"<li>{x}</li>" for x in ul)}</ul></div></div>''' for i, (im, loc, st, t, p, ul) in enumerate(projects))

projects_body = f'''
<section class="sec white"><div class="w split2">
  <div class="rv l"><div class="pic" style="aspect-ratio:1"><img src="{IMG}a1-sq.webp" alt="Flagship integrated farm" loading="lazy"/><span class="chip">Featured project</span></div></div>
  <div class="rv r txt">
    <span class="eyebrow">Featured Project</span>
    <h2 class="h2">Integrated Agriculture <em>& Modern Farming</em></h2>
    <p>Our proposed flagship project combines crop production, livestock, ducks, soil-free farming, fodder and modern farm management on a minimum of 5 kattha of land. It is the blueprint for every ACL partner farm.</p>
    <div class="figs" style="--n:4">
      <div class="fig"><b data-count="5" data-suf="+">0</b><span>Kattha land</span></div>
      <div class="fig"><b data-count="5" data-suf="">0</b><span>Buffaloes</span></div>
      <div class="fig"><b data-count="20" data-suf="">0</b><span>Goats</span></div>
      <div class="fig"><b data-count="50" data-suf="">0</b><span>Ducks</span></div>
    </div>
    <a class="btn btn-green" href="investment.html">Become a Partner Farmer {ARROW}</a>
  </div>
</div></section>

<section class="sec alt"><div class="w">
  {head("Project Portfolio", "Our projects <em>&amp; activities</em>", "Every project moves forward only after a feasibility study, local needs assessment and responsible financial planning.")}
  <div class="cards c3">{pcards}</div>
  <p class="count" style="margin-top:18px;text-align:center">Figures are initial plans; final decisions follow feasibility studies and written agreements.</p>
</div></section>

<section class="sec white"><div class="w">
  {head("Status & Progress", "From concept to <em>responsible action</em>", "We track every project transparently through each stage.")}
  <div class="prog">
    <div class="pg rv d1"><span class="n">01</span><div><h4>Feasibility Study</h4><p>Land, market, cost, technical needs and legal status.</p></div><span class="s">In progress</span></div>
    <div class="pg rv d2"><span class="n">02</span><div><h4>Agreement & Approval</h4><p>Clear terms for investment, responsibilities, risk and profit sharing.</p></div><span class="s">In progress</span></div>
    <div class="pg rv d3"><span class="n">03</span><div><h4>Infrastructure</h4><p>Animal housing, growing area, water, irrigation, storage and equipment.</p></div><span class="s next">Next phase</span></div>
    <div class="pg rv d4"><span class="n">04</span><div><h4>Operation & Market</h4><p>Production, training, collection and sales through the ACL network.</p></div><span class="s next">Next phase</span></div>
  </div>
</div></section>

<section class="sec alt"><div class="w">
  {head("Project Gallery", "Ideas brought <em>closer to reality</em>")}
  <div class="gal">
    <div class="rv z"><img src="{IMG}s6.webp" alt="Integrated farm" loading="lazy"/><span>Integrated farm</span></div>
    <div class="rv z d1"><img src="{IMG}s4.webp" alt="Hydroponics" loading="lazy"/><span>Hydroponics</span></div>
    <div class="rv z d2"><img src="{IMG}s2.webp" alt="Duck and fish farming" loading="lazy"/><span>Duck &amp; fish</span></div>
    <div class="rv z d3"><img src="{IMG}q1.webp" alt="Protected cultivation" loading="lazy"/><span>Protected cultivation</span></div>
    <div class="rv z d1"><img src="{IMG}q2.webp" alt="Livestock" loading="lazy"/><span>Livestock</span></div>
    <div class="rv z d2"><img src="{IMG}q4.webp" alt="Smart irrigation" loading="lazy"/><span>Smart irrigation</span></div>
    <div class="rv z d3"><img src="{IMG}q9.webp" alt="Produce packing" loading="lazy"/><span>Market linkage</span></div>
  </div>
</div></section>
{CTA}
'''
page('projects.html', 'Projects | ACL Agro Farm Ltd.', 'Integrated farms, livestock, cold storage, fodder, infrastructure and greenhouse projects by ACL Agro Farm Ltd. across Nepal.',
     'Projects page for an agriculture company in Nepal showing a featured integrated farm project with key numbers, six project cards with status badges, a progress tracker and a photo gallery.',
     'projects.html',
     phero('s6.webp', '<b>Projects</b>', ['Building modern agriculture', 'for a prosperous Nepal.'], "Our projects connect technology, livestock, production, storage and markets into one value chain."),
     projects_body)

# ------------------------------------------------------------------ INVESTMENT
inv_faq = [
    ("Who can become a partner farmer?", "Any farmer or landowner with at least 5 kattha of suitable land can apply. Our team checks the land, water and road access before moving ahead."),
    ("How much does ACL invest?", "For a 5 kattha partner farm, investment of up to Rs. 50 Lakh is available interest-free, and the company pays the bank EMI. Exact amounts depend on the farm plan and the written agreement."),
    ("How is the profit shared?", "The operating partner farmer receives 60% and ACL receives 40% of the profit. All accounts are recorded in ACL AGRO ERP."),
    ("Are returns guaranteed?", "No. Agriculture depends on weather, disease, market prices and operating costs. No return should be assumed unless a legally valid agreement says so."),
    ("Can I review the project budget first?", "Yes. Project budgets, assumptions and supporting documents are shared and discussed before any agreement is signed."),
]
investment_body = f'''
<section class="sec partner" id="partner" style="background:linear-gradient(160deg,var(--g9),var(--g8) 60%,#0d5c34)"><div class="w">
  <div class="center rv"><span class="eyebrow">Partner Farmer Model</span>
    <h2 class="h2">You bring the land. <em>We bring everything else.</em></h2>
    <p class="lead">A simple, transparent model built so that farmers can become self-employed at home instead of leaving for work abroad.</p></div>
  <div class="pt-grid">
    <div class="steps" id="steps"><span class="bar"></span>
      <div class="step rv"><span class="n">01</span><div class="c"><h5>Apply &amp; site visit</h5><p>Share your land details. Our team visits and checks soil, water and road access.</p></div></div>
      <div class="step rv d1"><span class="n">02</span><div class="c"><h5>Agreement</h5><p>A clear written agreement on roles, investment and profit sharing.</p></div></div>
      <div class="step rv d2"><span class="n">03</span><div class="c"><h5>We build the farm</h5><p>ACL invests, brings technology and prepares the farm ready to produce.</p></div></div>
      <div class="step rv d3"><span class="n">04</span><div class="c"><h5>You run it, we support</h5><p>Training, inputs and technical follow-up; the company pays the bank EMI.</p></div></div>
      <div class="step rv d4"><span class="n">05</span><div class="c"><h5>We buy the produce</h5><p>ACL collects, stores and sells in Nepal and, in time, for export.</p></div></div>
      <div class="step rv d5"><span class="n">06</span><div class="c"><h5>Share the profit</h5><p>60% to the operating farmer, 40% to the company, recorded in ACL AGRO ERP.</p></div></div>
    </div>
    <div class="split rv z">
      <h4 style="font-size:1.1rem">Profit Sharing</h4>
      <div class="donut" id="donut">
        <svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="80" stroke="rgba(255,255,255,.08)"/><circle class="a" cx="100" cy="100" r="80"/><circle class="b" cx="100" cy="100" r="80"/></svg>
        <div class="mid"><b>60/40</b><small>Profit split</small></div>
      </div>
      <div class="legend"><span><i style="background:var(--sun)"></i>60% Partner farmer</span><span><i style="background:var(--g5)"></i>40% ACL</span></div>
      <div class="offer"><span>With just 5 kattha of land</span><b>Investment up to Rs. 50 Lakh, interest-free!</b></div>
      <a class="btn btn-glass" style="margin-top:20px" href="investment-apply.html">Apply as Partner Farmer {ARROW}</a>
      <p class="risk2">{RISK}</p>
    </div>
  </div>
</div></section>

<section class="sec white"><div class="w">
  {head("Opportunity Areas", "Where you can <em>invest with us</em>", "Areas we evaluate for partnership, subject to feasibility, approvals and funding.")}
  {cards([
    dict(icon="cow", t="Livestock & Dairy", p="Dairy, goat and duck farming, animal nutrition and farm management."),
    dict(icon="drop", t="Modern Agricultural Systems", p="Greenhouses, hydroponics and aeroponics where technically and commercially right."),
    dict(icon="leaf", t="Fodder & Feed", p="Better fodder supply, feed management and efficient use of farm resources."),
    dict(icon="snow", t="Cold Storage & Infrastructure", p="Storage, irrigation, water management, equipment and farm facilities."),
    dict(icon="home", t="City Rooftop Farming", p="Hydroponic rooftop gardens for homes and buildings in Nepal's cities."),
    dict(icon="users", t="Branch & Agent Partnerships", p="Represent ACL in your district and grow with the national network.", href="agent-apply.html", cta="Apply as agent"),
  ], 3)}
</div></section>

<section class="sec alt"><div class="w">
  {head("Partnership Models", "Choose how you <em>collaborate</em>")}
  {cards([
    dict(icon="sprout", tag="MOST POPULAR", t="Partner Farmer", p="You provide 5+ kattha of land and run the farm; ACL invests, builds, buys the produce and shares profit 60/40."),
    dict(icon="book", t="Project-Based Collaboration", p="Work together on a defined project with agreed goals, responsibilities, budget and reporting."),
    dict(icon="truck", t="Equipment or Infrastructure", p="Contribute equipment, facilities or other resources under a documented agreement."),
    dict(icon="chart", t="Equity or Capital Participation", p="Considered only after review of legal structure, approvals, valuation, ownership terms and applicable law."),
  ], 4)}
</div></section>

<section class="sec white"><div class="w">
  {head("The Process", "How investment <em>works</em>")}
  {flow([("Enquiry", "Tell us your interest and preferred sector."), ("Discussion", "Scope, goals and needs."), ("Project Review", "Feasibility, costs and risks."), ("Due Diligence", "Documents, land and finances verified."), ("Agreement", "Terms, roles and exit written down."), ("Launch & Monitor", "Start only when everything is in place.")], 6)}
  <div class="notice rv">{ico("shield")}<div><h4>Transparency & risk disclosure</h4><p>Agriculture and livestock businesses face production, disease, weather, market-price, cost and financing risks. Projections are not guarantees, and ACL never presents an unverified forecast as a guaranteed return. Please review all information and seek independent financial and legal advice before you commit.</p></div></div>
</div></section>

<section class="sec faq"><div class="w fq-grid">
  <div class="rv l"><span class="eyebrow">Investment FAQ</span><h2 class="h2">Questions investors <em>ask us</em></h2><p class="lead">Need more detail? Our partnership desk will walk you through every step.</p>
    <a class="btn btn-green" style="margin-top:18px" href="investment-apply.html">Apply Now {ARROW}</a></div>
  <div class="rv r">{fq_items(inv_faq)}<p class="risk2" style="color:var(--mute)">{RISK}</p></div>
</div></section>
{CTA}
'''
page('investment.html', 'Investment & Partnership | ACL Agro Farm Ltd.', 'Partner with ACL Agro Farm: with 5 kattha of land, get up to Rs. 50 Lakh interest-free investment and a 60/40 profit share. Explore investment opportunities.',
     'Investment page for an agriculture company in Nepal explaining the partner farmer model with a 60/40 profit split chart, opportunity areas, partnership models, a six-step process, risk disclosure and FAQ.',
     'investment.html',
     phero('s2.webp', '<b>Investment</b>', ['Invest in farms.', 'Grow with Nepal.'], "Partner with ACL as a farmer, landowner or investor. We bring capital, technology and a guaranteed buyer, and every rupee is tracked transparently.",
           wave='#06331c', extra='<div class="pills fade-up fu4"><span><svg><use href="#i-check"/></svg>Up to <b>Rs. 50 Lakh</b> interest-free</span><span><svg><use href="#i-check"/></svg>Profit share <b>60% / 40%</b></span><span><svg><use href="#i-check"/></svg>Company pays the bank EMI</span></div>'),
     investment_body)

# ------------------------------------------------------------------ INVESTMENT APPLY
apply_body = f'''
<section class="sec alt"><div class="w split2" style="align-items:start;grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr)">
  <div class="formcard rv l">
    <span class="eyebrow">Application Form</span>
    <h2 class="h2" style="font-size:clamp(1.5rem,2.6vw,2rem)">Tell us about yourself and your land</h2>
    <form class="f" data-form="investment" novalidate>
      <div class="fld"><input id="fullName" name="fullName" placeholder=" " required /><label for="fullName">Full name *</label></div>
      <div class="fld"><input id="phone" name="phone" type="tel" placeholder=" " required /><label for="phone">Phone number *</label></div>
      <div class="fld"><input id="email" name="email" type="email" placeholder=" " /><label for="email">Email (optional)</label></div>
      <div class="fld"><input id="district" name="district" placeholder=" " required /><label for="district">District *</label></div>
      <div class="fld"><input id="municipality" name="municipality" placeholder=" " /><label for="municipality">Municipality</label></div>
      <div class="fld"><select id="farmingSector" name="farmingSector" required><option value="">Select a sector</option><option>Integrated Farm (Partner Farmer)</option><option>Hydroponic Farming</option><option>City Rooftop Farming</option><option>Greenhouse Farming</option><option>Dairy Farming</option><option>Goat Farming</option><option>Poultry Farming</option><option>Fodder Production</option><option>Cold Storage</option></select><label for="farmingSector">Interested sector *</label></div>
      <div class="fld"><input id="investmentAmount" name="investmentAmount" type="number" min="10000" placeholder=" " required /><label for="investmentAmount">Proposed investment (NPR) *</label></div>
      <div class="fld"><select id="partnershipModel" name="partnershipModel"><option value="">Select a model</option><option>Partner Farmer (5 kattha, 60/40)</option><option>Project-Based Collaboration</option><option>Operational Partnership</option><option>Equipment or Infrastructure</option><option>Equity Partnership</option></select><label for="partnershipModel">Preferred partnership model</label></div>
      <div class="fld full"><textarea id="message" name="message" placeholder=" "></textarea><label for="message">Land size, location and anything else we should know</label></div>
      <label class="chk"><input id="privacyConsent" name="privacyConsent" type="checkbox" required /><span>I agree that ACL Agro Farm Ltd. may process the information I provide according to the <a href="privacy-policy.html" style="color:var(--g7);font-weight:700">privacy policy</a>.</span></label>
      <button class="btn btn-green" type="submit">Submit Application {ARROW}</button>
      <div class="application-reference"></div>
    </form>
  </div>
  <aside class="ct-info side rv r">
    <span class="eyebrow" style="color:var(--sun)">What happens next</span>
    <h3 style="font-size:1.3rem;margin:10px 0 4px;position:relative;z-index:1">Four simple steps</h3>
    <ol style="position:relative;z-index:1">
      <li><div><b>We call you</b>Our team contacts you within one working day.</div></li>
      <li><div><b>Site visit</b>We check your land, water and road access.</div></li>
      <li><div><b>Plan &amp; agreement</b>You receive a clear farm plan and written terms.</div></li>
      <li><div><b>Farm setup</b>We build the farm and you start producing.</div></li>
    </ol>
    <div class="ct-row"><span class="ico"><svg><use href="#i-phone"/></svg></span><div><small>Questions? Call or WhatsApp</small><a href="tel:+9779812093798">+977-9812093798</a></div></div>
    <p class="risk2" style="position:relative;z-index:1">{RISK}</p>
  </aside>
</div></section>
'''
page('investment-apply.html', 'Apply for Investment | ACL Agro Farm Ltd.', 'Apply to become an ACL partner farmer or investor. Submit your details and our team will contact you within one working day.',
     'Application form page for farmers and investors to apply for an agriculture partnership, with a floating-label form and a side panel describing the next steps.',
     'investment.html',
     phero('s6.webp', '<a href="investment.html">Investment</a><span>/</span><b>Apply</b>', ['Start your farm', 'partnership today.'], "It takes less than two minutes. Share your details and our partnership team will get back to you within one working day.", wave='#fbf8f1'),
     apply_body, '<script src="js/forms.js"></script>')

# ------------------------------------------------------------------ CONTACT
contact_body = f'''
<section class="white" style="padding-bottom:60px"><div class="w">
  <div class="info4">
    <div class="card rv d1">{ico("pin")}<h3>Visit Us</h3><p>Head Office<br/>Dillibazar, Kathmandu, Nepal</p></div>
    <div class="card rv d2">{ico("phone")}<h3>Call / WhatsApp</h3><p><a href="tel:+9779812093798">+977-9812093798</a></p></div>
    <div class="card rv d3">{ico("mail")}<h3>Email</h3><p><a href="mailto:info@aclagrofarm.com">info@aclagrofarm.com</a></p></div>
    <div class="card rv d4">{ico("clock")}<h3>Office Hours</h3><p>Sunday – Friday<br/>9:00 AM – 5:00 PM</p></div>
  </div>
</div></section>

<section class="sec contact alt" id="contact" style="padding-top:20px"><div class="w ct-grid">
  <div class="rv l">
    <div class="ct-info">
      <span class="eyebrow" style="color:var(--sun)">Get in Touch</span>
      <h2 class="h2" style="color:#fff">Let's grow <em>together</em></h2>
      <p class="lead">Partnership, rooftop farming, cold storage or a simple question: our team will call you back.</p>
      <div class="ct-row"><span class="ico"><svg><use href="#i-pin"/></svg></span><div><small>Head Office</small>Dillibazar, Kathmandu, Nepal</div></div>
      <div class="ct-row"><span class="ico"><svg><use href="#i-phone"/></svg></span><div><small>Phone / WhatsApp</small><a href="tel:+9779812093798">+977-9812093798</a></div></div>
      <div class="ct-row"><span class="ico"><svg><use href="#i-mail"/></svg></span><div><small>Email</small><a href="mailto:info@aclagrofarm.com">info@aclagrofarm.com</a></div></div>
      <div class="socials">
        <a href="https://www.facebook.com/profile.php?id=1322054184332103" target="_blank" rel="noopener" aria-label="Facebook"><svg><use href="#i-fb"/></svg></a>
        <a href="https://www.instagram.com/aclagro.farm" target="_blank" rel="noopener" aria-label="Instagram"><svg><use href="#i-ig"/></svg></a>
        <a href="https://www.youtube.com/@aclagrofarm" target="_blank" rel="noopener" aria-label="YouTube"><svg><use href="#i-yt"/></svg></a>
        <a href="https://wa.me/9779812093798" target="_blank" rel="noopener" aria-label="WhatsApp"><svg><use href="#i-wa"/></svg></a>
      </div>
    </div>
    <div class="mapbox"><iframe title="ACL Agro Farm head office map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=Dillibazar,%20Kathmandu,%20Nepal&amp;z=15&amp;output=embed"></iframe></div>
  </div>
  <div class="formcard rv r">
    <span class="eyebrow">Send an Inquiry</span>
    <h2 class="h2" style="font-size:clamp(1.5rem,2.6vw,2rem)">We reply within one working day</h2>
    <form class="f" id="cform" novalidate>
      <div class="fld"><input id="c-name" name="name" placeholder=" " required /><label for="c-name">Full name *</label></div>
      <div class="fld"><input id="c-phone" name="phone" type="tel" placeholder=" " required /><label for="c-phone">Phone *</label></div>
      <div class="fld"><input id="c-email" name="email" type="email" placeholder=" " /><label for="c-email">Email (optional)</label></div>
      <div class="fld"><select id="c-sub" name="subject" required>
        <option>Partner Farmer (5 kattha offer)</option><option>Modern Farming</option><option>Hydroponic Farming</option><option>City Rooftop Farming</option><option>Cold Storage</option><option>Investment</option><option>Branch / Agent</option><option>Training</option><option>Other</option>
      </select><label for="c-sub">Subject *</label></div>
      <div class="fld full"><textarea id="c-msg" name="message" placeholder=" " required></textarea><label for="c-msg">Your message *</label></div>
      <div class="f-msg" id="fmsg" role="status"></div>
      <button class="btn btn-green" type="submit">Send Message {ARROW}</button>
    </form>
  </div>
</div></section>

<section class="sec white"><div class="w">
  {head("Our Network", "Reaching farmers <em>across Nepal</em>", "Province hubs and district branches bring ACL services close to every farmer.")}
  <div class="stat-grid st4 rv" style="transform:none;margin-top:36px">
    <div class="stat"><b data-count="5" data-suf="">0</b><span>Provinces</span><small>Phase one</small></div>
    <div class="stat"><b data-count="31">0</b><span>Districts</span><small>Branch network</small></div>
    <div class="stat"><b data-count="14">0</b><span>Cold Stores</span><small>Planned network</small></div>
    <div class="stat"><b data-count="100" data-suf="">0</b><span>Per District</span><small>Partner farm target</small></div>
  </div>
  <div class="center rv" style="margin-top:30px"><a class="btn btn-green" href="agent-apply.html">Become a Branch / Agent Partner {ARROW}</a></div>
</div></section>
'''
page('contact.html', 'Contact Us | ACL Agro Farm Ltd.', 'Contact ACL Agro Farm Ltd., Dillibazar, Kathmandu. Call or WhatsApp +977-9812093798 or email info@aclagrofarm.com.',
     'Contact page for an agriculture company in Kathmandu with contact cards, an inquiry form, a map of the head office and network figures.',
     'contact.html',
     phero('a1.webp', '<b>Contact</b>', ["We're here to help", 'you grow.'], "Call, WhatsApp, email or visit our head office in Dillibazar, Kathmandu. Our team is ready to answer your questions."),
     contact_body)

# ------------------------------------------------------------------ FAQ
CATS = {"partner": "Partnership", "services": "Services", "farming": "Farming", "company": "Company"}
faqs = [
    ("How much land do I need to become a partner farmer?", "You can apply with at least 5 kattha of land. Our team checks the land, water and road access, then recommends the right farming system.", "partner"),
    ("Who invests in the farm?", "ACL brings the investment and technology to set up the farm. On 5 kattha, up to Rs. 50 Lakh of interest-free investment is available, and the company pays the bank EMI. All terms are written in the agreement.", "partner"),
    ("How is the profit shared?", "The operating partner farmer receives 60% and the company receives 40% of the profit. All accounts are kept transparently in ACL AGRO ERP.", "partner"),
    ("Who buys the produce?", "ACL buys the produce and sells it across Nepal through our cold storage and market network, with the aim of exporting abroad in future.", "partner"),
    ("Does ACL guarantee investment returns?", "No. Agricultural investment involves risk and returns are not guaranteed. Please review the written terms and seek independent financial and legal advice before investing.", "partner"),
    ("What should I include in a project inquiry?", "Your location, land size, project purpose, crops or livestock involved, current stage and the support you need. Never send passwords or banking credentials.", "partner"),
    ("What services does ACL Agro Farm provide?", "Modern farming, hydroponic and aeroponic farming, city rooftop farming, greenhouse cultivation, livestock and dairy, fodder production, cold storage, consultancy, training and market linkage.", "services"),
    ("Do you set up rooftop hydroponic gardens for homes?", "Yes. City rooftop farming is one of our core services. Contact us with your location and rooftop size and we will suggest a suitable setup.", "services"),
    ("Can you help plan a greenhouse project?", "Yes. Share your crop, site and production goals through the inquiry form and our team will review your plan.", "services"),
    ("Is consultancy and training available?", "Yes. We offer farm planning, consultancy and hands-on farmer training. Tell us the topic, number of participants and location.", "services"),
    ("Do you provide livestock, dairy or fodder guidance?", "Yes. Livestock and dairy farming, along with fodder and feed production, are part of our core work.", "services"),
    ("Can I start modern farming on a small plot?", "Yes. The right system depends on your land, water, crop, budget and market. Share these details and we will recommend a method.", "farming"),
    ("What is the difference between hydroponic and aeroponic farming?", "Both grow plants without soil. Hydroponics feeds roots through nutrient-rich water, while aeroponics sprays nutrients as a mist around hanging roots.", "farming"),
    ("Why should I test my soil?", "A soil test shows which nutrients your land needs, so you spend less on inputs and get better harvests.", "farming"),
    ("How can I reduce water use on my farm?", "Drip irrigation, good scheduling, fixing leaks, mulching and choosing the right system for your crop can all save water.", "farming"),
    ("Where is your head office?", "Our head office is in Dillibazar, Kathmandu, Nepal. Please call before visiting to confirm availability.", "company"),
    ("What are your office hours?", "Sunday to Friday, 9:00 AM to 5:00 PM.", "company"),
    ("How can I become a branch or agent partner?", "Apply through the Become an Agent page. Our team will contact you about the opportunities in your district.", "company"),
    ("How do I request a consultation?", "Send an inquiry through the Contact page or WhatsApp us on +977-9812093798 with your name, location and what you need.", "company"),
]
chips = '<button class="on" data-cat="all" aria-pressed="true">All</button>' + ''.join(f'<button data-cat="{k}" aria-pressed="false">{v}</button>' for k, v in CATS.items())
faq_body = f'''
<section class="sec faq"><div class="w">
  {head("Help Center", "Frequently asked <em>questions</em>", "Search or filter by topic. Can't find your answer? Contact us any time.")}
  <div class="toolbar rv"><label class="search"><svg><use href="#i-search"/></svg><input id="faqSearch" type="search" placeholder="Search questions..." aria-label="Search questions"/></label><div class="chips" id="faqChips">{chips}</div></div>
  <p class="count" id="faqCount"></p>
  <div class="fqlist rv">{fq_items(faqs, cats=True)}<p class="empty" id="faqEmpty" hidden>No answers match your search. Try another word or <a href="contact.html" style="color:var(--g7);font-weight:700">ask us directly</a>.</p></div>
  <p class="risk2" style="color:var(--mute);text-align:center">{RISK}</p>
</div></section>
<section class="sec white"><div class="w split2">
  <div class="rv l"><span class="eyebrow">Still have questions?</span><h2 class="h2">Talk to a real person <em>today</em></h2><p class="lead">Our team speaks with farmers every day. Call, WhatsApp or send a message and we will explain everything clearly.</p>
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:22px"><a class="btn btn-green" href="contact.html">Contact Us {ARROW}</a><a class="btn btn-sun" href="https://wa.me/9779812093798" target="_blank" rel="noopener"><svg><use href="#i-wa"/></svg> WhatsApp</a></div></div>
  <div class="rv r"><div class="pic"><img src="{IMG}q3.webp" alt="ACL team talking with farmers" loading="lazy"/></div></div>
</div></section>
'''
page('faq.html', 'FAQ | ACL Agro Farm Ltd.', 'Answers to common questions about ACL partner farms, investment, profit sharing, services, farming and our office.',
     'FAQ page for an agriculture company with a search box, topic filter chips and an accordion of questions and answers about partnership, services, farming and the company.',
     'faq.html',
     phero('s1.webp', '<b>FAQ</b>', ['Questions?', "We've got answers."], "Everything you need to know about partner farms, investment, our services and modern farming.", wave='#fbf8f1'),
     faq_body)
print('built')
