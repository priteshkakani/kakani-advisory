"""KakaniMart shop flow: detailed product pages (Moglix-style layout, own wording), cart with coupons,
login-gated checkout (address -> payment summary -> place order) and order confirmation.
Online payment needs a merchant account (Razorpay/PayU); until then orders are 'pay after confirmation'."""
import html
import json

e = html.escape

# SAMPLE coupons: change or remove before going live. Validated in the browser; the team confirms the final discount.
COUPONS = [
    {"code": "WELCOME5", "pct": 5, "cap": 500, "min": 1000, "text": "5% off your first order, up to ₹500, on orders above ₹1,000"},
    {"code": "BULK10", "pct": 10, "cap": 5000, "min": 25000, "text": "10% off orders above ₹25,000, up to ₹5,000"},
]
TIERS = [(1, 0), (2, 2), (3, 4), (4, 6)]  # quantity -> % off unit price (sample bulk tiers)

DESC = {
    "power-tools": "built for regular use on site and in the workshop. Check the power, chuck or disc size and accessories against your job before ordering, and ask us for spare carbon brushes, bits or discs in the same quote.",
    "hand-tools": "made for day-to-day maintenance and assembly work. Drop-forged and chrome-plated tools resist wear and rust; pick the size range your team uses most.",
    "safety": "helps protect your team at work. Choose the size and protection level for the hazard, and order spare sizes so everyone on the shift is covered.",
    "electricals": "for wiring, panels and lighting work. Match the rating to the load and get installation done by a licensed electrician.",
    "pumps": "for water supply, pressure boosting and irrigation. Share the head (height), flow you need and water source, and we suggest the right model.",
    "plumbing": "for water lines and bathrooms. Check the size and pressure class against your pipe line before ordering.",
    "office": "for offices, schools and front desks. Buy in packs to keep stock and reduce repeat orders.",
    "cleaning": "for offices, factories, hospitals and hotels. Bulk packs lower the cost per use.",
    "material-handling": "for moving and storing goods safely. Never exceed the rated capacity.",
    "packaging": "for packing and shipping. Pick the size and strength for your product weight.",
    "lab": "for testing and measuring on site, in labs and in maintenance work. Check the range and accuracy you need.",
    "hvac": "for air movement and cooling in shops, factories and offices. Choose the sweep or tank size for the room size.",
    "welding": "for fabrication and repair work. Match the current rating and consumables to the metal thickness.",
    "agriculture": "for farms, gardens and landscaping. Pick the capacity for the area you cover in a day.",
    "automotive": "for garages, fleets and workshops. Check capacity and power rating before use.",
    "pantry": "for office pantries and canteens. Buy monthly packs to avoid running out.",
}


def unit_price(p, q):
    off = 0
    for n, o in TIERS:
        if q >= n:
            off = o
    return round(p["price"] * (100 - off) / 100)


