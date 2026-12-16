"""Sortable comparison tables with checkbox filters and side-by-side compare.
Personal loans: published rate ranges. Insurers: IRDAI FY2024-25 claims data. No offers, no rankings, no 'apply' links."""
import html as H

import build as B
import market as M
import data_compare as D

E = lambda t: H.escape(str(t), quote=True)


def emi(p, r, n):
    r = r / 1200
    return p * r * (1 + r) ** n / ((1 + r) ** n - 1)


def table(tid, cols, rows, filters, sorts, note, src_note):
    """cols: [(key, label, numeric)], rows: [dict with keys + _name + _src + _url + _checked + _cats(list)], filters: [(group label, [(value, label)])]"""
    fhtml = "".join(f'<fieldset class="cmp-fs"><legend>{E(g)}</legend>' + "".join(
        f'<label><input type="checkbox" class="cmp-f" data-g="{E(g)}" value="{E(v)}"> {E(l)}</label>' for v, l in opts) + "</fieldset>" for g, opts in filters)
    shtml = "".join(f'<label><input type="checkbox" class="cmp-s" value="{E(k)}" data-dir="{d}"> {E(l)}</label>' for k, l, d in sorts)
    head = "<th>Compare</th>" + "".join(f'<th><button type="button" class="cmp-th" data-k="{E(k)}" data-num="{1 if n else 0}">{E(l)} <span aria-hidden="true">↕</span></button></th>' for k, l, n in cols) + "<th>Source</th>"
    body = []
    for r in rows:
        attrs = " ".join(f'data-{E(k)}="{E(r.get(k + "_v", r.get(k, "")) if r.get(k + "_v", r.get(k)) is not None else "")}"' for k, _, _ in cols)
        cells = "".join(f"<td>{r.get(k + '_html', E(r.get(k))) if r.get(k) is not None else '–'}</td>" for k, _, _ in cols)
        src = f'<a href="{E(r["_url"])}" target="_blank" rel="noopener nofollow">{E(r["_src"])}</a>' if r.get("_url") else E(r["_src"])
        body.append(f'<tr data-name="{E(r["_name"])}" data-cats="{E("|".join(r["_cats"]))}" {attrs}><td><input type="checkbox" class="cmp-pick" aria-label="Compare {E(r["_name"])}"></td>{cells}'
                    f'<td class="small-note">{src}<br>checked {E(r["_checked"])}{"" if r.get("_verified") else "<br><i>secondary source</i>"}</td></tr>')
    return f'''<div class="cmp-wrap" id="{tid}">
            <div class="cmp-controls">{fhtml}<fieldset class="cmp-fs"><legend>Sort by</legend>{shtml}</fieldset></div>
            <p class="cmp-count small-note" aria-live="polite"></p>
            <div class="cmp-bar" hidden><span class="cmp-bar-n"></span><button type="button" class="btn btn-accent btn-sm cmp-go">Compare side by side</button><button type="button" class="link-btn cmp-clear">Clear</button></div>
            <div class="cmp-side" hidden></div>
            <div class="table-wrap"><table class="mk-table cmp-table"><thead><tr>{head}</tr></thead><tbody>{"".join(body)}</tbody></table></div>
            <p class="small-note">{note}</p><p class="small-note">{src_note}</p>
          </div>'''


def personal_loans():
    rows = []
    for name, typ, lo, hi, fee, fee5, amt, ten, (src, url, chk), _ in D.PERSONAL_LOANS:
        e = round(emi(500000, lo, 60))
        rows.append({"_name": name, "_src": src, "_url": url, "_checked": chk, "_verified": False,
                     "_cats": [typ] + (["upto20"] if lo <= 10 else []) + (["big"] if (amt or 0) >= 40 else []) + (["lowfee"] if fee5 <= 7500 else []),
                     "lender": name, "lender_html": f"<b>{E(name)}</b><br><span class='small-note'>{E(typ)}</span>",
                     "rate": lo, "rate_html": f"<b>{lo:.2f}%</b>" + (f" – {hi:.2f}%" if hi else " onwards"),
                     "emi": e, "emi_html": f"₹{e:,}",
                     "fee": fee5, "fee_html": E(fee),
                     "amount": amt, "amount_html": (f"Up to ₹{amt} lakh" if amt < 100 else "Up to ₹1 crore") if amt else None,
                     "tenure": ten, "tenure_html": f"Up to {ten} months" if ten else None})
    cols = [("lender", "Lender", False), ("rate", "Interest rate (p.a.)", True), ("emi", "EMI on ₹5 lakh, 5 yrs*", True), ("fee", "Processing fee", True),
            ("amount", "Max loan", True), ("tenure", "Max tenure", True)]
    filters = [("Lender type", [("Public sector bank", "Public sector banks"), ("Private bank", "Private banks"), ("NBFC", "NBFCs")]),
               ("Features", [("upto20", "Starting rate 10% or lower"), ("lowfee", "Fee ₹7,500 or less on ₹5 lakh"), ("big", "Loans of ₹40 lakh or more")])]
    sorts = [("rate", "Lowest interest rate", "asc"), ("fee", "Lowest processing fee", "asc"), ("amount", "Highest loan amount", "desc"), ("tenure", "Longest tenure", "desc")]
    return table("cmp-pl", cols, rows, filters, sorts,
                 "*EMI at the lender's starting rate. " + D.PL_NOTE + " Kakani Wealth is not a lender or loan agent and has no tie-ups with these lenders.",
                 "Sources: each lender's published ranges as reported by the comparison sites named in each row. Verify on the lender's website before applying.")


