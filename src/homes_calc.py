"""Kakani Homes interior cost calculator pages and the Interiors landing page."""
import homes_extra as X
from products import CONSENT_HTML, HONEYPOT, FORM_NOTE

CITY_OPTS = "".join(f"<option>{c}</option>" for c in X.CITY) + "<option>Other</option>"
PKGS = [("essential", "Essential", "₹1,500", "₹1,200", "₹95", ["MDF / HDHMR board", "Laminate finish", "Granite countertop", "Basic hardware"]),
        ("premium", "Premium", "₹2,200", "₹1,800", "₹130", ["BWP plywood", "High-gloss laminate", "Granite or quartz top", "Soft-close hardware"]),
        ("luxury", "Luxury", "₹3,200", "₹2,800", "₹180", ["BWP plywood", "Acrylic or PU finish", "Quartz countertop", "Premium hardware"])]


def pkg_cards(kind):
    col = {"kitchen": 2, "wardrobe": 3, "ceiling": 4, "home": None}[kind]
    out = []
    for k, n, kr, wr, cr, feats in PKGS:
        rate = {2: kr, 3: wr, 4: cr}.get(col)
        unit = "" if rate is None else f'<p class="kc-rate">{rate}<small>/sq ft (our estimate)</small></p>'
        out.append(f'<button type="button" class="kc-opt kc-pkg{" is-on" if k == "premium" else ""}" role="radio" aria-checked="{"true" if k == "premium" else "false"}" data-opt="pkg" data-val="{k}">'
                   f'<b>{n}</b>{unit}<ul>{"".join(f"<li>{f}</li>" for f in feats)}</ul></button>')
    return f'<div class="kc-grid kc-grid3" role="radiogroup" aria-label="Package">{"".join(out)}</div>'


def shell(kind, step_names, steps_html):
    dots = "".join(f'<button type="button" class="kc-dot" data-i="{i}"><span>{i + 1}</span>{n}</button>' for i, n in enumerate(step_names))
    steps = "".join(f'<section class="kc-step" hidden aria-label="{n}">{h}</section>' for n, h in zip(step_names, steps_html))
    return f'''<div class="kc" data-khcalc="{kind}">
        <nav class="kc-dots" aria-label="Steps">{dots}</nav>
        <div class="kc-body">{steps}<p class="kc-err" role="alert"></p>
          <div class="kc-nav"><button type="button" class="btn btn-outline kc-back" hidden>‹ Back</button><button type="button" class="btn btn-accent kc-next">Next ›</button></div></div></div>'''


def result_step(kind, label):
    return f'''<div class="kc-out"><div id="kc-result" class="kc-result" aria-live="polite"></div>
          <form class="lead-form contact-form kc-form" id="kc-form" data-kind="interiors-calc-{kind}" novalidate><h3>Get an exact quote</h3>
            <div class="form-row"><label>Full name<input name="name" required autocomplete="name" maxlength="100"></label><label>Mobile<input name="phone" type="tel" inputmode="numeric" required maxlength="13"></label></div>
            <label>City<select name="city">{CITY_OPTS}</select></label><input type="hidden" name="purpose" value="{label}"><input type="hidden" name="note" value="">
            {HONEYPOT}{CONSENT_HTML}<button class="btn btn-accent" type="submit">Book free consultation</button>{FORM_NOTE}
            <p class="small-note">We are lining up interior partners; this records your interest and estimate so we can call you.</p></form></div>'''


def shape_svg(k):
    p = {"straight": "M8 30h48", "l": "M10 10v40h44", "u": "M10 10v40h44V10", "parallel": "M8 16h48M8 48h48", "island": "M8 14h48M22 40h20"}[k]
    return f'<svg viewBox="0 0 64 60" aria-hidden="true"><path d="{p}" fill="none" stroke="currentColor" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>'


CALCS = {
    "modular-kitchen-cost-calculator": ("kitchen", "Modular Kitchen Cost Calculator", "Work out a rough budget for your modular kitchen in four steps: shape, size, package and add-ons.", "Modular kitchen"),
    "wardrobe-cost-calculator": ("wardrobe", "Wardrobe Cost Calculator", "Estimate the cost of sliding, hinged or walk-in wardrobes from size, finish and add-ons.", "Wardrobe"),
    "home-interior-cost-calculator": ("home", "Home Interior Cost Calculator", "Estimate full home interiors for a 1, 2, 3 or 4 BHK, room by room.", "Full home interiors"),
    "false-ceiling-cost-calculator": ("ceiling", "False Ceiling Cost Calculator", "Estimate gypsum or POP false ceiling cost with lights from the area.", "False ceiling"),
}


