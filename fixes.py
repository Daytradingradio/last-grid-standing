#!/usr/bin/env python3
"""Generates the Readiness Score "fix-it" pages: src/fix-<id>.html (one per quiz question).
Edit the FIXES data below, then run:  python3 fixes.py && python3 build.py
"""
import pathlib
SRC = pathlib.Path(__file__).parent / "src"

# Each fix: id, short title, question, why, gear [(item, what to look for)], where, steps [..], done [..], related [(href,label)], extra_html
FIXES = [
 dict(id="water", title="Store 14 Days of Water", q="At least 14 days of stored water (1 gal/person/day)?",
  why="You can only last about three days without water, and when the power goes out, water pressure can fail with it. One gallon per person per day covers drinking plus basic cooking and hygiene. Two weeks gets you through most outages and gives you time to set up purification.",
  gear=[("Food-grade water jugs (5–7 gallon)","Blue HDPE plastic marked food-grade or BPA-free, with a spigot. Small enough to lift when full (a 7-gallon jug is about 58 lbs)."),
        ("Cases of bottled water","The easiest start. Commercially bottled water keeps until the expiration date if unopened."),
        ("55-gallon water barrel (optional)","Food-grade barrel, a siphon or barrel pump, and a bung wrench. Great for garages and basements."),
        ("Bathtub water bladder","A 65–100 gallon liner you fill in the tub when a storm is coming. Cheap and huge capacity."),
        ("Unscented bleach","For keeping stored tap water fresh and for treating questionable water.")],
  where="Grocery stores and warehouse clubs (bottled water), Walmart, Home Depot and Lowe's (jugs and barrels), outdoor and camping stores, and online retailers.",
  steps=["Do the math: people × 14 days = gallons. A family of 4 needs 56 gallons. Add about half a gallon per pet per day. Use the <a href=\"tools.html#calc\">calculator</a>.",
         "Start with cases of bottled water, enough for 3 days, this week.",
         "Buy food-grade jugs or a barrel for the rest. Wash them with dish soap, rinse, then sanitize with a solution of 1 teaspoon of unscented bleach per quart of water, and rinse again.",
         "Fill from your tap. Treated city water needs nothing added. Well water: add 8 drops of 6% unscented bleach per gallon.",
         "Label every container with the fill date. Store in a cool, dark place away from gasoline, chemicals and direct sun.",
         "Replace self-filled water every 6 months. Set a phone reminder (daylight-saving-time weekends are easy to remember).",
         "Keep a bathtub bladder in the closet for when you get warning of a storm."],
  done=["You have 1 gallon per person per day for 14 days","Every container is labeled and dated","A 6-month refresh reminder is on your calendar"],
  related=[("skills.html#water","Skill: Water purification"),("gear.html#home","Gear: Home stockpile"),("tools.html#calc","Water &amp; food calculator")]),

 dict(id="filter", title="Water Filter + Backup Purification", q="A water filter AND a backup purification method?",
  why="Stored water runs out. After that you're drinking from rain barrels, streams, ponds or questionable taps. A filter removes most of what makes you sick, and a second method (chemical or boiling) covers what filters miss, like viruses.",
  gear=[("Gravity filter (home)","Holds 1–3 gallons, filters while you do other things. Look for a hollow-fiber or ceramic element rated to 0.1 micron or smaller."),
        ("Squeeze or straw filter (bags)","Lightweight, for go-bags and get-home bags. Same 0.1 micron spec. Carry a spare."),
        ("Chlorine dioxide tablets","Kill viruses that most filters don't remove. Light and long shelf life."),
        ("Unscented household bleach","Check the label: 6% or 8.25% sodium hypochlorite, no scents or additives."),
        ("Pot + stove","Boiling is the most reliable method of all."),
        ("Coffee filters or cloth","For pre-filtering cloudy water so your filter doesn't clog.")],
  where="Outdoor and camping stores (REI, Dick's, Bass Pro/Cabela's), Walmart's camping aisle, and online retailers. Bleach at any grocery store.",
  steps=["Buy one gravity filter for the house and one squeeze filter per go-bag.",
         "Pre-filter: pour cloudy water through a coffee filter or cloth into a clean container.",
         "Filter it, keeping dirty and clean containers separate. Never let raw water touch the clean side.",
         "For full protection (viruses), then treat it: boil at a rolling boil for 1 minute (3 minutes above 6,500 ft), or use tablets per the label, or add bleach: 8 drops of 6% (or 6 drops of 8.25%) per gallon, stir and wait 30 minutes. It should smell slightly of chlorine.",
         "Freezing destroys hollow-fiber filters. Keep them indoors in winter and above freezing in your bag.",
         "Practice once: filter a gallon from a local stream or rain barrel so you know how long it really takes."],
  done=["A gravity filter at home, a squeeze filter in every bag","Tablets or bleach as a backup","You've actually filtered a gallon from a wild source"],
  related=[("skills.html#water","Skill: Water"),("gear.html#bob","Gear: Bug-out bag")]),

 dict(id="food", title="Two Weeks of Shelf-Stable Food", q="Two weeks of food that needs no refrigeration?",
  why="When the power goes out, the fridge lasts about 4 hours and a full freezer about 48 hours if you keep them closed. After that, you're living on what's in the pantry. Two weeks of food you already eat means no panic runs to empty stores.",
  gear=[("Proteins","Canned tuna, chicken, salmon, chili, beans, peanut butter, nuts."),
        ("Carbs","Rice, pasta, oats, crackers, granola bars, instant potatoes."),
        ("Fruit &amp; vegetables","Canned and dried fruit, canned vegetables, applesauce, juice boxes."),
        ("Extras","Powdered or shelf-stable milk, coffee and tea, salt, sugar, honey, cooking oil, comfort food."),
        ("Special needs","Baby formula, allergy-safe foods, pet food."),
        ("Manual can opener","Two of them.")],
  where="Your normal grocery store or warehouse club. Buy what you already eat. Freeze-dried \"survival food\" buckets are optional for long-term storage and can be bought online or at outdoor stores.",
  steps=["Plan for about 2,000 calories per adult per day. A family of 4 for 14 days needs roughly 112,000 calories. Use the <a href=\"tools.html#calc\">calculator</a>.",
         "Write 14 simple dinners, breakfasts and lunches your family would eat using only pantry items.",
         "Buy one or two extra of each item every grocery trip. Most families get there in a month without a big bill.",
         "Pick foods that need little or no water and cooking. Canned goods already contain water.",
         "Store in a cool, dry, dark spot, off the floor, in bins that keep pests out.",
         "Rotate: new items go to the back, use from the front. Check dates twice a year.",
         "When the power goes out: eat fridge food first, then freezer food, then pantry."],
  done=["14 days of meals planned and on the shelf","A manual can opener (and a spare)","A rotation habit: new to the back"],
  related=[("gear.html#home","Gear: Home stockpile"),("skills.html#preserve","Skill: Food preservation"),("hunt-fish.html","Hunt &amp; Fish")]),

 dict(id="cook", title="Cook Without Grid Power", q="A safe way to cook without grid power?",
  why="Stored food is a lot more useful (and a lot better for morale) when you can heat it, boil water and cook rice and beans. You need a stove that doesn't need the grid, and enough fuel to last.",
  gear=[("Two-burner propane camp stove","The workhorse. Runs on 1-lb canisters or, with an adapter hose, a 20-lb tank."),
        ("Propane tanks","A couple of spare 20-lb tanks (the grill kind). Propane stores indefinitely in a good tank."),
        ("Charcoal or propane grill","You probably already have one. Keep extra fuel."),
        ("Backpacking stove","Small canister stove for go-bags."),
        ("Rocket stove or wood stove (optional)","Burns sticks and scrap wood, good for long events."),
        ("Lighters and matches","Several, stored with the stove.")],
  where="Walmart, Home Depot, Lowe's, Tractor Supply and outdoor stores. Propane tank exchanges at gas stations and hardware stores.",
  steps=["Choose your main stove (a propane camp stove is the easiest to start with).",
         "Test it: cook a full dinner on it this weekend and note how much fuel you used.",
         "Multiply that by 14 days and store at least that much fuel, plus extra for boiling water.",
         "Set up a cooking spot outdoors: a covered porch, a patio or an open garage door is NOT enough ventilation for long cooking sessions. Cook in the open air.",
         "Store propane tanks outside, upright, away from the house, never in a basement or living space.",
         "Plan low-fuel meals: one-pot dishes, cover the pot, soak beans and rice beforehand."],
  done=["A grid-free stove you have actually cooked on","14 days of fuel stored safely outside","A set outdoor cooking spot"],
  related=[("gear.html#power","Gear: Power &amp; safety"),("scenarios.html#grid","Scenario: Grid down")],
  warn="Never use a grill, camp stove, or generator indoors, in a garage, or near open windows. Carbon monoxide is invisible, odorless and kills. Run battery CO detectors."),

 dict(id="heat", title="Stay Warm Through a Winter Outage", q="A way to stay warm through a winter outage?",
  why="In a Northeast winter, a house without heat can drop toward freezing within a day or two. Cold kills faster than hunger, and the most common outage deaths come from carbon monoxide from unsafe heating. Plan this one carefully.",
  gear=[("Cold-weather sleeping bags","Rated 0–20°F, one per person. The single best investment here."),
        ("Wool blankets","Warm even when damp. Use them to cover doors and windows too."),
        ("Indoor-safe propane heater","Only models labeled for indoor use, with a low-oxygen shutoff sensor and tip-over shutoff. Crack a window for ventilation."),
        ("Battery carbon monoxide detectors","At least one in the room you heat and one near sleeping areas."),
        ("Warm layers","Wool or synthetic base layers, hats, gloves, wool socks for everyone."),
        ("Wood stove (long term)","Professionally installed to code, with a stack of seasoned wood.")],
  where="Outdoor and sporting goods stores (sleeping bags, layers), Home Depot, Lowe's and Tractor Supply (heaters, detectors), army-navy surplus stores (wool blankets).",
  steps=["Buy a cold-rated sleeping bag for every person first.",
         "Pick a \"warm room\": a small interior room with few windows, ideally on the south side.",
         "Seal it: hang blankets over doorways and windows, put towels at the bottom of doors.",
         "Everyone sleeps in that room, layered, with hats on. Body heat adds up.",
         "If you use an indoor-safe heater: follow the label, keep 3 feet clear around it, crack a window, never sleep with it running unless the manual says it's safe, and always run CO detectors.",
         "Protect pipes: drip faucets, and if the house will freeze for days, shut off the main and drain the lines.",
         "Know when to leave: if you can't keep the warm room above about 50°F, go to a warming center, friends or family."],
  done=["A cold-rated sleeping bag for every person","A chosen warm room and materials to seal it","CO detectors with fresh batteries"],
  related=[("skills.html#shelter","Skill: Shelter &amp; staying warm"),("scenarios.html#winter","Scenario: Winter storm")],
  warn="Never heat your home with a gas oven, grill, camp stove or generator. Never use an outdoor heater indoors."),

 dict(id="light", title="Lights for Every Person", q="Lights and batteries for every person?",
  why="Darkness makes every task harder and every injury more likely. Candles cause house fires during outages. Every person needs their own hands-free light, plus area lighting for the house.",
  gear=[("Headlamp for each person","Hands-free, 200+ lumens, with a red-light mode to save your night vision."),
        ("LED lanterns","One per main room. Pick models that run on the same batteries as everything else."),
        ("Standardized batteries","Choose one size (AA is the most common) and buy devices that use it."),
        ("Rechargeable batteries + charger","Plus a way to charge them: a solar panel or power station."),
        ("Flashlight","A bright handheld light for checking outside.")],
  where="Hardware stores, Walmart, outdoor stores and online. Warehouse clubs for bulk batteries.",
  steps=["Buy a headlamp for each person and keep it by their bed.",
         "Pick one battery size and stick with it across headlamps, lanterns and radios.",
         "Store a 2-week supply of batteries, or rechargeables plus a solar charging setup.",
         "Put a lantern in the kitchen, bathroom and main living area.",
         "Check everything twice a year when you check smoke detectors.",
         "Skip candles and oil lamps unless absolutely necessary, and never leave them unattended."],
  done=["A headlamp for every person, by their bed","Lanterns for main rooms","Batteries or recharging for 2 weeks"],
  related=[("gear.html#power","Gear: Power &amp; light")]),

 dict(id="radio", title="Get a NOAA Weather Radio", q="A battery or crank NOAA weather radio?",
  why="When the power, internet and cell towers go down, radio still works. A NOAA weather radio gets emergency alerts and forecasts directly from the National Weather Service, and AM/FM gets you local news and instructions.",
  gear=[("NOAA weather radio","Look for SAME alerting (so it only wakes you for your county), plus AM/FM."),
        ("Multiple power options","AA batteries plus hand crank and/or solar. A USB port to charge a phone is a bonus."),
        ("Spare batteries","In the same size as your other devices.")],
  where="Walmart, Target, electronics stores, hardware stores, outdoor stores and online.",
  steps=["Buy a NOAA weather radio with SAME alerts, hand crank and AA batteries.",
         "Look up your county's SAME code on the National Weather Service website and program it in.",
         "Find and write down your local AM news stations and NOAA frequency on a card taped to the radio.",
         "Test it monthly. Many NOAA stations run a weekly test alert.",
         "Keep it somewhere central, plugged in with batteries installed as backup."],
  done=["Radio programmed for your county","Local stations written on a card","Batteries installed and spare set stored"],
  related=[("gear.html#comms","Gear: Communications")]),

 dict(id="med", title="Build a Trauma Kit + Get Trained", q="A first-aid kit with a tourniquet you know how to use?",
  why="Severe bleeding can kill in minutes, faster than any ambulance arrives, especially when 911 is overwhelmed. A tourniquet and the training to use it are among the highest-value preps you can have.",
  gear=[("Tourniquet","CAT or SOF-T style. Buy from a reputable medical supplier, because fake tourniquets are common online and can fail. Get one per kit, plus a trainer to practice with."),
        ("Hemostatic or compressed gauze","For packing deep wounds."),
        ("Pressure bandage","An emergency trauma (\"Israeli\") bandage."),
        ("Basics","Nitrile gloves, trauma shears, tape, bandages, wound closure strips, burn gel, splint."),
        ("Medications","Pain relievers, antihistamines, anti-diarrheal, electrolytes."),
        ("A first-aid guide","A printed manual for when you can't look it up.")],
  where="Reputable medical and tactical medical suppliers, pharmacies (for basics), and outdoor stores. Avoid no-name tourniquets from marketplace sellers.",
  steps=["Sign up for a Stop the Bleed course. They take a few hours and are often free. Find one at stopthebleed.org.",
         "Build or buy a trauma kit and keep one at home, one in each car and a small one in each go-bag.",
         "Learn the basics: for life-threatening limb bleeding, apply the tourniquet high and tight above the wound, tighten until bleeding stops, and note the time.",
         "Practice with a trainer tourniquet until you can put one on yourself, with one hand, in under a minute.",
         "Next, take CPR/first aid, and then Wilderness First Aid for when help isn't coming.",
         "Check your kits twice a year for expired items."],
  done=["Stop the Bleed course completed","A trauma kit at home, in the car and in each bag","You can apply a tourniquet one-handed"],
  related=[("skills.html#firstaid","Skill: First aid"),("gear.html#med","Gear: Medical kit")],
  warn="This is a primer, not medical training. Take a hands-on course from a qualified instructor."),

 dict(id="rx", title="Build a Medication Buffer", q="A 30-day supply of essential medications?",
  why="Pharmacies close or run out during disasters, and supply chains can take weeks to recover. If someone in your house depends on a medication, it's one of the most important things to plan for.",
  gear=[("A medication list","Every person's medications, doses, prescribing doctor and pharmacy, printed."),
        ("Extra supply","Aim for at least 30 days on hand beyond what you normally have."),
        ("Storage","A cool, dry, dark place. For refrigerated medications, ask your pharmacist about safe storage and cooling options during an outage."),
        ("Copies","Photos of prescriptions and insurance cards.")],
  where="Your doctor, pharmacist and insurance plan. Mail-order pharmacies often provide 90-day supplies.",
  steps=["Make a written list of every medication for every person in the house.",
         "Ask your doctor whether a 90-day prescription is possible. Many insurance plans cover 90-day or mail-order supplies.",
         "Ask your pharmacist about refilling a few days early each month to slowly build a buffer, and about emergency refill rules in your state.",
         "Store medications properly and rotate: use the oldest first.",
         "For refrigerated medications, talk to your pharmacist about how long they're safe at room temperature and what cooling to use without power.",
         "Keep a few days' supply and a copy of the list in each go-bag.",
         "Don't forget glasses, contacts, hearing aid batteries and pet medications."],
  done=["A printed medication list","A 30-day buffer for essential medications","A few days' supply in each go-bag"],
  related=[("gear.html#med","Gear: Medical kit"),("scenarios.html#pandemic","Scenario: Pandemic")],
  warn="Never change, stop or stockpile medications in ways your doctor hasn't approved."),

 dict(id="bags", title="Build a 72-Hour Go-Bag", q="A packed go-bag for every family member?",
  why="Fire, flood, a gas leak or an evacuation order can give you minutes to leave. A packed bag means you walk out with water, food, shelter, medicine and documents instead of whatever you can grab. Each person (kids included, in smaller versions) should have one.",
  gear=None, where="Outdoor and camping stores, Walmart, army-navy surplus stores and online. Use gear you already own first.",
  steps=None, done=["One bag per person, packed and by the door","Bag weighs under about 20–25% of the carrier's body weight","You've walked 3–5 miles with it","Seasonal swap and check reminder set"],
  related=[("tools.html#bob","Interactive bug-out bag checklist"),("gear.html#bob","Gear: Bug-out bag"),("scenarios.html#decide","Bug in or bug out?")]),

 dict(id="plan", title="Write a Family Emergency Plan", q="A written family plan with meeting points?",
  why="When disaster hits, families are usually split up: at work, at school, on the road. Phones may not work. A written plan everyone knows means nobody has to guess where to go or who to contact.",
  gear=[("A written plan","On paper, with a copy in every go-bag, car and wallet."),
        ("Contact cards","Wallet-size cards with key numbers for each family member."),
        ("Paper maps","With meeting places and routes marked."),
        ("Radios","FRS/GMRS radios for close-range family communication.")],
  where="Free plan templates at Ready.gov. Print it at home.",
  steps=["Pick three meeting places: one right outside your home (for a fire), one in your neighborhood, and one outside your town in case you can't get home.",
         "Choose an out-of-state contact. Long-distance calls and texts often get through when local ones don't. Everyone checks in with that person.",
         "Text, don't call. Texts often get through on a jammed network.",
         "Find out your kids' school and daycare emergency plans and who's authorized to pick them up.",
         "Write it all down, plus each person's medical info, and give everyone a copy.",
         "Plan routes: primary, alternate and on foot to each meeting point.",
         "Practice twice a year. Run a family drill: \"The power is out and phones are down. Go.\""],
  done=["Three meeting places chosen","An out-of-state contact everyone knows","A printed plan in every bag, car and wallet","One family drill done"],
  related=[("start-here.html","Start Here: 30-day plan"),("skills.html#nav","Skill: Navigation"),("gear.html#comms","Gear: Comms")]),

 dict(id="cash", title="Cash + Copies of Key Documents", q="Cash on hand and copies of key documents?",
  why="When the power is out, card readers and ATMs stop working. Cash buys fuel, food and help. And if you have to evacuate or your home is damaged, you'll need to prove who you are, what you own and what insurance you have.",
  gear=[("Cash in small bills","Ones, fives, tens and twenties. Stores may not be able to make change."),
        ("Waterproof document pouch","Or a fire- and water-resistant document bag or safe."),
        ("Copies of documents","IDs, passports, birth certificates, insurance policies, deeds or leases, vehicle titles, medical info, prescriptions."),
        ("Encrypted digital copy","On a password-protected USB drive or secure cloud storage.")],
  where="Your bank for cash, office-supply stores for document pouches and fireproof bags, any printer for copies.",
  steps=["Build a cash reserve that covers about a week or two of essentials (food, fuel, basics) for your household. Take a little extra out each payday until you get there.",
         "Get it in small bills and split it: some at home, some in each go-bag, some in the car.",
         "Gather your key documents and make copies. Keep the originals in a fire-resistant safe or document bag.",
         "Put a set of copies in a waterproof pouch in your main go-bag.",
         "Scan everything to an encrypted USB drive or secure cloud folder.",
         "Add a list of account numbers and phone numbers for your bank, insurance and utilities, and keep it with the documents (never online in plain text)."],
  done=["Cash in small bills at home and in bags","Originals protected, copies in your go-bag","An encrypted digital backup"],
  related=[("scenarios.html#econ","Scenario: Economic collapse"),("gear.html#bob","Gear: Bug-out bag")]),
]