def health():
    rows = [{"_name": n, "_src": "IRDAI FY2024-25", "_url": D.IRDAI_URL, "_checked": D.CHECKED_INS, "_verified": True,
             "_cats": (["csr95"] if c >= 95 else []) + (["icr6080"] if 60 <= i <= 80 else []),
             "insurer": n, "insurer_html": f"<b>{E(n)}</b><br><span class='small-note'>Standalone health insurer</span>",
             "csr": c, "csr_html": f"<b>{c:.2f}%</b>", "icr": i, "icr_html": f"{i:.2f}%",
             "compl": comp, "compl_html": f"{comp:,}" if comp else None} for n, c, i, comp in D.HEALTH]
    return table("cmp-health", [("insurer", "Insurer", False), ("csr", "Claims paid (by number)", True), ("icr", "Incurred claims ratio", True), ("compl", "Complaints to Ombudsman (2024-25)", True)],
                 rows, [("Filters", [("csr95", "Claims paid 95% or more"), ("icr6080", "Claims ratio 60–80%")])],
                 [("csr", "Highest claims paid", "desc"), ("icr", "Highest claims ratio", "desc"), ("compl", "Fewest complaints", "asc")],
                 "Claims paid = share of claims decided in FY2024-25 that were paid. Incurred claims ratio = claims incurred ÷ premium earned; very low can mean strict claims, very high (over 100%) can strain the insurer. Complaint counts are totals, not adjusted for size. Premiums depend on your age, city and cover, so they are not shown.",
                 "Sources: IRDAI Handbook on Indian Insurance Statistics 2024-25 and IRDAI Annual Report 2024-25 (Statement 10); Council for Insurance Ombudsmen annual report 2024-25 for complaints. General insurers that also sell health cover are in the general insurer table.")


def life():
    rows = [{"_name": n, "_src": "IRDAI FY2024-25", "_url": D.IRDAI_URL, "_checked": D.CHECKED_INS, "_verified": True,
             "_cats": (["n99"] if c >= 99 else []) + (["a98"] if a >= 98 else []) + (["big"] if k >= 5000 else []),
             "insurer": n, "insurer_html": f"<b>{E(n)}</b>", "csr": c, "csr_html": f"<b>{c:.2f}%</b>", "amt": a, "amt_html": f"{a:.2f}%", "cnt": k, "cnt_html": f"{k:,}"} for n, c, a, k in D.LIFE]
    return table("cmp-life", [("insurer", "Life insurer", False), ("csr", "Death claims paid (by number)", True), ("amt", "Paid (by amount)", True), ("cnt", "Death claims in year", True)],
                 rows, [("Filters", [("n99", "99% or more by number"), ("a98", "98% or more by amount"), ("big", "5,000+ claims a year")])],
                 [("csr", "Highest by number", "desc"), ("amt", "Highest by amount", "desc"), ("cnt", "Most claims handled", "desc")],
                 "Individual death claims, FY2024-25. A ratio based on a few hundred claims is less reliable than one based on thousands; check the amount ratio too, since large claims are the ones most often investigated. Term premiums depend on your age, health and cover, so they are not shown.",
                 "Source: IRDAI Handbook on Indian Insurance Statistics 2024-25, Part I Table 15.")