def body(kind):
    if kind == "kitchen":
        shapes = "".join(f'<button type="button" class="kc-opt kc-shape{" is-on" if k == "l" else ""}" role="radio" aria-checked="{"true" if k == "l" else "false"}" data-opt="shape" data-val="{k}" data-auto="1">{shape_svg(k)}<b>{n}</b><small>{d}</small></button>'
                         for k, n, d in [("l", "L-shaped", "Two adjoining walls; most common"), ("straight", "Straight", "One wall; compact homes"), ("u", "U-shaped", "Three walls; most storage"),
                                         ("parallel", "Parallel", "Two facing counters"), ("island", "Island", "Wall counter plus island")])
        addons = "".join(f'<label class="kc-check"><input type="checkbox" data-addon="{k}"> {n}</label>' for k, n in [("chimney", "Chimney and hob"), ("tall", "Tall unit (pantry or appliance)"), ("loft", "Loft cabinets above"), ("acc", "Accessories: cutlery, corner and bottle pull-outs")])
        return ["Shape", "Size", "Package", "Add-ons", "Estimate"], [
            f'<h2>Select your kitchen shape</h2><div class="kc-grid kc-grid5" role="radiogroup" aria-label="Kitchen shape">{shapes}</div>',
            '<h2>Enter the size of your <span class="kc-shape-name">L-shaped</span> kitchen</h2><div class="kc-walls" id="kc-walls"></div>',
            f'<h2>Select a package</h2>{pkg_cards("kitchen")}', f'<h2>Add-ons</h2><div class="kc-checks">{addons}</div>', result_step("kitchen", "Modular kitchen")]
    if kind == "wardrobe":
        types = "".join(f'<button type="button" class="kc-opt{" is-on" if k == "sliding" else ""}" role="radio" aria-checked="{"true" if k == "sliding" else "false"}" data-opt="wtype" data-val="{k}" data-auto="1"><span class="kc-ico">{i}</span><b>{n}</b><small>{d}</small></button>'
                        for k, i, n, d in [("sliding", "↔️", "Sliding", "Saves space in front"), ("hinged", "🚪", "Hinged", "Classic, full access"), ("walkin", "🧥", "Walk-in", "Open shelving in a room")])
        addons = "".join(f'<label class="kc-check"><input type="checkbox" data-addon="{k}"> {n}</label>' for k, n in [("inner", "Inner accessories: drawers, pull-outs, locker"), ("mirror", "Mirror on a shutter"), ("light", "Profile lights inside")])
        return ["Type", "Size", "Package", "Add-ons", "Estimate"], [
            f'<h2>Select wardrobe type</h2><div class="kc-grid kc-grid3" role="radiogroup" aria-label="Wardrobe type">{types}</div>',
            '<h2>Enter wardrobe size</h2><div class="kc-walls"><label>Width (ft)<input type="number" name="width" min="2" max="30" step="0.5" value="6"></label><label>Height (ft)<input type="number" name="height" min="5" max="10" step="0.5" value="7"></label><label>How many wardrobes<input type="number" name="count" min="1" max="6" value="1"></label><label class="kc-check"><input type="checkbox" name="loft" checked> Loft above (2 ft)</label></div>',
            f'<h2>Select a package</h2>{pkg_cards("wardrobe")}', f'<h2>Add-ons</h2><div class="kc-checks">{addons}</div>', result_step("wardrobe", "Wardrobe")]
    if kind == "ceiling":
        return ["Area", "Package", "Estimate"], [
            '<h2>Enter the ceiling area</h2><div class="kc-walls"><label>Total area (sq ft)<input type="number" name="area" min="20" max="5000" value="120"></label><p class="small-note">Room length × width. For a whole 2 BHK, around 450–600 sq ft is typical; measure your own home.</p></div>',
            f'<h2>Select a finish</h2>{pkg_cards("ceiling")}', result_step("ceiling", "False ceiling")]
    bhk = "".join(f'<button type="button" class="kc-opt{" is-on" if b == "2" else ""}" role="radio" aria-checked="{"true" if b == "2" else "false"}" data-opt="bhk" data-val="{b}" data-auto="1"><span class="kc-ico">🏠</span><b>{b} BHK</b></button>' for b in "1234")
    return ["Home size", "Rooms", "Package", "Estimate"], [
        f'<h2>Select your home size</h2><div class="kc-grid kc-grid4" role="radiogroup" aria-label="Home size">{bhk}</div>',
        '<h2>What do you need?</h2><p class="small-note">We filled in typical quantities for your home size. Change any to 0 to leave it out.</p><div class="kc-rooms" id="kc-rooms"></div>',
        f'<h2>Select a package</h2>{pkg_cards("home")}', result_step("home", "Full home interiors")]


