"""Credit card explorer (cardinsider-style browsing), card pages, issuer pages and a compare tool.

Information only: no ratings, no 'best' rankings, no apply buttons, no referral links.
Card artwork is a neutral placeholder (no bank logos or card designs are reproduced).
"""
import html as H
import json

import build as B
import market as M
from data_cards import CARDS, ISSUERS, STALE_DAYS

CAT_LABEL = {"cashback-credit-cards": "Cashback", "rewards-credit-cards": "Rewards", "lifetime-free-credit-cards": "Lifetime free",
             "travel-credit-cards": "Travel", "fuel-credit-cards": "Fuel", "shopping-credit-cards": "Shopping",
             "premium-credit-cards": "Premium", "rupay-upi-credit-cards": "RuPay / UPI", "business-credit-cards": "Business",
             "secured-credit-cards": "Secured (against FD)"}
E = lambda t: H.escape(str(t), quote=True)
inr = lambda n: "Free" if n == 0 else f"₹{n:,}"


def fee_line(c):
    if c["joining"] == 0 and c["annual"] == 0:
        return "Lifetime free"
    return f"{inr(c['joining'])} joining · {inr(c['annual'])} annual (+ GST)"


def art(c, big=False):
    return (f'<div class="cc-art cc-art-{c["issuer"]}{" cc-art-big" if big else ""}" aria-hidden="true">'
            f'<span class="cc-art-issuer">{E(ISSUERS[c["issuer"]])}</span><span class="cc-art-chip"></span>'
            f'<span class="cc-art-name">{E(c["name"].replace(" Credit Card", "").replace(ISSUERS[c["issuer"]], "").strip() or c["name"])}</span></div>')


def tile(c):
    cats = "".join(f'<span class="cc-tag">{CAT_LABEL[x].replace(" credit cards", "").replace(" cards", "")}</span>' for x in c["cats"][:3])
    bens = "".join(f"<li>{E(x)}</li>" for x in c["benefits"][:3])
    allb = "".join(f"<li>{E(x)}</li>" for x in c["benefits"])
    url = f'/credit-cards/cards/{c["slug"]}/'
    jf = "Free" if c["joining"] == 0 else inr(c["joining"]) + " + GST"
    af = "Free" if c["annual"] == 0 else inr(c["annual"]) + " + GST"
    return (f'<article class="cc-tile cc-row" data-issuer="{c["issuer"]}" data-cats="{" ".join(c["cats"])}" data-annual="{c["annual"]}" data-joining="{c["joining"]}" data-checked="{c["checked"]}">'
            f'<div class="ccr-art">{art(c)}</div>'
            f'<div class="cc-body"><h3><a href="{url}">{E(c["name"])}</a></h3><div class="cc-tags">{cats}</div>'
            f'<ul class="ccr-bens">{bens}</ul></div>'
            f'<dl class="ccr-fees"><div><dt>Joining fee</dt><dd>{jf}</dd></div><div><dt>Annual / renewal fee <span class="ccr-i" title="{E(c["waiver"] or "No waiver")}">ⓘ</span></dt><dd>{af}</dd></div></dl>'
            f'<div class="ccr-act"><button type="button" class="link-btn ccr-more" aria-expanded="false">Read more <span aria-hidden="true">▾</span></button>'
            f'<a class="btn btn-accent btn-sm" href="{url}">View card details</a>'
            f'<label class="ccr-cmp"><input type="checkbox" value="{c["slug"]}" class="cc-cmp-box"><span>+ Compare</span></label></div>'
            f'<div class="ccr-detail" hidden><dl><div><dt>Best for</dt><dd>{E(c["best_for"])}</dd></div><div><dt>Joining fee</dt><dd>{jf}</dd></div>'
            f'<div><dt>Annual fee</dt><dd>{af}{(" · " + E(c["waiver"])) if c["waiver"] else ""}</dd></div><div><dt>Network</dt><dd>{E(c["network"])}</dd></div>'
            f'<div><dt>Lounge access</dt><dd>{E(c["lounge"])}</dd></div></dl><h4>Key features and benefits</h4><ul>{allb}</ul>'
            f'<p class="cc-src">{"Issuer source" if c["verified"] else "Secondary source"}: <a href="{E(c["url"])}" target="_blank" rel="noopener nofollow">{E(c["source"])}</a> · checked {c["checked"]}. Apply only on the issuer\'s own website.</p></div></article>')