def install(M, D, V):
    """Patch mart.py (M) with the new product, cart, checkout and order pages. V is mart_v3 (icons, card)."""
    P = M.PRODUCTS
    ico = V.ico

    def faqs(p):
        unit = p["unit"]
        return [
            (f"What is the price of the {p['name']}?", f"The sample price is {M.money(p['price'])} per {unit} plus {p['gst']}% GST. Buying more lowers the unit price (see bulk prices). Your order confirmation has the final price."),
            ("Will I get a GST invoice?", "Yes. Every confirmed order comes with a GST invoice. Add your company name and GSTIN with your delivery address to claim input tax credit."),
            ("How long does delivery take?", "We deliver across India. Delivery time and charges depend on your pincode and the item, and are confirmed when we confirm your order."),
            ("How do I pay?", "No payment is taken on the website yet. After you place an order we confirm availability and price, then share our invoice with bank transfer or UPI details."),
            (f"What is the minimum order quantity?", f"You can order from {p['moq']} {unit}. For larger quantities use the bulk order form for the best price."),
            ("Can I return it?", "Report damaged, short or wrong items within 48 hours of delivery with photos. Return and warranty terms are on your order confirmation."),
        ]

    def highlights(p):
        sp = [f"{k}: {v}" for k, v in p["specs"].items()]
        return sp + [f"Sold as {p['unit']}; minimum order {p['moq']}", "GST invoice with every order", "Bulk prices from 2 units"]

    def stars_html():
        return '<span class="km-stars" data-rev-stars>☆☆☆☆☆</span> <a href="#reviews" class="km-revlink" data-rev-count>Be the first to review</a>'

    def compare(p, sims):
        cols = [p] + sims[:4]
        keys = []
        for c in cols:
            for k in c["specs"]:
                if k not in keys:
                    keys.append(k)
        head = "".join(f'<th><a href="/p/{c["slug"]}/"><span class="km-pod km-cmpi" style="--c:{c["col"]}"><span>{c["icon"]}</span></span>{e(c["name"])}</a></th>' for c in cols)
        rows = "<tr><td>Price</td>" + "".join("<td><b>" + M.money(c["price"]) + "</b></td>" for c in cols) + "</tr>"
        rows += "<tr><td>MRP</td>" + "".join("<td><s>" + M.money(c["mrp"]) + "</s> " + str(c["off"]) + "% off</td>" for c in cols) + "</tr>"
        for k in keys:
            rows += f"<tr><td>{e(k)}</td>" + "".join(f"<td>{e(c['specs'].get(k, '–'))}</td>" for c in cols) + "</tr>"
        rows += "<tr><td></td>" + "".join(f'<td><button type="button" class="km-btn km-add" data-add="{c["id"]}">Add to cart</button></td>' for c in cols) + "</tr>"
        return f'<div class="km-cmpw"><table class="km-cmp"><thead><tr><th>Compare</th>{head}</tr></thead><tbody>{rows}</tbody></table></div>'

    def product_pages():
        for p in P:
            sims = [q for q in P if q["sub"] == p["sub"] and q["id"] != p["id"]]
            sims += [q for q in P if q["cat"] == p["cat"] and q["sub"] != p["sub"]][:8]
            tiers = "".join(f'<button type="button" class="km-tier" data-tier="{n}"><b>{n}{"+" if n == 4 else ""} {"unit" if n == 1 else "units"}</b><span>{M.money(unit_price(p, n))}/unit</span>{f"<i>{o}% less</i>" if o else ""}</button>' for n, o in TIERS)
            coup = "".join(f'<li><b>{c["code"]}</b> {e(c["text"])} <button type="button" class="km-link" data-copy="{c["code"]}">Copy</button></li>' for c in COUPONS)
            hl = "".join(f"<li>{e(x)}</li>" for x in highlights(p))
            spec = "".join(f"<tr><th>{e(k)}</th><td>{e(v)}</td></tr>" for k, v in p["specs"].items())
            spec += (f'<tr><th>Brand</th><td>Sample brand (actual brand shown in your order confirmation)</td></tr><tr><th>Product</th><td>{e(p["base"])}</td></tr>'
                     f'<tr><th>Category</th><td>{e(p["catName"])} › {e(p["subName"])}</td></tr><tr><th>Sold as</th><td>{e(p["unit"])}</td></tr>'
                     f'<tr><th>Minimum order</th><td>{p["moq"]}</td></tr><tr><th>GST</th><td>{p["gst"]}%</td></tr><tr><th>Product code</th><td>{p["id"]}</td></tr>')
            fq = "".join(f"<details><summary>Q: {e(q)}</summary><p>A: {e(a)}</p></details>" for q, a in faqs(p))
            gst_amt = round(p["price"] * p["gst"] / 100)
            thumbs = "".join(f'<button type="button" class="km-thumb{" on" if i == 0 else ""}" data-view="{i}" style="--c:{p["col"]}" aria-label="View {i + 1}"><span style="transform:{t}">{p["icon"]}</span></button>'
                             for i, t in enumerate(["none", "rotate(-14deg) scale(.9)", "scaleX(-1)", "rotate(10deg) scale(1.1)"]))
            rel_s = [b for b in dict.fromkeys(q["base"] for q in P if q["cat"] == p["cat"])][:12]
            rel_h = "".join(f'<a class="km-chip" href="/s/{D.slug(b)}/">{e(b)}</a>' for b in rel_s)
            best = "".join(f'<a class="km-chip" href="/{c}/">Best of {e(n)}</a>' for c, n, *_ in D.CATS[:10])
            desc = f"The {p['name']} ({', '.join(p['specs'].values())}) is {DESC.get(p['cat'], 'for business use.')} It is sold as {p['unit']}, with a minimum order of {p['moq']}."
            crumbs = [(p["catName"], f'/{p["cat"]}/'), (p["subName"], f'/{p["cat"]}/{p["sub"]}/'), (p["name"], None)]
            main = f'''<main class="km-wrap km-pdp km-pdp3" data-pid="{p["id"]}" data-price="{p["price"]}" data-moq="{p["moq"]}">{M.crumbs(crumbs)}
<div class="km-pd3">
<div class="km-galw"><div class="km-thumbs">{thumbs}</div>
<div class="km-gal km-pod" style="--c:{p["col"]}"><button type="button" class="km-wish km-wish-g" data-wish="{p["id"]}" aria-label="Add to wishlist">♡</button><span data-gal-main>{p["icon"]}</span><em>SAMPLE LISTING</em></div></div>
<div class="km-pinfo">
<h1>{e(p["name"])}</h1><p class="km-brand">By Sample brand · Code {p["id"]} · {stars_html()}</p>
<div class="km-pbox"><div class="km-pr km-pr-big"><b>{M.money(p["price"])}</b> <small>+ {M.money(gst_amt)} GST</small></div>
<div class="km-mrp">MRP <s>{M.money(p["mrp"])}</s> <i>{p["off"]}% OFF</i> · <span>{M.money(p["price"] + gst_amt)} incl. GST</span></div><p class="km-gst">Sample price per {e(p["unit"])}. Final price is in your order confirmation.</p></div>
<div class="km-offers"><h3>🏷️ Offers and coupons <small>(sample)</small></h3><ul>{coup}<li><b>GST invoice</b> on every order: claim input tax credit with your GSTIN</li></ul></div>
<div class="km-tiers"><h3>Bulk prices <small>(sample)</small></h3><div class="km-tierrow">{tiers}</div></div>
<div class="km-buy3"><div class="km-qty"><button type="button" data-qd="-1" aria-label="Less">−</button><input type="number" min="{p["moq"]}" value="{p["moq"]}" data-qty aria-label="Quantity"><button type="button" data-qd="1" aria-label="More">+</button></div>
<button class="km-btn km-add km-addbig" type="button" data-add="{p["id"]}">ADD TO CART</button><button class="km-btn km-btn-red km-buynow" type="button" data-buy="{p["id"]}">BUY NOW</button></div>
<div class="km-dcheck"><span>📍 Delivery to <b data-pin-label>your pincode</b></span><button type="button" class="km-link" data-pin-open>Change</button><small data-pin-eta>Enter your pincode. Delivery time and charges are confirmed with your order.</small><small>Cash on delivery: not available · Pay by bank transfer or UPI after confirmation</small></div>
<div class="km-benefits"><span>{ico("card", 26)}GST invoice</span><span>{ico("shield", 26)}Pay after confirmation</span><span>{ico("headset", 26)}WhatsApp help desk</span></div>
</div></div>
<div class="km-pdgrid">
<section class="km-sec"><h2>Key highlights</h2><ul class="km-hl3">{hl}</ul></section>
<section class="km-sec"><h2>Specifications</h2><table class="km-spec">{spec}</table></section>
<section class="km-sec km-desc"><h2>Product description</h2><p>{e(desc)}</p></section>
<section class="km-sec km-bulkcta"><div><h2>Looking to buy in bulk?</h2><p>Get a special price for large quantities, with one GST invoice.</p></div><a class="km-btn km-btn-red" href="/bulk-order/">Request bulk quote</a></section>
<section class="km-sec"><h2>Return and warranty</h2><p>Report damaged, short or wrong items within 48 hours of delivery with photos and we arrange a fix as per the terms on your order confirmation. Manufacturer warranty applies where the brand offers it; the warranty period is shown on your confirmation.</p></section>
</div>
<section class="km-sec"><h2>Compare with similar products</h2>{compare(p, sims)}</section>
<section class="km-sec km-reviews" id="reviews"><h2>Ratings and reviews</h2>
<div class="km-rgrid"><div class="km-rsum"><b data-rev-avg>–</b><span data-rev-stars2>☆☆☆☆☆</span><small data-rev-n>No reviews yet</small></div>
<div class="km-rbars" data-rev-bars>{"".join(f'<div><span>{s}★</span><i><em style="width:0%"></em></i><small>0</small></div>' for s in (5, 4, 3, 2, 1))}</div>
<div class="km-rcta"><p>Bought or used this product?</p><button type="button" class="km-btn km-btn-red" data-rev-write>Write a review</button></div></div>
<form class="km-revform" data-rev-form hidden><div class="km-rstarsin" role="radiogroup" aria-label="Your rating">{"".join(f'<button type="button" data-star="{i}" aria-label="{i} star">☆</button>' for i in range(1, 6))}</div>
<label>Title (optional)<input name="title" maxlength="80"></label><label>Your review<textarea name="text" maxlength="1000" rows="3" required placeholder="What did you like or dislike? How did you use it?"></textarea></label>
<button class="km-btn km-btn-red" type="submit">Submit review</button><p class="km-amsg" data-rev-msg></p></form>
<div data-rev-list><p class="km-empty">No reviews yet. Be the first to review this product.</p></div></section>
<section class="km-sec km-faq3"><h2>Frequently asked questions</h2>{fq}</section>
<section class="km-sec"><div class="km-sh"><h2>Similar products</h2><a href="/{p["cat"]}/{p["sub"]}/">View all ›</a></div>{V.row(sims[:10], "km-r-sim")}</section>
<section class="km-sec"><h2>Best of {M.SITE}</h2><div class="km-chips">{best}<a class="km-chip" href="/best-deals/">Best deals</a></div></section>
<section class="km-sec"><h2>Related searches</h2><div class="km-chips">{rel_h}</div></section>
<p class="km-sample">{M.NOTE}</p>
<div class="km-sticky"><div><b>{M.money(p["price"])}</b> <small>+GST</small></div><button class="km-btn km-add" type="button" data-add="{p["id"]}">ADD TO CART</button><button class="km-btn km-btn-red" type="button" data-buy="{p["id"]}">BUY NOW</button></div>
</main>'''
            M.page(f"p/{p['slug']}/index.html", f"{p['name']} ({p['id']}) | {M.SITE}",
                   f"{p['name']} ({', '.join(p['specs'].values())}). Price, specifications, bulk prices, FAQs and reviews. GST invoice and delivery across India from {M.SITE}.",
                   main, M.crumbs_ld(crumbs), index=False)

    def cart_page():
        cp = json.dumps(COUPONS)
        steps = '<ol class="km-steps3"><li class="on">Cart</li><li>Address</li><li>Payment</li></ol>'
        rfq = M.form("mart-rfq", "Prefer a quote first?", '<input type="hidden" name="note" data-cart-note><div class="form-row"><label>Company (optional)<input name="interest" maxlength="80"></label><label>Delivery city<input name="city" maxlength="60" required></label></div><label>Email (optional)<input name="email" type="email" maxlength="120"></label>', "Request quote")
        main = f'''<main class="km-wrap km-cartp">{M.crumbs([("Cart", None)])}{steps}<h1>My cart <small data-ct-items></small></h1>
<div class="km-cartlay"><section><div data-cart><p class="km-empty">Your cart is empty. <a href="/categories/">Browse categories</a>.</p></div>
<details class="km-rfqbox" data-rfq-box><summary>Need a quote before ordering? Send this cart as a quote request</summary>{rfq}</details></section>
<aside class="km-cartside"><div class="km-coupon"><h2>🏷️ Apply coupon</h2><form data-coupon-form><input name="code" placeholder="Enter coupon code" maxlength="20" autocomplete="off"><button type="submit">APPLY</button></form>
<p class="km-amsg" data-coupon-msg></p><ul class="km-clist">{"".join(f'<li><button type="button" class="km-link" data-coupon-pick="{c["code"]}">{c["code"]}</button> {e(c["text"])}</li>' for c in COUPONS)}</ul><small>Sample coupons. The discount is confirmed with your order.</small></div>
<div class="km-sum" data-summary><h2>Payment summary</h2>
<p><span>Total MRP</span><b data-s-mrp>₹0</b></p><p><span>Discount on MRP</span><b class="km-green" data-s-disc>−₹0</b></p>
<p data-s-cprow hidden><span>Coupon <em data-s-ccode></em> <button type="button" class="km-link" data-coupon-remove>Remove</button></span><b class="km-green" data-s-coupon>−₹0</b></p>
<p><span>Sub-total (excl. GST)</span><b data-s-sub>₹0</b></p><p><span>GST</span><b data-s-gst>₹0</b></p><p><span>Delivery charges</span><b data-s-ship>Confirmed with order</b></p>
<p class="km-tot"><span>Amount payable</span><b data-s-tot>₹0</b></p><p class="km-save" data-s-save hidden></p>
<button type="button" class="km-btn km-btn-red km-wide" data-checkout>PROCEED TO CHECKOUT</button>
<small>Sample prices. No payment is taken on this website yet.</small></div></aside></div>
<script type="application/json" id="km-coupons">{cp}</script></main>'''
        M.page("cart/index.html", f"Cart | {M.SITE}", "Your KakaniMart cart: items, coupon, GST and payment summary. Proceed to checkout to add your delivery address and place your order.", main, index=False)

    def checkout_page():
        states = ["Andhra Pradesh", "Assam", "Bihar", "Chandigarh", "Chhattisgarh", "Delhi", "Goa", "Gujarat", "Haryana", "Himachal Pradesh", "Jammu and Kashmir", "Jharkhand", "Karnataka", "Kerala",
                  "Madhya Pradesh", "Maharashtra", "Odisha", "Puducherry", "Punjab", "Rajasthan", "Tamil Nadu", "Telangana", "Uttar Pradesh", "Uttarakhand", "West Bengal", "Other"]
        st = "".join(f"<option>{s}</option>" for s in states)
        main = f'''<main class="km-wrap km-checkout">{M.crumbs([("Cart", "/cart/"), ("Checkout", None)])}
<ol class="km-steps3"><li class="done">Cart</li><li class="on" data-st-addr>Address</li><li data-st-pay>Payment</li></ol>
<section class="km-gate" data-co-gate hidden><span class="km-gate-i">{ico("user", 54)}</span><h2>Login to continue</h2><p>Please login or create a free account to add your delivery address and place your order.</p>
<p><button type="button" class="km-btn km-btn-red" data-auth-open="login">LOGIN</button> <button type="button" class="km-btn" data-auth-open="signup">SIGN UP</button></p></section>
<p class="km-empty" data-co-empty hidden>Your cart is empty. <a href="/categories/">Browse categories</a>.</p>
<div class="km-cartlay" data-co-main hidden><div>
<section class="km-sec" data-co-addr><h2>{ico("pin", 22)} Delivery address</h2><div data-addr-list></div>
<button type="button" class="km-link" data-addr-new>+ Add a new address</button>
<form class="km-addrf" data-addr-form hidden novalidate><div class="km-2"><label>Full name<input name="name" maxlength="80" required autocomplete="name"></label><label>Mobile<input name="phone" type="tel" inputmode="numeric" maxlength="10" required autocomplete="tel-national"></label></div>
<div class="km-2"><label>Pincode<input name="pincode" inputmode="numeric" maxlength="6" required autocomplete="postal-code"></label><label>City<input name="city" maxlength="60" required autocomplete="address-level2"></label></div>
<label>Flat, house no., building, company<input name="line1" maxlength="120" required autocomplete="address-line1"></label><label>Area, street, sector<input name="line2" maxlength="120" autocomplete="address-line2"></label>
<div class="km-2"><label>Landmark (optional)<input name="landmark" maxlength="80"></label><label>State<select name="state" required><option value="">Select state</option>{st}</select></label></div>
<div class="km-2"><label>Company name (optional)<input name="company" maxlength="100" autocomplete="organization"></label><label>GSTIN (optional)<input name="gstin" maxlength="15" placeholder="For GST invoice" style="text-transform:uppercase"></label></div>
<label class="km-chk"><input type="checkbox" name="isDefault" checked> Make this my default address</label>
<button class="km-btn km-btn-red" type="submit">SAVE AND DELIVER HERE</button><p class="km-amsg" data-addr-msg></p></form></section>
<section class="km-sec" data-co-pay hidden><h2>{ico("card", 22)} Payment method</h2>
<label class="km-paym"><input type="radio" name="paym" value="pay_after_confirmation" checked><span><b>Pay after order confirmation</b><small>We confirm availability, final price and delivery, then send our invoice with bank transfer (NEFT/RTGS/IMPS) or UPI details. Pay only to the account named on our invoice.</small></span></label>
<label class="km-paym km-off"><input type="radio" name="paym" value="online" disabled><span><b>Pay online: UPI, cards, net banking <em>Coming soon</em></b><small>Online payment will be available once our payment gateway is live.</small></span></label>
<label class="km-paym km-off"><input type="radio" name="paym" value="cod" disabled><span><b>Cash on delivery <em>Not available</em></b></span></label>
<div class="km-revieww"><h3>Review your items</h3><div data-co-items></div><p class="km-tiny">Deliver to: <span data-co-addrline></span> <button type="button" class="km-link" data-co-change>Change</button></p></div>
<label class="km-chk km-coconsent"><input type="checkbox" name="consent" data-co-consent> I agree to the <a href="/terms/" target="_blank">terms</a> and to be contacted on call, WhatsApp, SMS or email about this order.</label>
<button type="button" class="km-btn km-btn-red km-wide" data-place>PLACE ORDER</button><p class="km-amsg" data-place-msg></p></section></div>
<aside class="km-cartside"><div class="km-sum" data-summary><h2>Payment summary</h2>
<p><span>Total MRP</span><b data-s-mrp>₹0</b></p><p><span>Discount on MRP</span><b class="km-green" data-s-disc>−₹0</b></p>
<p data-s-cprow hidden><span>Coupon <em data-s-ccode></em></span><b class="km-green" data-s-coupon>−₹0</b></p>
<p><span>Sub-total (excl. GST)</span><b data-s-sub>₹0</b></p><p><span>GST</span><b data-s-gst>₹0</b></p><p><span>Delivery charges</span><b data-s-ship>Confirmed with order</b></p>
<p class="km-tot"><span>Amount payable</span><b data-s-tot>₹0</b></p><p class="km-save" data-s-save hidden></p><small>Sample prices. Final amount is on your order confirmation and invoice.</small></div></aside></div>
<script type="application/json" id="km-coupons">{json.dumps(COUPONS)}</script></main>'''
        M.page("checkout/index.html", f"Checkout | {M.SITE}", "KakaniMart checkout: delivery address, payment summary and place your order. Pay after order confirmation by bank transfer or UPI.", main, index=False)

    def order_page():
        main = f'''<main class="km-wrap km-narrow2 km-orderp">{M.crumbs([("My orders", "/track-order/"), ("Order", None)])}
<div data-ord-loading><p class="km-empty">Loading your order…</p></div>
<section class="km-gate" data-ord-gate hidden><h2>Login to see this order</h2><p><button type="button" class="km-btn km-btn-red" data-auth-open="login">LOGIN</button></p></section>
<div data-ord hidden><section class="km-sec km-okbox"><span>✅</span><div><h1>Order placed</h1><p>Order ID <code data-o-id></code> · <span data-o-date></span></p>
<p>Thank you! We will call or WhatsApp you to confirm availability, final price and delivery date, then send our invoice with payment details. <b>Pay only to the account named on our invoice.</b></p></div></section>
<ol class="km-ost km-ost-big" data-o-steps></ol>
<div class="km-cartlay"><section class="km-sec"><h2>Items</h2><div data-o-items></div><h2>Delivery address</h2><p data-o-addr></p></section>
<aside class="km-sum"><h2>Payment summary</h2><div data-o-sum></div><p class="km-tiny">Payment: pay after confirmation (bank transfer or UPI)</p></aside></div>
<p><a class="km-btn km-btn-red" href="/track-order/">TRACK ORDER</a> <a class="km-btn" href="/">CONTINUE SHOPPING</a></p></div></main>'''
        M.page("order/index.html", f"Order Confirmation | {M.SITE}", "Your KakaniMart order confirmation: order ID, items, delivery address and payment summary.", main, index=False)

    orig_util = M.utility_pages

    def utility_pages():
        orig_util()
        cart_page(); checkout_page(); order_page()

    M.product_pages, M.utility_pages = product_pages, utility_pages
