"""Mutual fund explorer: live NAVs and trailing returns of Regular-plan Growth options, fetched in the browser from
mfapi.in (which republishes AMFI NAVs). A curated list of widely held funds per category plus search for any fund.
No rankings or recommendations: the visitor chooses the sort."""
import build as B
import market as M

# scheme code (Regular plan, Growth), our category label. Codes checked against mfapi.in on 16 Dec 2026.
FUNDS = [
    (108466, "Large cap"), (106235, "Large cap"), (103504, "Large cap"), (102000, "Large cap"), (112277, "Large cap"),
    (122640, "Flexi cap"), (101762, "Flexi cap"), (112090, "Flexi cap"), (100669, "Flexi cap"),
    (100349, "Large & mid cap"), (147701, "Large & mid cap"),
    (105758, "Mid cap"), (100377, "Mid cap"),
    (113177, "Small cap"), (125494, "Small cap"), (130502, "Small cap"), (125350, "Small cap"), (100177, "Small cap"),
    (135784, "ELSS"), (105628, "ELSS"), (100175, "ELSS"),
    (104685, "Hybrid"), (100119, "Hybrid"),
    (113070, "Debt"), (103178, "Debt"), (113047, "Debt"),
    (100822, "Index"), (101525, "Index"),
]
CATS = ["Large cap", "Flexi cap", "Large & mid cap", "Mid cap", "Small cap", "ELSS", "Hybrid", "Debt", "Index"]
PAGE_CAT = {"mutual-funds/equity-mutual-funds/index.html": "", "mutual-funds/large-cap-funds/index.html": "Large cap", "mutual-funds/mid-cap-funds/index.html": "Mid cap",
            "mutual-funds/small-cap-funds/index.html": "Small cap", "mutual-funds/debt-mutual-funds/index.html": "Debt", "mutual-funds/hybrid-mutual-funds/index.html": "Hybrid",
            "mutual-funds/index-funds-etfs/index.html": "Index", "services/elss-tax-saving/index.html": "ELSS", "mutual-funds/index.html": "", "services/mutual-funds/index.html": "",
            "services/sip-investment/index.html": "", "mutual-funds/daily-sip/index.html": "", "mutual-funds/how-to-choose-sip-funds/index.html": ""}

SIDE = [("Funds by type", [("/mutual-funds/equity-mutual-funds/", "Equity mutual funds"), ("/mutual-funds/debt-mutual-funds/", "Debt mutual funds"), ("/mutual-funds/hybrid-mutual-funds/", "Hybrid mutual funds"), ("/services/elss-tax-saving/", "ELSS tax saver funds"), ("/mutual-funds/index-funds-etfs/", "Index funds and ETFs")]),
        ("Funds by size", [("/mutual-funds/large-cap-funds/", "Large cap funds"), ("/mutual-funds/mid-cap-funds/", "Mid cap funds"), ("/mutual-funds/small-cap-funds/", "Small cap funds")]),
        ("Learn", [("/mutual-funds/#pl-overview", "What is NAV"), ("/services/sip-investment/", "What is SIP"), ("/mutual-funds/daily-sip/", "Daily SIP"), ("/calculators/swp-calculator/", "What is SWP"), ("/mutual-funds/how-to-choose-sip-funds/", "How to choose a fund"), ("/calculators/sip-calculator/", "SIP calculator")])]