def explorer(cards=None, title="Find a credit card", sub=None, with_filters=True):
    cards = cards or CARDS
    iss = "".join(f'<label><input type="checkbox" class="ccf" data-g="issuer" value="{k}"> {E(v)}</label>' for k, v in ISSUERS.items() if any(c["issuer"] == k for c in cards))
    cats = "".join(f'<label><input type="checkbox" class="ccf" data-g="cat" value="{k}"> {E(v.replace(" credit cards", "").replace(" cards", ""))}</label>' for k, v in CAT_LABEL.items() if any(k in c["cats"] for c in cards))
    fees = "".join(f'<label><input type="checkbox" class="ccf" data-g="fee" value="{v}"> {l}</label>' for v, l in [("0-0", "Lifetime free"), ("1-500", "Up to ₹500"), ("501-1000", "₹501 – ₹1,000"), ("1001-99999", "Above ₹1,000")])
    side = f'''<aside class="ccf-side" aria-label="Filters">
            <div class="ccf-head"><h3>Filters</h3><span><button type="button" class="link-btn ccf-clear">Clear all</button> <button type="button" class="btn btn-ghost-dark btn-sm ccf-toggle" aria-expanded="false">Show filters</button></span></div>
            <fieldset><legend>Banks</legend>{iss}</fieldset>
            <fieldset><legend>Categories</legend><p class="small-note">Max. 3 selections</p>{cats}</fieldset>
            <fieldset><legend>Annual fee</legend>{fees}</fieldset>
          </aside>'''
    return f'''      <section class="section cc-explorer" id="card-finder">
        <div class="wrap">
          <div class="ms-head"><h2>{title}</h2>
            <p>{sub or "Compare fees, key benefits and lounge access across popular Indian credit cards. Each card shows where the details came from and when we checked them."}</p></div>
          <div class="ccf-grid">
            {side}
            <div>
              <div class="ccf-bar"><span class="cc-count" id="cc-count">{len(cards)} cards</span><label>Sort by <select id="cc-sort"><option value="">Default order</option><option value="annual">Lowest annual fee</option><option value="joining">Lowest joining fee</option></select></label></div>
              <div class="cc-grid cc-list" id="cc-grid">{"".join(tile(c) for c in cards)}</div>
              <p class="cc-empty small-note" hidden>No cards match these filters. <button type="button" class="link-btn ccf-clear">Clear filters</button></p>
            </div>
          </div>
          <div class="cc-cmpbar" id="cc-cmpbar" hidden><span id="cc-cmp-n"></span><a class="btn btn-accent" id="cc-cmp-go" href="/credit-cards/compare/">Compare now</a><button type="button" class="link-btn ccf-uncmp">Clear</button></div>
          <p class="info-note" style="margin-top:1.2rem">Kakani Wealth does not issue, sell or arrange credit cards and earns nothing from them. Card terms change often; confirm fees, rewards, caps and eligibility on the issuer's website before you apply directly with the issuer. Fees shown are before 18% GST. The order is not a ranking.</p>
        </div>
      </section>
''' + GUIDE


GUIDE = '''      <section class="section ms-sec ms-alt" id="cc-how">
        <div class="wrap">
          <div class="ms-head"><h2>How to apply for a credit card</h2><p>Apply directly with the bank; it takes a few minutes online.</p></div>
          <ol class="st-row">
            <li class="st-item"><span class="st-n">1</span><h3>Shortlist 2–3 cards</h3><p>Filter by bank, category and fee, then compare them side by side.</p></li>
            <li class="st-item"><span class="st-n">2</span><h3>Check your credit health</h3><p>Most cards want a score of 750 or more. <a href="/credit-score/#score-check">Free self-check</a>.</p></li>
            <li class="st-item"><span class="st-n">3</span><h3>Apply on the bank's site</h3><p>Keep PAN, Aadhaar-linked mobile and income proof ready; complete video KYC if asked.</p></li>
            <li class="st-item"><span class="st-n">4</span><h3>Read the Key Fact Statement</h3><p>Check fees, interest, reward caps and waiver rules before you activate.</p></li>
          </ol>
        </div>
      </section>
      <section class="section ms-sec" id="cc-choose">
        <div class="wrap">
          <div class="ms-head"><h2>How we chose these cards, and how you should</h2></div>
          <div class="fx-grid">
            <article class="fx-card"><span class="fx-ic" aria-hidden="true">💰</span><h3>Value across categories</h3><p>Where you actually spend: online, groceries, fuel, travel or bills. Match the card's best rates to your top two categories.</p></article>
            <article class="fx-card"><span class="fx-ic" aria-hidden="true">📏</span><h3>Reward rates and caps</h3><p>A 5% rate with a ₹500 monthly cap is worth less than it looks. Check caps and excluded categories such as rent, wallet loads and fuel.</p></article>
            <article class="fx-card"><span class="fx-ic" aria-hidden="true">🤝</span><h3>Co-brand benefits</h3><p>Partner cards (Amazon, Flipkart, Airtel, Tata Neu) pay most on that partner. Pick one only if you use the partner often.</p></article>
            <article class="fx-card"><span class="fx-ic" aria-hidden="true">⚖️</span><h3>Fees versus benefits</h3><p>Add up a year of likely rewards and subtract the fee you will really pay after any spend-based waiver.</p></article>
          </div>
        </div>
      </section>
'''


