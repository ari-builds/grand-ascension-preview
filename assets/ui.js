/* Shared site UI: chat assistant. Needs <body data-site="..."> */
(function(){
const d=document,site=d.body.dataset.site,API='https://superagent-bd01ce0e.base44.app/functions/siteChat';
const CFG={blumer:{name:'Blumer Homes',hi:"Hi, I'm Steve's assistant. Ask about building, costs or timelines.",chips:['Do you build duplexes?','How do the 3 ways to build work?','Do you work outside Calgary?'],cta:['Call 403-923-0015','tel:4039230015']},
grandascension:{name:'Grand Ascension',hi:"Hi! Ask me how credit restoration works here.",chips:['When do I pay?','How does it work?','Do you serve Boston?'],cta:['Book a free review','contact.html']},
netclicks:{name:'NetClicks by Ari',hi:"Hi, I'm Ari's assistant. Ask about sites, leads or how we get paid.",chips:['How do result-based ads work?','What is Permit Watch?','Is this a fit for my business?'],cta:['Apply','apply.html']}}[site]||{name:'',hi:'Hi! How can I help?',chips:[],cta:['Contact','contact.html']};

/* ---- chat ---- */
const w=d.createElement('div');w.className='cw';w.innerHTML=`<button class="cw-btn" aria-label="Chat"><svg viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z"/></svg><span>Ask a question</span></button>
<div class="cw-pan" role="dialog" aria-label="Chat"><div class="cw-top"><b>${CFG.name}</b><small><i></i>Usually replies instantly</small><button class="cw-x" aria-label="Close">×</button></div>
<div class="cw-log"></div><div class="cw-chips">${CFG.chips.map(c=>`<button>${c}</button>`).join('')}</div>
<form class="cw-in"><input placeholder="Type a question…" maxlength="500" aria-label="Message"><button aria-label="Send">➤</button></form><div class="cw-note">AI assistant. For anything important, <a href="${CFG.cta[1]}">${CFG.cta[0].toLowerCase()}</a>.</div></div>`;
d.body.appendChild(w);
const log=w.querySelector('.cw-log'),inp=w.querySelector('input'),hist=JSON.parse(sessionStorage.getItem('cw-'+site)||'[]');
const add=(r,t)=>{const p=d.createElement('div');p.className='m '+r;p.textContent=t;log.appendChild(p);log.scrollTop=log.scrollHeight;return p};
if(!hist.length)add('assistant',CFG.hi);else hist.forEach(m=>add(m.role,m.content));
const open=o=>{w.classList.toggle('open',o);if(o)setTimeout(()=>inp.focus(),200)};
w.querySelector('.cw-btn').onclick=()=>open(true);w.querySelector('.cw-x').onclick=()=>open(false);
async function send(t){t=t.trim();if(!t)return;w.querySelector('.cw-chips').style.display='none';add('user',t);hist.push({role:'user',content:t});inp.value='';
  const ty=add('assistant typing','');ty.innerHTML='<i></i><i></i><i></i>';
  try{const r=await fetch(API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({site,messages:hist,facts:FACTS})});const j=await r.json();ty.remove();const msg=j.reply||'Sorry, try the contact page.';add('assistant',msg);hist.push({role:'assistant',content:msg})}
  catch(e){ty.remove();add('assistant',"I can't connect right now. Please use the contact page.")}
  sessionStorage.setItem('cw-'+site,JSON.stringify(hist.slice(-20)))}
w.querySelector('form').onsubmit=e=>{e.preventDefault();send(inp.value)};w.querySelectorAll('.cw-chips button').forEach(c=>c.onclick=()=>send(c.textContent));
})();

/* Grand Ascension fact list for the chat assistant (updated Dec 17, 2026).
 * Facts only, no scripted lines. The assistant answers from these. */
const FACTS=[
"Grand Ascension is a credit repair / credit consulting company in Massachusetts, run by Jelinsky Alteus.",
"Everything is 100% online, anywhere in Massachusetts. No office visit.",
"First step is always a free 30-minute credit report review with Jelinsky, then a written dispute plan.",
"Payment happens only after the dispute work is complete. Federal law (CROA) and Massachusetts law (M.G.L. c. 93, section 68B) require this order. No one can legally charge up front for credit repair in Massachusetts.",
"Personal funding: Grand Ascension now helps individuals get ready for personal funding only. That means personal loans, credit cards, auto loans, and mortgage readiness after the credit work is done. There is a Personal funding page on the site.",
"Business funding is NOT offered yet. Jelinsky has decided not to offer business funding for now. If someone asks about business funding, say it is not offered yet and that the focus right now is personal funding for individuals.",
"No percentages, prices, or approval promises for funding. Jelinsky has not set terms, and funding is never guaranteed. Approval always depends on the person's credit and the lender.",
"An individual funding guide (best credit cards and credit unions for personal funding) is being built and is coming soon. No date announced.",
"Paid DIY guides have been removed. There is no $37 Dispute Vault, no $97 Score-Boost & Rebuild Blueprint, no $147 Complete DIY Playbook, and no bundles. Nothing is for sale as a paid guide.",
"The DIY page offers the FREE Credit Rebuild Blueprint only, plus affiliate tool links with a referral disclosure. A free Credit Score Improvement Checklist is coming soon.",
"The case study result (TransUnion 467 to 724, Experian 493 to 723, Equifax 497 to 738) took 60 days. Every credit file is different, and most people should plan for about 90 days. Results are not guaranteed.",
"Three done-for-you packages: Credit Analysis (starter), Fresh Start (most popular, up to 10 hard inquiries and 5 negative accounts), Complete Premium (everything plus debt validation and priority handling). Exact pricing is confirmed by Jelinsky on the free call, before any work starts.",
"Phone and text: 617-639-7975. Text the word CREDIT to start. Email: grandascensionllc@gmail.com.",
"Services all of Massachusetts: Boston, Worcester, Springfield, Quincy, Brockton, Cambridge, Lowell, and every other city and town.",
"No guarantees of score changes. Individual results vary. No one can legally remove accurate, verified information."
];

