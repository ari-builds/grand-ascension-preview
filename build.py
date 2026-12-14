#!/usr/bin/env python3
"""Builds every page of the Grand Ascension preview from shared parts."""
import re
FONTS = open('/tmp/ga_fonts.txt').read() if False else '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,500&family=Outfit:wght@400;500;600;700&display=swap" rel="stylesheet">'
SMS = 'sms:+16176397975?&body=CREDIT'
NAV = [('index.html', 'Home'), ('how-it-works.html', 'How it works'), ('services.html', 'Packages'),
       ('about.html', 'About'), ('areas.html', 'Areas'), ('blog.html', 'Blog'), ('partners.html', 'Partners'),
       ('faq.html', 'FAQ'), ('fit.html', 'Which option fits me?'), ('contact.html', 'Contact')]

EXTRA_CSS = r"""
.regs{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px;margin-top:22px}
.reg{background:#fff;border:1px solid rgba(0,0,0,.08);border-radius:18px;padding:20px 22px}
.reg h3{margin:0 0 6px;font-size:1.15rem}.reg p{margin:0;color:var(--mute);font-size:.92rem;line-height:1.5}
.map svg text{font-size:13px}
@media(max-width:768px){.map svg text{font-size:22px}.map svg text.minor{display:none}}

.phero{padding:70px 0 40px}.phero h1{font-size:clamp(2.4rem,5vw,3.8rem);max-width:18ch}.phero p{color:var(--mute);font-size:1.15rem;max-width:56ch;margin-top:16px}
.crumb{font-size:.85rem;color:var(--mute);margin-bottom:14px}.crumb a{color:var(--mute)}
.nl a.on{color:var(--ink);font-weight:600}
/* scroll timeline */
.tl{position:relative;padding-left:46px;max-width:760px}
.tl .rail{position:absolute;left:14px;top:6px;bottom:6px;width:3px;background:var(--line);border-radius:3px}
.tl .fill{position:absolute;left:14px;top:6px;width:3px;height:0;background:var(--gold);border-radius:3px}
.tl .it{position:relative;padding:0 0 46px}
.tl .it::before{content:"";position:absolute;left:-40px;top:4px;width:18px;height:18px;border-radius:50%;background:var(--bg);border:3px solid var(--line);transition:all .4s}
.tl .it.on::before{border-color:var(--gold);background:var(--gold);box-shadow:0 0 0 6px var(--gold-soft)}
.tl .when{font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;color:var(--gold-2);font-weight:700}
.tl h3{margin:4px 0 6px}.tl p{color:var(--mute)}
/* letter typing */
.letter{background:#fff;border:1px solid var(--line);border-radius:6px;padding:40px 44px;box-shadow:0 30px 60px -36px rgba(0,0,0,.4);font-family:Georgia,serif;font-size:.98rem;line-height:1.75;min-height:420px;position:relative}
.letter .redact{background:var(--ink);color:transparent;border-radius:3px;padding:0 .2em}
.letter .stamp{position:absolute;right:26px;bottom:26px;border:3px solid var(--green);color:var(--green);font-family:Outfit,sans-serif;font-weight:800;letter-spacing:.1em;padding:.3em .8em;border-radius:8px;transform:rotate(-8deg) scale(1.6);opacity:0;transition:all .5s cubic-bezier(.2,1.4,.4,1)}
.letter .stamp.on{opacity:1;transform:rotate(-8deg) scale(1)}
.caret{display:inline-block;width:2px;height:1.05em;background:var(--gold);vertical-align:-2px;animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}
.two{display:grid;grid-template-columns:1fr 1fr;gap:52px;align-items:center}@media(max-width:768px){.two{grid-template-columns:1fr}}
/* flip cards */
.flips{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}@media(max-width:768px){.flips{grid-template-columns:1fr 1fr}}
.flip{perspective:900px;height:190px;cursor:pointer}
.flip .in{position:relative;width:100%;height:100%;transition:transform .7s cubic-bezier(.3,.8,.3,1);transform-style:preserve-3d}
.flip:hover .in,.flip.on .in{transform:rotateY(180deg)}
.flip .f,.flip .b{position:absolute;inset:0;backface-visibility:hidden;border-radius:18px;padding:22px;display:flex;flex-direction:column;justify-content:space-between}
.flip .f{background:#fff;border:1px solid var(--line)}.flip .f b{font-family:"Playfair Display",serif;font-size:1.3rem}
.flip .f small{color:var(--mute)}.flip .b{background:var(--ink);color:#efe8da;transform:rotateY(180deg);font-size:.93rem}
.flip .b span{color:var(--gold);font-weight:700;font-size:.75rem;letter-spacing:.1em;text-transform:uppercase}
/* law callout */
.law{background:var(--ink);color:#efe8da;border-radius:26px;padding:44px;display:grid;grid-template-columns:auto 1fr;gap:30px;align-items:center}
.law .seal{width:110px;height:110px;border-radius:50%;border:2px dashed var(--gold);display:grid;place-items:center;text-align:center;font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;color:var(--gold);animation:spin 26s linear infinite}
.law .seal b{display:block;font-family:"Playfair Display",serif;font-size:1.6rem;letter-spacing:0;text-transform:none;animation:spin 26s linear infinite reverse}
@keyframes spin{to{transform:rotate(360deg)}}.law p{color:#b9af9c;margin-top:10px}
@media(max-width:768px){.law{grid-template-columns:1fr}}
/* map constellation */
.map{background:#fff;border:1px solid var(--line);border-radius:26px;padding:18px;position:relative}
.map svg{width:100%;height:auto}.map .ln{stroke:var(--gold);stroke-width:1.6;fill:none;stroke-dasharray:4 5;opacity:.0;transition:opacity .6s}
.map.in .ln{opacity:.8;animation:dash 1.6s linear infinite}@keyframes dash{to{stroke-dashoffset:-18}}
.map .pin{fill:var(--ink);transition:r .3s}.map .home{fill:var(--gold)}
.map .pulse{fill:none;stroke:var(--gold);stroke-width:2;transform-box:fill-box;transform-origin:center;animation:pl 2.4s ease-out infinite}
@keyframes pl{from{transform:scale(.4);opacity:1}to{transform:scale(3);opacity:0}}
.map text{font:600 11px Outfit,sans-serif;fill:var(--ink)}
.cityg{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}@media(max-width:768px){.cityg{grid-template-columns:1fr}}
.city{background:#fff;border:1px solid var(--line);border-radius:20px;padding:26px;text-decoration:none;transition:transform .25s,box-shadow .25s}
.city:hover{transform:translateY(-4px);box-shadow:var(--shadow)}.city p{color:var(--mute);font-size:.95rem;margin-top:6px}
.city .go{color:var(--gold-2);font-weight:600;margin-top:14px;display:block}
/* ticker */
.tick{overflow:hidden;border-block:1px solid var(--line);background:#fff}
.tick div{display:flex;gap:46px;white-space:nowrap;padding:16px 0;animation:mq 30s linear infinite;width:max-content;font-weight:600;color:var(--mute)}
.tick span::before{content:"✦ ";color:var(--gold)}@keyframes mq{to{transform:translateX(-50%)}}
/* gauge */
.gauge{max-width:420px;margin:0 auto}.gauge .needle{transform-origin:200px 200px;transition:transform 1.8s cubic-bezier(.3,1.2,.4,1);transform:rotate(-90deg)}
.gauge.in .needle{transform:rotate(38deg)}
.contactg{display:grid;grid-template-columns:1fr 1fr;gap:28px}@media(max-width:768px){.contactg{grid-template-columns:1fr}}
.form{background:#fff;border:1px solid var(--line);border-radius:24px;padding:32px;display:grid;gap:12px}
.form input,.form select,.form textarea{width:100%;padding:14px 16px;border-radius:12px;border:1px solid var(--line);background:var(--bg);font:inherit}
.form textarea{min-height:110px}
.ways3{display:grid;gap:14px}.ways3 a{display:flex;justify-content:space-between;align-items:center;background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px 24px;text-decoration:none;font-weight:600;transition:transform .2s}
.ways3 a:hover{transform:translateX(6px)}.ways3 small{display:block;color:var(--mute);font-weight:400}

/* Reviews carousel - mobile-first, no horizontal overflow */
.reviews-carousel{overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;padding:0 16px 24px;margin:0 -16px}
.reviews-track{display:flex;gap:16px;min-width:fit-content;padding-bottom:8px}
.review-card{flex:0 0 clamp(280px,85%,340px);background:#fff;border:1px solid var(--line);border-radius:20px;padding:24px;scroll-snap-align:start;display:flex;flex-direction:column;min-height:320px;scroll-snap-stop:always}
@media(max-width:768px){.review-card{flex:0 0 clamp(280px,90%,320px);min-height:auto}}
@media(max-width:480px){.review-card{flex:0 0 calc(100% - 32px);min-height:auto;padding:20px 16px}}
.review-header{display:flex;gap:14px;align-items:flex-start;margin-bottom:12px}
.reviewer-avatar{width:44px;height:44px;border-radius:50%;background:linear-gradient(135deg,var(--gold),#d98b7a);color:#1a1814;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:1.1rem;font-family:Outfit,sans-serif;flex-shrink:0}
.reviewer-info{flex:1;min-width:0}
.reviewer-name{font-weight:600;font-size:1.05rem;color:var(--ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.review-rating{margin-top:4px}
.review-rating .stars{color:var(--gold);font-size:1rem;letter-spacing:2px}
.review-source{display:flex;align-items:center;gap:8px;margin:8px 0 12px;font-size:.82rem;color:var(--mute)}
.review-source .google-g{flex-shrink:0}
.review-link{color:var(--gold-2);text-decoration:none;font-weight:600;font-size:.78rem;transition:opacity .2s}
.review-link:hover{opacity:.7}
.review-text{flex:1;color:var(--ink);line-height:1.65;font-size:.95rem;margin:0;font-family:Georgia,serif;font-style:italic;word-wrap:break-word;overflow-wrap:break-word}
.reviews-actions{padding-top:4px}
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}

/* Spacing fixes for pill, chat, hero buttons, sticky bar, review cards */
@media(max-width:768px){
  body{padding-bottom:120px} /* space for sticky bar + pill/chat */
  .sticky{padding-bottom:env(safe-area-inset-bottom,0)}
  .reviews-carousel{padding-bottom:32px}
}
@media(max-width:480px){
  .pref-source{margin-bottom:80px} /* extra space above footer for pill */
}
"""

