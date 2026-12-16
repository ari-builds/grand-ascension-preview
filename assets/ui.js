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
  try{const r=await fetch(API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({site,messages:hist})});const j=await r.json();ty.remove();const msg=j.reply||'Sorry, try the contact page.';add('assistant',msg);hist.push({role:'assistant',content:msg})}
  catch(e){ty.remove();add('assistant',"I can't connect right now. Please use the contact page.")}
  sessionStorage.setItem('cw-'+site,JSON.stringify(hist.slice(-20)))}
w.querySelector('form').onsubmit=e=>{e.preventDefault();send(inp.value)};w.querySelectorAll('.cw-chips button').forEach(c=>c.onclick=()=>send(c.textContent));
})();
/* smooth inertia scroll, same settings Azends uses (Lenis lerp .1) */
(function(){if(matchMedia('(prefers-reduced-motion: reduce)').matches||matchMedia('(pointer:coarse)').matches)return;const s=document.createElement('script');s.src='https://unpkg.com/lenis@1.1.13/dist/lenis.min.js';s.onload=()=>{const l=new Lenis({lerp:.1});const raf=t=>{l.raf(t);requestAnimationFrame(raf)};requestAnimationFrame(raf);window.__lenis=l};document.head.appendChild(s)})();

/* Flip cards: tap to flip, tap again to flip back, on every page */
document.addEventListener('DOMContentLoaded',function(){document.querySelectorAll('.flip').forEach(function(f){f.onclick=function(){f.classList.toggle('on')};});});
/* Dec 13: fade floating buttons while scrolling so they never sit on top of text */
(function(){var t;addEventListener('scroll',function(){document.body.classList.add('ga-scrolling');clearTimeout(t);t=setTimeout(function(){document.body.classList.remove('ga-scrolling')},500)},{passive:true})})();
/* Dec 15: Google pill fades while scrolling on phones (no body-class observers, no loops) */
(function(){var t;addEventListener('scroll',function(){if(innerWidth>768)return;var p=document.querySelector('.gpref');if(!p)return;p.style.opacity='0';clearTimeout(t);t=setTimeout(function(){p.style.opacity=''},600)},{passive:true})})();

/* Global reveal: replays in both directions, never leaves content hidden, respects prefers-reduced-motion.
 * Uses IntersectionObserver with rootMargin for earlier triggers, removes .in class when fully out of viewport (above or below).
 * Scroll fallback ensures elements in viewport always have .in class. */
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

  var io = new IntersectionObserver(function(entries) {
    entries.forEach(function(entry) {
      var target = entry.target;
      if (entry.isIntersecting) {
        target.classList.add('in');
      } else if (isFullyOutOfViewport(target)) {
        target.classList.remove('in');
      }
    });
  }, {
    threshold: 0,
    rootMargin: '0px 0px -10% 0px'
  });

  els.forEach(function(el) {
    if (isInViewport(el)) {
      setTimeout(function() { el.classList.add('in'); }, 0);
    }
    io.observe(el);
  });

  // Scroll fallback - throttled
  var scrollFallbackTimer = null;
  function scrollFallback() {
    els.forEach(function(el) {
      if (isInViewport(el) && !el.classList.contains('in')) {
        el.classList.add('in');
      }
    });
  }
  window.addEventListener('scroll', function() {
    if (scrollFallbackTimer) return;
    scrollFallbackTimer = requestAnimationFrame(function() {
      scrollFallback();
      scrollFallbackTimer = null;
    });
  }, { passive: true });

  // Failsafe: reveal all after 3s
  setTimeout(function(){
    els.forEach(function(e){ if (!e.classList.contains('in')) e.classList.add('in'); });
  }, 3000);

  // Also handle dynamic content if added later
  window.GARevealSystem = { io: io, observe: function(el) { if (el) io.observe(el); } };
})();