FOOD_CALC = '''
<section class="food-print-scope" id="calculator">
<div class="wrap">
  <div class="section-head"><span class="eyebrow">Food calculator</span><h2>How much to buy &amp; what it costs at Costco</h2>
  <p>Enter your family size and how long you want to be covered. You'll get an itemized Costco shopping list with quantities and current estimated prices that you can print and take to the store. Switch to <b>90-Day Extreme</b> for a long-term, bulk-staples plan.</p></div>
  <div id="food-calc" data-days="14"></div>
</div>
</section>
<script src="assets/food-calc.js?v=1"></script>
'''

GOBAG = '''
<section class="section-ink2">
<div class="wrap">
  <div class="section-head"><span class="eyebrow">Step 1</span><h2>Choose the bag</h2>
  <p>A 35–50 liter backpack with a hip belt for adults. A hip belt moves weight off your shoulders. Plain colors draw less attention than a tactical look. Kids carry a smaller school-sized pack with their own water, snacks, a light, a comfort item and a contact card.</p></div>
  <div class="section-head" style="margin-top:48px"><span class="eyebrow">Step 2</span><h2>Gather the items</h2><p>One set per adult. Check off what you have with the <a href="tools.html#bob">interactive checklist</a>, then buy what's missing.</p></div>
  <div class="grid g3">
    <div class="card"><h3>Water</h3><ul class="check"><li>3 liters in bottles or a bladder</li><li>Squeeze filter (+ spare)</li><li>Purification tablets</li><li>Metal cup or small pot (to boil)</li></ul></div>
    <div class="card"><h3>Food</h3><ul class="check"><li>3 days of no-cook food: bars, jerky, nuts, nut-butter packets, dried fruit, tuna pouches</li><li>About 2,000+ calories per day</li><li>Spork</li><li>Small stove + fuel canister (optional)</li></ul></div>
    <div class="card"><h3>Shelter &amp; warmth</h3><ul class="check"><li>Tarp or lightweight tent</li><li>Sleeping bag rated for the season</li><li>Emergency bivvy or blanket</li><li>Rain jacket</li><li>Warm layer, hat, gloves</li><li>2 pairs wool socks</li></ul></div>
    <div class="card"><h3>Fire &amp; tools</h3><ul class="check"><li>2 lighters</li><li>Ferro rod + tinder</li><li>Fixed-blade knife</li><li>Multitool</li><li>50 ft paracord</li><li>Duct tape (wrapped on a bottle)</li><li>Work gloves</li></ul></div>
    <div class="card"><h3>First aid &amp; hygiene</h3><ul class="check"><li>Trauma kit with tourniquet</li><li>Basic first-aid kit</li><li>3–7 days of personal meds + list</li><li>Spare glasses/contacts</li><li>Sanitizer, wipes, TP, trowel</li><li>Toothbrush, sunscreen, bug spray</li><li>N95 masks</li></ul></div>
    <div class="card"><h3>Navigation, light &amp; comms</h3><ul class="check"><li>Paper maps with routes marked</li><li>Compass</li><li>Headlamp + spare batteries</li><li>Small radio</li><li>Power bank + cable</li><li>Whistle</li><li>Family contact card</li></ul></div>
    <div class="card"><h3>Documents &amp; cash</h3><ul class="check"><li>Copies of IDs and insurance (waterproof pouch)</li><li>Cash in small bills</li><li>Encrypted USB with document scans</li><li>Family plan printout</li></ul></div>
    <div class="card"><h3>Clothing</h3><ul class="check"><li>Broken-in boots or trail shoes</li><li>Quick-dry pants and shirt</li><li>Underwear and spare socks</li><li>Shemagh or bandana</li></ul></div>
    <div class="card"><h3>Don't forget</h3><ul class="check"><li>Pet food, leash, vaccination records</li><li>Baby supplies</li><li>Spare car and house keys</li><li>Small notebook and pencil</li></ul></div>
  </div>
</div>
</section>
<section>
<div class="wrap">
  <div class="section-head"><span class="eyebrow">Step 3</span><h2>Pack it the right way</h2></div>
  <div class="grid g2">
    <div class="card"><h3>Packing order</h3><ul class="check">
      <li><b>Line the bag</b> with a contractor trash bag or pack liner. Everything stays dry.</li>
      <li><b>Bottom:</b> sleeping bag and clothes you won't need until night.</li>
      <li><b>Middle, close to your back:</b> the heavy stuff: water, food, stove. Keeping weight centered and close makes it far easier to carry.</li>
      <li><b>Top:</b> shelter, rain jacket, warm layer, so you can grab them fast.</li>
      <li><b>Lid and outer pockets:</b> what you need all day: map, compass, headlamp, snacks, filter, sanitizer, first-aid kit.</li>
      <li><b>Hip belt pockets:</b> phone, lighter, knife, a little cash.</li>
      <li><b>Trauma kit</b> goes where you can reach it in seconds, on the outside or the very top. Mark it.</li>
      <li>Group small items into labeled zip bags or pouches by category.</li></ul></div>
    <div class="card"><h3>Weight &amp; fit</h3><ul class="check">
      <li>Aim for under about 20–25% of your body weight. Under 30 lbs is a good target for most adults.</li>
      <li>Weigh it on a bathroom scale. Too heavy? Cut duplicates and \"just in case\" gear first, never water or meds.</li>
      <li>Tighten the hip belt first so it rides on your hips, then shoulder straps, then load lifters.</li>
      <li>Walk 3–5 miles with it. Anything that rubs, rattles or hurts gets fixed now.</li></ul>
      <h3 style="margin-top:18px">Keep it ready</h3><ul class="check">
      <li>Store it by the door or in the car, not buried in a closet.</li>
      <li>Every 6 months: swap seasonal clothes, rotate food and water, check meds and batteries.</li>
      <li>Keep a printed packing list taped inside the lid.</li></ul></div>
  </div>
</div>
</section>
'''