def browse_blocks():
    cats = "".join(f'<a class="cc-chip" href="/credit-cards/{k}/">{E(v)}<small>{(str(n) + " cards") if (n := sum(k in c["cats"] for c in CARDS)) else "Guide"}</small></a>' for k, v in CAT_LABEL.items())
    iss = "".join(f'<a class="cc-chip" href="/credit-cards/issuer/{k}/">{E(v)}<small>{sum(c["issuer"] == k for c in CARDS)} cards</small></a>' for k, v in ISSUERS.items())
    return f'''      <section class="section alt">
        <div class="wrap">
          <div class="cc-browse"><div><h2 class="sub-h">Browse by category</h2><div class="cc-chips">{cats}</div></div>
            <div><h2 class="sub-h">Browse by issuer</h2><div class="cc-chips">{iss}</div></div></div>
          <p style="margin-top:1rem"><a class="btn btn-primary" href="/credit-cards/compare/">Compare cards side by side</a></p>
        </div>
      </section>
'''


def card_page(c):
    rows = [("Issuer", ISSUERS[c["issuer"]]), ("Network", c["network"]), ("Joining fee", inr(c["joining"]) + ("" if c["joining"] == 0 else " + GST")),
            ("Annual fee", inr(c["annual"]) + ("" if c["annual"] == 0 else " + GST")), ("Fee waiver", c["waiver"]), ("Lounge access", c["lounge"]), ("May suit", c["best_for"])]
    tbl = "".join(f"<tr><th>{a}</th><td>{E(b)}</td></tr>" for a, b in rows)
    ben = "".join(f"<li>{E(b)}</li>" for b in c["benefits"])
    src = f'<a href="{E(c["url"])}" rel="noopener nofollow" target="_blank">{E(c["source"])}</a>' if c["url"] else E(c["source"])
    similar = [x for x in CARDS if x is not c and set(x["cats"]) & set(c["cats"])][:3]
    sim = "".join(tile(x) for x in similar)
    cats = " · ".join(f'<a href="/credit-cards/{k}/">{CAT_LABEL[k]}</a>' for k in c["cats"])
    main = f'''    <main>
{M.hero("Credit Cards", c["name"], c["headline"] + ".", [("Credit Cards", "/credit-cards/"), (ISSUERS[c["issuer"]], f"/credit-cards/issuer/{c['issuer']}/"), (c["name"], None)], "#details", "See fees and benefits")}
      <section class="section" id="details">
        <div class="wrap cc-detail">
          <div>{art(c, True)}<p class="cc-src cc-stale-check" data-checked="{c["checked"]}">Source: {src}. Checked {c["checked"]}.{"" if c["verified"] else " Not verified on the issuer's own website."}</p>
            <p class="cc-cats">Categories: {cats}</p></div>
          <div>
            <h2>Fees and key facts</h2>
            <div class="table-wrap"><table class="mk-table legal-ids"><tbody>{tbl}</tbody></table></div>
            <h2 class="sub-h">Benefits and conditions</h2>
            <ul class="checks">{ben}</ul>
            <p class="info-note">This is general information, not a recommendation. Rewards usually have caps, exclusions and redemption rules, and banks revise them often. Read the card's Most Important Terms and Conditions (MITC) and Key Fact Statement on the issuer's website, and apply directly with {E(ISSUERS[c["issuer"]])}. Paying only the minimum due attracts interest of roughly 40% a year or more on most cards.</p>
            <p><a class="btn btn-primary" href="/credit-cards/compare/?cards={c["slug"]}">Compare with other cards</a>{f' <a class="text-link" href="{E(c["url"])}" rel="noopener nofollow" target="_blank">Issuer page →</a>' if c["url"] else ""}</p>
          </div>
        </div>
      </section>
      {f'<section class="section alt"><div class="wrap"><h2 class="sub-h">Similar cards</h2><div class="cc-grid">{sim}</div></div></section>' if sim else ""}
{B.disclaimer()}
    </main>'''
    B.write(f"credit-cards/cards/{c['slug']}/index.html", B.page(f"{c['name'].replace(' Credit Card', '')}: Fees, Benefits, Lounge | {B.SITE}",
            f"{c['name']}: {fee_line(c)}. {c['headline']}. Source and check date shown; information only.", main))