/* smooth inertia scroll, same settings Azends uses (Lenis lerp .1) */
(function(){if(matchMedia('(prefers-reduced-motion: reduce)').matches||matchMedia('(pointer:coarse)').matches)return;const s=document.createElement('script');s.src='https://unpkg.com/lenis@1.1.13/dist/lenis.min.js';s.onload=()=>{const l=new Lenis({lerp:.1});const raf=t=>{l.raf(t);requestAnimationFrame(raf)};requestAnimationFrame(raf);window.__lenis=l};document.head.appendChild(s)})();

/* Flip cards: tap to flip, tap again to flip back, on every page */
document.addEventListener('DOMContentLoaded',function(){document.querySelectorAll('.flip').forEach(function(f){f.onclick=function(){f.classList.toggle('on')};});});
/* Dec 13: fade floating buttons while scrolling so they never sit on top of text */
(function(){var t;addEventListener('scroll',function(){document.body.classList.add('ga-scrolling');clearTimeout(t);t=setTimeout(function(){document.body.classList.remove('ga-scrolling')},500)},{passive:true})})();

/* Global reveal: replays in both directions, never leaves content hidden, respects prefers-reduced-motion.
 * Enter observer: rootMargin '0px 0px -10% 0px' for early trigger at 90% viewport line.
 * Exit observer: no rootMargin → fires only when element FULLY leaves viewport (top OR bottom).
 * Scroll fallback ensures in-viewport elements always have .in; removes .in from fully-out-of-viewport.
 * Failsafe ONLY if NO observer ever fired (broken IO), NOT after idle timeout. */
(function(){
  var selectors = '.rv,.map,.gauge,.letter,.case .cs,.steps li,.flip,.city,.review-card';
  var els = [].slice.call(document.querySelectorAll(selectors));
  if(!els.length)return;

  var prefersReducedMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(prefersReducedMotion){
    els.forEach(function(e){e.classList.add('in')});return;
  }

  function isInViewport(el) {
    var r = el.getBoundingClientRect();
    return r.top < window.innerHeight && r.bottom > 0 && r.left < window.innerWidth && r.right > 0;
  }

  function isFullyOutOfViewport(el) {
    var r = el.getBoundingClientRect();
    return r.bottom <= 0 || r.top >= window.innerHeight;
  }

  var observerFired = false;

  // ENTER observer: early trigger at 90% viewport line
  var enterIO = new IntersectionObserver(function(entries) {
    observerFired = true;
    entries.forEach(function(entry) {
      if (entry.isIntersecting) entry.target.classList.add('in');
    });
  }, { threshold: 0, rootMargin: '0px 0px -10% 0px' });

  // EXIT observer: fires ONLY when element fully leaves viewport (top OR bottom)
  var exitIO = new IntersectionObserver(function(entries) {
    observerFired = true;
    entries.forEach(function(entry) {
      if (!entry.isIntersecting) entry.target.classList.remove('in');
    });
  }, { threshold: 0 });

  els.forEach(function(el) {
    if (isInViewport(el)) setTimeout(function(){ el.classList.add('in'); }, 0);
    enterIO.observe(el);
    exitIO.observe(el);
  });

  // Scroll fallback - runs synchronously on scroll for immediate effect
  function scrollFallback() {
    els.forEach(function(el) {
      if (isInViewport(el) && !el.classList.contains('in')) {
        el.classList.add('in');
      } else if (isFullyOutOfViewport(el) && el.classList.contains('in')) {
        el.classList.remove('in');
      }
    });
  }
  window.addEventListener('scroll', scrollFallback, { passive: true });

  // Smart failsafe: ONLY if NO observer ever fired (broken IO), NOT after idle
  // Working observers fire immediately on observe(), so this never triggers normally
  setTimeout(function(){
    if (!observerFired) {
      els.forEach(function(e){ if (!e.classList.contains('in')) e.classList.add('in'); });
      enterIO.disconnect();
      exitIO.disconnect();
    }
  }, 2500);

  // Also handle dynamic content if added later
  window.GARevealSystem = { enterIO: enterIO, exitIO: exitIO, observe: function(el) { if (el) { enterIO.observe(el); exitIO.observe(el); } } };
})();