def page(f):
    i = [x["id"] for x in FIXES].index(f["id"])
    num = f"{i+1:02d}"
    nxt = FIXES[(i+1) % len(FIXES)]
    head = f'''title: Fix It: {f["title"]}
desc: How to close this readiness gap — {f["title"].lower()}: what to get, where to get it, and how to do it step by step.
nav: tools
<div class="page-head"><div class="wrap">
  <span class="crumb"><a href="index.html">Home</a> / <a href="tools.html">Tools</a> / <a href="tools.html#score">Readiness Score</a> / Fix {num}</span>
  <span class="eyebrow" style="margin-top:14px">Readiness gap {num} of {len(FIXES)}</span>
  <h1>{f["title"]}</h1>
  <p><b>The question:</b> {f["q"]}</p>
  <div class="btn-row" style="margin-top:20px"><a class="btn btn-ghost" href="tools.html#score">← Back to my score</a><a class="btn btn-ghost" href="fix-{nxt["id"]}.html">Next gap: {nxt["title"]} →</a></div>
</div></div>
<section>
<div class="wrap">
  <div class="section-head" style="margin-bottom:0"><span class="eyebrow">Why it matters</span><p style="color:#E9E4D4">{f["why"]}</p></div>
  {'<div class="callout"><strong>Safety</strong>' + f["warn"] + '</div>' if f.get("warn") else ''}
</div>
</section>
'''
    if f["id"] == "bags":
        body = GOBAG
    else:
        gear = "".join(f'<div class="card"><h3>{n}</h3><p>{d}</p></div>' for n, d in f["gear"])
        steps = "".join(f'<li>{s}</li>' for s in f["steps"])
        food_calc = FOOD_CALC if f["id"] == "food" else ""
        body = f'''
<section class="section-ink2">
<div class="wrap">
  <div class="section-head"><span class="eyebrow">Step 1</span><h2>What you need</h2></div>
  <div class="grid g3">{gear}</div>
  <div class="callout"><strong>Where to get it</strong>{f["where"]}</div>
</div>
</section>
{food_calc}<section>
<div class="wrap">
  <div class="section-head"><span class="eyebrow">Step 2</span><h2>How to do it</h2></div>
  <ol class="steps">{steps}</ol>
</div>
</section>
'''
    if f["id"] == "bags":
        body = body.replace('<div class="section-head"><span class="eyebrow">Step 1</span><h2>Choose the bag</h2>',
                            '<div class="callout" style="margin-top:0"><strong>Where to get it</strong>' + f["where"] + '</div><div class="section-head" style="margin-top:40px"><span class="eyebrow">Step 1</span><h2>Choose the bag</h2>')
    done = "".join(f'<li>{d}</li>' for d in f["done"])
    rel = "".join(f'<a class="btn btn-ghost" href="{h}">{l}</a>' for h, l in f["related"])
    tail = f'''
<section class="section-olive">
<div class="wrap grid g2" style="gap:40px">
  <div><span class="eyebrow">Gap closed when</span><h2>You're done when…</h2><ul class="check">{done}</ul>
  <p style="margin-top:18px">Then go back and switch this answer to <b>Yes</b>.</p>
  <div class="btn-row" style="margin-top:10px"><a class="btn btn-primary" href="tools.html#score">Update my score</a></div></div>
  <div><span class="eyebrow">Go deeper</span><h2>Related guides</h2><div class="btn-row">{rel}</div>
  <p style="margin-top:22px;font-size:15px">Specific product picks and sponsor deals are coming to the <a href="gear.html">Gear</a> section.</p></div>
</div>
</section>
'''
    return head + body + tail

for f in FIXES:
    (SRC / f"fix-{f['id']}.html").write_text(page(f), encoding="utf-8")
print(f"wrote {len(FIXES)} fix pages")
