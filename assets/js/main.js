/* ARK Services Pvt. Ltd. — site interactions */
(function () {
  const header = document.querySelector('.site-header');
  const toTop = document.querySelector('.to-top');
  const onScroll = () => {
    const y = window.scrollY;
    header && header.classList.toggle('scrolled', y > 10);
    toTop && toTop.classList.toggle('show', y > 600);
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  toTop && toTop.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));

  // Mobile menu
  const toggle = document.querySelector('.menu-toggle');
  const links = document.querySelector('.nav-links');
  if (toggle && links) {
    toggle.addEventListener('click', () => {
      const open = links.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open);
    });
    links.querySelectorAll('.has-dropdown > a').forEach((a) => {
      a.addEventListener('click', (e) => {
        if (window.matchMedia('(max-width: 980px)').matches) {
          e.preventDefault();
          a.parentElement.classList.toggle('open');
        }
      });
    });
  }

  // Active nav link
  const page = (location.pathname.split('/').pop() || 'index.html').toLowerCase();
  document.querySelectorAll('.nav-links > li > a').forEach((a) => {
    const href = (a.getAttribute('href') || '').split('#')[0].toLowerCase();
    if (href === page) a.classList.add('active');
  });

  // Reveal on scroll
  const reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    reveals.forEach((el) => io.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add('in'));
  }

  // Years of experience, always calculated from the founding year (2002)
  const FOUNDED = 2002;
  const years = new Date().getFullYear() - FOUNDED;
  document.querySelectorAll('[data-years]').forEach((el) => {
    el.textContent = years;
    if (el.dataset.count) el.dataset.count = years;
  });

  // Animated counters
  const counters = document.querySelectorAll('[data-count]');
  const runCounter = (el) => {
    const target = +el.dataset.count;
    const dur = 1400;
    const start = performance.now();
    const tick = (now) => {
      const p = Math.min((now - start) / dur, 1);
      el.textContent = Math.round(target * (1 - Math.pow(1 - p, 3))).toLocaleString('en-IN');
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };
  if ('IntersectionObserver' in window) {
    const co = new IntersectionObserver((entries) => {
      entries.forEach((en) => { if (en.isIntersecting) { runCounter(en.target); co.unobserve(en.target); } });
    }, { threshold: 0.5 });
    counters.forEach((c) => co.observe(c));
  }

  // Services side-nav highlight
  const svcLinks = document.querySelectorAll('.svc-nav a');
  if (svcLinks.length && 'IntersectionObserver' in window) {
    const map = new Map([...svcLinks].map((a) => [a.getAttribute('href').slice(1), a]));
    const so = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) {
          svcLinks.forEach((l) => l.classList.remove('active'));
          const l = map.get(en.target.id);
          l && l.classList.add('active');
        }
      });
    }, { rootMargin: '-40% 0px -55% 0px' });
    document.querySelectorAll('.svc[id]').forEach((s) => so.observe(s));
  }

  // Contact form → opens the visitor's email app with the enquiry pre-filled.
  // To receive submissions directly instead, point the form's action at a form
  // service (e.g. Formspree) and remove this handler.
  const form = document.querySelector('#enquiry-form');
  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const d = new FormData(form);
      const subject = `Enquiry: ${d.get('service') || 'General'} — ${d.get('name')}`;
      const body = [
        `Name: ${d.get('name')}`,
        `Company: ${d.get('company') || '-'}`,
        `Email: ${d.get('email')}`,
        `Phone: ${d.get('phone') || '-'}`,
        `Service: ${d.get('service') || '-'}`,
        '',
        d.get('message'),
      ].join('\n');
      window.location.href = `mailto:contact@ark-services.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      const ok = document.querySelector('.form-success');
      if (ok) ok.style.display = 'block';
    });
  }

  // Footer year
  document.querySelectorAll('[data-year]').forEach((el) => (el.textContent = new Date().getFullYear()));
})();