def general():
    rows = [{"_name": n, "_src": "IRDAI FY2024-25", "_url": D.IRDAI_URL, "_checked": D.CHECKED_INS, "_verified": True,
             "_cats": (["psu"] if n in D.PSU_GEN else ["pvt"]) + (["p95"] if c >= 95 else []) + (["r3"] if r <= 3 else []),
             "insurer": n, "insurer_html": f"<b>{E(n)}</b><br><span class='small-note'>{'Public sector' if n in D.PSU_GEN else 'Private'}</span>",
             "csr": c, "csr_html": f"<b>{c:.2f}%</b>", "rep": r, "rep_html": f"{r:.2f}%", "cnt": k, "cnt_html": f"{k:,}"} for n, c, r, k in D.GENERAL]
    return table("cmp-gen", [("insurer", "General insurer", False), ("csr", "Claims paid (by number)", True), ("rep", "Claims rejected", True), ("cnt", "Claims decided", True)],
                 rows, [("Insurer type", [("psu", "Public sector"), ("pvt", "Private")]), ("Filters", [("p95", "Claims paid 95% or more"), ("r3", "Rejected 3% or less")])],
                 [("csr", "Highest claims paid", "desc"), ("rep", "Lowest rejection", "asc"), ("cnt", "Most claims handled", "desc")],
                 "All lines combined (motor, health, travel, home, commercial), FY2024-25. Claims not paid include rejected claims and those closed without payment. Motor and travel premiums depend on your vehicle or trip, so they are not shown.",
                 "Source: IRDAI Handbook on Indian Insurance Statistics 2024-25.")


def home_loans():
    rows = []
    for name, typ, lo, hi, fee, ten, (src, url, chk) in D.HOME_LOANS:
        e = round(emi(5000000, lo, 240))
        rows.append({"_name": name, "_src": src, "_url": url, "_checked": chk, "_verified": False,
                     "_cats": [typ] + (["lt76"] if lo < 7.6 else []) + (["cap"] if fee and "max" in fee else []),
                     "lender": name, "lender_html": f"<b>{E(name)}</b><br><span class='small-note'>{E(typ)}</span>",
                     "rate": lo, "rate_html": f"<b>{lo:.2f}%</b> – {hi:.2f}%",
                     "emi": e, "emi_html": f"₹{e:,}", "per": round(emi(100000, lo, 240)), "per_html": f"₹{round(emi(100000, lo, 240)):,}",
                     "fee": fee, "fee_html": E(fee) if fee else "Check with lender",
                     "tenure": ten, "tenure_html": f"Up to {ten} years" if ten else None})
    return table("cmp-hl", [("lender", "Lender", False), ("rate", "Interest rate (p.a.)", True), ("emi", "EMI on ₹50 lakh, 20 yrs*", True), ("per", "EMI per ₹1 lakh*", True), ("fee", "Processing fee", False), ("tenure", "Max tenure", True)],
                 rows, [("Lender type", [("Public sector bank", "Public sector banks"), ("Private bank", "Private banks"), ("Housing finance company", "Housing finance companies")]),
                        ("Features", [("lt76", "Starting rate below 7.6%"), ("cap", "Processing fee capped in rupees")])],
                 [("rate", "Lowest interest rate", "asc"), ("emi", "Lowest EMI", "asc"), ("tenure", "Longest tenure", "desc")],
                 "*EMI at the lender's starting rate. " + D.HL_NOTE + " Kakani Wealth is not a lender or loan agent and has no tie-ups with these lenders.",
                 "Sources: lenders' published ranges as reported by the comparison sites named in each row. Verify on the lender's website before applying.")


def biz_loans():
    rows = []
    for name, typ, lo, hi, amt, (src, url, chk) in D.BIZ_LOANS:
        e = round(emi(1000000, lo, 36))
        rows.append({"_name": name, "_src": src, "_url": url, "_checked": chk, "_verified": False,
                     "_cats": [typ] + (["lt12"] if lo < 12 else []) + (["big"] if (amt or 0) >= 100 else []),
                     "lender": name, "lender_html": f"<b>{E(name)}</b><br><span class='small-note'>{E(typ)}</span>",
                     "rate": lo, "rate_html": f"<b>{lo:.2f}%</b>" + (f" – {hi:.2f}%" if hi else " onwards"),
                     "emi": e, "emi_html": f"₹{e:,}",
                     "amount": amt, "amount_html": (f"Up to ₹{amt} lakh" if amt < 100 else f"Up to ₹{amt/100:g} crore") if amt else None})
    return table("cmp-bl", [("lender", "Lender", False), ("rate", "Interest rate (p.a.)", True), ("emi", "EMI on ₹10 lakh, 3 yrs*", True), ("amount", "Max loan (collateral-free)", True)],
                 rows, [("Lender type", [("Private bank", "Banks"), ("NBFC", "NBFCs")]), ("Features", [("lt12", "Starting rate below 12%"), ("big", "₹1 crore or more")])],
                 [("rate", "Lowest interest rate", "asc"), ("amount", "Highest loan amount", "desc")],
                 "*EMI at the lender's starting rate. " + D.BL_NOTE + " Kakani Wealth is not a lender or loan agent and has no tie-ups with these lenders. Government-backed options: <a href='/loans/mudra-loan/'>Mudra</a>, <a href='/loans/cgtmse-loan/'>CGTMSE</a>, <a href='/loans/pmegp-loan/'>PMEGP</a>.",
                 "Source: lender websites as read by the tracker named in each row. Verify on the lender's website before applying.")


