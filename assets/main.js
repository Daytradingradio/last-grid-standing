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
