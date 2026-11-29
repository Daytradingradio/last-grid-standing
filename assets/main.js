/* Last Grid Standing — site scripts */
(function () {
  // Mobile menu
  var btn = document.querySelector('.menu-btn'), menu = document.getElementById('menu');
  if (btn && menu) btn.addEventListener('click', function () {
    var open = menu.classList.toggle('open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // Safe storage (some browsers block it)
  var store = {
    get: function (k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };

  // Newsletter forms (no backend yet)
  document.querySelectorAll('form.signup').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var note = f.parentNode.querySelector('.form-note');
      if (note) note.textContent = 'Thanks — the Field Brief list opens with Episode 001. We’ll be in touch.';
      f.reset();
    });
  });

  // ---------- Episodes (edit assets/episodes.js to add shows) ----------
  var epList = document.getElementById('episode-list');
  if (epList && window.LGS_EPISODES) {
    epList.innerHTML = window.LGS_EPISODES.map(function (ep) {
      var links = ep.status === 'live'
        ? '<div class="btn-row" style="margin-top:12px">' +
          (ep.spotify ? '<a class="btn btn-primary" href="' + ep.spotify + '">Spotify</a>' : '') +
          (ep.apple ? '<a class="btn btn-ghost" href="' + ep.apple + '">Apple Podcasts</a>' : '') + '</div>'
        : '<span class="tag" style="margin-top:10px">Coming soon</span>';
      return '<article class="card ep"><div class="ep-num"><span>EP</span><b>' + ep.num + '</b></div><div>' +
        '<h3>' + ep.title + '</h3><p>' + ep.summary + '</p>' + links + '</div></article>';
    }).join('');
  }

  // ---------- Readiness score ----------
  var quiz = document.getElementById('quiz');
  if (quiz) {
    var answers = store.get('lgs-quiz') || {};
    var qs = quiz.querySelectorAll('.q');
    function render() {
      var yes = 0, gaps = [];
      qs.forEach(function (q) {
        var id = q.dataset.id, val = answers[id];
        q.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.v === val ? 'true' : 'false'); });
        if (val === 'yes') yes++; else gaps.push({ id: id, text: q.dataset.gap });
      });
      var pct = Math.round(yes / qs.length * 100);
      var rank = pct >= 90 ? 'LONG HAUL' : pct >= 65 ? 'TWO-WEEK STRONG' : pct >= 35 ? 'WEEKEND READY' : 'GRID DEPENDENT';
      document.getElementById('score-num').textContent = pct;
      document.getElementById('score-rank').textContent = rank;
      document.getElementById('score-bar').style.width = pct + '%';
      var g = document.getElementById('score-gaps');
      g.innerHTML = gaps.length ? '<h4 style="margin-top:26px">Close these gaps — tap one for the full fix-it guide</h4><ul class="gap-list">' +
        gaps.map(function (x) { return '<li><a href="fix-' + x.id + '.html"><span>' + x.text + '</span><span class="fix">FIX IT →</span></a></li>'; }).join('') + '</ul>' : '<p style="margin-top:18px">Solid. Now drill it — run a weekend with the main breaker off.</p>';
    }
    quiz.addEventListener('click', function (e) {
      var b = e.target.closest('button[data-v]'); if (!b) return;
      answers[b.closest('.q').dataset.id] = b.dataset.v; store.set('lgs-quiz', answers); render();
    });
    render();
  }

  // ---------- Water & food calculator ----------
  var calc = document.getElementById('calc');
  if (calc) {
    var inp = calc.querySelectorAll('input');
    function num(id) { var v = parseFloat(document.getElementById(id).value); return isNaN(v) || v < 0 ? 0 : v; }
    function run() {
      var people = num('c-people'), pets = num('c-pets'), days = num('c-days');
      var water = people * days * 1 + pets * days * 0.5;
      var cals = people * days * 2000;
      document.getElementById('r-water').textContent = Math.ceil(water).toLocaleString();
      document.getElementById('r-cases').textContent = Math.ceil(water / 5).toLocaleString();
      document.getElementById('r-cal').textContent = (cals / 1000).toLocaleString(undefined, {maximumFractionDigits: 0}) + 'k';
      document.getElementById('r-rice').textContent = Math.ceil(cals / 1650).toLocaleString();
    }
    inp.forEach(function (i) { i.addEventListener('input', run); });
    run();
  }

  // ---------- Bug-out bag checklist ----------
  var bob = document.getElementById('bob');
  if (bob) {
    var done = store.get('lgs-bob') || {};
    var items = bob.querySelectorAll('input[type=checkbox]');
    function upd() {
      var n = 0;
      items.forEach(function (c) { c.checked = !!done[c.id]; c.closest('.bob-item').classList.toggle('done', c.checked); if (c.checked) n++; });
      document.getElementById('bob-count').textContent = n + ' / ' + items.length;
      document.getElementById('bob-bar').style.width = Math.round(n / items.length * 100) + '%';
    }
    items.forEach(function (c) { c.addEventListener('change', function () { done[c.id] = c.checked; store.set('lgs-bob', done); upd(); }); });
    var reset = document.getElementById('bob-reset');
    if (reset) reset.addEventListener('click', function () { done = {}; store.set('lgs-bob', done); upd(); });
    var pr = document.getElementById('bob-print');
    if (pr) pr.addEventListener('click', function () { window.print(); });
    upd();
  }
})();