def section(sid, eyebrow, h, lede, body):
    return f'''      <section class="section cmp-sec" id="{sid}">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">{eyebrow}</p><h2>{h}</h2><p class="lede">{lede}</p></div>
          {body}
        </div>
      </section>
'''


def enhance(rel, html):
    blocks = {
        "loans/personal-loan/index.html": lambda: section("pl-compare", "Compare lenders", "Personal loan interest rates compared", "13 banks and NBFCs: published rate ranges, processing fees, maximum amounts and tenures. Tick filters, sort, and pick lenders to compare side by side.", personal_loans()),
        "insurance/health-insurance/index.html": lambda: section("ins-compare", "Compare insurers", "Health insurers compared on claims", "Standalone health insurers on IRDAI's FY2024-25 claims data. Tick filters, sort and compare.", health()),
        "insurance/term-insurance/index.html": lambda: section("ins-compare", "Compare insurers", "Life insurers compared on death claims", "All 22 life insurers on IRDAI's FY2024-25 individual death claims data.", life()),
        "insurance/life-insurance/index.html": lambda: section("ins-compare", "Compare insurers", "Life insurers compared on death claims", "All 22 life insurers on IRDAI's FY2024-25 individual death claims data.", life()),
    }
    hl = lambda: section("hl-compare", "Compare lenders", "Home loan interest rates compared", "9 banks and housing finance companies: published rate ranges, EMI on ₹50 lakh, fees and tenure. Filter, sort and compare side by side.", home_loans())
    bl = lambda: section("bl-compare", "Compare lenders", "Business loan interest rates compared", "Banks and NBFCs offering collateral-free business loans: published ranges, EMI and maximum amounts.", biz_loans())
    pl = blocks["loans/personal-loan/index.html"]
    blocks.update({"loans/home-loan/index.html": hl, "loans/home-loan-interest-rates/index.html": hl, "loans/home-loan-balance-transfer/index.html": hl,
                   "loans/business-loan/index.html": bl, "loans/business-loan-interest-rates/index.html": bl, "loans/msme-loan/index.html": bl,
                   "loans/personal-loan-interest-rates/index.html": pl, "loans/pre-approved-personal-loan/index.html": pl})
    for a in ("5", "10", "20", "30", "40", "50"):
        blocks[f"loans/{a}-lakh-personal-loan/index.html"] = pl
    for a in ("20-lakh", "40-lakh", "60-lakh", "1-crore", "2-crore", "5-crore"):
        blocks[f"loans/{a}-home-loan/index.html"] = hl
    for g in ("car-insurance", "two-wheeler-insurance", "travel-insurance", "home-insurance"):
        blocks[f"insurance/{g}/index.html"] = lambda: section("ins-compare", "Compare insurers", "General insurers compared on claims", "24 general insurers on IRDAI's FY2024-25 claims data (all lines).", general())
    f = blocks.get(rel)
    if not f or 'class="section cmp-sec"' in html:
        return html
    i = html.find("<main"); j = html.find("</section>", i) + len("</section>")
    return html[:j] + "\n" + f() + html[j:]


def build_all():
    main = f'''    <main>
{M.hero("Insurance", "Compare insurance companies", "Health, life and general insurers side by side on IRDAI's latest claims data. Filter with checkboxes, sort any column, and pick insurers to compare.", [("Insurance", "/insurance/"), ("Compare insurers", None)], "#cmp-tabs", "Start comparing")}
      <section class="section" id="cmp-tabs" style="padding-bottom:0">
        <div class="wrap"><nav class="pl-tabs" aria-label="Insurance type"><a class="pl-tab" href="#health">Health</a><a class="pl-tab" href="#life">Life and term</a><a class="pl-tab" href="#general">Car, bike, travel, home</a></nav></div>
      </section>
{section("health", "Health insurance", "Health insurers", "Standalone health insurers, FY2024-25.", health())}
{section("life", "Life and term insurance", "Life insurers", "Individual death claims, FY2024-25.", life())}
{section("general", "Motor, travel and home", "General insurers", "All lines combined, FY2024-25.", general())}
      <section class="section"><div class="wrap"><p class="info-note">Kakani Wealth is not an insurance company, agent, broker or web aggregator and does not sell or recommend policies. This page is information from IRDAI's published statistics. Buy directly from an insurer or an IRDAI-registered intermediary after reading the policy wording. Need help with a claim? <a href="/claims/">Claim help centre</a>.</p></div></section>
{B.disclaimer()}
    </main>'''
    B.write("insurance/compare-insurers/index.html", B.page("Compare Insurance Companies: Claims Data 2024-25 | Kakani Wealth",
            "Compare health, life and general insurers on IRDAI FY2024-25 claim settlement and claims ratios. Sortable table with checkbox filters and side-by-side compare.", main))
