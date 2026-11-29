/* ============================================================
   FOOD STOCKPILE CALCULATOR + COSTCO SHOPPING LIST
   ------------------------------------------------------------
   Prices: Costco US warehouse prices, checked Nov 2026 from
   in-store price tracking (Warehouse Runner) and Costco.com.
   "est: true" = no current listing found; typical estimate.
   Prices vary by location and change often. Update here.
   kcal = calories in ONE package (from nutrition labels).
   ============================================================ */
window.LGS_FOOD = {
  updated: "November 2026",
  items: {
    rice:    { name: "Kirkland Long Grain White Rice", pack: "25 lb bag", kcal: 41250, price: 13.99, shelf: "25+ yrs sealed", cat: "Grains" },
    pasta:   { name: "Barilla Pasta", pack: "8 × 1 lb boxes", kcal: 12800, price: 9.99, shelf: "2+ yrs", cat: "Grains" },
    oats:    { name: "Quaker Old Fashioned Oats", pack: "10 lb (2 × 5 lb)", kcal: 16950, price: 7.89, shelf: "2+ yrs", cat: "Grains" },
    pinto:   { name: "Dry Pinto Beans", pack: "25 lb bag", kcal: 39350, price: 20.00, est: true, shelf: "10+ yrs sealed", cat: "Protein" },
    bbeans:  { name: "S&W Organic Black Beans", pack: "8 × 15 oz cans", kcal: 3080, price: 8.99, shelf: "2–3 yrs", cat: "Protein" },
    pb:      { name: "Kirkland Organic Peanut Butter", pack: "2 × 28 oz jars", kcal: 9370, price: 9.99, shelf: "1–2 yrs", cat: "Protein" },
    chicken: { name: "Kirkland Chunk Chicken Breast", pack: "6 × 12.5 oz cans", kcal: 1260, price: 9.99, shelf: "3–4 yrs", cat: "Protein" },
    tuna:    { name: "Kirkland Albacore Tuna", pack: "8 × 7 oz cans", kcal: 1500, price: 15.69, shelf: "3–5 yrs", cat: "Protein" },
    chili:   { name: "Hormel Chili with Beans", pack: "6 × 15 oz cans", kcal: 2700, price: 10.49, shelf: "2–3 yrs", cat: "Meals" },
    greenb:  { name: "Del Monte Cut Green Beans", pack: "12 × 14.5 oz cans", kcal: 840, price: 10.69, shelf: "2–3 yrs", cat: "Fruit & Veg" },
    fruit:   { name: "Canned Fruit (peaches / mixed)", pack: "~12 cans", kcal: 2500, price: 13.00, est: true, shelf: "1–2 yrs", cat: "Fruit & Veg" },
    oil:     { name: "Kirkland Canola Oil", pack: "2 × 3 qt bottles", kcal: 46080, price: 11.47, shelf: "1–2 yrs", cat: "Fats & Sweet" },
    honey:   { name: "Kirkland Raw Honey", pack: "3 lb bottle", kcal: 4140, price: 11.99, shelf: "Indefinite", cat: "Fats & Sweet" },
    sugar:   { name: "Granulated Sugar", pack: "10 lb bag", kcal: 17550, price: 9.00, est: true, shelf: "Indefinite", cat: "Fats & Sweet" },
    bars:    { name: "Granola / Protein Bars", pack: "~48-count box", kcal: 9100, price: 15.00, est: true, shelf: "~1 yr", cat: "Snacks" },
    crackers:{ name: "Crackers (saltines / Triscuits)", pack: "~3 lb box", kcal: 6000, price: 10.00, est: true, shelf: "~1 yr", cat: "Snacks" },
    milk:    { name: "Nonfat Dry Milk", pack: "~4 lb", kcal: 6500, price: 18.00, est: true, shelf: "2–5 yrs", cat: "Dairy" }
  },
  /* share of total calories per item, by plan */
  plans: {
    short: { label: "Pantry plan", mix: { rice: 14, pasta: 10, oats: 9, bbeans: 6, pb: 12, chicken: 5, tuna: 4, chili: 10, greenb: 3, fruit: 5, oil: 6, honey: 4, bars: 7, crackers: 5 } },
    extreme: { label: "90-Day Extreme plan", mix: { rice: 25, pinto: 12, oats: 10, pasta: 6, oil: 12, pb: 9, honey: 3, sugar: 4, chicken: 3, tuna: 3, chili: 3, greenb: 2, fruit: 2, milk: 4, bars: 2 } }
  },
  extras: {
    short: [
      { name: "Manual can openers (2)", price: 12.00, est: true },
      { name: "Salt, spices, bouillon", price: 12.00, est: true }
    ],
    extreme: [
      { name: "Manual can openers (2)", price: 12.00, est: true },
      { name: "Salt (iodized), 2 × 4 lb", price: 6.00, est: true },
      { name: "Spices, bouillon, hot sauce (food fatigue is real)", price: 25.00, est: true },
      { name: "Daily multivitamins (per person, 90-day)", price: 12.00, est: true, perPerson: true },
      { name: "Food-grade 5-gal buckets + gamma lids (store rice & beans)", price: 12.00, est: true, perBuckets: true },
      { name: "Mylar bags + oxygen absorbers kit", price: 25.00, est: true }
    ]
  }
};