def block(cat="", full=False):
    chips = "".join(f'<button type="button" class="mfx-chip{" is-on" if c == cat else ""}" data-cat="{c}">{c}</button>' for c in [""] + CATS).replace('data-cat="">', 'data-cat="">All')
    side = "".join(f'<div class="mfx-box"><h3>{h}</h3>' + "".join(f'<a href="{u}">{t}<span aria-hidden="true">↗</span></a>' for u, t in links) + "</div>" for h, links in SIDE)
    codes = ",".join(f"{c}:{k}" for c, k in FUNDS)
    return f'''      <section class="section mfx-sec" id="mf-explorer">
        <div class="wrap mfx-grid">
          <div class="mfx-main">
            <h2>Explore mutual funds</h2>
            <p class="small-note">Live NAVs and trailing returns of the Regular plan, Growth option. Pick a category, sort, search any fund, and add up to 3 to compare.</p>
            <div class="mfx-tools">
              <label class="mfx-search"><span class="sr-only">Search mutual funds</span><input type="search" id="mfx-q" placeholder="Search any fund or AMC, e.g. Parag Parikh" autocomplete="off"></label>
              <label class="mfx-sort"><span class="sr-only">Sort by</span><select id="mfx-sort"><option value="">Sort by</option><option value="r1">1Y return: high to low</option><option value="r3">3Y return: high to low</option><option value="r5">5Y return: high to low</option><option value="name">Name A–Z</option></select></label>
            </div>
            <div class="mfx-chips" role="group" aria-label="Category">{chips}</div>
            <div id="mfx-results" class="mfx-list" hidden></div>
            <p class="mfx-count small-note" aria-live="polite">Loading live NAVs…</p>
            <div id="mfx-list" class="mfx-list" data-funds="{codes}" data-cat="{cat}"></div>
            <div class="hp-tray mfx-tray" hidden><div class="hp-tray-items"></div><button type="button" class="btn btn-accent mfx-go">Compare</button><button type="button" class="link-btn mfx-clear">Clear</button></div>
            <div class="hp-modal mfx-modal" hidden role="dialog" aria-modal="true" aria-label="Compare funds"><div class="hp-modal-box"><div class="hp-modal-head"><h3>Compare funds</h3><button type="button" class="link-btn mfx-close">Close ✕</button></div><div class="mfx-cmp"></div></div></div>
            <p class="small-note">Mutual fund investments are subject to market risks; read all scheme-related documents carefully. Past performance may or may not be sustained in future. Returns are computed from AMFI NAVs published through mfapi.in: 1-year is absolute, 3- and 5-year are annualised (CAGR), before tax and exit load. The list shows widely held funds in each category, not recommendations or a ranking. Kakani Wealth is an AMFI-registered mutual fund distributor (ARN-373766) and earns trail commission on Regular plans; Direct plans of the same schemes have lower expense ratios.</p>
            <div class="data-src" id="data-sources"><h3>Data sources</h3><table class="mk-table"><tbody>
              <tr><th>NAV (net asset value)</th><td>Published daily by each fund house and compiled by <a href="https://www.amfiindia.com/net-asset-value" target="_blank" rel="noopener noreferrer">AMFI (Association of Mutual Funds in India)</a>. AMFI updates NAVs every business day, usually by 11 pm.</td></tr>
              <tr><th>How we fetch it</th><td>Live in your browser from <a href="https://www.mfapi.in/" target="_blank" rel="noopener noreferrer">mfapi.in</a>, a free public service that republishes AMFI's NAV history. It is not run by or affiliated with AMFI or Kakani Wealth.</td></tr>
              <tr><th>Fund name, house, category, scheme code</th><td>AMFI scheme master, via mfapi.in (AMFI scheme codes, Regular plan, Growth option).</td></tr>
              <tr><th>1Y, 3Y, 5Y returns, 52-week high</th><td>Calculated by Kakani Wealth from the NAV history: 1-year absolute, 3- and 5-year annualised (CAGR), before tax and exit load. Dividends are not added back for IDCW options.</td></tr>
              <tr><th>Funds listed per category</th><td>Chosen by Kakani Wealth as widely held funds; not a ranking or recommendation. Codes checked 16 Dec 2026.</td></tr>
              <tr><th>Expense ratio, portfolio, risk</th><td>Not shown here. See the fund's factsheet, Scheme Information Document and riskometer on the AMC's website or <a href="https://www.amfiindia.com/" target="_blank" rel="noopener noreferrer">amfiindia.com</a>.</td></tr>
            </tbody></table><p class="small-note">If a NAV looks wrong or out of date, the AMC's own website and AMFI are the official sources. Tell us and we'll check: <a href="https://wa.me/918618302179">WhatsApp</a>.</p></div>
          </div>
          <aside class="mfx-side">{side}</aside>
        </div>
      </section>
      <script src="/assets/mfx.js?v={B._v("assets/mfx.js")}" defer></script>
'''


def enhance(rel, html):
    if rel not in PAGE_CAT or 'id="mf-explorer"' in html:
        return html
    i = html.find("<main"); j = html.find("</section>", i) + len("</section>")
    return html[:j] + "\n" + block(PAGE_CAT[rel]) + html[j:]


def build_all():
    main = f'''    <main>
{M.hero("Mutual funds", "Mutual fund explorer", "Live NAVs and 1, 3 and 5-year returns for widely held funds across categories, plus search across every scheme. Compare up to three funds side by side, then start a SIP or lump sum with us.", [("Mutual funds", "/mutual-funds/"), ("Explorer", None)], "#mf-explorer", "Explore funds")}
{block("")}
{B.disclaimer()}
    </main>'''
    B.write("mutual-funds/explore/index.html", B.page("Mutual Fund Explorer: Live NAV, 1Y 3Y 5Y Returns, Compare Funds | Kakani Wealth",
            "Explore large, mid, small cap, flexi cap, ELSS, hybrid, debt and index funds with live NAVs and trailing returns. Search any scheme and compare up to three funds.", main))