def calc_pages(H):
    links = "".join(f'<a class="kc-link" href="/interiors/{s}/"><b>{t}</b><span>{d}</span></a>' for s, (k, t, d, n) in CALCS.items())
    for s, (kind, title, lede, label) in CALCS.items():
        names, steps = body(kind)
        faq = [("How accurate is this estimate?", "It is a rough planning range from our own rate assumptions. Final cost depends on exact measurements, materials, hardware and site conditions, so treat it as a budget guide, not a quote."),
               ("What is not included?", "Civil changes, electrical and plumbing work, appliances (unless you chose them), transport to far locations and GST."),
               ("How can I reduce the cost?", "Pick a simpler layout, laminate instead of acrylic or PU, fewer tall units and accessories, and standard sizes."),
               ("Do you do the work?", "Not yet. We are lining up interior partners. Book a consultation and we will tell you clearly who would do the work before you pay anything.")]
        others = "".join(f'<a href="/interiors/{x}/">{n}</a>' for x, n, *_ in X.ROOMS)
        content = f'''{shell(kind, names, steps)}
        <h2 class="khc-h kc-sec">Other cost calculators</h2><div class="kc-links">{links}</div>
        <h2 class="khc-h kc-sec">What decides the cost</h2><div class="kh-whys kh-whys-1">
          <div class="kh-why"><span>📐</span><b>Size and layout</b><p>Running length of cabinets or shutter area, and corners.</p></div>
          <div class="kh-why"><span>🪵</span><b>Board</b><p>MDF and HDHMR cost less; BWP plywood resists water better.</p></div>
          <div class="kh-why"><span>✨</span><b>Finish</b><p>Laminate is cheapest; acrylic, PU and veneer cost more.</p></div>
          <div class="kh-why"><span>🔩</span><b>Hardware</b><p>Soft-close hinges, tandem drawers and pull-outs add cost.</p></div></div>
        <h2 class="khc-h kc-sec">Questions</h2><div class="faq">{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)}</div>
        <h2 class="khc-h kc-sec">Interior ideas</h2><div class="kh-locs">{others}</div>'''
        H.svc(f"interiors/{s}/index.html", f"{title}: Estimate Your Cost | Kakani Homes", lede, title, lede, content, [("Interiors", "/interiors/"), (title, None)], faq=faq, js="khcalc")
    # interiors landing
    rooms = "".join(f'<a class="kh-agrid-a" href="/interiors/{s}/"><span aria-hidden="true">{i}</span>{t}</a>' for s, t, i, *_ in X.ROOMS)
    calcs = "".join(f'<a class="kc-link kc-link-big" href="/interiors/{s}/"><span aria-hidden="true">{ {"kitchen": "🍳", "wardrobe": "🚪", "home": "🏠", "ceiling": "💡"}[k] }</span><b>{t}</b><span>{d}</span><em>Calculate ›</em></a>' for s, (k, t, d, n) in CALCS.items())
    steps = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in [("1. Estimate", "Use a calculator for a rough budget."), ("2. Consult", "A call to understand your home and needs."), ("3. Design", "Layouts and material choices."), ("4. Build", "Factory-made units, then installation.")])
    land = f'''<div class="kh-int-hero2"><div><h2>Plan your interiors with a clear budget</h2><p>Estimate your kitchen, wardrobes, ceilings or whole home in a minute, then book a free consultation.</p>
          <a class="btn btn-accent" href="/interiors/modular-kitchen-cost-calculator/">Start with the kitchen calculator</a></div><span aria-hidden="true">🛋️</span></div>
        <h2 class="khc-h kc-sec">Cost calculators</h2><div class="kc-links kc-links-big">{calcs}</div>
        <h2 class="khc-h kc-sec">Interiors by room and home</h2><div class="kh-agrid kh-agrid-int">{rooms}</div>
        <h2 class="khc-h kc-sec">How it works</h2><ol class="pt-steps">{steps}</ol>
        <div class="pr-one" id="in-form">{X._form("property-interiors", "Book a free consultation", f'<label>Home size<select name="purpose"><option>1 BHK</option><option selected>2 BHK</option><option>3 BHK</option><option>4 BHK+</option></select></label><label>City<select name="city">{CITY_OPTS}</select></label>', "Book consultation", '<p class="small-note">We are lining up interior partners; this records your interest.</p>')}</div>'''
    H.svc("interiors/index.html", "Home Interiors: Cost Calculators and Design Ideas | Kakani Homes",
          "Modular kitchen, wardrobe, false ceiling and full home interior cost calculators, design ideas by room, and a free consultation.",
          "Home interiors", "Cost calculators, design ideas for every room, and a free consultation.", land, [("Interiors", None)], faq=None)
