#!/usr/bin/env python3
"""Generates one gear-guide page per item: src/gear-<slug>.html
Buy buttons and product photos come from assets/products.js (edit that file to add affiliate links).
Run:  python3 items.py && python3 build.py
"""
import pathlib
SRC = pathlib.Path(__file__).parent / "src"

# slug, name, category, icon, summary, why, look_for[], how_many, tips[], related[(href,label)]
ITEMS = [
 ("gravity-water-filter","Gravity Water Filter","Water","drop",
  "A countertop or hanging filter that cleans gallons of water while you do other things.",
  "When stored water runs out, a gravity filter is the easiest way to make rain, stream or pond water safe for a whole household with no power and no pumping.",
  ["Filter element rated 0.1 micron or smaller (hollow fiber or ceramic) to remove bacteria and protozoa","Capacity of 1–3 gallons per fill for a family","Element life of thousands of gallons, and spare elements available","Independent lab testing or NSF/ANSI certification listed by the maker","Easy to clean or backflush"],
  "One for the house. A spare element in storage.",
  ["Pre-filter cloudy water through cloth first to make the element last longer","Most filters don't remove viruses, so add boiling or chemical treatment when the source is questionable","Never let it freeze; ice cracks hollow-fiber membranes"],
  [("fix-filter.html","Fix it: filter + backup"),("skills.html#water","Skill: Water")]),
 ("squeeze-water-filter","Squeeze / Straw Water Filter","Water","drop",
  "A pocket-sized filter you squeeze or drink through. Made for bags and on-the-move use.",
  "It's light enough to live in every go-bag, get-home bag and glovebox, so you can drink safely from almost any fresh water you find.",
  ["0.1 micron hollow-fiber element","Threads onto standard water bottles","Comes with a backflush syringe","Rated for hundreds to thousands of gallons"],
  "One per bag, per person. Carry a spare.",
  ["Keep it inside your jacket in freezing weather","Backflush after dirty water","Pair with purification tablets for viruses"],
  [("fix-filter.html","Fix it: filter + backup"),("fix-bags.html","Build a go-bag")]),
 ("water-purification-tablets","Water Purification Tablets","Water","drop",
  "Chlorine dioxide tablets that kill bacteria, viruses and protozoa in treated water.",
  "They weigh almost nothing, last for years and cover the viruses that most filters miss. They're the perfect backup.",
  ["Chlorine dioxide (better against protozoa than plain chlorine)","Individually sealed foil packs","Clear wait times on the label (often 30 minutes to 4 hours)"],
  "A 30-tablet pack per go-bag; more at home.",
  ["Follow the label wait time exactly","Cold or cloudy water needs longer","Store away from heat"],
  [("fix-filter.html","Fix it: filter + backup")]),
 ("water-storage-jugs","Water Storage Jugs","Water","drop",
  "Food-grade 5–7 gallon jugs for storing drinking water at home.",
  "Two weeks of water for a family of four is 56 gallons. Stackable jugs are the easiest way to store it.",
  ["Food-grade, BPA-free HDPE plastic (usually blue)","Built-in spigot and vent cap","A size you can lift full (water weighs about 8.3 lbs per gallon)","Stackable shape"],
  "Enough for 1 gallon per person per day for 14 days.",
  ["Wash, sanitize and rinse before filling","Label with the fill date and refresh every 6 months","Store away from sunlight and chemicals"],
  [("fix-water.html","Fix it: store water"),("tools.html#calc","Water calculator")]),
 ("water-storage-barrel","55-Gallon Water Barrel","Water","drop",
  "A food-grade drum that holds a lot of water in a small footprint.",
  "One barrel holds about a week and a half of water for a family of four. It's the cheapest way to store water in bulk.",
  ["Food-grade, blue HDPE","Comes with or fits a siphon or barrel pump","Bung wrench for the caps","Stand or dolly if you'll ever need to move it"],
  "One or two for a family's 2-week supply.",
  ["Fill it where it will stay; it weighs 450+ lbs full","Use a water preserver or refresh every 6 months","Keep it off direct sun"],
  [("fix-water.html","Fix it: store water")]),
 ("bathtub-water-bladder","Bathtub Water Bladder","Water","drop",
  "A heavy plastic liner that fills your tub with 65–100 gallons of clean water.",
  "When a storm is forecast, it turns your bathtub into a sealed water tank in about 20 minutes.",
  ["65–100 gallon capacity","Built-in hand pump to draw water out","Food-grade material"],
  "One per household.",
  ["Fill it when a storm warning is issued, not after the power fails","Keep it in the bathroom closet so it's ready"],
  [("fix-water.html","Fix it: store water")]),
 ("camp-stove","Propane Camp Stove","Cooking","flame",
  "A two-burner stove that runs on propane canisters or a grill tank.",
  "It lets you cook real meals and boil water with no grid power, using fuel that stores indefinitely.",
  ["Two burners, around 10,000 BTU each","Wind screens","Adapter hose to run off a 20-lb tank","Simple push-button or match-light ignition"],
  "One per household, plus fuel for 14+ days of cooking.",
  ["Outdoors only — carbon monoxide kills","Test-cook a full meal to learn your fuel use","Store tanks outside, upright"],
  [("fix-cook.html","Fix it: cook without power")]),
 ("cold-weather-sleeping-bag","Cold-Weather Sleeping Bag","Warmth","home",
  "A sleeping bag rated for freezing temperatures.",
  "In a winter outage, a good sleeping bag keeps a person warm all night with zero fuel. It's the single best heating investment there is.",
  ["Temperature rating of 0–20°F (use the \"comfort\" rating, not the \"limit\")","Synthetic fill stays warm when damp; down is lighter and packs smaller","Draft collar and hood","A sleeping pad underneath, because the floor steals heat"],
  "One per person.",
  ["Wear a dry hat and dry socks inside","Don't store it compressed; hang it or keep it loose"],
  [("fix-heat.html","Fix it: stay warm"),("fix-bags.html","Build a go-bag")]),
 ("indoor-safe-propane-heater","Indoor-Safe Propane Heater","Warmth","flame",
  "A portable propane heater certified for indoor use, with safety shutoffs.",
  "It can keep one room livable in a winter outage, but only models built and labeled for indoor use are safe.",
  ["Explicitly labeled for indoor use","Low-oxygen shutoff sensor (ODS)","Tip-over shutoff","Correct size for your room's square footage"],
  "One per household, for the warm room.",
  ["Crack a window for fresh air","Keep 3 feet clear around it","Always run CO detectors","Follow the manual on sleeping with it running"],
  [("fix-heat.html","Fix it: stay warm"),("gear-co-detector.html","CO detectors")]),
 ("co-detector","Battery Carbon Monoxide Detector","Safety","shield",
  "An alarm that warns you about invisible, odorless carbon monoxide gas.",
  "Outages are when CO deaths spike, from generators, grills and heaters. Battery models keep working without power.",
  ["Battery-powered or with battery backup","UL 2034 listed","Digital display of CO levels","End-of-life warning"],
  "One on every level of the home, near sleeping areas, and in any room with a heater.",
  ["Test monthly","Replace the unit at its end-of-life date (often 7–10 years)"],
  [("fix-heat.html","Fix it: stay warm"),("fix-cook.html","Fix it: cooking")]),
 ("headlamp","Headlamp","Light","sun",
  "A hands-free light worn on your head.",
  "It keeps both hands free for cooking, first aid and repairs. It's the most useful light you can own.",
  ["200+ lumens","Red-light mode","Runs on AA/AAA or rechargeable (ideally both)","Comfortable strap"],
  "One per person, by their bed, and one per bag.",
  ["Standardize batteries across all devices","Use the lowest setting you can to stretch battery life"],
  [("fix-light.html","Fix it: lights")]),
 ("led-lantern","LED Lantern","Light","sun",
  "A battery or rechargeable lantern that lights a whole room.",
  "Area light makes a dark house safer and calmer, without the fire risk of candles.",
  ["300+ lumens with low and high modes","Same battery type as your headlamps, or USB rechargeable","Long runtime on low"],
  "One for each main room: kitchen, bathroom, living area.",
  ["Hang it high to light the whole room","Keep spare batteries taped to it"],
  [("fix-light.html","Fix it: lights")]),
 ("portable-power-station","Portable Power Station + Solar Panel","Power","bolt",
  "A big rechargeable battery with outlets, recharged by folding solar panels.",
  "It runs phones, lights, radios, CPAP machines and small appliances silently and safely indoors, with no fuel and no fumes.",
  ["Capacity in watt-hours (Wh): 500 Wh+ for basics, 1,000–2,000 Wh for a fridge or medical devices","LiFePO4 batteries last longest","Pure sine wave AC outlets","Solar input that matches the panels you buy"],
  "One per household. Pair it with 200+ watts of solar.",
  ["Keep it charged to around 80% in storage","Test running your fridge or medical device on it before you need to"],
  [("gear.html#power","Gear: Power &amp; light")]),
 ("dual-fuel-generator","Dual-Fuel Generator","Power","bolt",
  "A generator that runs on gasoline or propane.",
  "It powers a fridge, freezer, sump pump and well pump through long outages. Dual-fuel means you can use propane, which stores far longer than gas.",
  ["Running watts that cover your must-run appliances","Dual fuel (gas + propane)","CO shutoff sensor","Electric start; inverter models are quieter and safer for electronics"],
  "One per household, plus a transfer switch installed by an electrician.",
  ["At least 20 feet from the house, exhaust pointed away","Never in a garage, even with the door open","Never back-feed through an outlet"],
  [("gear.html#power","Gear: Power &amp; safety")]),
 ("noaa-weather-radio","NOAA Weather Radio","Comms","radio",
  "A radio that receives National Weather Service emergency alerts plus AM/FM.",
  "When cell and internet go down, it's how you'll get warnings and news.",
  ["SAME county alerting","AM/FM","AA batteries plus hand crank or solar","USB port to charge a phone"],
  "One per household; a small one for the go-bag.",
  ["Program your county's SAME code","Test monthly"],
  [("fix-radio.html","Fix it: NOAA radio")]),
 ("two-way-radios","FRS / GMRS Two-Way Radios","Comms","radio",
  "Walkie-talkies for talking with family and neighbors when phones don't work.",
  "They keep a family coordinated across a neighborhood or campsite when cell networks are down.",
  ["FRS: no license needed, shorter range","GMRS: more power and range; requires an FCC license (no exam)","Rechargeable plus AA battery option","Weather alert channels"],
  "One per adult and older child.",
  ["Agree on a channel and check-in times","Real range is usually far less than the box says"],
  [("gear.html#comms","Gear: Communications"),("fix-plan.html","Fix it: family plan")]),
 ("tourniquet","Tourniquet","Medical","cross",
  "A strap and windlass that stops life-threatening bleeding from an arm or leg.",
  "Severe bleeding can kill in minutes. A tourniquet, used correctly, saves lives before help arrives.",
  ["CAT or SOF-T style windlass tourniquet","Bought from a reputable medical supplier, because counterfeits are common online","A separate trainer tourniquet for practice"],
  "One per kit: home, each car, each go-bag.",
  ["Take a Stop the Bleed course","Practice until you can apply it one-handed","Keep it reachable, not buried in a bag"],
  [("fix-med.html","Fix it: trauma kit")]),
 ("trauma-first-aid-kit","Trauma &amp; First-Aid Kit","Medical","cross",
  "A kit for both serious bleeding and everyday injuries.",
  "When 911 is overwhelmed, you're the first responder for your family.",
  ["Tourniquet, hemostatic or compressed gauze, pressure bandage","Gloves, shears, tape","Bandages, wound closure strips, burn gel, splint","OTC medications"],
  "One at home, one per car, a small one per go-bag.",
  ["Organize by injury type","Check expiration dates twice a year"],
  [("fix-med.html","Fix it: trauma kit"),("gear.html#med","Gear: Medical")]),
 ("go-bag-backpack","Go-Bag Backpack","Bags","pack",
  "The backpack that carries your 72-hour kit.",
  "A pack with a real hip belt lets you carry 25–30 lbs for miles. A school backpack won't.",
  ["35–50 liters for adults","Padded hip belt and adjustable torso length","Durable, low-key colors","Lots of outer pockets and lid storage"],
  "One per adult. Smaller packs for kids.",
  ["Line it with a contractor bag","Heavy items close to your back, mid-height"],
  [("fix-bags.html","Build a 72-hour go-bag"),("tools.html#bob","Bug-out bag checklist")]),
 ("fixed-blade-knife","Fixed-Blade Knife","Tools","target",
  "A sturdy knife with no folding parts.",
  "It handles camp chores, food prep, shelter building and processing game without breaking.",
  ["Full tang","3.5–5 inch blade","Carbon or quality stainless steel","Secure sheath"],
  "One per go-bag.",
  ["Keep it sharp; carry a small sharpener","Know your local carry laws"],
  [("fix-bags.html","Build a go-bag"),("hunt-fish.html#process","Field processing")]),
 ("multitool","Multitool","Tools","target",
  "Pliers, blades, screwdrivers and more in one pocket tool.",
  "It handles the hundred small repairs that come up when you can't run to the hardware store.",
  ["Full-size pliers and wire cutters","Locking blades","Screwdriver bits"],
  "One for EDC, one per bag.",
  ["Oil the joints once a year"],
  [("gear.html#edc","Gear: EDC")]),
 ("ferro-rod","Ferro Rod Fire Starter","Fire","flame",
  "A rod that throws hot sparks when you scrape it.",
  "It works wet, in wind and at altitude, for thousands of strikes. It's the backup that never runs out of fuel.",
  ["Thick rod (3/8 inch or more)","Comes with a striker","Paired with a tinder kit"],
  "One per bag, alongside lighters.",
  ["Practice with natural tinder before you need it"],
  [("skills.html#fire","Skill: Fire")]),
 ("compass","Baseplate Compass","Navigation","compass",
  "A clear-based compass made for map work.",
  "GPS fails when batteries die or satellites are unavailable. A compass and a paper map never do.",
  ["Clear baseplate with ruler","Rotating bezel with degree markings","Declination adjustment"],
  "One per bag.",
  ["Learn to take and follow a bearing","Keep it away from magnets and electronics"],
  [("skills.html#nav","Skill: Navigation")]),
 ("emergency-food-kit","Long-Term Emergency Food","Food","food",
  "Freeze-dried or dehydrated meals with a 20–30 year shelf life.",
  "It's a set-and-forget layer on top of your everyday pantry. It's light, compact and lasts decades.",
  ["Check real calories per day, not \"servings\" (many kits are under 2,000 calories per day)","Shelf life of 20+ years","Meals your family will actually eat (buy a sampler first)","Know how much water it takes to prepare"],
  "Start with 2 weeks per person, then build.",
  ["Store cool and dry","Store extra water for rehydrating"],
  [("fix-food.html","Fix it: two weeks of food")]),
 ("fireproof-document-bag","Fireproof Document Bag","Documents","check",
  "A fire- and water-resistant pouch for documents and cash.",
  "It protects IDs, deeds, insurance papers and cash at home, and grabs fast in an evacuation.",
  ["Fire-resistant and water-resistant","Zipper closure","Fits letter-size papers"],
  "One at home; a waterproof pouch for each go-bag.",
  ["Keep copies, not originals, in your go-bag"],
  [("fix-cash.html","Fix it: cash + documents")]),
 ("quick-access-gun-safe","Quick-Access Gun Safe","Defense","shield",
  "A small, fast-opening safe that keeps a defensive firearm secured but reachable in seconds.",
  "It solves the home-defense storage problem: locked away from kids and intruders, but open in seconds when you need it. In New York, locked storage is becoming the rule for every gun owner.",
  ["Biometric (fingerprint) or keypad entry, with a backup key","Steel construction with pry-resistant door","Bolt-down mounting holes, so it can't be carried off","Battery backup and a low-battery warning","Interior padding; fits your handgun plus a light"],
  "One per defensive firearm kept at the bedside, plus a full-size safe for everything else.",
  ["Practice opening it in the dark until it's automatic","Change batteries on a schedule","Bolt it to the floor, a nightstand or a stud"],
  [("home-defense.html#firearms","Home defense: firearms")]),
 ("pepper-spray","Pepper Spray","Defense","shield",
  "A compact, less-lethal self-defense spray.",
  "It gives every adult in the family a legal, less-lethal option at home, in the car and on the go.",
  ["OC (oleoresin capsicum) formula from a reputable brand","Gel or stream pattern resists wind blowback","Safety cap or flip-top to prevent accidental discharge","In New York: 0.75 oz max canister, bought in person from a licensed firearms dealer or pharmacist (18+)"],
  "One per adult, plus one in each car (where legal).",
  ["Buy an inert practice canister to train with","Replace it before the expiration date","Know your state's rules on purchase and carry"],
  [("home-defense.html#firearms","Home defense: personal defense")]),
 ("hunting-binoculars","Hunting Binoculars","Hunting","target",
  "Binoculars for spotting game, scouting land and watching your perimeter.",
  "You'll find game, read terrain and identify what you're looking at without moving, and without ever using a rifle scope as a spotting tool.",
  ["8x42 (wider, steadier view) or 10x42 (more reach)","Fully multi-coated lenses for low light at dawn and dusk","Waterproof and fog-proof (nitrogen or argon purged)","Comfortable weight and a chest harness to carry them"],
  "One pair per hunter. Also useful for home security.",
  ["Keep lens caps on and use a lens pen to clean","A chest harness keeps them ready and protected"],
  [("hunt-fish.html#huntgear","Hunting gear list")]),
 ("spinning-rod-combo","Spinning Rod & Reel Combo","Fishing","fish",
  "A matched spinning rod and reel, the most versatile fishing setup there is.",
  "One medium-light combo catches panfish, trout and bass from shore or boat. That's steady protein when stores are empty.",
  ["6–7 ft, medium-light power for all-around use","Reel in the 2500–3000 size range","Pre-spooled with 6–10 lb monofilament","Telescoping or pack rod versions for go-bags"],
  "One per family member who fishes, plus a pack rod for your bag.",
  ["Rinse after use, especially in salt water","Replace line every season"],
  [("hunt-fish.html#fishgear","Fishing gear list")]),
 ("fishing-tackle-kit","Fishing Tackle Kit","Fishing","fish",
  "Hooks, sinkers, bobbers, swivels and lures, organized and ready.",
  "Terminal tackle is cheap, light and gets lost constantly. A well-stocked kit keeps you fishing for years.",
  ["Assorted hooks (#10 to 2/0) including circle hooks","Split shot and egg sinkers, bobbers, swivels and snaps","Inline spinners, spoons, soft plastics and jig heads","A compact survival tin version for every go-bag"],
  "One main tackle box plus a mini kit per bag.",
  ["Buy hooks and sinkers in bulk packs","Keep a spare line spool in the box"],
  [("hunt-fish.html#fishgear","Fishing gear list")]),
 ("trapping-starter-kit","Trapping Starter Kit","Trapping","target",
  "Traps, stakes, tools and supplies to start legal trapping.",
  "Traps work 24 hours a day while you do other things. Learning to trap legally now builds a skill that could feed your family later.",
  ["Live cage traps to start: legal almost everywhere","Body-grip and foothold traps sized for your target species, where legal","Stakes, chain, swivels, trowel, gloves","Lures, baits, trap dye and wax, and ID tags as your state requires"],
  "Start with 2–4 cage traps, then expand after trapper education.",
  ["Take your state's trapper education course first","Check traps at least as often as the law requires","Keep human scent off your gear"],
  [("hunt-fish.html#trapgear","Trap materials list"),("hunt-fish.html#trap","Trapping basics")])
]

