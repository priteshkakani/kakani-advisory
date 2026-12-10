"""Investment, credit and local pillar guides. Facts checked 10 Dec 2026: small savings rates for Oct–Dec 2026 (PPF 7.1%,
SSY 8.2%, SCSS 8.2%, NSC 7.7%); equity LTCG 12.5% above ₹1.25 lakh and STCG 20% unchanged for FY 2026-27; NPS exit rules for
non-government subscribers (PFRDA amendment, Dec 2025); fortnightly credit bureau updates."""
from pillar import P

MFD = "Kakani Wealth (Pritesh Kakani trading as Kakani Financial Services) is an AMFI-Registered Mutual Fund Distributor, ARN-373766. We earn commission from fund houses on regular plans; direct plans have no distributor commission and a lower expense ratio. Mutual fund investments are subject to market risks; read all scheme-related documents carefully."
SS_NOTE = "Rates shown are for October–December 2026. The government reviews small savings rates every quarter; check the rate for January–March 2027 on the India Post or Ministry of Finance website."

# =========================================================================================== MUTUAL FUNDS
P("mutual-funds/index.html",
  title="Mutual Funds in India 2026: Types, SIP, Risk, Tax, How to Start | Kakani Wealth",
  desc="Mutual funds explained: equity, debt and hybrid categories, SIP vs lump sum, risk-o-meter, direct vs regular plans, costs, and capital gains tax for FY 2026-27.",
  h2="Mutual funds explained: how they work and how to choose",
  facts=[("Regulator", "SEBI"), ("Equity LTCG tax", "12.5% above ₹1.25 lakh (held > 12 months)"), ("Equity STCG tax", "20%"), ("ELSS lock-in", "3 years"), ("Minimum SIP", "Often ₹100–₹500")],
  related=[("SIP investment", "/services/sip-investment/"), ("Equity funds", "/mutual-funds/equity-mutual-funds/"), ("Debt funds", "/mutual-funds/debt-mutual-funds/"), ("Hybrid funds", "/mutual-funds/hybrid-mutual-funds/"),
           ("Index funds & ETFs", "/mutual-funds/index-funds-etfs/"), ("ELSS", "/services/elss-tax-saving/"), ("SIP calculator", "/calculators/sip-calculator/")],
  tabs=[
   ("Overview", """
A mutual fund pools money from many investors and invests it in shares, bonds, money market instruments or gold according to a stated objective. A professional fund manager runs the portfolio, and you own **units** whose value (the **NAV**) moves with the market.
Mutual funds in India are regulated by SEBI. Your money is held by an independent custodian, not by the fund house or the distributor, and every transaction goes straight from your bank account to the fund house.
## Why people use them
- Diversification with small amounts, even ₹100–₹500 a month
- Professional management and daily liquidity (except ELSS and close-ended schemes)
- Transparent: portfolios are published every month
- Tax-efficient compared with FDs for long holding periods in equity funds
"""),
   ("Types", """
| Category | Invests in | Risk | Suits time frames of |
| Large cap | Top 100 companies | Moderate–high | 5+ years |
| Flexi cap / multi cap | Companies of all sizes | High | 5–7+ years |
| Mid cap / small cap | 101st–250th / beyond | Very high | 7–10+ years |
| ELSS | Equity, 3-year lock-in | High | 3+ years (tax saving, old regime) |
| Index funds / ETFs | Copy an index at low cost | Market risk | 5+ years |
| Hybrid (balanced advantage, aggressive, equity savings) | Equity + debt | Moderate | 3–5 years |
| Debt (liquid, short duration, corporate bond, gilt) | Bonds, money market | Low–moderate | Days to 3 years |
| Arbitrage | Hedged equity positions | Low | 3–12 months |
| Gold / silver funds | Commodity ETFs | Moderate | Diversifier |
Every scheme shows a **risk-o-meter** from Low to Very High. Match it to your own risk profile; try our [risk profiler](/#risk-profiler).
"""),
   ("SIP vs lump sum", """
A **SIP** (systematic investment plan) invests a fixed amount every month. It builds discipline and averages your purchase cost across market ups and downs. A **lump sum** invests at once; it suits large amounts when you have a long horizon, often via an STP (systematic transfer) from a liquid fund over 6–12 months.
| | SIP | Lump sum / STP |
| Best for | Monthly income | Bonuses, sale proceeds, maturity amounts |
| Timing risk | Spread out | Concentrated (STP reduces it) |
| Discipline | Automatic | One decision |
## Step-up SIP
Raise the SIP by 5–10% every year as income grows. Over 20 years, the difference in final corpus is large. Try the [SIP calculator](/calculators/sip-calculator/).
"""),
   ("Costs", """
- **Expense ratio**: an annual percentage deducted from the fund's assets. Direct plans are cheaper than regular plans.
- **Direct vs regular**: regular plans include a distributor commission (this is how Kakani Wealth is paid). Direct plans have no commission; you research and manage on your own. See [how we are paid](/commission-disclosure/).
- **Exit load**: a small charge if you redeem early (commonly 1% within 1 year in equity funds).
- **Stamp duty**: 0.005% on purchases.
"""),
   ("Tax (FY 2026-27)", """
| Fund type | Holding period | Tax |
| Equity-oriented (65%+ equity) | Over 12 months | 12.5% on gains above ₹1.25 lakh a year |
| Equity-oriented | Up to 12 months | 20% |
| Debt funds bought on or after 1 April 2023 | Any | Added to income, taxed at slab rate |
| Other non-equity funds (gold, international, some hybrids) | Over 24 months | 12.5% (rules vary by fund type) |
| Dividends (IDCW) | — | Taxed at slab rate; TDS above the threshold |
- Budget 2026 left equity capital gains rates unchanged.
- ELSS investment qualifies for the Section 80C deduction (old regime only).
- Gains are calculated per unit on a first-in-first-out basis.
> Tax rules change. Consult a CA for your situation.
"""),
   ("How to start", """
1. Complete KYC once (PAN, Aadhaar, photo, bank details); it works across all fund houses.
2. Define goals: emergency fund, children's education, retirement, house.
3. Choose categories to match each goal's time frame and your risk profile.
4. Start SIPs by auto-debit (mandate) from your bank account.
5. Review once a year; rebalance when allocation drifts; don't stop SIPs in falling markets.
> """ + MFD + """
"""),
  ],
  faqs=[("Are mutual funds safe?", "Mutual funds are regulated by SEBI and assets are held by independent custodians, but returns are not guaranteed. Equity funds can fall sharply in the short term."),
        ("What is the minimum amount to invest?", "Many funds accept SIPs from ₹100–₹500 a month and lump sums from ₹500–₹5,000."),
        ("How are equity mutual funds taxed in 2026-27?", "Long-term gains (held over 12 months) above ₹1.25 lakh a year are taxed at 12.5%; short-term gains at 20%. Budget 2026 left these unchanged."),
        ("Direct or regular plan: which should I choose?", "Direct plans cost less because there is no distributor commission. Regular plans pay a distributor for help with selection, paperwork and reviews. Choose based on whether you will manage it yourself."),
        ("Can I stop a SIP anytime?", "Yes. SIPs can be paused or stopped without penalty; units already bought stay invested (ELSS units remain locked for 3 years).")])

