/* Sticky scroll sections and parallax - Grand Ascension */
(function(){
  'use strict';
  if(window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  // How it works: highlight timeline item and update sticky panel
  const tl = document.querySelector('.tl-sticky-wrap .tl');
  const stickPanel = document.querySelector('.tl-sticky-wrap .stick-panel .letter');
  if(tl && stickPanel){
    const items = tl.querySelectorAll('.it');
    const panelContent = [
      {title:'SAMPLE DISPUTE LETTER',body:'To the credit bureau,<br><br>I am writing to dispute the following item on my credit report: <span class="redact">XXXX XXXX</span> collection account, balance reported as <span class="redact">$X,XXX</span>.<br><br>This account has not been verified, and the balance is not accurate. Under the Fair Credit Reporting Act, I am asking you to investigate and correct or remove this item.<br><br>Sincerely,<br><span class="redact">XXXXXXX XXXXXX</span>'},
      {title:'SAMPLE DISPUTE LETTER',body:'To the credit bureau,<br><br>I am writing to dispute the following item on my credit report: <span class="redact">XXXX XXXX</span> late payment, reported as <span class="redact">30 days late</span>.<br><br>The payment was made on time. Under the Fair Credit Reporting Act, I am asking you to investigate and correct or remove this item.<br><br>Sincerely,<br><span class="redact">XXXXXXX XXXXXX</span>'},
      {title:'SAMPLE DISPUTE LETTER',body:'To the credit bureau,<br><br>I am writing to dispute the following items on my credit report: <span class="redact">multiple hard inquiries</span> from the last 24 months.<br><br>These inquiries were not authorized. Under the Fair Credit Reporting Act, I am asking you to investigate and remove these items.<br><br>Sincerely,<br><span class="redact">XXXXXXX XXXXXX</span>'},
      {title:'SAMPLE DISPUTE LETTER',body:'To the credit bureau,<br><br>I am writing to dispute the following item on my credit report: <span class="redact">XXXX XXXX</span> charge-off, reported twice with incorrect balances.<br><br>This account has been duplicated. Under the Fair Credit Reporting Act, I am asking you to investigate and correct or remove this item.<br><br>Sincerely,<br><span class="redact">XXXXXXX XXXXXX</span>'},
      {title:'SAMPLE DISPUTE LETTER',body:'To the credit bureau,<br><br>I am writing to request debt validation for the following item: <span class="redact">XXXX XXXX</span> collection account.<br><br>Under the Fair Debt Collection Practices Act, I am requesting validation of this debt. If you cannot validate, please remove it.<br><br>Sincerely,<br><span class="redact">XXXXXXX XXXXXX</span>'},
      {title:'SAMPLE DISPUTE LETTER',body:'To the credit bureau,<br><br>I am writing to request the addition of positive tradelines to my credit report to rebuild my credit profile.<br><br>Under the Fair Credit Reporting Act, accurate positive information should be reported.<br><br>Sincerely,<br><span class="redact">XXXXXXX XXXXXX</span>'}
    ];

    function updateSticky(){
      const tlRect = tl.getBoundingClientRect();
      const mid = window.innerHeight * 0.55;
      items.forEach((it, i) => {
        const itRect = it.getBoundingClientRect();
        const isActive = itRect.top < mid && itRect.bottom > 0;
        it.classList.toggle('on', isActive);
        if(isActive && panelContent[i]){
          stickPanel.querySelector('.caret')?.remove();
          stickPanel.innerHTML = `<div style="color:var(--mute);font-size:.8rem;margin-bottom:14px;font-family:Outfit">${panelContent[i].title}</div><div id="letterbody">${panelContent[i].body}</div><div class="stamp" id="stamp">SENT</div>`;
        }
      });
    }

    window.addEventListener('scroll', updateSticky, {passive: true});
    updateSticky();
  }

  // Packages: highlight active package and update sticky visual
  const pkWrap = document.querySelector('.pk-sticky-wrap');
  if(pkWrap){
    const packages = pkWrap.querySelectorAll('.pk .p');
    const stickVis = pkWrap.querySelector('.stick-visual .vis-card');
    const pkgData = [
      {icon:'', title:'Credit Analysis', desc:'Full report review, written plan, personal score analysis', price:'Free consultation'},
      {icon:'', title:'Fresh Start', desc:'Up to 10 hard inquiries, 5 negative accounts, dispute letters each', price:'Most popular'},
      {icon:'', title:'Complete Premium', desc:'Debt validation letters, ongoing strategy, priority handling', price:'Comprehensive'}
    ];

    function updatePackages(){
      const wrapRect = pkWrap.getBoundingClientRect();
      const mid = window.innerHeight * 0.55;
      packages.forEach((pkg, i) => {
        const pkgRect = pkg.getBoundingClientRect();
        const isActive = pkgRect.top < mid && pkgRect.bottom > 0;
        pkg.classList.toggle('on', isActive);
        if(isActive && pkgData[i] && stickVis){
          stickVis.innerHTML = `<div class="big">${pkgData[i].icon}</div><h4>${pkgData[i].title}</h4><p>${pkgData[i].desc}</p><div style="color:var(--gold);font-weight:600;margin-top:12px">${pkgData[i].price}</div>`;
        }
      });
    }

    window.addEventListener('scroll', updatePackages, {passive: true});
    updatePackages();
  }

  // Parallax on hero floating elements
  const hero = document.querySelector('.hero-parallax');
  if(hero){
    const flElements = hero.querySelectorAll('.fl');
    function parallaxHero(){
      const rect = hero.getBoundingClientRect();
      const progress = 1 - Math.max(0, Math.min(1, rect.top / window.innerHeight));
      flElements.forEach((el, i) => {
        const speed = 0.3 + i * 0.1;
        const y = progress * 30 * speed;
        el.style.transform = `translateY(${y}px)`;
      });
    }
    window.addEventListener('scroll', parallaxHero, {passive: true});
    parallaxHero();
  }

  // Report section parallax
  const repParallax = document.querySelector('.rep-parallax');
  if(repParallax){
    const pseudo = repParallax.style;
    function parallaxReport(){
      const rect = repParallax.getBoundingClientRect();
      const progress = 1 - Math.max(0, Math.min(1, rect.top / window.innerHeight));
      repParallax.style.setProperty('--parallax-y', `${progress * 40}px`);
    }
    window.addEventListener('scroll', parallaxReport, {passive: true});
  }
})();
