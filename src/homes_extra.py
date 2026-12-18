"""Extra Kakani Homes pages: city hubs, interior design sub-pages, Partner with us. Content is general guidance in our own
words; nothing here states prices or facts we cannot back up. Cost figures are labelled as rough, editable assumptions."""
from products import CONSENT_HTML, HONEYPOT, FORM_NOTE

CITY = {
    "Mumbai": ("Maharashtra", "India's financial capital, where homes are compact and priced by carpet area. Western suburbs such as Andheri, Goregaon and Malad suit people working along the Western Express Highway; Powai and Chembur suit the central and eastern business districts.",
               ["Andheri West", "Bandra West", "Powai", "Goregaon East", "Malad West", "Chembur", "Worli", "Borivali West", "Kandivali East", "Mulund West", "Wadala", "Juhu"]),
    "Thane": ("Maharashtra", "A large, greener neighbour of Mumbai with bigger homes for the money, good rail and highway links, and newer gated societies along Ghodbunder Road.",
              ["Ghodbunder Road", "Majiwada", "Kolshet Road", "Hiranandani Estate", "Kasarvadavali"]),
    "Navi Mumbai": ("Maharashtra", "A planned city with wide roads and sector-wise layouts. Kharghar and Ulwe are popular for value; Vashi is the older, established centre.",
                    ["Kharghar", "Vashi", "Ulwe", "Nerul", "Panvel"]),
    "Pune": ("Maharashtra", "A large IT and education hub. Hinjewadi, Wakad and Baner suit people working in the western IT parks; Kharadi and Hadapsar suit the eastern business parks; Kothrud is a settled residential area.",
             ["Baner", "Wakad", "Hinjewadi", "Kharadi", "Kothrud", "Hadapsar"]),
    "Ahilyanagar": ("Maharashtra", "A growing district city (formerly Ahmednagar) with independent houses and smaller apartment societies. Savedi is the most sought-after residential area.",
                    ["Savedi", "Bhingar", "Kedgaon", "Pipeline Road", "Tarakpur"]),
    "Nashik": ("Maharashtra", "A fast-growing city with lower prices than Mumbai and Pune; Gangapur Road and Indira Nagar are well-established residential areas.",
               ["Gangapur Road", "Indira Nagar", "College Road", "Pathardi Phata"]),
    "Bengaluru": ("Karnataka", "India's largest IT hub. Whitefield and Sarjapur Road suit the eastern tech corridor; Electronic City suits the south; Hebbal is close to the airport road.",
                  ["Whitefield", "Sarjapur Road", "Electronic City", "Hebbal", "HSR Layout"]),
    "Hyderabad": ("Telangana", "A large IT city where Gachibowli and Kondapur sit close to the financial district and HITEC City, and Kukatpally is an established residential area.",
                  ["Gachibowli", "Kondapur", "Kukatpally", "Madhapur", "Kokapet"]),
}
slug = lambda c: c.lower().replace(" ", "-")