# =========================================================================================== SIP
P("services/sip-investment/index.html",
  title="SIP Investment Guide 2026: How SIP Works, Step-Up, Returns, Tax | Kakani Wealth",
  desc="SIP explained: how systematic investment plans work, rupee cost averaging, step-up SIPs, how much to invest for goals, SIP mistakes to avoid and tax on SIP redemptions.",
  h2="SIP explained: building wealth one month at a time",
  facts=[("Start from", "₹100–₹500 a month"), ("Frequency", "Daily, weekly, monthly, quarterly"), ("Lock-in", "None (ELSS: 3 years per instalment)"), ("Stop / pause", "Anytime, no penalty")],
  related=[("SIP calculator", "/calculators/sip-calculator/"), ("Goal planner", "/calculators/goal-planner/"), ("How to choose SIP funds", "/mutual-funds/how-to-choose-sip-funds/"), ("Daily SIP", "/mutual-funds/daily-sip/"), ("Mutual funds", "/mutual-funds/")],
  tabs=[
   ("Overview", """
A SIP automatically invests a fixed amount in a mutual fund at regular intervals. When the market is down, your fixed amount buys more units; when it is up, fewer. Over time this **rupee cost averaging** smooths your average purchase price, and **compounding** does the heavy lifting.
| Monthly SIP | 10 years | 15 years | 20 years |
| ₹5,000 | ≈ ₹11.6 lakh | ≈ ₹25 lakh | ≈ ₹50 lakh |
| ₹10,000 | ≈ ₹23 lakh | ≈ ₹50 lakh | ≈ ₹1 crore |
(Illustration at an assumed 12% a year; actual returns vary and are not guaranteed.)
"""),
   ("How much to invest", """
1. Put a price on each goal in today's money (e.g. engineering degree ₹15 lakh).
2. Inflate it to the goal year (education costs often rise 8–10% a year).
3. Use the [goal planner](/calculators/goal-planner/) to find the monthly SIP needed.
4. Add a **step-up** of 5–10% a year to reach the goal sooner or with a smaller starting SIP.
## A simple split for a salaried family
- Emergency fund first: 6 months of expenses in a liquid fund or FD
- Long-term goals (7+ years): flexi cap / index funds
- Medium-term goals (3–5 years): hybrid or short-duration debt funds
"""),
   ("Mistakes to avoid", """
- Stopping SIPs when markets fall: that is when SIPs buy the most units.
- Owning 10–15 funds that overlap; 3–5 well-chosen funds are usually enough.
- Chasing last year's top performer.
- Using equity SIPs for money needed within 2–3 years.
- Forgetting to update nominees and KYC.
"""),
   ("Tax", """
Each SIP instalment is treated as a separate purchase. When you redeem, units bought first are sold first. For equity funds, units held over 12 months are long-term (12.5% above ₹1.25 lakh of gains a year); others are short-term (20%). For ELSS, each instalment is locked in for 3 years from its own date.
> """ + MFD + """
"""),
  ],
  faqs=[("Can I change my SIP amount?", "Yes. You can start a new SIP with a different amount or use a step-up option; existing SIPs can be stopped anytime."),
        ("What happens if a SIP instalment fails?", "The instalment is skipped. Most fund houses cancel a SIP after a few consecutive failures; banks may charge a bounce fee."),
        ("Is a daily SIP better than monthly?", "Over long periods the difference in returns is small; choose the frequency that matches your cash flow.")])

