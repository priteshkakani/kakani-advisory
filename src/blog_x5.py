"""Depth for credit card, purchase loan, gold and loan app articles (reviewed 25 Dec 2026)."""
X = {
"credit-card-billing-cycle-due-date": dict(secs=[
  ("Example timeline", ["tbl:Date|Event;;1 March|Billing cycle starts;;31 March|Cycle ends; statement generated;;18 April|Payment due date;;Purchase on 2 March|Up to about 47 days interest-free;;Purchase on 30 March|About 19 days interest-free"]),
  ("Timing big purchases", ["Making a large planned purchase just after your statement date gives you the longest time to pay without interest, as long as you can clear the full amount by the due date."]),
  ("If you miss the due date", ["Pay the full amount as soon as possible. Issuers report payments as overdue to bureaus only after they are more than a set number of days past due, but late fees and interest apply from the due date."])],
  faqs=[("Does the grace period apply to EMI transactions?", "EMI conversions have their own interest; the interest-free period applies to regular purchases paid in full."), ("What is 'total amount due' vs 'minimum due'?", "Total due clears the bill; minimum due only avoids late fees.")]),
"credit-card-minimum-due-trap": dict(secs=[
  ("Escape plan: ₹1 lakh card balance", ["tbl:Option|Monthly payment|Approximate time to clear;;Pay minimum only|Starts around ₹5,000, falls with balance|Many years, with high total interest;;Pay fixed ₹10,000|₹10,000|About a year, still costly;;Convert to EMI at about 15% for 12 months|About ₹9,000|12 months;;Personal loan at 13% for 12 months|About ₹8,930|12 months",
    "Converting or refinancing cuts the cost sharply compared with revolving at 40%."]),
  ("Stop the bleeding", ["ul:Remove the card from saved payment options.|Set spending alerts.|Ask for a lower credit limit if overspending is the cause."]),
  ("When you are behind on several cards", ["List cards by rate, pay minimums on all, and direct extra money to the highest rate first, or consolidate with a lower-rate loan if eligible."])],
  faqs=[("Does converting to EMI hurt my score?", "No, it can help by reducing revolving balances; pay EMIs on time."), ("Will issuers waive interest?", "Sometimes for first-time late payments if you ask; not for ongoing revolving.")]),
"choose-first-credit-card": dict(secs=[
  ("Matching card to spending", ["tbl:If you mostly spend on|Look for;;Online shopping|Cashback on major e-commerce sites;;Fuel|Fuel surcharge waiver;;Travel|Lounge access and low forex mark-up (later, as an upgrade);;Groceries and bills|Flat cashback"]),
  ("Applying", ["ul:Check eligibility on the issuer's site.|Apply with your salary bank first.|Use your correct income and employer details.|Avoid multiple applications in the same month."]),
  ("First 6 months", ["Use the card for regular small spends, pay the full statement every time, and check your credit report after six months to see your new history."])],
  faqs=[("Can I get a card without a salary slip?", "A secured card against an FD needs no income proof."), ("What limit will I get?", "First cards often have modest limits; they grow with good use.")]),
"consumer-durable-loan-explained": dict(secs=[
  ("Example: 'zero interest' TV", ["tbl:|Pay by card upfront|Consumer loan, 6 months 'zero interest';;Price|₹48,000 (after ₹2,000 cash discount)|₹50,000;;Processing fee|₹0|₹999 + GST;;Total paid|₹48,000|About ₹51,180",
    "The 'free' EMI costs about ₹3,180 more than paying upfront in this example."]),
  ("Before you click 'EMI'", ["ul:Ask for the cash or card price.|Check processing fee, GST and down payment.|Confirm the lender's name.|Make sure the EMI fits your budget without new debt."]),
  ("Managing several EMIs", ["Keep a list of all EMIs with end dates; avoid starting new ones until older ones finish."])],
  faqs=[("Does a consumer loan need a credit card?", "No, many are approved with PAN, bank details and a quick check."), ("Will it show on my credit report?", "Yes, as a loan account.")]),
"buy-now-pay-later-risks": dict(secs=[
  ("Example: BNPL adds up", ["tbl:App|Due;;App 1 (food and groceries)|₹3,500;;App 2 (fashion)|₹4,200;;App 3 (electronics EMI)|₹2,800;;Total due this month|₹10,500",
    "Each looks small; together they can exceed what you planned to spend."]),
  ("Questions to ask", ["ul:Who is the lender?|What happens if I pay late?|Is there any fee even when paid on time?|Is the account reported to credit bureaus?"]),
  ("Healthier alternatives", ["A credit card paid in full, or saving first for planned purchases, gives similar convenience without spreading debt across apps."])],
  faqs=[("Can BNPL limits increase automatically?", "Often yes, which can encourage spending; you can ask to reduce limits."), ("Is BNPL good for building credit?", "On-time payments can help, but a single card used carefully does the same with less risk.")]),
"digital-gold-vs-gold-etf-vs-sgb": dict(secs=[
  ("Costs over five years: ₹1 lakh in gold (illustrative)", ["tbl:Option|Entry cost|Ongoing cost|Exit cost;;Digital gold|3% GST plus spread|Possible holding fees|Spread on sale;;Gold ETF|Brokerage|Expense ratio, often well under 1%|Brokerage;;Gold fund|None|ETF expense plus fund expense|Possible exit load;;SGB (secondary market)|Brokerage, market price|None|Market price or redemption",
    "For larger or longer holdings, regulated ETFs and funds usually cost less than digital gold."]),
  ("Choosing", ["ul:Small, occasional purchases for convenience: digital gold, but understand the risks.|Regular SIP into gold without demat: gold mutual fund.|Have demat and want the lowest cost: gold ETF.|Existing SGB holders: holding to maturity has been tax-efficient."]),
  ("Jewellery versus investment gold", ["Jewellery carries making charges and is often sold at a deduction; it is consumption first. For investment, the options above are more efficient."])],
  faqs=[("Can I do a SIP in gold?", "Yes, through gold mutual funds or ETF SIPs offered by brokers."), ("Is gold safer than equity?", "It behaves differently and can fall too; it is a diversifier, not a guaranteed safe asset.")]),
"is-digital-gold-safe": dict(secs=[
  ("Questions to ask a platform", ["ul:Which company sells and stores the gold?|Is there an independent trustee overseeing the vault?|What purity is stored?|What are the buy-sell spread and any storage fees?|How long can I hold before charges apply?"]),
  ("Example of spread cost", ["If the buy price is ₹13,000 per gram plus 3% GST and the sell price is ₹12,600, you lose about 6% immediately; gold must rise that much before you break even."]),
  ("When digital gold makes sense", ["For very small, occasional purchases or gifting, if you understand the costs and lack of regulation. For investing meaningful amounts, regulated options are usually better."])],
  faqs=[("Can I get physical delivery?", "Usually yes, in coins or bars, with making and delivery charges."), ("What if the platform shuts down?", "Check the trustee and custody arrangement; recovery depends on these contracts.")]),
"rbi-digital-lending-rules-borrower-rights": dict(secs=[
  ("Checking an app in five steps", ["ul:Find the lender's name inside the app or website.|Search for the lender on RBI's website (for NBFCs, the registered list).|Read the KFS before accepting.|Review app permissions; deny contacts and photos.|Note the grievance officer's contact."]),
  ("Cooling-off example", ["If you take a digital loan and change your mind within the cooling-off period stated in the KFS, you can exit by repaying the principal and the proportionate APR for the days used, without a penalty."]),
  ("Data and privacy", ["Lenders and their apps should collect only the data needed, with explicit consent, and allow you to withdraw consent and request deletion under the rules that apply."])],
  faqs=[("Do these rules apply to BNPL?", "Yes, BNPL offered by regulated entities falls under the digital lending framework."), ("Can a lender auto-increase my credit limit?", "Limit increases require your explicit consent under the rules.")]),
"loan-app-harassment-what-to-do": dict(secs=[
  ("Evidence checklist", ["ul:Screenshots of threatening messages with timestamps|Call logs and recordings where lawful|App name, lender name and loan details|Bank statements showing payments|Messages sent to your contacts"]),
  ("Sample complaint points", ["ul:Your name and loan details|What happened, with dates|Evidence attached|What you want: harassment to stop, account statement, data deletion"]),
  ("Look after yourself", ["Harassment is stressful. Talk to family or friends, and remember that the law is on your side; you do not have to face this alone."])],
  faqs=[("Can they share my photos?", "Sharing morphed or private photos is a crime; report it to cybercrime authorities immediately."), ("Will a complaint stop recovery of a genuine loan?", "It stops illegal methods; a genuine debt to a regulated lender still needs a repayment plan.")]),
"credit-card-reward-points-guide": dict(secs=[
  ("Example: value per point", ["tbl:Redemption|Value of 10,000 points (illustrative);;Statement credit|₹2,500;;Shopping vouchers|₹3,000–₹4,000;;Air miles transfer|Varies; can be higher for some flights",
    "Always check the conversion rate before redeeming."]),
  ("Fee versus rewards", ["If a card's annual fee is ₹2,500 and you earn rewards worth ₹1,800 a year, the card costs you money unless the fee is waived on spending."]),
  ("Simple rewards strategy", ["Use one main card for everyday spending, redeem points twice a year, and review whether the card still suits your spending annually."])],
  faqs=[("Do reward points expire?", "Many expire after two or three years; check your card's terms."), ("Is it worth having many reward cards?", "Only if you track them well and pay all in full.")]),
}