SHARED_JS = r"""
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.rv,.map,.gauge').forEach(el=>io.observe(el));
document.querySelectorAll('.flip').forEach(f=>f.onclick=()=>f.classList.toggle('on'));
// scroll timeline
const tl=document.querySelector('.tl');if(tl){const fill=tl.querySelector('.fill'),its=[...tl.querySelectorAll('.it')];
const f=()=>{const r=tl.getBoundingClientRect(),mid=innerHeight*.6;let p=(mid-r.top)/r.height;p=Math.max(0,Math.min(1,p));fill.style.height=(p*100)+'%';
its.forEach(it=>{const ir=it.getBoundingClientRect();it.classList.toggle('on',ir.top<mid)})};addEventListener('scroll',f,{passive:true});f()}
// typing letter
const L=document.getElementById('letterbody');if(L){const src=L.innerHTML;L.innerHTML='';let started=false;
const o=new IntersectionObserver(es=>{if(es[0].isIntersecting&&!started){started=true;let i=0;const tok=src.match(/<[^>]+>[^<]*<\/[^>]+>|<br>|[^<]/g);
const t=setInterval(()=>{i+=3;L.innerHTML=tok.slice(0,i).join('')+'<span class="caret"></span>';if(i>=tok.length){clearInterval(t);L.innerHTML=src;document.getElementById('stamp').classList.add('on')}},22)}},{threshold:.3});o.observe(L)}
"""

SCHEMA = """<script type="application/ld+json">{"@context":"https://schema.org","@type":"LocalBusiness","name":"Grand Ascension LLC","url":"https://grandascensionsllc.com","sameAs":["https://www.google.com/maps/search/Grand+Ascension+LLC+Massachusetts"],"telephone":"+16176397975","address":{"@type":"PostalAddress","addressRegion":"MA","addressCountry":"US"},"aggregateRating":{"@type":"AggregateRating","ratingValue":5.0,"reviewCount":2,"bestRating":5,"worstRating":1}}</script>"""