# =========================================================================================== FIXED DEPOSITS
P("fixed-deposits/index.html",
  title="Fixed Deposits 2026: FD Rates, Safety (DICGC), Tax, Senior Citizens | Kakani Wealth",
  desc="Fixed deposits explained: bank vs small finance bank vs corporate FDs, DICGC cover of ₹5 lakh, how FD rates move after the Dec 2026 repo hike, TDS and tax, laddering.",
  h2="Fixed deposits explained",
  facts=[("DICGC cover", "₹5 lakh per depositor per bank"), ("Repo rate", "6.00% (4 Dec 2026)"), ("Senior citizens", "Often 0.25–0.75% extra"), ("Interest tax", "Added to income (slab rate)")],
  related=[("Compare FD rates", "/fixed-deposits/compare-fd-rates/"), ("Senior citizen FDs", "/fixed-deposits/senior-citizen-fd/"), ("Corporate FDs", "/fixed-deposits/corporate-fd/"), ("Small finance bank FDs", "/fixed-deposits/small-finance-bank-fd/"),
           ("FD laddering", "/fixed-deposits/fd-laddering/"), ("DICGC insurance", "/fixed-deposits/dicgc-fd-insurance/"), ("Post Office deposits", "/fixed-deposits/post-office-fd/")],
  tabs=[
   ("Overview", """
A fixed deposit locks money for a chosen period at a rate fixed on the day you invest. It is simple, predictable and, at banks, insured by DICGC up to ₹5 lakh per depositor per bank (principal and interest combined).
The RBI raised the repo rate to 6.00% on 4 December 2026. Banks usually raise FD rates with a lag after repo hikes, so it can pay to keep some deposits short or ladder them rather than locking everything for 5 years at once.
"""),
   ("Types", """
| Type | Safety | Return | Note |
| Large bank FD | Very high, DICGC up to ₹5 lakh | Lower | Easy, branch support |
| Small finance bank FD | DICGC up to ₹5 lakh | Higher | Keep within ₹5 lakh per bank for full cover |
| Post Office Time Deposit | Government-backed | Notified quarterly | 1, 2, 3, 5 years |
| Corporate / NBFC FD | Not DICGC-insured; check credit rating | Higher | Credit risk; see our [corporate FD guide](/fixed-deposits/corporate-fd/) |
| Tax-saver FD | Bank | Bank rate | 5-year lock-in, 80C (old regime) |
| Recurring deposit | Bank | Similar to FD | Monthly savings |
"""),
   ("Tax & TDS", """
- FD interest is added to your income and taxed at your slab rate, whether paid out or reinvested.
- Banks deduct TDS when interest crosses the threshold in a year (₹50,000 for most people; ₹1 lakh for senior citizens, under the rules applicable from 1 April 2025). Submit Form 15G/15H if your total income is below the taxable limit.
- Senior citizens get a higher TDS threshold and, under the old regime, a deduction for interest income within limits.
"""),
   ("Strategies", """
## FD laddering
Split money into 4–5 FDs maturing in different years. Each year one matures, giving liquidity and the chance to reinvest at current rates.
## Keep DICGC limits in mind
Spread large deposits across banks so each stays within ₹5 lakh per depositor per bank, especially at small finance banks.
## FD or debt fund?
For investors in high tax slabs, debt funds and FDs are now taxed similarly at slab rate; FDs win on simplicity and certainty, debt funds on liquidity and potential rate gains when rates fall.
"""),
  ],
  faqs=[("Is my FD safe if a bank fails?", "Bank deposits are insured by DICGC up to ₹5 lakh per depositor per bank, including interest."),
        ("Will FD rates rise after the December 2026 repo hike?", "Banks often raise deposit rates after repo hikes, but timing and size vary by bank."),
        ("Are corporate FDs insured?", "No. Corporate and NBFC deposits are not covered by DICGC; check the credit rating and the company's track record.")])