ROOMS = [
    ("modular-kitchen", "Modular Kitchen", "🍳", "L-shaped, U-shaped, parallel and island layouts with cabinets, a counter, chimney and hob, and storage planned around how you cook.",
     ["Layout: L-shaped, U-shaped, parallel, straight or island", "Carcass: BWP plywood, HDHMR board or MDF", "Shutters: laminate, acrylic, PU paint or glass",
      "Countertop: granite, quartz or engineered stone", "Hardware: soft-close hinges, tall units, corner carousels, tandem drawers"],
     ["Kitchen size and layout", "Board and shutter material", "Hardware brand", "Appliances included"]),
    ("wardrobe", "Wardrobes", "🚪", "Sliding and hinged wardrobes, walk-in closets and lofts, sized to the wall and planned for how you store clothes.",
     ["Type: sliding, hinged or walk-in", "Inside: hanging, shelves, drawers, trouser pull-outs, locker", "Finish: laminate, acrylic, veneer or mirror shutters", "Lofts above for seasonal storage"],
     ["Width and height", "Sliding vs hinged", "Inner accessories", "Shutter finish"]),
    ("living-room", "Living Room", "🛋️", "TV units, storage, false ceiling, wall panelling and lighting that make the living room feel open and finished.",
     ["TV unit and wall panel", "Shoe rack and foyer storage", "False ceiling with cove lights", "Display and book shelves", "Wall paint, wallpaper or texture"],
     ["Room size", "Panelling material", "Ceiling design", "Lighting"]),
    ("bedroom", "Bedroom", "🛏️", "Beds with storage, wardrobes, side tables, a study corner and soft lighting.",
     ["Bed with hydraulic or drawer storage", "Wardrobe and loft", "Headboard panel", "Dresser and side tables", "Study or work desk"],
     ["Bed size and storage", "Wardrobe size", "Headboard design", "Finishes"]),
    ("kids-room", "Kids Room", "🧸", "Safe, flexible rooms with study desks, bunk or storage beds and space that can change as children grow.",
     ["Bunk or storage bed", "Study table and book shelves", "Toy storage at child height", "Rounded edges and anti-tip fixing", "Washable wall finishes"],
     ["Bed type", "Study unit", "Storage", "Theme and colours"]),
    ("bathroom", "Bathroom", "🚿", "Vanity units, shower partitions, fittings, tiles and storage for a bathroom that is easy to clean.",
     ["Vanity with basin and mirror cabinet", "Glass shower partition", "Wall and floor tiles", "Waterproofing", "CP fittings and sanitaryware"],
     ["Bathroom size", "Tile choice", "Fitting brands", "Waterproofing scope"]),
    ("pooja-room", "Pooja Room", "🪔", "Mandir units and pooja corners in wood, MDF jaali or marble, with lighting and storage for puja items.",
     ["Wall-mounted or floor-standing mandir", "Jaali (CNC) doors or panels", "Back-lit panel", "Drawers for puja items", "Bell and diya space"],
     ["Size", "Material: wood, MDF, marble or Corian", "CNC work", "Lighting"]),
    ("false-ceiling", "False Ceiling", "💡", "Gypsum and POP ceilings with cove lights and profile lights for every room.",
     ["Gypsum or POP ceiling", "Cove and profile lighting", "Peripheral or full-room designs", "Wooden or PVC accents"],
     ["Area in sq ft", "Design", "Lights and fittings"]),
    ("home-office", "Home Office", "💻", "A study or work corner with a desk, storage and good lighting for working from home.",
     ["Desk sized for monitors", "Overhead and side storage", "Cable management", "Task lighting", "Ergonomic chair space"],
     ["Desk size", "Storage", "Finishes"]),
    ("dining-room", "Dining Room", "🍽️", "Crockery units, bar cabinets and dining storage that tie the living and kitchen areas together.",
     ["Crockery unit", "Bar cabinet", "Wall panel or mirror", "Pendant lighting"],
     ["Unit size", "Glass and finishes", "Lighting"]),
    ("balcony", "Balcony", "🌿", "Seating, planters, decking and storage to make a small balcony usable.",
     ["Wooden or artificial-grass decking", "Planters and vertical garden", "Foldable seating", "Utility storage", "Safety grill or invisible grill"],
     ["Balcony size", "Decking", "Grills"]),
    ("full-home-interiors", "Full Home Interiors", "🏠", "Kitchen, wardrobes, living, bedrooms and ceilings planned and finished together, with one design and one timeline.",
     ["Design and 3D views", "Kitchen and wardrobes", "Living and bedroom furniture", "False ceiling, lights and paint", "Handover and cleaning"],
     ["Home size", "Rooms in scope", "Finish level", "Timeline"]),
    ("1bhk-interior-design", "1 BHK Interiors", "1️⃣", "Space-saving interiors for compact 1 BHK homes: storage beds, wall-mounted units and multi-use furniture.",
     ["Kitchen and one wardrobe", "Storage bed", "TV unit and shoe rack", "Space-saving study"], ["Carpet area", "Finish level"]),
    ("2bhk-interior-design", "2 BHK Interiors", "2️⃣", "Interiors for 2 BHK homes, planned around a family's daily routine and storage needs.",
     ["Kitchen and two wardrobes", "Living and dining", "Two bedrooms", "False ceiling and lights"], ["Carpet area", "Finish level"]),
    ("3bhk-interior-design", "3 BHK Interiors", "3️⃣", "Interiors for 3 BHK homes, including a study or guest room and more storage.",
     ["Kitchen and three wardrobes", "Living, dining and foyer", "Three bedrooms or study", "Ceilings and lights"], ["Carpet area", "Finish level"]),
    ("home-renovation", "Home Renovation", "🛠️", "Re-tiling, painting, plumbing, electrical and civil work for older homes, with interiors if needed.",
     ["Flooring and tiling", "Painting and waterproofing", "Electrical and plumbing", "Kitchen and bathroom remodel", "Civil changes"],
     ["Age and condition of the home", "Scope", "Materials"]),
]
FAQ_INT = [("How is the cost worked out?", "Mostly by the area of furniture and finishes (per sq ft of shutter or ceiling), the board and finish you choose, and hardware. Use our estimator for a rough budget, then get a measured quote."),
           ("Which board should I choose for the kitchen?", "Kitchens are damp, so boiling-water-resistant (BWP) plywood is the common choice for base units. HDHMR and MDF suit dry areas."),
           ("How long does it take?", "Modular work is usually made in a factory and installed in a few weeks; full homes with civil work take longer. Ask for a written timeline."),
           ("Do you do the work yourselves?", "Not today. We are lining up interior partners; registering records your interest and we call you. We will tell you clearly who would do the work before you pay anything.")]