(function () {
  var root = document.getElementById('food-calc'); if (!root) return;
  var D = window.LGS_FOOD;
  var startDays = parseInt(root.dataset.days || '14', 10);
  root.innerHTML =
    '<div class="tool">' +
    '<div class="seg-tabs no-print" role="group" aria-label="Plan length">' +
      '<button type="button" data-days="14">2 Weeks</button><button type="button" data-days="30">30 Days</button>' +
      '<button type="button" data-days="90" class="extreme">90-Day Extreme</button></div>' +
    '<div class="fields no-print" style="margin-top:18px;grid-template-columns:repeat(4,minmax(0,1fr))">' +
      '<div class="field"><label for="fc-adults">Adults &amp; teens</label><input id="fc-adults" type="number" min="0" value="2" inputmode="numeric"></div>' +
      '<div class="field"><label for="fc-kids">Kids (4–12)</label><input id="fc-kids" type="number" min="0" value="2" inputmode="numeric"></div>' +
      '<div class="field"><label for="fc-days">Days</label><input id="fc-days" type="number" min="1" max="365" value="' + startDays + '" inputmode="numeric"></div>' +
      '<div class="field"><label for="fc-work">Workload</label><select id="fc-work"><option value="1">Normal</option><option value="1.25">Hard physical work (+25%)</option></select></div>' +
    '</div>' +
    '<div id="fc-mode" class="callout" style="margin:18px 0 0"></div>' +
    '<div class="results" id="fc-stats"></div>' +
    '<div class="print-head"><h3 id="fc-title"></h3><p id="fc-sub"></p></div>' +
    '<div class="table-box" style="margin-top:18px"><table class="shop"><thead><tr><th class="ck">✓</th><th>Item</th><th>Package</th><th>Qty</th><th>Est. each</th><th>Subtotal</th></tr></thead><tbody id="fc-rows"></tbody>' +
    '<tfoot><tr><td></td><td colspan="4"><b>Estimated total</b></td><td><b id="fc-total"></b></td></tr></tfoot></table></div>' +
    '<p class="fc-note">Costco warehouse prices checked ' + D.updated + '. Items marked ~ are typical estimates. Prices vary by location and change often; tax not included. Calorie targets: 2,000/day per adult, 1,400 per child.</p>' +
    '<div class="btn-row no-print" style="margin-top:16px"><button class="btn btn-primary" type="button" id="fc-print">Print shopping list</button><a class="btn btn-ghost" href="tools.html#calc">Water calculator →</a></div>' +
    '</div>';

  function n(id) { var v = parseFloat(document.getElementById(id).value); return isNaN(v) || v < 0 ? 0 : v; }
  function $(id) { return document.getElementById(id); }
  function money(x) { return '$' + x.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }

  function run() {
    var adults = n('fc-adults'), kids = n('fc-kids'), days = Math.max(1, Math.round(n('fc-days'))), work = parseFloat($('fc-work').value);
    var people = adults + kids;
    var perDay = (adults * 2000 + kids * 1400) * work;
    var totalCal = perDay * days;
    var key = days >= 60 ? 'extreme' : 'short';
    var plan = D.plans[key];
    root.querySelectorAll('.seg-tabs button').forEach(function (b) { b.setAttribute('aria-pressed', String(parseInt(b.dataset.days, 10) === days)); });

    $('fc-mode').innerHTML = key === 'extreme'
      ? '<strong>90-Day Extreme plan</strong>Built for a long grid-down event when stores are empty: heavy on bulk rice, dry beans, oats and oil (the cheapest, longest-lasting calories), with canned protein, dry milk and vitamins to fill nutrition gaps. Store bulk grains in sealed buckets. Plan on fuel and extra water for cooking dry beans and rice.'
      : '<strong>Pantry plan</strong>Easy, mostly ready-to-eat food your family already knows: canned meats, chili, peanut butter, pasta, rice and snacks. Rotate it into your normal meals so nothing expires.';

    var rows = [], total = 0, groceryCal = 0, buckets = 0;
    Object.keys(plan.mix).forEach(function (k) {
      var it = D.items[k], share = plan.mix[k] / 100;
      var qty = people > 0 ? Math.max(1, Math.ceil(totalCal * share / it.kcal)) : 0;
      if (k === 'rice' || k === 'pinto') buckets += qty * 2; /* ~12 lb per 5-gal bucket */
      var sub = qty * it.price; total += sub; groceryCal += qty * it.kcal;
      rows.push({ name: it.name, cat: it.cat, pack: it.pack, qty: qty, price: it.price, est: it.est, sub: sub, shelf: it.shelf });
    });
    (D.extras[key] || []).forEach(function (x) {
      var q = x.perPerson ? Math.ceil(people) : x.perBuckets ? buckets : 1;
      if (!people) q = 0;
      var sub = q * x.price; total += sub;
      rows.push({ name: x.name, cat: 'Supplies', pack: '—', qty: q, price: x.price, est: x.est, sub: sub });
    });

    $('fc-rows').innerHTML = rows.map(function (r, i) {
      return '<tr><td class="ck"><input type="checkbox" aria-label="Got ' + r.name + '"></td><td><b>' + r.name + '</b><span class="cat">' + r.cat + (r.shelf ? ' · shelf life ' + r.shelf : '') + '</span></td>' +
        '<td>' + r.pack + '</td><td class="qty">' + r.qty + '</td><td>' + (r.est ? '~' : '') + money(r.price) + '</td><td>' + money(r.sub) + '</td></tr>';
    }).join('');
    $('fc-total').textContent = money(total);
    var ppd = people && days ? total / (people * days) : 0;
    $('fc-stats').innerHTML =
      '<div class="stat"><b>' + Math.round(totalCal / 1000).toLocaleString() + 'k</b><span>calories needed</span></div>' +
      '<div class="stat"><b>' + money(total).replace('.00', '') + '</b><span>estimated Costco cost</span></div>' +
      '<div class="stat"><b>' + money(ppd) + '</b><span>per person, per day</span></div>' +
      '<div class="stat"><b>' + Math.ceil(people * days).toLocaleString() + '</b><span>gallons of water too</span></div>';
    $('fc-title').textContent = 'Last Grid Standing — ' + (key === 'extreme' ? days + '-Day Extreme' : days + '-Day') + ' Food Shopping List';
    $('fc-sub').textContent = adults + ' adult(s), ' + kids + ' kid(s) · ' + Math.round(totalCal).toLocaleString() + ' calories · est. ' + money(total) + ' at Costco (' + D.updated + ')';
  }
  root.addEventListener('input', run);
  root.addEventListener('change', run);
  root.querySelectorAll('.seg-tabs button').forEach(function (b) {
    b.addEventListener('click', function () { $('fc-days').value = b.dataset.days; run(); });
  });
  $('fc-print').addEventListener('click', function () { document.body.classList.add('printing-food'); window.print(); setTimeout(function () { document.body.classList.remove('printing-food'); }, 500); });
  run();
})();