# =========================================================================================== NPS
P("nps/index.html",
  title="NPS Guide 2026: New Exit Rules (80% Lump Sum), Tax, Tier I vs II | Kakani Wealth",
  desc="National Pension System explained with PFRDA's new exit rules: up to 80% lump sum for non-government subscribers, annuity, tax benefits under old and new regimes, and how to invest.",
  h2="NPS explained: low-cost retirement saving",
  facts=[("Regulator", "PFRDA"), ("Normal exit lump sum (non-govt)", "Up to 80% if corpus > ₹12 lakh"), ("Annuity (non-govt)", "Minimum 20%"), ("Defer till", "Age 85")],
  related=[("Pension plans", "/insurance/pension-plans/"), ("Retirement planner", "/calculators/retirement-calculator/"), ("Mutual funds", "/mutual-funds/")],
  tabs=[
   ("Overview", """
The National Pension System is a low-cost, market-linked retirement account regulated by PFRDA. You choose a pension fund manager and an asset mix across equity, corporate bonds and government securities, or let the 'auto' choice reduce equity as you age.
Tier I is the retirement account with withdrawal restrictions. Tier II is an optional, flexible savings account without the same tax benefits.
"""),
   ("Exit rules", """
PFRDA amended its exit and withdrawal rules for **non-government subscribers** (All Citizen and Corporate models) in December 2025:
| Exit type | Corpus | What you can take |
| Normal exit (60 / retirement / 15 years) | Up to ₹8 lakh | 100% lump sum (or systematic withdrawals) |
| Normal exit | ₹8–12 lakh | Up to ₹6 lakh lump sum; rest via systematic withdrawal or annuity |
| Normal exit | Above ₹12 lakh | Up to 80% lump sum, at least 20% annuity |
| Premature exit | Up to ₹5 lakh | 100% lump sum |
| Premature exit | Above ₹5 lakh | Up to 20% lump sum, at least 80% annuity |
| Death | Any | 100% to nominee |
- Annuity purchase or lump sum can be deferred up to age 85.
- Government employees continue under separate rules (60% lump sum cap).
- The minimum 5-year lock-in for premature exit was removed for non-government subscribers.
"""),
   ("Tax", """
| Benefit | Old regime | New regime |
| Own contribution, Section 80CCD(1) within ₹1.5 lakh | Yes | No |
| Extra ₹50,000, Section 80CCD(1B) | Yes | No |
| Employer contribution, Section 80CCD(2) | Up to 10% of salary | Up to 14% of salary |
| 60% of corpus at exit | Tax-free | Tax-free |
| Annuity income | Taxable | Taxable |
Tax treatment of the extra lump sum above 60% under the new rules should be confirmed with a CA. The Income-tax Act, 2025 carries corresponding provisions from tax year 2026-27.
"""),
   ("How to invest", """
1. Open an account online through eNPS or a point of presence (bank or authorised entity).
2. Choose active or auto choice and a pension fund.
3. Contribute any amount above the minimum; set up auto-debit.
4. Review allocation every few years.
> Kakani Wealth is not an NPS point of presence. This page is education; we can help you think through how NPS fits with mutual funds and PPF.
"""),
  ],
  faqs=[("How much can I withdraw from NPS at 60?", "Non-government subscribers with a corpus above ₹12 lakh can take up to 80% as lump sum and must use at least 20% for an annuity. Smaller corpuses have more flexible options."),
        ("Is NPS better than mutual funds?", "NPS is cheaper and gives extra tax benefits under the old regime, but money is locked until retirement. Mutual funds are flexible. Many people use both."),
        ("Can I get NPS tax benefits in the new regime?", "Only the employer contribution deduction (up to 14% of salary) is available under the new regime.")])

# =========================================================================================== BONDS
P("bonds/index.html",
  title="Bonds in India 2026: Types, Yields, Credit Ratings, Risks, Tax | Kakani Wealth",
  desc="Bonds explained: government securities, RBI floating rate bonds, corporate bonds and NCDs, tax-free and 54EC bonds, how yields and ratings work, and the key risks.",
  h2="Bonds explained",
  facts=[("RBI Floating Rate Bonds", "8.05% (Jul–Dec 2026)"), ("Rising rates", "Existing bond prices fall"), ("Key risk", "Credit (default) and interest-rate risk"), ("Our role", "Information and enquiry only")],
  related=[("Corporate bonds", "/bonds/corporate-bonds/"), ("Government bonds", "/bonds/government-bonds/"), ("Tax-free bonds", "/bonds/tax-free-bonds/"), ("54EC bonds", "/bonds/capital-gain-bonds/"), ("How to invest", "/bonds/how-to-invest-in-bonds/")],
  tabs=[
   ("Overview", """
A bond is a loan you give to a government or company. In return you receive interest (the coupon) and your principal back at maturity, if the issuer pays. Bonds suit investors who want predictable income and are willing to understand credit risk.
"""),
   ("Types", """
| Type | Issuer | Risk | Note |
| G-secs, T-bills, SDLs | Central / state government | Lowest credit risk | Buy via RBI Retail Direct |
| RBI Floating Rate Savings Bonds | Government of India | Lowest credit risk | Rate resets every 6 months (8.05% for Jul–Dec 2026); 7-year lock-in |
| Corporate bonds / NCDs | Companies, NBFCs | Depends on rating | Check rating, security and liquidity |
| Tax-free bonds | PSUs | Low | Only on secondary market now |
| 54EC capital gain bonds | REC, PFC, IRFC and others | Low | Save LTCG tax on property, 5-year lock-in |
"""),
   ("Yields & ratings", """
- **Yield to maturity (YTM)** is the return if you hold to maturity and every payment is made on time.
- **Interest-rate risk**: when rates rise (as after the December 2026 repo hike), existing bond prices fall; long-maturity bonds fall more.
- **Credit ratings** (AAA to D) from SEBI-registered agencies show default risk. A higher yield usually means higher risk.
- **Liquidity**: many corporate bonds trade rarely; you may not be able to sell before maturity at a fair price.
"""),
   ("Tax", """
- Interest is taxed at your slab rate (except tax-free bonds).
- Listed bonds held over 12 months: long-term gains at 12.5% without indexation; unlisted bonds and debt-like instruments follow different rules.
- 54EC bonds let you save long-term capital gains tax on land or buildings within limits.
"""),
   ("Checklist", """
1. Issuer and what it does
2. Credit rating and outlook, and whether the bond is secured
3. Yield compared with a government bond of similar maturity
4. Liquidity and how you would exit
5. Concentration: don't put a large share of savings in one issuer
> Kakani Wealth currently offers bonds on an information and enquiry basis only; no bond transaction partner is active. We never show live bond prices or inventory.
"""),
  ],
  faqs=[("Are bonds safer than FDs?", "Government bonds have very low credit risk. Corporate bonds can be riskier than bank FDs, which are DICGC-insured up to ₹5 lakh."),
        ("Why did my bond fund fall when rates rose?", "Bond prices move opposite to interest rates. When the RBI raises rates, existing bonds with lower coupons become less attractive and fall in price.")])