def issuer_page(k, name):
    cards = [c for c in CARDS if c["issuer"] == k]
    main = f'''    <main>
{M.hero("Credit Cards", f"{name} credit cards", f"Fees, key benefits and lounge access for {len(cards)} {name} credit card{'s' if len(cards) > 1 else ''}, with sources and check dates.", [("Credit Cards", "/credit-cards/"), (name, None)], "#card-finder", "See cards")}
{explorer(cards, f"{name} cards", None, False)}
{browse_blocks()}
{B.disclaimer()}
    </main>'''
    B.write(f"credit-cards/issuer/{k}/index.html", B.page(f"{name} Credit Cards: Fees and Benefits Compared | {B.SITE}",
            f"{name} credit cards compared: joining and annual fees, waivers, key benefits and lounge access, with sources. Information only.", main))


def compare_page():
    data = json.dumps([{k: c[k] for k in ("slug", "name", "issuer", "network", "joining", "annual", "waiver", "headline", "lounge", "best_for", "checked", "verified", "source")} | {"issuerName": ISSUERS[c["issuer"]]} for c in CARDS], ensure_ascii=False).replace("</", "<\\/")
    opts = "".join(f'<option value="{c["slug"]}">{E(c["name"])}</option>' for c in CARDS)
    sel = "".join(f'<label>Card {i}<select class="cmp-sel" data-i="{i}"><option value="">Choose a card</option>{opts}</select></label>' for i in (1, 2, 3))
    main = f'''    <main>
{M.hero("Credit Cards", "Compare credit cards side by side", "Pick up to three cards to compare fees, waivers, benefits and lounge access.", [("Credit Cards", "/credit-cards/"), ("Compare", None)], "#compare", "Start comparing")}
      <section class="section" id="compare">
        <div class="wrap">
          <div class="cmp-pick">{sel}</div>
          <div class="table-wrap"><table class="mk-table cmp-table" id="cmp-table"><tbody></tbody></table></div>
          <p class="info-note" style="margin-top:1rem">Information only. Fees are before GST. Confirm current terms on each issuer's website before applying directly with the issuer.</p>
        </div>
        <script type="application/json" id="cc-data">{data}</script>
      </section>
{B.disclaimer()}
    </main>'''
    B.write("credit-cards/compare/index.html", B.page(f"Compare Credit Cards: Fees and Benefits Side by Side | {B.SITE}",
            "Compare up to three Indian credit cards on joining and annual fees, waivers, key benefits and lounge access. Information only.", main))


def enhance(rel, html):
    """Add the explorer to the credit card hub and matching cards to each category page."""
    if rel == "credit-cards/index.html" and 'id="card-finder"' not in html:
        i = html.find("<main"); j = html.find("</section>", i) + len("</section>")
        return html[:j] + "\n" + explorer() + browse_blocks() + html[j:]
    for k in CAT_LABEL:
        if rel == f"credit-cards/{k}/index.html" and 'id="card-finder"' not in html:
            cards = [c for c in CARDS if k in c["cats"]]
            if not cards:
                return html
            block = explorer(cards, f"{CAT_LABEL[k]} cards to compare", f"Popular {CAT_LABEL[k].lower()} cards, with fees and sources. Order does not imply a ranking.", False)
            return html.replace('      <section class="regulatory">', block + '      <section class="regulatory">', 1)
    return html


def build_all():
    for c in CARDS:
        card_page(c)
    for k, v in ISSUERS.items():
        issuer_page(k, v)
    compare_page()