def _form(kind, title, fields, button, note=""):
    return f'''<form class="lead-form contact-form pr-form" id="{kind}-form" data-kind="{kind}" novalidate><h2>{title}</h2>
            <div class="form-row"><label>Full name<input name="name" required autocomplete="name" maxlength="100"></label><label>Mobile<input name="phone" type="tel" inputmode="numeric" required maxlength="13"></label></div>
            {fields}{HONEYPOT}{CONSENT_HTML}<button class="btn btn-accent" type="submit">{button}</button>{FORM_NOTE}{note}</form>'''


def _city_opts():
    return "".join(f"<option>{c}</option>" for c in CITY) + "<option>Other</option>"


def nav_panes():
    """Extra mega-menu panes for Kakani Homes: Cities (first) and a full Interiors menu."""
    mh = [c for c in CITY if CITY[c][0] == "Maharashtra"]
    oth = [c for c in CITY if CITY[c][0] != "Maharashtra"]
    cities = ("Cities", "/cities/", [
        ("Maharashtra", [(f"/city/{slug(c)}/", c) for c in mh]),
        ("South India", [(f"/city/{slug(c)}/", c) for c in oth] + [("/cities/", "All cities")]),
        ("Popular searches", [("/sale/apartments-for-sale-in-pune/", "Flats for sale in Pune"), ("/rent/apartments-for-rent-in-mumbai/", "Flats for rent in Mumbai"),
                              ("/sale/property-for-sale-in-ahilyanagar/", "Property in Ahilyanagar"), ("/sale/villas-for-sale-in-bengaluru/", "Villas in Bengaluru"),
                              ("/rent/apartments-for-rent-in-hyderabad/", "Rent in Hyderabad")]),
    ])
    by_room = [(f"/interiors/{s}/", t) for s, t, *_ in ROOMS[:11]]
    interiors = ("Interiors", "/interiors/", [
        ("By room", by_room[:6]),
        ("More rooms", by_room[6:]),
        ("By home", [(f"/interiors/{s}/", t) for s, t, *_ in ROOMS[11:15]]),
        ("Services & tools", [("/interiors/home-renovation/", "Home renovation"), ("/interiors/", "Interior cost estimator"), ("/interiors/#in-form", "Book a free consultation"),
                              ("https://kakaniwealth.com/loans/home-renovation-loan/", "Home renovation loan")]),
    ])
    return cities, interiors