# =========================================================================================== PPF / SSY / SCSS (new pages)
P("investments/ppf/index.html", standalone=True, eyebrow="Small savings", h1="PPF (Public Provident Fund): interest rate, rules and tax",
  lede="7.1% a year for October–December 2026, tax-free under the old regime, 15-year lock-in with partial withdrawals and loans. Everything you need before opening or extending a PPF account.",
  crumbs=[("Investments", "/investments/"), ("PPF", None)], form="invest", interest="General Enquiry", form_h="Ask about PPF in your plan",
  title="PPF Interest Rate 2026 (7.1%), Rules, Withdrawal, Tax | Kakani Wealth",
  desc="PPF explained: 7.1% rate for Oct–Dec 2026, ₹500 to ₹1.5 lakh a year, 15-year tenure, extensions, partial withdrawal, loans, and tax-free (EEE) status.",
  h2="PPF explained",
  facts=[("Interest (Oct–Dec 2026)", "7.1% a year, compounded yearly"), ("Deposit", "₹500 to ₹1.5 lakh a year"), ("Tenure", "15 years, extendable in 5-year blocks"), ("Tax", "EEE under the old regime")],
  related=[("Sukanya Samriddhi", "/investments/sukanya-samriddhi-yojana/"), ("SCSS", "/investments/senior-citizen-savings-scheme/"), ("NPS", "/nps/"), ("Post Office deposits", "/fixed-deposits/post-office-fd/"), ("ELSS", "/services/elss-tax-saving/")],
  tabs=[
   ("Overview", """
The Public Provident Fund is a government-backed savings scheme available at post offices and authorised banks. It offers safety, a rate reviewed every quarter, and tax-free interest and maturity, making it a backbone of many families' long-term debt allocation.
The government kept the PPF rate at 7.1% for October–December 2026, unchanged for many consecutive quarters.
> """ + SS_NOTE + """
"""),
   ("Rules", """
| Rule | Detail |
| Who can open | Resident individuals (one account each); guardian for a minor |
| NRIs | Cannot open new accounts; existing accounts continue to maturity |
| Deposit | Minimum ₹500, maximum ₹1.5 lakh in a financial year (all your PPF accounts combined, including minors') |
| Interest | Calculated on the lowest balance between the 5th and the last day of each month; deposit before the 5th |
| Tenure | 15 full financial years; extend in blocks of 5 years, with or without deposits |
| Loan | From the 3rd to the 6th financial year, up to 25% of an earlier balance |
| Partial withdrawal | From the 7th financial year, once a year, within limits |
| Premature closure | After 5 years, for specified reasons such as serious illness or higher education, with a rate penalty |
"""),
   ("Tax", """
- Deposits qualify for the Section 80C deduction (₹1.5 lakh limit) under the **old regime**.
- Interest and maturity are tax-free (EEE) and remain tax-free in the new regime too, but the deposit deduction is not available there.
"""),
   ("PPF in a plan", """
PPF suits the safe, long-term part of a portfolio: it complements equity mutual funds for goals 15+ years away. At 7.1% tax-free, it compares well with taxable FDs for people in higher slabs. The lock-in is a feature for disciplined saving, but keep emergency money elsewhere.
"""),
  ],
  faqs=[("What is the PPF interest rate now?", "7.1% a year for October–December 2026. The government reviews it every quarter."),
        ("Can I have two PPF accounts?", "No. One account per individual; you can open one for a minor child as guardian, but the ₹1.5 lakh limit is combined."),
        ("Is PPF interest taxable in the new regime?", "No. PPF interest and maturity remain tax-free; only the deposit deduction under 80C is unavailable in the new regime.")])

