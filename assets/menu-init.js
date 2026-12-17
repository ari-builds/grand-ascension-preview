/**
 * Grand Ascension — Mobile Menu Configuration
 * Uses the NetClicks Mobile Menu component (mobile-menu.js)
 */

document.addEventListener('DOMContentLoaded', function () {
  // Determine current page from filename
  var path = window.location.pathname.split('/').pop() || 'index.html';
  var pageMap = {
    'index.html': 'home',
    'how-it-works.html': 'how-it-works',
    'fit.html': 'fit',
    'free-blueprint.html': 'free-blueprint',
    'contact.html': 'contact',
    'services.html': 'services',
    'start-a-business.html': 'start-a-business',
    'areas.html': 'areas',
    'blog.html': 'blog',
    'faq.html': 'faq',
    'partners.html': 'partners',
    'about.html': 'about',
    'work.html': 'work',
    'disclosures.html': 'disclosures',
    'privacy.html': 'privacy',
    'terms.html': 'terms',
    'credit-repair-boston-ma.html': 'boston',
    'credit-repair-brockton-ma.html': 'brockton',
    'credit-repair-quincy-ma.html': 'quincy',
    'diy.html': 'diy'
  };
  var currentPage = pageMap[path] || 'home';

  window.NCMobileMenu.init({
    brand: {
      initials: 'GA',
      name: 'Grand Ascension',
      tagline: 'Credit Consultant Solutions',
      href: 'index.html',
      ariaLabel: 'Grand Ascension - home'
    },
    currentPage: currentPage,
    groups: [
      {
        label: 'GET STARTED',
        links: [
          { href: 'index.html', text: 'Home' },
          { href: 'how-it-works.html', text: 'How it works' },
          { href: 'fit.html', text: 'Which option fits me?' },
          { href: 'free-blueprint.html', text: 'Free Blueprint' },
          { href: 'contact.html', text: 'Contact' }
        ]
      },
      {
        label: 'SERVICES',
        links: [
          { href: 'services.html', text: 'Packages' },
          { href: 'diy.html', text: 'DIY Products' },
          { href: 'start-a-business.html', text: 'Start a business' },
          { href: 'areas.html', text: 'Areas we serve' }
        ]
      },
      {
        label: 'LEARN',
        links: [
          { href: 'blog.html', text: 'Blog' },
          { href: 'faq.html', text: 'FAQ' },
          { href: 'partners.html', text: 'Partners' },
          { href: 'about.html', text: 'About Jelinsky' }
        ]
      }
    ],
    cta: {
      text: 'Text CREDIT to 617-639-7975',
      href: 'sms:+16176397975?&body=CREDIT'
    },
    note: 'Serving all of Massachusetts • 100% online',
    headerSelector: 'header nav'
  });
});