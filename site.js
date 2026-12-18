/* Open Byte Engineering - comportamento della pagina unica. Nessuna dipendenza. */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---- Menu: apre l'elenco sezioni, il click porta alla sezione e chiude ---- */
  var menu = $('#menu'), btn = $('#menuBtn');
  function setMenu(open) {
    menu.classList.toggle('open', open);
    btn.setAttribute('aria-expanded', open);
  }
  btn.addEventListener('click', function (e) { e.stopPropagation(); setMenu(!menu.classList.contains('open')); });
  document.addEventListener('click', function (e) { if (!menu.contains(e.target)) setMenu(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });
  $$('a', menu).forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });

  /* ---- Scrollspy: sezione corrente -> accento, tema header, menu, indicatore laterale ---- */
  var hdr = $('#hdr'), dots = $('#dots');
  var secs = $$('main > section[id]');
  function onScroll() { hdr.classList.toggle('solid', scrollY > 30); }
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  var spy = new IntersectionObserver(function (en) {
    en.forEach(function (e) {
      if (!e.isIntersecting) return;
      var s = e.target, dark = s.dataset.theme === 'dark';
      document.documentElement.style.setProperty('--acc', s.dataset.acc || '#00D2FF');
      hdr.classList.toggle('dark', dark);
      dots.classList.toggle('dark', dark); dots.classList.toggle('light', !dark);
      $$('#menu a, #dots a').forEach(function (a) { a.classList.toggle('on', a.getAttribute('href') === '#' + s.id); });
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  secs.forEach(function (s) { spy.observe(s); });

  /* ---- Comparsa all'ingresso + contatori ---- */
  var io = new IntersectionObserver(function (en) {
    en.forEach(function (e) {
      if (!e.isIntersecting) return;
      e.target.classList.add('in'); io.unobserve(e.target);
      if (e.target.dataset.count) countUp(e.target);
    });
  }, { threshold: 0.15, rootMargin: '0px 0px -40px 0px' });
  $$('.rv, [data-count]').forEach(function (el) { io.observe(el); });

  function countUp(el) {
    var n = el.dataset.count;
    var to = n === 'projects' ? (window.PROJECTS || []).length :
             n === 'countries' ? new Set((window.PROJECTS || []).map(function (p) { return p.paese; })).size : +n;
    if (reduced) { el.textContent = to; return; }
    var t0 = performance.now(), d = 1200;
    (function f(t) {
      var k = Math.min((t - t0) / d, 1);
      el.textContent = Math.round(to * (1 - Math.pow(1 - k, 3)));
      if (k < 1) requestAnimationFrame(f);
    })(t0);
  }

  /* ---- Hero: rete di particelle (nodi di campo collegati) ---- */
  var cv = $('#net');
  if (cv && !reduced) {
    var ctx = cv.getContext('2d'), W, H, P = [], mx = -999, my = -999, run = true;
    var N = innerWidth < 700 ? 40 : 90;
    function size() {
      var r = devicePixelRatio || 1; W = cv.clientWidth; H = cv.clientHeight;
      cv.width = W * r; cv.height = H * r; ctx.setTransform(r, 0, 0, r, 0, 0);
    }
    size(); addEventListener('resize', size);
    for (var i = 0; i < N; i++) P.push({ x: Math.random() * W, y: Math.random() * H, vx: (Math.random() - .5) * .35, vy: (Math.random() - .5) * .35 });
    cv.parentNode.addEventListener('pointermove', function (e) { var b = cv.getBoundingClientRect(); mx = e.clientX - b.left; my = e.clientY - b.top; });
    new IntersectionObserver(function (e) { run = e[0].isIntersecting; if (run) draw(); }).observe(cv);
    function draw() {
      if (!run) return;
      ctx.clearRect(0, 0, W, H);
      P.forEach(function (p, i) {
        p.x += p.vx; p.y += p.vy;
        if (p.x < 0 || p.x > W) p.vx *= -1; if (p.y < 0 || p.y > H) p.vy *= -1;
        var dm = Math.hypot(p.x - mx, p.y - my);
        ctx.fillStyle = dm < 150 ? '#00D2FF' : 'rgba(148,180,220,.7)';
        ctx.beginPath(); ctx.arc(p.x, p.y, dm < 150 ? 2.6 : 1.8, 0, 6.3); ctx.fill();
        for (var j = i + 1; j < P.length; j++) {
          var q = P[j], d = Math.hypot(p.x - q.x, p.y - q.y);
          if (d < 130) { ctx.strokeStyle = 'rgba(0,160,255,' + (1 - d / 130) * .35 + ')'; ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(q.x, q.y); ctx.stroke(); }
        }
      });
      requestAnimationFrame(draw);
    }
    draw();
  }

  /* ---- Metodologia: i passi Zero-Risk si accendono in sequenza ---- */
  var steps = $$('.col.new .step');
  new IntersectionObserver(function (e, o) {
    if (!e[0].isIntersecting) return; o.disconnect();
    steps.forEach(function (s, i) { setTimeout(function () { s.classList.add('hit'); }, reduced ? 0 : 350 * i); });
  }, { threshold: 0.4 }).observe($('.col.new'));

  /* ---- Progetti: filtri, ricerca, "mostra tutti" ---- */
  var L = window.L, data = window.PROJECTS || [], cat = 'all', showAll = false, LIMIT = 6;
  var grid = $('#grid'), q = $('#q'), more = $('#more');
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function render() {
    var v = q.value.toLowerCase();
    var list = data.filter(function (p) {
      return (cat === 'all' || p.cat === cat) &&
        [p.progetto, p.descrizione, p.dettagli, p.sfida, p.paese].join(' ').toLowerCase().indexOf(v) > -1;
    });
    var shown = showAll || v || cat !== 'all' ? list : list.slice(0, LIMIT);
    grid.innerHTML = shown.length ? shown.map(function (p, i) {
      return '<article class="pc" data-c="' + p.cat + '" style="animation-delay:' + i * 40 + 'ms"><div>' +
        '<div class="pc-h"><b>' + esc(p.progetto) + '</b><span class="tag">' + esc(L.cats[p.cat]) + '</span></div>' +
        (p.techTags.length ? '<div class="tt">' + p.techTags.map(function (t) { return '<span>' + esc(t) + '</span>'; }).join('') + '</div>' : '') +
        '<p class="row s"><u>' + L.challenge + '</u>' + esc(p.sfida) + '</p>' +
        '<p class="row d"><u>' + L.solution + '</u>' + esc(p.descrizione) + '</p>' +
        (p.dettagli !== '-' ? '<p class="row r"><u>' + L.details + '</u>' + esc(p.dettagli) + '</p>' : '') +
        '</div><div class="pc-f">' + L.country + ': <b>' + esc(p.paese) + '</b></div></article>';
    }).join('') : '<div class="none">' + L.none + '</div>';
    var hidden = list.length > shown.length;
    more.hidden = !(hidden || (showAll && !v && cat === 'all' && list.length > LIMIT));
    more.textContent = showAll ? L.less : L.all + ' (' + list.length + ')';
  }
  $$('.f').forEach(function (b) {
    b.addEventListener('click', function () {
      cat = b.dataset.c; $$('.f').forEach(function (x) { x.classList.toggle('on', x === b); }); render();
    });
  });
  q.addEventListener('input', render);
  more.addEventListener('click', function () { showAll = !showAll; render(); if (!showAll) $('#progetti').scrollIntoView(); });
  render();

  /* ---- Privacy: finestra modale (<dialog>) ---- */
  var dlg = $('#privacy');
  function openPrivacy() { if (!dlg.open) dlg.showModal(); history.replaceState(null, '', '#privacy'); }
  function closePrivacy() { if (dlg.open) dlg.close(); }
  $$('[data-open="privacy"]').forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); openPrivacy(); }); });
  $$('[data-close]', dlg).forEach(function (b) { b.addEventListener('click', closePrivacy); });
  dlg.addEventListener('click', function (e) { if (e.target === dlg) closePrivacy(); });   /* click sullo sfondo */
  dlg.addEventListener('close', function () { if (location.hash === '#privacy') history.replaceState(null, '', location.pathname + location.search); });
  if (location.hash === '#privacy') openPrivacy();
})();