P("investments/sukanya-samriddhi-yojana/index.html", standalone=True, eyebrow="Small savings", h1="Sukanya Samriddhi Yojana (SSY): rate, rules and how it works",
  lede="8.2% a year for October–December 2026 for a girl child's education and marriage fund, with deposits for 15 years and maturity at 21 years.",
  crumbs=[("Investments", "/investments/"), ("Sukanya Samriddhi Yojana", None)], form="invest", interest="General Enquiry", form_h="Plan your daughter's goals",
  title="Sukanya Samriddhi Yojana 2026: 8.2% Rate, Rules, Tax | Kakani Wealth",
  desc="Sukanya Samriddhi Yojana explained: 8.2% for Oct–Dec 2026, who can open, ₹250 to ₹1.5 lakh a year, 15-year deposits, maturity at 21, withdrawals and tax benefits.",
  h2="Sukanya Samriddhi Yojana explained",
  facts=[("Interest (Oct–Dec 2026)", "8.2% a year"), ("Girl's age at opening", "Below 10 years"), ("Deposit", "₹250 to ₹1.5 lakh a year"), ("Maturity", "21 years from opening")],
  related=[("PPF", "/investments/ppf/"), ("Children's education planner", "/calculators/children-education-planner/"), ("SIP", "/services/sip-investment/"), ("Child savings plans", "/insurance/child-savings-plans/")],
  tabs=[
   ("Overview", """
Sukanya Samriddhi Yojana (SSY) is a government savings scheme for a girl child, opened by a parent or legal guardian at a post office or authorised bank. Its rate, 8.2% for October–December 2026, is among the highest of the small savings schemes.
> """ + SS_NOTE + """
"""),
   ("Rules", """
| Rule | Detail |
| Eligibility | Girl child below 10 years; up to two daughters per family (exceptions for twins/triplets) |
| Deposit | Minimum ₹250, maximum ₹1.5 lakh a financial year |
| Deposit period | 15 years from opening |
| Maturity | 21 years from opening |
| Partial withdrawal | Up to 50% of the previous year's balance after the girl turns 18 or passes Class 10, for education |
| Premature closure | For marriage after 18, or on compassionate grounds |
| Missed minimum | Account becomes default; can be revived with a penalty |
"""),
   ("Tax", """
Deposits qualify under Section 80C (old regime). Interest and maturity are tax-free.
"""),
   ("SSY in a plan", """
SSY is a strong, safe core for a daughter's education and marriage fund. Because higher education costs often rise faster than 8% a year, many parents combine SSY with equity SIPs for the growth part of the goal.
"""),
  ],
  faqs=[("What is the SSY interest rate?", "8.2% a year for October–December 2026, reviewed every quarter."),
        ("Can I open SSY for a 10-year-old?", "No. The account must be opened before the girl turns 10."),
        ("When can money be withdrawn?", "Up to 50% for education after she turns 18 or passes Class 10; full maturity at 21 years from opening.")])

P("investments/senior-citizen-savings-scheme/index.html", standalone=True, eyebrow="Small savings", h1="Senior Citizen Savings Scheme (SCSS): rate, limits and tax",
  lede="8.2% a year for October–December 2026, paid quarterly, for investors aged 60 and above, with a ₹30 lakh limit and a 5-year term.",
  crumbs=[("Investments", "/investments/"), ("Senior Citizen Savings Scheme", None)], form="invest", interest="General Enquiry", form_h="Plan retirement income",
  title="Senior Citizen Savings Scheme 2026: 8.2% Rate, ₹30 Lakh Limit | Kakani Wealth",
  desc="SCSS explained: 8.2% for Oct–Dec 2026, quarterly interest, ₹30 lakh limit, 5-year term with 3-year extension, eligibility, premature closure and tax.",
  h2="Senior Citizen Savings Scheme explained",
  facts=[("Interest (Oct–Dec 2026)", "8.2%, paid quarterly"), ("Maximum", "₹30 lakh per individual"), ("Term", "5 years, extendable by 3"), ("Interest tax", "Taxable at slab rate")],
  related=[("Senior citizen FDs", "/fixed-deposits/senior-citizen-fd/"), ("Senior citizen health insurance", "/insurance/senior-citizen-health-insurance/"), ("PPF", "/investments/ppf/"), ("Retirement planner", "/calculators/retirement-calculator/")],
  tabs=[
   ("Overview", """
SCSS gives retirees a government-backed, regular quarterly income at a rate fixed for the full term at the time of investment. For October–December 2026 it pays 8.2% a year.
> """ + SS_NOTE + """
"""),
   ("Rules", """
| Rule | Detail |
| Eligibility | Age 60+; retirees aged 55–60 within one month of receiving retirement benefits; defence retirees from 50 (conditions apply) |
| Investment | ₹1,000 to ₹30 lakh per individual across accounts |
| Interest | Paid quarterly; rate fixed for the term |
| Term | 5 years; extend once by 3 years |
| Premature closure | Allowed with a penalty depending on timing |
"""),
   ("Tax", """
- Deposit: Section 80C deduction under the old regime.
- Interest: taxable at your slab rate; TDS applies above the senior citizen threshold unless Form 15H is given.
"""),
   ("SCSS in a plan", """
A common retirement income structure: SCSS for steady quarterly income, senior citizen FDs and a debt fund ladder for the next layer, and a smaller equity allocation to keep up with inflation over a long retirement.
"""),
  ],
  faqs=[("What is the SCSS rate now?", "8.2% a year for October–December 2026, fixed for the full term of accounts opened in that quarter."),
        ("Can husband and wife both invest ₹30 lakh?", "Yes, each eligible individual can invest up to ₹30 lakh in their own name.")])