def page(fn, title, desc, body, js=''):
    nav = ''.join(f'<a href="{h}"{" class=on" if h == fn else ""}>{t}</a>' for h, t in NAV if h != 'index.html')
    footer_nav = ''.join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    html = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{FONTS}
{SCHEMA}
<link rel="stylesheet" href="assets/site.css"><link rel="stylesheet" href="assets/extra.css">
<link rel="stylesheet" href="assets/ui.css"><link rel="stylesheet" href="assets/mobile-menu.css"><script async src="https://news.google.com/swg/js/v1/publisher.js"></script><script src="https://ari-builds.github.io/netclicks-jobs/insight/nc-insight.js" data-site="grand-ascension" async defer></script></head><body data-site="grandascension">
<header><div class="wrap"><nav>
<a class="logo" href="index.html"><i>GA</i><span>Grand Ascension<small>Credit Consultant Solutions</small></span></a>
<div class="nl">{nav}</div>
<a class="btn btn-dark" href="{SMS}" style="padding:.6em 1.1em;font-size:.9rem">Text CREDIT</a>
</nav></div></header>
{body}
<footer><div class="wrap"><span class="foot-mass">Serving anywhere and everywhere in Massachusetts, 100% online.</span>Grand Ascension · Better Credit. Brighter Future. · <a href="mailto:grandascensionllc@gmail.com">grandascensionllc@gmail.com</a> · <a href="tel:+16176397975">(617) 639-7975</a><br>
<span class="footer-nav" style="display:inline-flex;gap:16px;flex-wrap:wrap;margin:10px 0">{footer_nav}</span><br>
Individual results vary. We are not affiliated with any credit bureau. You have the right to dispute inaccurate information yourself at no cost.<div class="pref-source" style="margin-top:14px;min-height:40px"><div google-add-preferred-source-btn data-theme="dark"></div><a class="pref-fallback" href="https://www.google.com/preferences/source?q=grandascensionsllc.com" target="_blank" rel="noopener" style="display:inline-flex;align-items:center;gap:8px;min-height:44px;font-size:14px;color:inherit;text-decoration:underline;text-underline-offset:4px">Add us as a preferred source on Google</a></div></div></footer>
<div class="sticky"><a class="btn btn-gold" href="{SMS}">Text CREDIT</a><a class="btn btn-dark" href="tel:+16176397975">Call</a></div>
<script>{SHARED_JS}{js}</script>
<script src="assets/mobile-menu.js" defer></script><script src="assets/menu-init.js" defer></script><script src="assets/ui.js" defer></script><script src="assets/pref.js" data-domain="grandascensionsllc.com" defer></script><script src="assets/chat.js" defer></script></body></html>"""
    open(fn, 'w').write(html)

CTA = f"""<section style="padding-top:0"><div class="wrap"><div class="cta rv">
<div><div class="eyebrow" style="color:var(--gold)">Start here</div><h2 style="margin-top:10px">Free 30-minute <em>consultation.</em></h2><p>Text the word CREDIT. Jelinsky replies himself and books your review.</p></div>
<div class="big"><a class="btn btn-gold" href="{SMS}">Text CREDIT to 617-639-7975</a><a class="btn" style="background:#2a251d;color:#efe8da" href="tel:+16176397975">Call (617) 639-7975</a><a class="btn" style="background:#2a251d;color:#efe8da" href="contact.html">Send the form</a></div>
</div></div></section>"""

LAW = """<section style="padding-top:0"><div class="wrap"><div class="law rv">
<div class="seal"><div><b>$0</b>until it's done</div></div>
<div><div class="eyebrow" style="color:var(--gold)">Why you pay last</div><h2 style="margin-top:8px">It's not a promo. <em>It's the law.</em></h2>
<p>Federal law (the Credit Repair Organizations Act) and Massachusetts law (M.G.L. c. 93, §68B) say a credit repair company can't take your money before the work is fully done. Anyone asking you to pay first is breaking it. We never ask.</p></div>
</div></div></section>"""

# ---------- index ----------

CASE = """<section class="case"><div class="wrap"><div class="head rv"><div class="eyebrow">Real client result</div><h2>From the 400s to the 700s. <em>All three bureaus.</em></h2><p style="color:var(--mute);max-width:620px">One of Jelinsky's Massachusetts clients, shared with their permission. Name and account details are hidden.</p></div>
<div class="cs rv">""" + ''.join(f'<div class="cb"><div class="cn">{b}</div><div class="cr"><span class="from">{a}</span><span class="arr">&rarr;</span><span class="to">{c}</span></div><div class="bar"><i style="--a:{(a-300)/550*100:.1f}%;--c:{(c-300)/550*100:.1f}%"></i></div><div class="up">+{c-a} points</div></div>' for b,a,c in [('TransUnion',467,724),('Experian',493,723),('Equifax',497,738)]) + """</div>
<div class="proof rv"><figure><figcaption>Before</figcaption><img src="assets/result-before.jpg" alt="Client credit scores before: TransUnion 467, Experian 493, Equifax 497" loading="lazy" width="1460" height="408"></figure><figure><figcaption>After</figcaption><img src="assets/result-after.jpg" alt="Client credit scores after: Equifax 738, TransUnion 724, Experian 723, all rated Very Good" loading="lazy" width="1460" height="681"></figure></div><style>.case .proof{display:grid;grid-template-columns:1fr 1.15fr;gap:18px;margin-top:22px;align-items:start}.case .proof figure{margin:0;border:1px solid rgba(201,162,77,.35);border-radius:18px;padding:12px;background:rgba(255,255,255,.03)}.case .proof figcaption{font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;color:var(--gold-2,var(--gold));font-weight:700;margin:2px 4px 10px}.case .proof img{display:block;width:100%;height:auto;border-radius:10px;box-shadow:0 18px 40px -26px rgba(0,0,0,.5)}@media(max-width:768px){.case .proof{grid-template-columns:1fr}}</style><p style="font-size:.8rem;color:var(--mute);margin-top:14px">Individual results vary. Every credit report is different, and no one can legally remove accurate, verified information.</p></div></section>
<style>.case .cs{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:22px}.case .cb{border:1px solid rgba(201,162,77,.35);border-radius:18px;padding:22px;background:rgba(255,255,255,.03)}.case .cn{font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;color:var(--gold-2,var(--gold));font-weight:700}.case .cr{display:flex;align-items:baseline;gap:10px;margin:10px 0 14px;font-family:Outfit,sans-serif}.case .from{font-size:1.5rem;color:var(--mute);text-decoration:line-through;text-decoration-thickness:2px}.case .arr{color:var(--gold)}.case .to{font-size:2.6rem;font-weight:800;color:var(--gold)}.case .bar{height:10px;border-radius:99px;background:rgba(255,255,255,.08);overflow:hidden;position:relative}.case .bar i{position:absolute;inset:0 auto 0 0;width:var(--a);background:linear-gradient(90deg,#8a6d2e,var(--gold));border-radius:99px;transition:width 1.6s cubic-bezier(.2,.8,.2,1)}.case .cs.in .bar i,.case .cs.on .bar i,.case .cs.vis .bar i{width:var(--c)}.case .up{margin-top:10px;font-weight:700;font-size:.95rem}@media(max-width:768px){.case .cs{grid-template-columns:1fr}}</style>
<script>(function(){var c=document.querySelector('.case .cs');if(!c)return;var o=new IntersectionObserver(function(e){if(e[0].isIntersecting){c.classList.add('vis');o.disconnect()}},{threshold:.3});o.observe(c)})()</script>"""
body = open('src/index_body.html').read()
body = body.replace('href="#check">Check what we can challenge', 'href="#check">Check what we can challenge')
body = body.replace('<section style="padding-bottom:0"><div class="wrap"><div class="story', LAW + '<section style="padding-bottom:0"><div class="wrap"><div class="story')
ticker = '<div class="tick"><div>' + ''.join(f'<span>{w}</span>' for w in ['Late payments', 'Collections', 'Charge-offs', 'Repossessions', 'Hard inquiries', 'Medical bills', 'Closed accounts', 'Debt validation', 'Builder cards', 'Tradelines'] * 2) + '</div></div>'
body = body.replace('<section id="check"', ticker + '<section id="check"', 1)
body = body.replace('<div class="eyebrow">Credit repair for Massachusetts</div>', '<div class="eyebrow">Credit repair anywhere in Massachusetts</div>', 1)
body = body.replace('<span><b>100%</b> online, anywhere in MA</span>', '<span><b>All of MA</b> every city and town, 100% online</span>', 1)
body = body.replace('<h2>All online. <em>Anywhere in Massachusetts.</em></h2>', '<h2>Every city and town. <em>Anywhere in Massachusetts.</em></h2>', 1)
body = body.replace('<div class="tick">', '<div class="mass-band"><div class="wrap"><b>We serve every city and town in Massachusetts.</b><span>Boston to the Berkshires, Worcester to Cape Cod. 100% online, no office visit.</span></div></div>\n\n<div class="tick">', 1)
body = body.replace('<section id="check"', CASE + '<section id="check"', 1)
body = re.sub(r'<div class="areas rv">.*?</div>', '<div class="areas rv">' + ''.join(f'<span>{c}</span>' for c in ['Quincy', 'Boston', 'Brockton', 'Braintree', 'Weymouth', 'Randolph', 'Milton', 'Dorchester', 'Mattapan']) + '<a class="btn btn-line" href="areas.html" style="padding:.5em 1.1em">See all areas</a></div>', body, flags=re.S)

# Quiz/Screener CTA to fit.html (prominent)
QUIZ_CTA = """<section id="quiz-cta" style="padding-top:40px"><div class="wrap">
<div class="rv" style="background:#fff;border:1px solid var(--line);border-radius:22px;padding:40px;display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center">
<div>
<div class="eyebrow">Free credit fit screener</div>
<h2 style="margin-top:10px">Which option <em>fits you?</em></h2>
<p style="color:var(--mute);margin-top:12px">Answer 5 quick questions. We'll tell you exactly which package fits your situation and what to expect on your free call.</p>
<a class="btn btn-gold" href="fit.html" style="margin-top:18px">Start the screener</a>
</div>
<div style="background:var(--bg2);border-radius:18px;padding:30px;text-align:center">
<div style="font-size:3rem;margin-bottom:10px">🎯</div>
<div style="font-weight:600;margin-bottom:6px">Takes 30 seconds</div>
<div style="color:var(--mute);font-size:.9rem">No email required to see your result</div>
</div>
</div>
</div></section>"""

# Free Blueprint Promo
BLUEPRINT_PROMO = """<section id="blueprint" style="padding-top:40px"><div class="wrap">
<div class="rv" style="background:#fff;border:1px solid var(--line);border-radius:22px;padding:40px;display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center">
<div>
<div class="eyebrow">Free resource</div>
<h2 style="margin-top:10px">Free Credit Rebuild <em>Blueprint</em></h2>
<p style="color:var(--mute);margin-top:12px">Step-by-step: read your 3 reports, lower utilization, add positive history, freeze secondary bureaus (LexisNexis, Innovis, SageStream, CoreLogic), and know when to get help. Plus tools we like with affiliate links.</p>
<a class="btn btn-gold" href="free-blueprint.html" style="margin-top:18px">Get the blueprint</a>
</div>
<div style="background:var(--bg2);border-radius:18px;padding:30px;text-align:center">
<div style="font-size:3rem;margin-bottom:10px">📋</div>
<div style="font-weight:600;margin-bottom:6px">Name + email unlocks the full guide</div>
<div style="color:var(--mute);font-size:.9rem">No spam. Unsubscribe anytime.</div>
</div>
</div>
</div></section>"""

# Blog/Free Resources section
BLOG_SECTION = """<section id="blog" style="padding-top:40px"><div class="wrap">
<div class="head rv"><div class="eyebrow">Free resources</div><h2>Blog &amp; guides. <em>No gatekeeping.</em></h2><p>Everything we publish is free. No email wall, no upsell.</p></div>
<div class="cityg" style="grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px">
<a class="city rv" href="blog.html"><h3>Credit Repair Blog</h3><p>Articles on disputes, utilization, tradelines, builder cards, and the laws that protect you.</p><span class="go">Read the blog →</span></a>
<a class="city rv" href="free-blueprint.html"><h3>Free Credit Rebuild Blueprint</h3><p>The complete step-by-step guide to rebuilding credit on your own terms.</p><span class="go">Get the guide →</span></a>
<a class="city rv" href="fit.html"><h3>Which Option Fits Me?</h3><p>Our branching screener matches you to the right starting package in under a minute.</p><span class="go">Take the screener →</span></a>
</div>
</div></section>"""

# Map section
MAP_SECTION = """<section class="map-wrap" style="padding:0;background:var(--bg)">
<div class="wrap" style="max-width:400px">
<iframe class="map rv" src="https://www.google.com/maps?q=Grand+Ascension+LLC+Massachusetts&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" style="width:100%;aspect-ratio:1/1;border:0;border-radius:16px;box-shadow:0 8px 24px rgba(0,0,0,.15)"></iframe>
<p style="font-size:.75rem;color:var(--mute);margin-top:8px;text-align:center"><a href="https://www.google.com/maps/search/Grand+Ascension+LLC+Massachusetts" target="_blank" rel="noopener" style="color:var(--gold);text-decoration:underline">See us on Google Maps →</a></p>
</div></section>"""

# Insert sections before the final CTA section in src/index_body.html
# The src/index_body.html ends with a CTA section, so insert before it
insert_before = '<section style="padding-top:0"><div class="wrap"><div class="cta rv">'
new_sections = QUIZ_CTA + BLUEPRINT_PROMO + BLOG_SECTION + MAP_SECTION
body = body.replace(insert_before, new_sections + insert_before, 1)

page('index.html', 'Grand Ascension | Credit repair in Massachusetts. Pay only after final results.',
     'Credit repair for Massachusetts. Free 30-minute review, personal dispute plan, and you pay only after final results.',
     body, open('src/index.js').read())

# ---------- how it works ----------
page('how-it-works.html', 'How credit repair works | Grand Ascension', 'Step by step: free review, dispute letters for each item, bureau responses in 30 to 45 days, then rebuilding.', f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / How it works</div>
<div class="eyebrow">How it works</div><h1>No magic. <em>Just letters, laws and follow-up.</em></h1>
<p>Here is exactly what happens from the day you text CREDIT to the day you start rebuilding.</p></div></section>
<section style="padding-top:20px"><div class="wrap two">
<div class="tl"><div class="rail"></div><div class="fill"></div>
<div class="it"><div class="when">Day 0</div><h3>You text CREDIT</h3><p>Text 617-639-7975 or send the form. Jelinsky replies himself and books your free 30 minutes.</p></div>
<div class="it"><div class="when">Your free call</div><h3>We read the report together</h3><p>Personal info first, then every negative item. You leave knowing what can be challenged and what can't.</p></div>
<div class="it"><div class="when">Days 1 to 3</div><h3>Your letters get written</h3><p>One letter per item, built on the specific reason it is wrong: unverified, inaccurate, reported twice, outdated.</p></div>
<div class="it"><div class="when">Days 30 to 45</div><h3>The bureaus answer</h3><p>The bureaus usually respond within 30 days, sometimes up to 45. We read every response with you.</p></div>
<div class="it"><div class="when">Round 2 and on</div><h3>We go again where it makes sense</h3><p>Items that come back verified get a closer look: debt validation, method of verification, or a different angle.</p></div>
<div class="it"><div class="when">Rebuild</div><h3>Build it back up</h3><p>Tradelines, builder cards and a bank relationship that fit your profile, so the score keeps moving after the disputes.</p></div>
</div>
<div style="position:sticky;top:110px"><div class="letter rv"><div style="color:var(--mute);font-size:.8rem;margin-bottom:14px;font-family:Outfit">SAMPLE DISPUTE LETTER</div>
<div id="letterbody">To the credit bureau,<br><br>I am writing to dispute the following item on my credit report: <span class="redact">XXXX XXXX</span> collection account, balance reported as <span class="redact">$X,XXX</span>.<br><br>This account has not been verified, and the balance is not accurate. Under the Fair Credit Reporting Act, I am asking you to investigate and correct or remove this item.<br><br>Sincerely,<br><span class="redact">XXXXXXX XXXXXX</span></div>
<div class="stamp" id="stamp">SENT</div></div>
<p style="font-size:.8rem;color:var(--mute);margin-top:10px">Example only. Every letter is written for the specific item.</p></div>
</div></section>
{LAW}
<section style="padding-top:0"><div class="wrap" style="max-width:860px"><div class="head rv"><div class="eyebrow">Good to know</div><h2>What we <em>can't</em> do.</h2></div>
<details open><summary>Remove accurate items</summary><p>No one can legally remove accurate, verified information. If someone promises that, walk away.</p></details>
<details><summary>Guarantee a number</summary><p>Every report is different. We tell you honestly what has a real shot on your free call.</p></details>
<details><summary>Do it overnight</summary><p>Bureaus get 30 days to respond, sometimes 45. Most plans take a few rounds.</p></details>
</div></section>
{CTA}""")

# ---------- services ----------
_b=open('src/index_body.html').read(); _i=_b.index('<div class="pk">'); PK=_b[_i:_b.index('</section>',_i)]
flips = [('Late payments', '30, 60, 90 days late', 'Wrong dates, wrong amounts or no proof on file get challenged.'),
         ('Collections', 'Medical, utility, old debts', 'We ask the collector to prove the debt is theirs and correct. If they can\'t, it gets disputed.'),
         ('Charge-offs', 'Store cards, credit cards', 'Reported twice or with the wrong balance? Each error gets its own letter.'),
         ('Repossessions', 'Auto loans', 'Missing documents or a wrong deficiency balance are common.'),
         ('Hard inquiries', 'Last 24 months', 'Inquiries you didn\'t approve can be challenged. Fresh Start covers up to 10.'),
         ('Closed accounts', 'Showing the wrong status', 'Closed by you but showing closed by the lender? That hurts and can be fixed.'),
         ('Medical bills', 'Hospital, ambulance', 'Medical debt often has billing errors and insurance mix-ups worth disputing.'),
         ('Personal info', 'Old names, addresses', 'Wrong info ties strangers\' accounts to you. We clean it first.')]
fl = ''.join(f'<div class="flip rv"><div class="in"><div class="f"><small>Tap to flip</small><b>{a}</b><small>{b}</small></div><div class="b"><span>What we do</span>{c}</div></div></div>' for a, b, c in flips)
page('services.html', 'Credit repair packages | Grand Ascension', 'Credit Analysis, Fresh Start and Complete Premium. Free consultation, pay only after final results.', f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / Packages</div>
<div class="eyebrow">Packages</div><h1>Pick your <em>starting point.</em></h1>
<p>Every package starts with a free 30-minute review and a written plan. You pay only after final results.</p></div></section>
<section style="padding-top:10px"><div class="wrap">
{PK}</section>
{BLUEPRINT_PROMO}
<section style="padding-top:0"><div class="wrap"><div class="head rv"><div class="eyebrow">What we challenge</div><h2>If it's hurting your score, <em>it's on the table.</em></h2><p>Hover or tap a card.</p></div>
<div class="flips">{fl}</div></div></section>
<section class="rep"><div class="wrap two">
<div class="rv"><div class="eyebrow">After the disputes</div><h2 style="margin:10px 0 16px">Removing the bad is half. <em>Building the good is the rest.</em></h2>
<p style="color:var(--mute)">Once the disputes are moving, we help you add positive history: tradelines, builder cards and a bank relationship that fit your profile. That's what keeps the score climbing.</p></div>
<div class="gauge rv"><svg viewBox="0 0 400 230"><path d="M30 200 A170 170 0 0 1 370 200" fill="none" stroke="#e8e0d1" stroke-width="26" stroke-linecap="round"/>
<path d="M30 200 A170 170 0 0 1 120 53" fill="none" stroke="#d98b7a" stroke-width="26" stroke-linecap="round"/><path d="M128 48 A170 170 0 0 1 272 48" fill="none" stroke="#e7c36d" stroke-width="26"/><path d="M280 53 A170 170 0 0 1 370 200" fill="none" stroke="#7fb894" stroke-width="26" stroke-linecap="round"/>
<g class="needle"><line x1="200" y1="200" x2="200" y2="60" stroke="#232019" stroke-width="5" stroke-linecap="round"/></g><circle cx="200" cy="200" r="12" fill="#232019"/>
<text x="40" y="228" font-family="Outfit" font-size="13" fill="#7d7462">Poor</text><text x="182" y="22" font-family="Outfit" font-size="13" fill="#7d7462">Fair</text><text x="336" y="228" font-family="Outfit" font-size="13" fill="#7d7462">Good</text></svg>
<p style="text-align:center;font-size:.8rem;color:var(--mute)">Illustration only. Results vary.</p></div>
</div></section>
{LAW}{CTA}""")

REVIEWS_SECTION = """<!-- Google Reviews Section -->
<section id="reviews" class="rep" style="padding-top:20px"><div class="wrap">
<div class="head rv"><div class="eyebrow">Google reviews</div><h2>What clients say about <em>Grand Ascension.</em></h2><p>Real reviews from our Google Business Profile. <a href="https://www.google.com/maps/search/Grand+Ascension+LLC+Massachusetts" target="_blank" rel="noopener" style="color:var(--gold);text-decoration:underline">See all reviews on Google →</a></p></div>
<div class="reviews-carousel" role="region" aria-label="Google reviews">
<div class="reviews-track">
<article class="review-card rv"><div class="review-header"><div class="reviewer-avatar" aria-hidden="true">SM</div><div class="reviewer-info"><div class="reviewer-name">Stanley M.</div><div class="review-rating" aria-label="5 out of 5 stars"><span class="stars" aria-hidden="true">★★★★★</span><span class="sr-only">5.0 out of 5 stars</span></div></div></div><div class="review-source"><svg class="google-g" aria-hidden="true" viewBox="0 0 24 24" width="16" height="16"><path fill="#4285F4" d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z"/><path fill="#34A853" d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"/><path fill="#FBBC05" d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z"/><path fill="#EA4335" d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z"/></svg><span>Google review</span><a href="https://www.google.com/maps/search/Grand+Ascension+LLC+Massachusetts" target="_blank" rel="noopener" class="review-link" aria-label="View on Google Maps">→</a></div><p class="review-text">"Helped me get my credit up when starting from a 400-credit score to where I'm around a 700-credit score with credit guidance and consulting with me for steps I should take. From there he kept updating when changes were shown in my score and…"</p></article>
<article class="review-card rv"><div class="review-header"><div class="reviewer-avatar" aria-hidden="true">LU</div><div class="reviewer-info"><div class="reviewer-name">LocalUser</div><div class="review-rating" aria-label="5 out of 5 stars"><span class="stars" aria-hidden="true">★★★★★</span><span class="sr-only">5.0 out of 5 stars</span></div></div></div><div class="review-source"><svg class="google-g" aria-hidden="true" viewBox="0 0 24 24" width="16" height="16"><path fill="#4285F4" d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z"/><path fill="#34A853" d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"/><path fill="#FBBC05" d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z"/><path fill="#EA4335" d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z"/></svg><span>Google review</span><a href="https://www.google.com/maps/search/Grand+Ascension+LLC+Massachusetts" target="_blank" rel="noopener" class="review-link" aria-label="View on Google Maps">→</a></div><p class="review-text">"Very professional and has a high expertise"</p></article>
</div>
</div>
<div class="reviews-actions" style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:28px">
<a class="btn btn-line" href="https://www.google.com/maps/search/Grand+Ascension+LLC+Massachusetts" target="_blank" rel="noopener">See all reviews on Google</a>
<a class="btn btn-gold" href="https://www.google.com/maps/search/Grand+Ascension+LLC+Massachusetts" target="_blank" rel="noopener">Leave a review</a>
</div>
</div></section>"""

# ---------- about ----------
page('about.html', 'About Jelinsky Alteus | Grand Ascension', 'Jelinsky Alteus has a Finance degree and studied the laws behind credit. He reviews every report himself.', f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / About</div>
<div class="eyebrow">Our story</div><h1>Most people were never taught <em>how credit works.</em></h1></div></section>
<section style="padding-top:10px"><div class="wrap fd">
<img class="rv" src="assets/founder.jpg" alt="Jelinsky Alteus">
<div class="rv"><div class="eyebrow">Founder and credit consultant</div><h2 style="margin-top:10px">Jelinsky Alteus</h2>
<blockquote>"I graduated college with a Finance degree. One of the biggest things I struggled with was finding a career I actually wanted in the finance field."</blockquote>
<p>So he read books and found a mentor to help map out the path. The more he learned about credit, the clearer it got. Credit is a big part of financial literacy, and a lot of people either reject it or were never taught how to manage it.</p>
<p style="margin-top:12px">He studied how it works, especially the laws that govern it, until he understood the ins and outs. That's what led him to start Grand Ascension.</p></div>
</div></section>
<section class="rep"><div class="wrap"><div class="head rv"><div class="eyebrow">The goal</div><h2>A better score means <em>a better everything.</em></h2></div>
<div class="cityg">
<div class="city rv"><h3>Lower interest</h3><p>On car loans, cards and mortgages. That's real money every month.</p></div>
<div class="city rv"><h3>Better housing</h3><p>Landlords check credit. A stronger report opens more doors.</p></div>
<div class="city rv"><h3>Better car options</h3><p>Better terms, more choice, less money down.</p></div>
</div></div></section>
<section><div class="wrap two"><div class="rv"><div class="eyebrow">How we work</div><h2 style="margin-top:10px">Simple rules.</h2></div>
<div class="rows rv"><div class="ways3"><a href="how-it-works.html">You talk to Jelinsky<small>Not a call center.</small><span>→</span></a><a href="services.html">Every item gets its own letter<small>No copy-paste disputes.</small><span>→</span></a><a href="faq.html">You pay last<small>Only after final results.</small><span>→</span></a></div></div></div></section>
{REVIEWS_SECTION}
{CTA}""")

# ---------- areas ----------
# lat/lon of towns, projected to the svg
towns = {'Quincy': (42.2529, -71.0023), 'Boston': (42.3601, -71.0589), 'Brockton': (42.0834, -71.0184), 'Lynn': (42.4668, -70.9495), 'Lowell': (42.6334, -71.3162), 'Lawrence': (42.7070, -71.1631),
         'Worcester': (42.2626, -71.8023), 'Fitchburg': (42.5834, -71.8023), 'Framingham': (42.2793, -71.4162), 'Springfield': (42.1015, -72.5898), 'Northampton': (42.3251, -72.6412),
         'Pittsfield': (42.4501, -73.2454), 'Fall River': (41.7015, -71.1550), 'New Bedford': (41.6362, -70.9342), 'Plymouth': (41.9584, -70.6673), 'Hyannis': (41.6525, -70.2881)}
def xy(lat, lon):
    return (20 + (lon + 73.4) * 225, 40 + (42.8 - lat) * 300)
pins = lines = ''
hx, hy = xy(*towns['Quincy'])
for t, (la, lo) in towns.items():
    x, y = xy(la, lo)
    if t != 'Quincy':
        lines += f'<path class="ln" d="M{hx:.0f} {hy:.0f} Q {(hx+x)/2:.0f} {min(hy,y)-30:.0f} {x:.0f} {y:.0f}"/>'
    major = t in ('Quincy','Boston','Worcester','Springfield','Pittsfield','Lowell','New Bedford','Hyannis','Brockton')
    left = t in ('Boston','Lawrence','Fall River','Framingham')
    tx = x-8 if left else x+8
    pins += f'<circle class="pin{" home" if t=="Quincy" else ""}" cx="{x:.0f}" cy="{y:.0f}" r="{7 if t=="Quincy" else 4.5}"/><text class="{"" if major else "minor"}" text-anchor="{"end" if left else "start"}" x="{tx:.0f}" y="{y-6:.0f}">{t}</text>'
pins += f'<circle class="pulse" cx="{hx:.0f}" cy="{hy:.0f}" r="8"/>'
CITIES = {
 'quincy': ('Quincy', 'Our home base, south of Boston.', 'Grand Ascension is based in Quincy. Clients here can still do everything online, but you\'re working with someone who knows the area.',
            ['Renting an apartment when the landlord runs a credit check', 'Car buyers along Route 3A and the Southern Artery dealerships', 'First-time buyers looking at condos and two-families']),
 'boston': ('Boston', 'Dorchester, Mattapan, Roxbury, Hyde Park and the rest.', 'Boston apartments move fast, and a weak report can lose you the place before you see it twice. We start with what landlords look at first.',
            ['Apartment applications where a credit check decides who gets the lease', 'Collections from old addresses that follow you across the city', 'Medical bills from hospital stays that were never sorted out with insurance']),
 'brockton': ('Brockton', 'And the South Shore towns around it.', 'In Brockton, credit usually matters most when it is time for a car loan or a first home. We look at what the lender will actually see.',
            ['Repossessions and auto loan charge-offs holding back the next car', 'Late payments from a rough year that still show up', 'Families getting ready to buy their first home']),
}
cards = ''.join(f'<a class="city rv" href="credit-repair-{k}-ma.html"><h3>{v[0]}</h3><p>{v[1]}</p><span class="go">Credit repair in {v[0]} →</span></a>' for k, v in CITIES.items())
REGIONS = [('Greater Boston', 'Boston, Cambridge, Somerville, Quincy, Newton, Brookline, Chelsea, Everett, Malden, Medford'),
 ('North Shore', 'Lynn, Salem, Peabody, Revere, Beverly, Gloucester, Saugus, Danvers'),
 ('Merrimack Valley', 'Lowell, Lawrence, Haverhill, Methuen, Andover, Chelmsford, Dracut, Tyngsborough'),
 ('MetroWest', 'Framingham, Natick, Marlborough, Waltham, Hudson, Milford, Ashland'),
 ('South Shore', 'Brockton, Weymouth, Braintree, Plymouth, Randolph, Hingham, Marshfield, Abington'),
 ('South Coast', 'New Bedford, Fall River, Taunton, Attleboro, Dartmouth, Fairhaven'),
 ('Central Mass', 'Worcester, Fitchburg, Leominster, Shrewsbury, Auburn, Gardner, Southbridge'),
 ('Pioneer Valley', 'Springfield, Chicopee, Holyoke, Northampton, Westfield, Amherst, Agawam'),
 ('The Berkshires', 'Pittsfield, North Adams, Great Barrington, Lenox, Dalton, Adams'),
 ('Cape and Islands', 'Hyannis, Barnstable, Falmouth, Yarmouth, Provincetown, Nantucket, Martha\'s Vineyard')]
regions = ''.join(f'<div class="reg rv"><h3>{r}</h3><p>{t}, and every town around them.</p></div>' for r, t in REGIONS)
STEPS = [('Text or call', 'Text CREDIT to 617-639-7975 from anywhere in the state. Your free 30-minute consult happens by phone.'),
 ('Share your reports online', 'You send your reports securely online. No office visit, no driving to Quincy.'),
 ('We send the disputes', 'Jelinsky reviews every item and sends the disputes to the bureaus for you.'),
 ('Updates by text and email', 'You hear back after each round. You pay only after final results.')]
steps = ''.join(f'<li><b>{a}</b> {b}</li>' for a, b in STEPS)
page('areas.html', 'Areas we serve | Credit repair anywhere in Massachusetts | Grand Ascension', 'Credit repair for every city and town in Massachusetts, 100% online. No office visit. Boston to the Berkshires, Worcester to Cape Cod.', f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / Areas</div>
<div class="eyebrow">Where we work</div><h1>Every city and town <em>in Massachusetts.</em></h1>
<p>100% online. No office visit, no matter where you live. Boston to the Berkshires, Worcester to Cape Cod.</p></div></section>
<section style="padding-top:10px"><div class="wrap">
<div class="map"><svg viewBox="0 0 820 420">{lines}{pins}</svg></div>
<div class="head rv" style="margin-top:46px"><h2>All 351 towns. <em>Every region.</em></h2><p>Don't see your town? You're still covered. If it's in Massachusetts, we work with you.</p></div>
<div class="regs">{regions}</div>
</div></section>
<section style="padding-top:0"><div class="wrap two"><div class="rv"><div class="eyebrow">How it works from anywhere</div><h2 style="margin:10px 0 20px">Fully remote, <em>start to finish.</em></h2>
<ol class="steps">{steps}</ol>
<div class="ctas" style="margin-top:22px"><a class="btn btn-gold" href="{SMS}">Text CREDIT</a></div></div>
<div class="rv"><div class="eyebrow">Local guides</div><h2 style="margin:10px 0 20px">Credit help <em>by city.</em></h2><div class="cityg" style="grid-template-columns:1fr">{cards}</div></div></div></section>{LAW}{CTA}""")
# City page extra sections
HOW_IT_WORKS_CITY = """<section style="padding-top:0"><div class="wrap two"><div class="rv"><div class="eyebrow">How it works from {name}</div><h2 style="margin:10px 0 20px">Fully remote, <em>start to finish.</em></h2>
<ol class="steps"><li><b>Text or call</b> Text CREDIT to 617-639-7975 from anywhere in {name}. Your free 30-minute consult happens by phone.</li><li><b>Share your reports online</b> You send your reports securely online. No office visit, no driving to Quincy.</li><li><b>We send the disputes</b> Jelinsky reviews every item and sends the disputes to the bureaus for you.</li><li><b>Updates by text and email</b> You hear back after each round. You pay only after final results.</li></ol>
<div class="ctas" style="margin-top:22px"><a class="btn btn-gold" href="sms:+16176397975?&body=CREDIT%20-%20{name}">Text CREDIT from {name}</a></div></div>
<div class="rv"><div class="eyebrow">Quick quote</div><h2 style="margin:10px 0 20px">Text us your <em>situation.</em></h2>
<form id="qq" onsubmit="return false" style="display:flex;flex-direction:column;gap:10px;max-width:360px"><input name="name" placeholder="First name" required><input name="phone" placeholder="Phone" required type="tel"><select name="goal" required><option value="">What are you trying to do?</option><option value="apartment">Rent an apartment</option><option value="car">Buy or lease a car</option><option value="home">Buy a home</option><option value="other">Something else</option></select><button class="btn btn-gold" onclick="const d=new FormData(this.form);location.href='sms:+16176397975?&body='+encodeURIComponent('CREDIT - {name} - '+d.get('name')+' - '+d.get('goal')+' - '+d.get('phone'))">Text my details</button></form>
<p style="font-size:.8rem;color:var(--mute);margin-top:8px">Opens your Messages app with the details filled in. Nothing is saved on this site.</p></div></div></section>"""

for k, (name, sub, intro, issues) in CITIES.items():
    iss = ''.join(f'<li><b>{i}</b></li>' for i in issues)
    how_city = HOW_IT_WORKS_CITY.format(name=name)
    page(f'credit-repair-{k}-ma.html', f'Credit repair in {name}, MA | Grand Ascension', f'Credit repair for {name}, Massachusetts. Free 30-minute review, pay only after final results.', f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / <a href="areas.html">Areas</a> / {name}</div>
<div class="eyebrow">Credit repair in {name}, MA</div><h1>{name} credit repair. <em>Pay only after final results.</em></h1><p>{intro}</p>
<div class="ctas" style="margin-top:26px"><a class="btn btn-gold" href="sms:+16176397975?&body={'CREDIT%20-%20'+name}">Text CREDIT from {name}</a><a class="btn btn-line" href="services.html">See packages</a></div></div></section>
<section class="rep"><div class="wrap two"><div class="rv"><div class="eyebrow">Where credit gets in the way in {name}</div><h2 style="margin:10px 0 20px">The usual <em>problems.</em></h2>
<ol class="steps">{iss}</ol></div>
<div class="report rv" id="report"><div class="top"><span>Sample report</span><span>Status</span></div>
<div class="row"><div>Collection, medical<span>Unverified balance</span></div><b class="st">Negative</b></div>
<div class="row"><div>Late payment, auto loan<span>30 days late</span></div><b class="st">Negative</b></div>
<div class="row"><div>Hard inquiry x4<span>Last 24 months</span></div><b class="st">Negative</b></div>
<p style="font-size:.78rem;color:var(--mute);margin-top:12px">Example only. Every report and result is different.</p></div></div></section>
{LAW}
{how_city}
<section style="padding-top:0"><div class="wrap" style="max-width:860px"><div class="head rv"><h2>{name} <em>questions.</em></h2></div>
<details><summary>Do I have to come to an office?</summary><p>No. Everything is online and by text, anywhere in {name} or the rest of Massachusetts.</p></details>
<details><summary>When do I pay?</summary><p>Only after final results. That's federal and Massachusetts law, and it's how we've always worked.</p></details>
<details><summary>How fast can we start?</summary><p>Text CREDIT and Jelinsky will book your free 30 minutes, usually within a few days.</p></details>
</div></section>{CTA}""", """const rows=[...document.querySelectorAll('.row')],rep=document.getElementById('report');
addEventListener('scroll',()=>{const r=rep.getBoundingClientRect();const t=Math.max(0,Math.min(1,(innerHeight*.85-r.top)/(r.height+200)));rows.forEach((row,i)=>{const on=t>(i+1)/(rows.length+1);row.classList.toggle('done',on);row.querySelector('.st').textContent=on?'Disputed':'Negative'})},{passive:true});""")

# ---------- faq ----------
FAQ = [('When do I pay?', 'Only after final results. The first 30-minute consultation is always free.'),
 ('Why do you charge after, not before?', 'Federal law (the Credit Repair Organizations Act) and Massachusetts law (M.G.L. c. 93, §68B) say a credit repair company can\'t charge before the work is fully done.'),
 ('Can you remove anything from my report?', 'No one can legally remove accurate, verified information. We challenge items that are inaccurate, unverified or reported incorrectly.'),
 ('Can I dispute items myself?', 'Yes. You have the right to dispute inaccurate information with the credit bureaus yourself, for free. We do the review, the letters, the follow-up and the rebuilding plan so you don\'t have to.'),
 ('How long does it take?', 'Bureaus usually respond within 30 days, sometimes up to 45. Most plans run over a few rounds.'),
 ('Will disputing hurt my score?', 'No. Disputing an item does not lower your score.'),
 ('Do you work outside Quincy?', 'Yes. Everything is online, anywhere in Massachusetts.'),
 ('Who will I talk to?', 'Jelinsky. Not a call center.'),
 ('Which package is right for me?', 'Use the free check on the home page, or text CREDIT and we\'ll tell you on your call.')]
page('faq.html', 'Credit repair FAQ | Grand Ascension', 'Straight answers about credit repair in Massachusetts: cost, timing, what can and can\'t be removed.', f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / FAQ</div><div class="eyebrow">Questions</div><h1>Straight <em>answers.</em></h1></div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:860px">{''.join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)}</div></section>{CTA}""")

# Calendly widget section
CALENDLY_SECTION = """<section style="padding-top:0"><div class="wrap"><div class="law rv" style="background:transparent;border:none;padding:0">
<div style="max-width:1000px;margin:0 auto"><h2>Book your free 30-minute consultation</h2><div class="calendly-inline-widget" data-url="https://calendly.com/grandascensionllc/30min?primary_color=b8892e&background_color=faf7f1&hide_gdpr_banner=1" style="min-width:320px;height:740px;border:1px solid rgba(214,179,95,.16);border-radius:1rem;overflow:hidden;background:#faf7f1"></div><script src="https://assets.calendly.com/assets/external/widget.js" async></script></div>
</div></div></section>"""

# File upload form section
FILE_UPLOAD_SECTION = """<section style="padding-top:0"><div class="wrap" style="max-width:1000px;margin:0 auto"><h2>Send your credit report</h2><form id="rnmForm" onsubmit="return false">
<div style="margin-bottom:16px"><label for="rnmName" style="display:block;font-weight:600;margin-bottom:6px">Your name</label><input id="rnmName" type="text" autocomplete="name" placeholder="First and last name" style="width:100%;padding:14px 16px;border-radius:12px;border:1px solid var(--line);background:var(--bg);font:inherit"></div>
<div class="two" style="margin-bottom:16px;display:grid;grid-template-columns:1fr 1fr;gap:16px">
<div><label for="rnmPhone" style="display:block;font-weight:600;margin-bottom:6px">Phone</label><input id="rnmPhone" type="tel" autocomplete="tel" placeholder="(555) 555-5555" style="width:100%;padding:14px 16px;border-radius:12px;border:1px solid var(--line);background:var(--bg);font:inherit"></div>
<div><label for="rnmEmail" style="display:block;font-weight:600;margin-bottom:6px">Email</label><input id="rnmEmail" type="email" autocomplete="email" placeholder="you@email.com" style="width:100%;padding:14px 16px;border-radius:12px;border:1px solid var(--line);background:var(--bg);font:inherit"></div>
</div>
<div style="margin-bottom:16px"><label for="rnmJob" style="display:block;font-weight:600;margin-bottom:6px">What's on your report?</label><div class="rnm-shell"><textarea id="rnmJob" placeholder="Late payments, collections, repossessions, closed accounts, hard inquiries. Type what you can see." style="width:100%;min-height:110px;padding:14px 16px;border-radius:12px;border:1px solid var(--line);background:var(--bg);font:inherit"></textarea><div id="rnmPreviews" style="margin-top:10px;display:flex;gap:8px;flex-wrap:wrap"></div><div class="rnm-tools" style="margin-top:10px;display:flex;align-items:center;gap:10px"><label for="rnmFiles" id="rnmAdd" class="rnm-add" aria-label="Add a photo of your report" style="display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;border-radius:12px;border:1px solid var(--line);background:#fff;color:var(--ink);font-size:1.5rem;cursor:pointer">&plus;</label><span class="rnm-hint" id="rnmHint" style="font-size:.8rem;color:var(--mute)">Optional. If you attach a photo of your report, cover or crop your Social Security number first.</span></div><input type="file" id="rnmFiles" accept="image/*,.pdf" multiple hidden></div></div>
<div class="send-row" style="display:flex;gap:12px;flex-wrap:wrap;margin-top:16px"><button class="btn btn-gold" id="rnmSend" type="button">Send by text</button><button class="btn" id="rnmMail" type="button" style="background:#2a251d;color:#efe8da">Send by email</button></div>
<p class="note" style="font-size:.8rem;color:var(--mute);margin-top:12px">Your name, number and notes are written into the message for you. Text opens your messages app, email opens your mail app. Nothing is saved on this website.</p>
</form></div></section>
<style>
.rnm-shell{position:relative}.rnm-add:hover{border-color:var(--gold);color:var(--gold)}.rnm-preview{position:relative;width:72px;height:72px;border-radius:10px;overflow:hidden;border:1px solid var(--line)}.rnm-preview img{width:100%;height:100%;object-fit:cover}.rnm-preview button{position:absolute;top:4px;right:4px;width:24px;height:24px;border-radius:50%;background:rgba(0,0,0,.7);color:#fff;border:none;font-size:1rem;cursor:pointer}@media(max-width:768px){.two{grid-template-columns:1fr}}
</style>
<script>
(function(){
const filesInput=document.getElementById('rnmFiles'),previews=document.getElementById('rnmPreviews'),hint=document.getElementById('rnmHint'),sendBtn=document.getElementById('rnmSend'),mailBtn=document.getElementById('rnmMail');
filesInput.onchange=()=>{previews.innerHTML='';hint.style.display='none';Array.from(filesInput.files).forEach(f=>{const url=URL.createObjectURL(f),w=document.createElement('div');w.className='rnm-preview';w.innerHTML='<img src="'+url+'" alt=""><button type="button" aria-label="Remove">×</button>';w.querySelector('button').onclick=()=>{URL.revokeObjectURL(url);w.remove();if(!previews.children.length)hint.style.display='block'};previews.appendChild(w)})};
function buildBody(){const name=document.getElementById('rnmName').value.trim(),phone=document.getElementById('rnmPhone').value.trim(),email=document.getElementById('rnmEmail').value.trim(),job=document.getElementById('rnmJob').value.trim();let body='CREDIT';if(name)body+=' - '+name;if(phone)body+=' - '+phone;if(email)body+=' - '+email;if(job)body+='\\n\\n'+job;return encodeURIComponent(body)};
sendBtn.onclick=()=>{location.href='sms:+16176397975?&body='+buildBody()};
mailBtn.onclick=()=>{location.href='mailto:grandascensionllc@gmail.com?subject='+encodeURIComponent('Free consultation')+'&body='+buildBody()};
})();
</script>"""

# ---------- contact ----------
page('contact.html', 'Contact | Grand Ascension', 'Text CREDIT to 617-639-7975, call, or send the form for a free 30-minute consultation.', f"""
<section class="phero"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / Contact</div><div class="eyebrow">Start here</div><h1>Free 30-minute <em>consultation.</em></h1><p>Pick whatever's easiest. Jelinsky replies himself.</p></div></section>
<section style="padding-top:10px"><div class="wrap contactg">
<div class="ways3 rv"><a href="{SMS}">Text CREDIT<small>617-639-7975, fastest</small><span>→</span></a><a href="tel:+16176397975">Call<small>(617) 639-7975</small><span>→</span></a><a href="mailto:grandascensionllc@gmail.com">Email<small>grandascensionllc@gmail.com</small><span>→</span></a></div>
<form class="form rv" id="cf" action="https://formsubmit.co/grandascensionllc@gmail.com" method="POST">
<input type="hidden" name="_next" value="https://grandascensionsllc.com/contact.html?submitted=1">
<input type="hidden" name="_subject" value="New Contact Form Lead">
<input type="hidden" name="_captcha" value="false">
<input type="hidden" name="_template" value="table">
<input name="name" placeholder="Your name" required><input name="phone" placeholder="Phone" required>
<select name="pkg"><option>Not sure yet</option><option>Credit Analysis</option><option>Fresh Start</option><option>Complete Premium</option></select>
<textarea name="msg" placeholder="What's on your report? What are you trying to do (apartment, car, home)?"></textarea>
<p class="form-note" style="font-size:.8rem;color:var(--mute);margin:8px 0 4px;text-align:center">By submitting you agree to our <a href="terms.html">Terms</a> and <a href="privacy.html">Privacy Policy</a>.</p>
<button class="btn btn-gold" style="border:0;cursor:pointer" type="submit">Send to Jelinsky</button>
<div id="cfSuccess" class="success-msg" style="display:none;text-align:center;padding:20px;color:var(--gold)">
<svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="margin-bottom:12px"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>
<h3 style="margin:8px 0 4px">Thanks! Your message has been sent.</h3>
<p style="color:var(--mute);font-size:.9rem">Jelinsky will reach out within 1 business day.</p>
</div>
</form>
</div></section>
{CALENDLY_SECTION}
{FILE_UPLOAD_SECTION}
{REVIEWS_SECTION}
{LAW}""", """document.getElementById('cf').onsubmit=e=>{e.preventDefault();const d=new FormData(e.target);const cfSuccess=document.getElementById('cfSuccess'),cfSubmit=e.target.querySelector('button[type="submit"]');cfSubmit.disabled=true;cfSubmit.textContent='Sending...';fetch(e.target.action,{method:'POST',body:d,headers:{'Accept':'application/json'}}).then(r=>{if(r.ok){e.target.style.display='none';cfSuccess.style.display='block';window.scrollTo({top:cfSuccess.offsetTop-80,behavior:'smooth'})}else throw new Error('Form submission failed')}).catch(err=>{console.error('FormSubmit error:',err);cfSubmit.disabled=false;cfSubmit.textContent='Send to Jelinsky';alert('There was a problem sending your message. Please try texting CREDIT to 617-639-7975 or calling directly.')});if(new URLSearchParams(window.location.search).get('submitted')==='1'){document.getElementById('cf').style.display='none';document.getElementById('cfSuccess').style.display='block';}""")

open('assets/extra.css', 'w').write(EXTRA_CSS)
print('built')