/* ---------- Product picks on gear guide pages ---------- */
(function () {
  var slots = document.querySelectorAll('[data-products]');
  if (!slots.length) return;
  var data = window.LGS_PRODUCTS || {};
  function esc(s) { return String(s || '').replace(/[&<>"]/g, function (c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  slots.forEach(function (el) {
    var picks = data[el.dataset.products] || [];
    if (!picks.length) {
      el.innerHTML = [1, 2, 3].map(function () {
        return '<div class="card product"><div class="pimg ph" aria-hidden="true">PICK COMING SOON</div>' +
          '<h3>Field-tested pick coming soon</h3><p>We’re testing options now. Use the “What to look for” list above in the meantime.</p></div>';
      }).join('');
      return;
    }
    el.innerHTML = picks.map(function (p) {
      var img = p.image ? '<img class="pimg" src="' + esc(p.image) + '" alt="' + esc(p.name) + '" loading="lazy">' : '<div class="pimg ph" aria-hidden="true">NO IMAGE</div>';
      var links = (p.links || []).map(function (l, i) {
        return '<a class="btn ' + (i === 0 ? 'btn-primary' : 'btn-ghost') + '" href="' + esc(l.url) + '" target="_blank" rel="sponsored noopener">' + esc(l.label) + '</a>';
      }).join('');
      return '<div class="card product">' + img + (p.note ? '<span class="tag tag-orange">' + esc(p.note) + '</span>' : '') +
        '<h3>' + esc(p.name) + '</h3>' + (p.price ? '<p class="price">' + esc(p.price) + '</p>' : '') +
        '<div class="btn-row" style="margin-top:auto;padding-top:12px">' + links + '</div></div>';
    }).join('');
  });
})();

/* ---------- Team page + profile pages ---------- */
(function () {
  var team = window.LGS_TEAM; if (!team) return;
  function esc(s) { return String(s || '').replace(/[&<>"]/g, function (c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function initials(n) { var w = String(n).replace(/[\[\]]/g, '').trim().split(/\s+/); return ((w[0] || '?')[0] + (w.length > 1 ? w[w.length - 1][0] : '')).toUpperCase(); }
  function photo(p, cls) {
    return p.photo ? '<img class="' + cls + '" src="' + esc(p.photo) + '" alt="Photo of ' + esc(p.name) + '" loading="lazy">'
      : '<div class="' + cls + ' ph-person" aria-hidden="true">' + esc(initials(p.name)) + '</div>';
  }
  function tags(list) { return (list || []).map(function (t) { return '<span class="tag">' + esc(t) + '</span>'; }).join(''); }

  var hosts = document.getElementById('team-hosts');
  if (hosts) hosts.innerHTML = team.filter(function (p) { return p.group === 'host'; }).map(function (p) {
    return '<article class="card host-card">' + photo(p, 'host-photo') + '<div class="host-body">' +
      '<span class="eyebrow">' + esc(p.role) + '</span><h3 class="host-name">' + esc(p.name) + '</h3>' +
      '<p>' + esc(p.short) + '</p><div class="tag-row">' + tags(p.expertise) + '</div>' +
      '<a class="btn btn-ghost" href="profile.html?id=' + esc(p.id) + '" style="align-self:flex-start;margin-top:14px">View full profile →</a></div></article>';
  }).join('');

  var adv = document.getElementById('team-advisors');
  if (adv) adv.innerHTML = team.filter(function (p) { return p.group === 'advisor'; }).map(function (p) {
    return '<a class="card advisor-card" href="profile.html?id=' + esc(p.id) + '">' + photo(p, 'advisor-photo') +
      '<span class="tag tag-orange">' + esc(p.role) + '</span><h3>' + esc(p.name) + '</h3><p>' + esc(p.short) + '</p>' +
      '<div class="tag-row">' + tags(p.expertise) + '</div><span class="more">View profile →</span></a>';
  }).join('');

  var prof = document.getElementById('profile');
  if (prof) {
    var id = new URLSearchParams(location.search).get('id');
    var p = team.filter(function (x) { return x.id === id; })[0];
    if (!p) { prof.innerHTML = '<div class="wrap" style="padding:80px 24px"><h1>Profile not found</h1><p><a href="team.html">Back to the team</a></p></div>'; return; }
    document.title = p.name + ' | Last Grid Standing';
    var creds = (p.creds || []).length ? '<div class="card"><span class="eyebrow">Background &amp; credentials</span><ul class="check">' +
      p.creds.map(function (c) { return '<li>' + esc(c) + '</li>'; }).join('') + '</ul></div>' : '';
    var links = (p.links || []).map(function (l) { return '<a class="btn btn-ghost" href="' + esc(l.url) + '" target="_blank" rel="noopener">' + esc(l.label) + '</a>'; }).join('');
    prof.innerHTML =
      '<div class="page-head"><div class="wrap profile-head">' + photo(p, 'profile-photo') + '<div>' +
      '<span class="crumb"><a href="index.html">Home</a> / <a href="team.html">Team</a> / ' + esc(p.name) + '</span>' +
      '<span class="eyebrow" style="margin-top:14px">' + esc(p.role) + (p.location ? ' · ' + esc(p.location) : '') + '</span>' +
      '<h1>' + esc(p.name) + '</h1><p>' + esc(p.short) + '</p></div></div></div>' +
      '<section><div class="wrap grid g2" style="gap:28px;align-items:start">' +
      '<div class="card"><span class="eyebrow">Profile</span>' + (p.bio || []).map(function (b) { return '<p style="color:#E9E4D4;font-size:17px">' + esc(b) + '</p>'; }).join('') + '</div>' +
      '<div style="display:grid;gap:22px"><div class="card"><span class="eyebrow">Areas of expertise</span><div class="tag-row">' + tags(p.expertise) + '</div></div>' + creds +
      (links ? '<div class="btn-row">' + links + '</div>' : '') + '</div></div>' +
      '<div class="wrap" style="margin-top:28px"><a class="btn btn-ghost" href="team.html">← Back to the team</a></div></section>';
  }
})();