def city_pages(H, listing_page_fn):
    """City hub pages /city/<slug>/ and the /cities/ index."""
    for c, (state, blurb, locs) in CITY.items():
        s = slug(c)
        quick = [("🏢", "Flats for sale", f"/sale/apartments-for-sale-in-{s}/"), ("🏡", "Houses and villas", f"/sale/villas-for-sale-in-{s}/"),
                 ("🔑", "Flats for rent", f"/rent/apartments-for-rent-in-{s}/"), ("📍", "All property", f"/sale/property-for-sale-in-{s}/"),
                 ("🟩", "Plots", f"/search/?purpose=sell&city={c.replace(' ', '+')}&type=Plot+%2F+land"), ("🏬", "Commercial for rent", f"/search/?purpose=rent&city={c.replace(' ', '+')}&type=Shop+%2F+showroom")]
        q = "".join(f'<a class="kh-svc" href="{u}"><span aria-hidden="true">{i}</span><b>{t} in {c}</b><em>View ›</em></a>' for i, t, u in quick)
        loc = "".join(f'<a href="/search/?city={c.replace(" ", "+")}&q={l.replace(" ", "+")}">{l}</a>' for l in locs)
        faq = [(f"Is it better to buy or rent in {c}?", f"It depends on how long you will stay, the rent for a similar home and the home loan rate. Use our <a href=\"/rent-vs-buy-calculator/\">rent vs buy calculator</a> with {c} numbers."),
               (f"What should I check before buying a resale flat in {c}?", "The sale deed chain, society share certificate and no-objection letter, property tax and electricity bills, occupancy certificate, and for under-construction homes the project's RERA registration."),
               (f"Can I get a home loan for a resale flat in {c}?", "Yes. Banks and housing finance companies lend for resale homes after a legal and technical check of the property. <a href=\"https://kakaniwealth.com/loans/check-eligibility/?type=home\">Check your eligibility</a>.")]
        body = f'''<div class="kh-svcs">{q}</div>
          <h2>About {c} real estate</h2><p>{blurb}</p>
          <h2>Popular localities in {c}</h2><div class="kh-locs">{loc}</div>
          <h2>Listings in {c}</h2><div id="pr-latest" class="pr-list kh-feat" data-limit="8" data-city="{c}"><p class="small-note">Loading…</p></div>
          <p class="sy-sample-note"><b>Sample listings:</b> cards marked <span class="pr-sample">SAMPLE</span> are illustrations, not real properties.</p>
          <div class="kh-two"><a class="pr-big" href="/post/"><b>Own a home in {c}?</b><span>Post it free; no brokerage.</span><i>Post property ›</i></a>
          <a class="pr-big pr-alt" href="/requirement/"><b>Looking in {c}?</b><span>Tell us your budget and area.</span><i>Post requirement ›</i></a></div>
          <h2>Questions about {c}</h2><div class="faq">{"".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a, b in faq)}</div>'''
        H.svc(f"city/{s}/index.html", f"{c} Real Estate: Flats, Houses and Plots for Sale and Rent | Kakani Homes",
              f"Buy or rent flats, houses and plots in {c}, {state}. Popular localities, home loan help and owner listings with no brokerage.",
              f"Real estate in {c}", f"Flats, houses, plots and rentals across {c}, {state}.", body, [("Cities", "/cities/"), (c, None)], faq=faq)
    cards = "".join(f'<a class="kh-city" href="/city/{slug(c)}/"><span aria-hidden="true">{H.CITY_ICON.get(c, "🏙️")}</span><b>{c}</b><small class="kh-cl">{st}</small></a>' for c, (st, *_ ) in CITY.items())
    H.svc("cities/index.html", "Cities: Property for Sale and Rent Across India | Kakani Homes", "Explore flats, houses and plots for sale and rent city by city.",
          "Explore cities", "Pick a city to see localities, listings and home loan help.", f'<div class="kh-cities">{cards}</div>', [("Cities", None)])