# =========================================================================================== CREDIT SCORE
P("credit-score/index.html",
  title="Credit Score Guide 2026: CIBIL, Experian, How to Improve, RBI Rules | Kakani Wealth",
  desc="Credit score explained: what CIBIL and other bureau scores mean, what affects them, RBI's fortnightly reporting rule, free reports, fixing errors and improving your score.",
  h2="Credit scores explained",
  facts=[("Score range", "300–900 (most bureaus)"), ("Good score", "750+"), ("Bureau updates", "Every 15 days (RBI)"), ("Free full report", "Once a year from each bureau")],
  related=[("CIBIL score", "/credit-score/cibil-score/"), ("Improve your score", "/credit-score/improve-credit-score/"), ("Free credit report", "/credit-score/free-credit-report/"), ("Experian", "/credit-score/experian-credit-score/"), ("Credit cards", "/credit-cards/")],
  tabs=[
   ("Overview", """
A credit score is a three-digit number summarising how you have handled loans and credit cards. Lenders use it to decide whether to lend and at what rate. India has four RBI-registered credit bureaus: TransUnion CIBIL, Experian, Equifax and CRIF High Mark.
| Score | What it usually means |
| 750–900 | Best rates and quick approvals |
| 700–749 | Good; most loans available |
| 650–699 | Fair; higher rates, smaller limits |
| Below 650 | Difficult; work on improving first |
| NA / NH | No credit history yet |
"""),
   ("What affects it", """
| Factor | Weight | What helps |
| Payment history | Highest | Never miss an EMI or card due date |
| Credit utilisation | High | Use under 30% of card limits |
| Credit mix and age | Medium | A mix of secured and unsecured; keep old cards open |
| Recent enquiries | Medium | Avoid many loan applications in a short time |
| Settled / written-off accounts | Very negative | Pay in full instead of 'settling' where possible |
Since January 2025, lenders report to bureaus every 15 days, so good repayment behaviour (and missed payments) show up faster than before.
"""),
   ("Improve your score", """
1. Pay every EMI and card bill in full and on time; set up auto-debit.
2. Bring card utilisation below 30%; ask for a limit increase rather than spending more.
3. Check your report from all bureaus and dispute errors.
4. Don't close your oldest card without reason.
5. If you have no history, a secured card against an FD builds one; see [cards against an FD](/credit-cards/secured-credit-cards/).
6. Space out loan applications.
"""),
   ("Errors & disputes", """
- Raise a dispute on the bureau's website with proof; the bureau checks with the lender.
- Under RBI's framework, complaints should be resolved within 30 days; delays can entitle you to compensation of ₹100 a day from the bureau or lender responsible.
- If unresolved, escalate to the RBI Ombudsman through the RBI's complaint portal (cms.rbi.org.in).
"""),
  ],
  faqs=[("Does checking my own score lower it?", "No. Your own checks are soft enquiries. Only lenders' hard enquiries for applications can affect it."),
        ("How quickly does my score improve after paying dues?", "Lenders now report every 15 days, so changes can show within weeks, but rebuilding after a default takes longer."),
        ("Can Kakani Wealth fix my CIBIL score?", "No one can 'fix' a score for a fee. We can explain your report and the steps to dispute errors yourself.")])

# =========================================================================================== CREDIT CARDS (guide below the explorer)
P("credit-cards/index.html", before='<section class="section process"',
  title="Credit Cards 2026: Compare Fees, Rewards, Lounge Access | Kakani Wealth",
  desc="Compare popular credit cards by fees, rewards and lounge access, with sources and dates. Plus how to choose a card, RBI credit card rules, and costs to avoid.",
  h2="How to choose a credit card",
  facts=[("Interest if you revolve", "Often 36–45%+ a year"), ("Closure request", "Within 7 working days (RBI)"), ("Unactivated card", "Must be closed after notice"), ("Our role", "Information only")],
  related=[("Lifetime free cards", "/credit-cards/lifetime-free-credit-cards/"), ("Cashback cards", "/credit-cards/cashback-credit-cards/"), ("Travel cards", "/credit-cards/travel-credit-cards/"), ("Credit score", "/credit-score/"), ("Compare cards", "/credit-cards/compare/")],
  tabs=[
   ("Overview", """
The best card is the one that matches where you already spend and that you pay in full every month. Rewards of 1–5% are wiped out quickly by interest of 3%+ a month on unpaid balances.
1. List your top three spending categories (online shopping, fuel, travel, groceries, bills).
2. Pick a card whose accelerated rewards match them; check caps and exclusions.
3. Compare the annual fee with the spend needed for a waiver.
4. Check the lounge access conditions; many cards now link lounge visits to quarterly spend.
5. Use the [card finder](/credit-cards/#card-finder) and [compare tool](/credit-cards/compare/).
"""),
   ("Costs to know", """
| Cost | Typical | Avoid it by |
| Annual fee | ₹0 to ₹10,000+ | Choosing lifetime-free or meeting the waiver spend |
| Interest (revolving) | Around 3–3.75% a month | Paying the full amount, not the minimum |
| Late payment fee | Slab-based | Auto-pay for the full amount |
| Forex markup | 0–3.5% | Using a zero-forex card abroad |
| Cash withdrawal | Fee + interest from day one | Never using the card at an ATM |
| Fuel, rent, wallet surcharges | 1% or more | Checking the card's rules |
"""),
   ("Your rights (RBI)", """
- Card issuers must close a card within **7 working days** of your request if dues are cleared, or pay a penalty for each day of delay.
- A card not activated within 30 days must be activated with your OTP consent or closed after notice.
- You can choose to change your billing cycle.
- Unsolicited cards or upgrades without consent are not allowed.
- Complaints: first the issuer's grievance officer, then the RBI Ombudsman (cms.rbi.org.in).
"""),
  ],
  faqs=[("Which credit card is best?", "There is no single best card. The right card matches your biggest spending categories and has a fee you can justify or waive. Use our compare tool."),
        ("Does Kakani Wealth issue or recommend credit cards?", "No. We publish information with sources and dates. Apply directly with the issuer after reading its terms.")])

