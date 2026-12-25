"""Depth for mutual fund articles (reviewed 25 Dec 2026)."""
X = {
"what-is-nav-mutual-fund": dict(secs=[
  ("Worked example: calculating NAV", ["tbl:Item|Amount;;Market value of shares and bonds|₹1,005 crore;;Cash|₹10 crore;;Expenses and liabilities due|₹15 crore;;Net assets|₹1,000 crore;;Units outstanding|50 crore;;NAV|₹20 per unit"]),
  ("Common NAV mistakes", ["ul:Waiting for NAV to 'fall back' before investing, and missing months of SIPs|Choosing NFOs because the NAV is ₹10|Comparing NAVs across different funds|Treating IDCW payouts as profit on top of NAV"])],
  faqs=[("Why did my fund's NAV drop after a dividend?", "The payout comes out of the fund's assets, so NAV falls by about the same amount.")]),
"types-of-mutual-funds": dict(secs=[
  ("Example portfolio by goal (illustrative)", ["tbl:Goal|Horizon|Possible fund types;;Emergency fund|Any time|Liquid fund;;Car purchase|3 years|Short-duration debt or arbitrage;;Child's education|12 years|Flexi cap plus index fund;;Retirement|25 years|Large cap index, flexi cap, some mid cap"]),
  ("Mistakes when picking a type", ["ul:Putting short-term money in equity funds|Holding many funds of the same type|Choosing sector or thematic funds as the main holding|Ignoring debt funds for stability"])],
  faqs=[("What is a fund of funds?", "A fund that invests in other mutual funds, such as international or multi-asset funds of funds.")]),
"direct-vs-regular-mutual-fund": dict(secs=[
  ("Questions to ask any distributor", ["ul:Which plan is this, and what is its expense ratio?|How are you paid, and how much?|How often will you review my portfolio?|What will you do if markets fall sharply?"]),
  ("Doing it yourself well", ["If you choose direct plans, set clear goals, keep a simple portfolio, review yearly, and avoid reacting to short-term news. The savings are only real if behaviour stays disciplined."])],
  faqs=[("Will a distributor push high-commission funds?", "SEBI rules require disclosure of commissions; ask to see them and the reason for each recommendation.")]),
"expense-ratio-mutual-fund": dict(secs=[
  ("Cost over time: ₹10 lakh lump sum, 15 years (illustrative)", ["tbl:Expense ratio|Net return (assumed 11% gross)|Value after 15 years;;0.5%|10.5%|About ₹44.7 lakh;;1.0%|10.0%|About ₹41.8 lakh;;1.5%|9.5%|About ₹39.0 lakh"]),
  ("How to compare costs", ["ul:Compare expense ratios within the same category.|Compare direct with direct and regular with regular.|Check the factsheet each year; ratios change with fund size."])],
  faqs=[("Do ETFs have expense ratios?", "Yes, usually very low, plus brokerage when buying and selling.")]),
"exit-load-mutual-fund": dict(secs=[
  ("SIP example: which units carry a load?", ["tbl:SIP instalment date|Held for (at redemption on 1 Jan 2027)|Exit load (1% within 1 year);;Jan 2025|24 months|No;;Jun 2025|19 months|No;;Mar 2026|10 months|Yes;;Dec 2026|1 month|Yes"]),
  ("Planning withdrawals", ["Redeem only the units older than the exit load period when possible, and use the fund house's statement to see each lot's purchase date."])],
  faqs=[("Is exit load charged on switches?", "Yes, a switch within the load period usually attracts exit load.")]),
"mutual-fund-taxation": dict(secs=[
  ("Worked example: equity fund redemption", ["tbl:Item|Amount;;Long-term gain in the year|₹2,00,000;;Exempt amount|₹1,25,000;;Taxable long-term gain|₹75,000;;Tax at 12.5%|₹9,375 plus cess"]),
  ("Tax harvesting (equity)", ["Some investors redeem and reinvest to use the yearly ₹1.25 lakh exemption on long-term equity gains, resetting the purchase cost. Consider exit loads and costs first."])],
  faqs=[("Are losses useful?", "Capital losses can be set off against gains under tax rules and carried forward for up to eight years if returns are filed on time.")]),
"mutual-fund-riskometer": dict(secs=[
  ("Matching riskometer to horizon", ["tbl:Your horizon|Riskometer range to consider;;Under 1 year|Low to Low-to-Moderate;;1–3 years|Low-to-Moderate to Moderate;;3–5 years|Moderate to High;;5+ years|High to Very High"]),
  ("Beyond the riskometer", ["Also look at the fund's worst past falls and recovery time, and ask yourself whether you could hold through a similar fall."])],
  faqs=[("Is the riskometer in advertisements?", "Yes, it must appear in scheme documents and promotional material.")]),
"index-funds-vs-active-funds": dict(secs=[
  ("Tracking error and difference", ["Tracking error measures how closely an index fund follows its index; tracking difference is the return gap, mostly due to costs. Lower is better for both."]),
  ("Example core-satellite split", ["tbl:Part|Share|Example;;Core|60–70%|Nifty 50 or total market index fund;;Satellite|30–40%|Flexi cap or mid cap active fund"])],
  faqs=[("Do index funds need reviewing?", "Less often; check costs and tracking yearly.")]),
"large-cap-mid-cap-small-cap-funds": dict(secs=[
  ("How far they can fall", ["In past market falls in India, small cap indices have at times dropped much more than large cap indices from their peaks, and taken longer to recover. Be sure you could hold through such a fall before investing heavily."]),
  ("Rebalancing example", ["If your target is 60/25/15 and a small cap rally takes it to 50/25/25, moving some gains back to large caps brings risk back to plan."])],
  faqs=[("Is a large cap fund safe?", "Safer than small caps, but it can still fall significantly in a bear market.")]),
"flexi-cap-vs-multi-cap": dict(secs=[
  ("Checking a fund's actual mix", ["Look at the factsheet: the share in large, mid and small caps over the last few years shows whether a flexi cap fund behaves more like a large cap or a mid cap fund."]),
  ("Mistakes", ["ul:Holding a flexi cap and a large cap fund with heavy overlap|Expecting multi caps to be less volatile|Judging on one year's performance"])],
  faqs=[("Which is better for a beginner?", "Many beginners start with a flexi cap or a large cap index fund.")]),
"hybrid-funds-explained": dict(secs=[
  ("Example: smoother ride", ["In a year when equity falls 20%, an aggressive hybrid fund with 70% equity might fall noticeably less because the debt part cushions it, though exact results depend on the portfolio."]),
  ("Choosing a hybrid", ["ul:Match equity share to your comfort|Check tax classification|Compare expense ratios|Look at performance across a full market cycle"])],
  faqs=[("Can retirees use hybrid funds?", "Conservative or balanced advantage funds with SWPs are common choices, depending on needs.")]),
"elss-explained": dict(secs=[
  ("Tax saved example (old regime)", ["tbl:Annual ELSS investment|Tax slab|Tax saved (incl. 4% cess, approx.);;₹1,50,000|30%|₹46,800;;₹1,50,000|20%|₹31,200;;₹50,000|30%|₹15,600"]),
  ("Mistakes", ["ul:Investing in ELSS under the new regime only for tax|Lump sum in March at market highs|Redeeming the day the lock-in ends without a reason"])],
  faqs=[("Can I hold several ELSS funds?", "One or two are enough for most people.")]),
"does-sip-date-matter": dict(secs=[
  ("What actually boosts SIP results", ["tbl:Change|Effect (illustrative, ₹10,000 for 15 years at 12%);;Flat SIP|About ₹50 lakh;;10% yearly step-up|About ₹87 lakh;;Starting 5 years earlier|Far larger than any date effect"]),
  ("Avoiding bounces", ["Keep a buffer equal to one month's SIPs in your bank account, especially if your salary date varies."])],
  faqs=[("Should I do weekly SIPs?", "Weekly and monthly SIPs give very similar long-term results; monthly is simpler.")]),
"how-to-redeem-mutual-funds": dict(secs=[
  ("Redeem by amount or units?", ["Redeeming by amount is convenient for planned needs; by units helps when you want to sell specific lots, such as only long-term units."]),
  ("Checklist before redeeming", ["ul:Do I need the money now, or can I redeem in parts?|Which lots are outside the exit load?|Will gains be short- or long-term?|Is my bank account and KYC up to date?"])],
  faqs=[("Can I cancel a redemption?", "Usually not after the cut-off time once processed.")]),
"stp-and-swp-explained": dict(secs=[
  ("STP options", ["tbl:Type|How it works;;Fixed STP|Moves a fixed amount each period;;Capital appreciation STP|Moves only the gains;;Flex or value STP|Moves more when markets fall (as offered by some fund houses)"]),
  ("SWP safety rule of thumb", ["Withdrawing about 4–6% of the corpus a year has historically been more sustainable than higher rates, but it depends on returns, inflation and how long the money must last."])],
  faqs=[("Does an SWP need a specific fund type?", "It can run from most funds; retirees often use hybrid or debt funds.")]),
"how-to-choose-mutual-fund": dict(secs=[
  ("Example: narrowing down", ["tbl:Step|Result;;Goal: retirement in 20 years|Equity category;;Category: flexi cap|Dozens of funds;;Consistency over 7–10 years vs benchmark|Shortlist of a few;;Lower expense ratio and stable manager|One or two choices"]),
  ("Where to find data", ["Use fund house factsheets, AMFI data and scheme documents; check rolling returns rather than single-period returns where available."])],
  faqs=[("Are star ratings reliable?", "They are based on past data; use them as one input, not the decision.")]),
"consolidated-account-statement": dict(secs=[
  ("Spotting problems", ["ul:Folios without nominees|Old folios with outdated bank accounts|Duplicate folios at the same fund house|Units you do not remember buying"]),
  ("Fixing them", ["Update details through MF Central or the registrar; merge folios at the same fund house by request."])],
  faqs=[("Does CAS show returns?", "Some CAS formats show cost and current value; detailed XIRR may need another tool.")]),
"mutual-fund-myths": dict(secs=[
  ("Myth-busting example: stopping SIPs in a fall", ["An investor who kept a SIP running through a market fall bought units at lower prices; one who paused missed those units and often restarted after prices recovered. Over a full cycle, continuing has usually led to better outcomes."]),
  ("Healthy habits instead", ["ul:Invest for goals with dates|Keep a simple portfolio|Review yearly|Rebalance to targets"])],
  faqs=[("Do mutual funds guarantee returns?", "No; only some products like FDs offer fixed returns.")]),
"xirr-cagr-absolute-returns": dict(secs=[
  ("Example: same profit, different returns", ["tbl:Investment|Invested|Value now|Absolute|Annualised;;₹1 lakh lump sum, 5 years|₹1,00,000|₹1,76,000|76%|About 12% CAGR;;₹1,667/month SIP, 5 years|₹1,00,000|₹1,36,000|36%|About 12% XIRR",
    "Both earned about 12% a year, but the SIP shows a lower absolute return because money was invested gradually."]),
  ("Calculating XIRR yourself", ["List each investment as a negative amount with its date, add the current value as a positive amount with today's date, and use the XIRR function in a spreadsheet."])],
  faqs=[("Why do apps show different returns?", "They may use different methods or dates; check whether they show XIRR or absolute returns.")]),
"pause-or-stop-sip": dict(secs=[
  ("Cost of stopping in a fall (illustration)", ["If markets fall 20% and recover over two years, an investor who continued buys units cheaper during the fall; one who stopped buys none of those units and often restarts at higher prices."]),
  ("A better plan for tight months", ["ul:Reduce the SIP amount temporarily|Use the platform's pause feature for a few months|Keep an emergency fund so SIPs need not stop"])],
  faqs=[("How long can I pause?", "Platforms usually allow a few months; check your platform.")]),
}