def interior_pages(H):
    for s, t, icon, lede, inc, cost in ROOMS:
        others = "".join(f'<a href="/interiors/{x}/">{n}</a>' for x, n, *_ in ROOMS if x != s)
        body = f'''<div class="kh-int"><div><div class="kh-int-hero" aria-hidden="true">{icon}</div>
            <h2>What's included</h2><ul class="sy-am">{"".join(f"<li>✓ {i}</li>" for i in inc)}</ul>
            <h2>What decides the cost</h2><ul>{"".join(f"<li>{c}</li>" for c in cost)}</ul>
            <p>For a rough budget by home size and finish, use the <a href="/interiors/">interior cost estimator</a>. A real quote needs site measurement.</p>
            <h2>How it works</h2><ol class="pt-steps"><li><b>1. Tell us</b><span>Your home, rooms and budget.</span></li><li><b>2. Consult</b><span>A call to understand your needs.</span></li>
              <li><b>3. Design</b><span>Layout and material choices.</span></li><li><b>4. Execute</b><span>Factory-made units and on-site work.</span></li></ol>
            <h2>Questions</h2><div class="faq">{"".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a, b in FAQ_INT)}</div>
            <h2>More interior ideas</h2><div class="kh-locs">{others}</div></div>
          <aside class="pr-dside">{_form("interiors-" + s, "Get a free consultation", f'<label>City<select name="city">{_city_opts()}</select></label><input type="hidden" name="purpose" value="{t}">', "Book consultation", '<p class="small-note">We are lining up interior partners; this records your interest.</p>')}</aside></div>'''
        H.svc(f"interiors/{s}/index.html", f"{t} Design Ideas and Cost | Kakani Homes", f"{t}: design options, materials, what decides the cost, and a free consultation. {lede[:90]}",
              f"{t} design", lede, body, [("Interiors", "/interiors/"), (t, None)], faq=FAQ_INT)


def partner_page(H):
    kinds = [("🤝", "Channel partners", "Brokers and agents with resale and rental homes to share. RERA registration where the law needs it."),
             ("🏦", "Home loan partners", "DSAs and connectors who want to refer home loan customers."),
             ("🛋️", "Interior designers", "Designers and modular manufacturers who can take on interior work."),
             ("🔧", "Service vendors", "Plumbers, electricians, painters, packers and movers, and cleaning services."),
             ("📣", "Referral partners", "CAs, society secretaries and anyone who knows owners, buyers or tenants.")]
    k = "".join(f'<div class="kh-why"><span aria-hidden="true">{i}</span><b>{t}</b><p>{d}</p></div>' for i, t, d in kinds)
    form = _form("homes-partner", "Partner with us", f'''<label>City<select name="city">{_city_opts()}</select></label>
            <label>You are a<select name="purpose">{"".join(f"<option>{t}</option>" for _, t, _ in kinds)}</select></label>
            <label>Business name (optional)<input name="note" maxlength="100"></label>''', "Register interest",
                 '<p class="small-note">Registering records your interest. We share written terms before any work; no fee or commission is offered or promised today.</p>')
    body = f'<div class="pr-dgrid"><div><h2>Who we work with</h2><div class="kh-whys kh-whys-1">{k}</div><h2>How it works</h2><ol class="pt-steps"><li><b>1. Register</b><span>Tell us who you are.</span></li><li><b>2. Call</b><span>We discuss the work and terms.</span></li><li><b>3. Agreement</b><span>Written terms before any work.</span></li><li><b>4. Work together</b><span>Track every lead in one place.</span></li></ol></div><aside class="pr-dside">{form}</aside></div>'
    H.svc("partner-with-us/index.html", "Partner with Kakani Homes: Brokers, Loan DSAs, Interior Designers | Kakani Homes",
          "Brokers, home loan DSAs, interior designers and service vendors: partner with Kakani Homes.", "Partner with us",
          "Brokers, loan DSAs, interior designers and service vendors: grow with Kakani Homes.", body, [("Partner with us", None)])