def page(it):
    slug,name,cat,icon,summary,why,look,howmany,tips,related = it
    lf = "".join(f"<li>{x}</li>" for x in look)
    tp = "".join(f"<li>{x}</li>" for x in tips)
    rel = "".join(f'<a class="btn btn-ghost" href="{h}">{l}</a>' for h,l in related)
    return f'''title: {name}
desc: {name} buying guide for preppers: what it is, why you need it, what to look for, and recommended picks.
nav: gear
<div class="page-head"><div class="wrap">
  <span class="crumb"><a href="index.html">Home</a> / <a href="gear.html">Gear</a> / <a href="gear.html#guides">Gear Guides</a> / {cat}</span>
  <div style="display:flex;gap:18px;align-items:center;margin-top:14px;color:#FFB36B">{{{{icon:{icon}}}}}<span class="eyebrow" style="margin:0">Gear guide · {cat}</span></div>
  <h1>{name}</h1>
  <p>{summary}</p>
  <div class="btn-row" style="margin-top:20px"><a class="btn btn-primary" href="#shop">See recommended picks ↓</a></div>
</div></div>
<section>
<div class="wrap grid g2" style="gap:28px">
  <div class="card"><span class="eyebrow">Why you need it</span><p style="color:#E9E4D4;font-size:17px">{why}</p>
    <span class="eyebrow" style="margin-top:18px">How many</span><p style="color:#E9E4D4;font-size:17px">{howmany}</p></div>
  <div class="card"><span class="eyebrow">What to look for</span><ul class="check">{lf}</ul></div>
</div>
<div class="wrap" style="margin-top:28px"><div class="card"><span class="eyebrow">Tips &amp; care</span><ul class="check">{tp}</ul></div></div>
</section>
<section class="section-ink2" id="shop">
<div class="wrap">
  <div class="section-head"><span class="eyebrow">Shop</span><h2>Recommended picks</h2></div>
  <div class="grid g3" data-products="{slug}"></div>
  <p class="disclosure">As an Amazon Associate and affiliate partner, Last Grid Standing may earn a commission from qualifying purchases, at no extra cost to you. We only recommend gear we'd use ourselves.</p>
</div>
</section>
<section>
<div class="wrap"><span class="eyebrow">Related</span><div class="btn-row">{rel}<a class="btn btn-ghost" href="gear.html#guides">All gear guides</a></div></div>
</section>
<script src="assets/products.js?v=1"></script>
'''

def index_grid():
    cards = "".join(f'<a class="card" href="gear-{s}.html"><span class="tag">{c}</span><h3 style="margin-top:10px">{n}</h3><p>{su}</p><span class="more">Gear guide →</span></a>'
                    for s,n,c,i,su,*_ in ITEMS)
    return f'<div class="grid g4">{cards}</div>'

for it in ITEMS:
    (SRC / f"gear-{it[0]}.html").write_text(page(it), encoding="utf-8")
(pathlib.Path(__file__).parent / "src" / "_gear-guides-grid.part").write_text(index_grid(), encoding="utf-8")
print(f"wrote {len(ITEMS)} gear guides")