# =========================================================================================== AHILYANAGAR (local, long-tail)
LOCAL_INTRO = "Kakani Wealth is based in Savedi, Ahilyanagar (Ahmednagar), Maharashtra. Meetings in person can be arranged in Ahilyanagar by appointment; we also work by phone, WhatsApp and video call."
P("ahilyanagar/index.html", standalone=True, eyebrow="Ahilyanagar (Ahmednagar)", h1="Mutual fund distributor in Ahilyanagar (Ahmednagar)",
  lede="Mutual funds, SIPs and PMS from an AMFI-Registered Mutual Fund Distributor based in Savedi, Ahilyanagar, plus plain-language help with insurance and loan questions.",
  crumbs=[("Ahilyanagar", None)], form="invest", interest="Mutual Funds", form_h="Enquiry from Ahilyanagar",
  title="Mutual Fund Distributor in Ahilyanagar (Ahmednagar) | SIP, PMS | Kakani Wealth",
  desc="AMFI-Registered Mutual Fund Distributor (ARN-373766) in Savedi, Ahilyanagar (Ahmednagar): SIPs, mutual funds, PMS, goal planning; meet in person or by video call.",
  h2="Investing from Ahilyanagar with Kakani Wealth",
  facts=[("Address", "Savedi, Ahilyanagar 414003"), ("AMFI ARN", "ARN-373766"), ("APMI APRN", "APRN10835 (PMS)"), ("Meetings", "In person by appointment, phone, video")],
  related=[("Mutual funds", "/mutual-funds/"), ("SIP", "/services/sip-investment/"), ("Health insurance guide", "/insurance/health-insurance/"), ("Business loan guide", "/loans/business-loan/"), ("Home loan guide", "/loans/home-loan/"), ("PPF", "/investments/ppf/")],
  tabs=[
   ("Overview", LOCAL_INTRO + """
Ahilyanagar district's economy is broad: the MIDC industrial area and its suppliers, sugar and dairy cooperatives, traders and transporters, doctors and professionals, government and defence families, and many households with members working in Pune, Mumbai or abroad. Each has different cash flows and goals, and that shapes how money should be invested.
"""),
   ("How we help", """
| Need | What we do |
| Start SIPs for children's education or retirement | Goal-based plan with clear amounts and dates |
| Park seasonal income (agriculture, sugar cane payments, business) | Liquid or arbitrage funds for short-term parking, SIPs sized for lean months |
| Large investments (₹50 lakh+) | PMS options explained with costs and risks |
| Review an existing portfolio | Overlap, cost and risk check |
| NRIs with family in Ahilyanagar | Investing from NRE/NRO accounts |
| Insurance or loan questions | Plain-language explanation; we do not sell insurance or arrange loans |
"""),
   ("Local tips", """
- **Health insurance**: for major surgery many families in the district go to Pune. Check that your insurer's cashless network covers hospitals both in Ahilyanagar and in Pune. Read our [health insurance guide](/insurance/health-insurance/).
- **Business loans**: Mudra (up to ₹20 lakh) and CGTMSE-backed loans suit many small units in the district; keep GST returns and ITRs up to date. See [business loans](/loans/business-loan/).
- **Dairy and allied activities**: Mudra covers dairy, poultry and fisheries; see [dairy farming loans](/loans/dairy-farming-loan/).
- **Stamp duty on property**: budget for Maharashtra stamp duty and registration separately from the home loan.
"""),
   ("How to start", """
1. Send an enquiry below, WhatsApp +91 86183 02179, or book a call.
2. We discuss your goals, time frame and risk comfort, and explain costs including our commission.
3. KYC and investments are done online and approved by you; money goes directly from your bank to the fund house.
> """ + MFD + """
"""),
  ],
  faqs=[("Is there a mutual fund distributor in Savedi, Ahilyanagar?", "Yes. Kakani Wealth (Pritesh Kakani, ARN-373766) is based in Savedi, Ahilyanagar. Meetings are by appointment."),
        ("Is Ahilyanagar the same as Ahmednagar?", "Yes. The city and district were renamed Ahilyanagar; many people still search for Ahmednagar."),
        ("Can I invest without visiting an office?", "Yes. KYC, SIP registration and transactions are fully online and approved by you.")])
