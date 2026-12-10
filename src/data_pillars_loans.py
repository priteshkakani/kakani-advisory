"""Loan pillar guides. Facts checked 10 Dec 2026: RBI repo rate 6.00% (MPC, 4 Dec 2026); RBI (Pre-payment Charges on Loans)
Directions, 2025 for loans sanctioned/renewed from 1 Jan 2026; gold loan LTV tiers 85/80/75% (RBI Lending Against Gold and Silver
Collateral Directions, 2025); PMMY categories incl. Tarun Plus up to ₹20 lakh; credit bureaus updated fortnightly.
Kakani Wealth is not a lender, DSA or loan agent; loans are enquiry-only."""
from pillar import P

NOTE_LOAN = "Kakani Wealth is not a lender or a loan agent and has no lender tie-ups today. We explain eligibility, costs and documents so you can approach banks and NBFCs prepared; the loan decision is always the lender's."
REPO = "The RBI raised the repo rate to **6.00%** on 4 December 2026, its second increase since October. Floating-rate loans linked to the repo rate (EBLR) usually reset within a quarter, so EMIs or tenures on such loans may rise."
PREPAY = """
## Prepayment and foreclosure (RBI rules from 1 January 2026)
For loans sanctioned or renewed on or after 1 January 2026, banks and NBFCs **cannot charge prepayment or foreclosure fees on floating-rate loans to individuals for non-business purposes**. Floating-rate business loans to individuals and micro and small enterprises are also covered, subject to limits that depend on the type of lender. Fixed-rate loans can still carry charges as per the loan agreement, which must disclose them upfront.
"""
EMI = """
## How EMI is calculated
EMI = P × r × (1 + r)^n ÷ ((1 + r)^n − 1), where P is the loan, r the monthly rate (annual rate ÷ 12 ÷ 100) and n the number of months. Try our [EMI calculator](/calculators/emi-calculator/).
"""
RED_FLAGS = """
## Red flags: loan fraud
- Anyone asking for an 'advance processing fee' or 'insurance fee' **before** sanction, by UPI to a personal account
- Loan apps not linked to an RBI-regulated bank or NBFC, or that demand access to contacts and photos
- Promises of 'guaranteed approval' regardless of CIBIL score
Check that the lender is regulated on the RBI website and read the **Key Fact Statement (KFS)**, which lenders must give before you sign. It shows the annual percentage rate (APR) including all fees.
"""

# =========================================================================================== PERSONAL LOAN
P("loans/personal-loan/index.html",
  title="Personal Loan Guide 2026: Eligibility, Interest, CIBIL, Documents | Kakani Wealth",
  desc="Personal loan explained: eligibility, how interest rates are set, CIBIL score needed, documents, EMI, prepayment rules from 2026, and how to avoid loan-app fraud.",
  h2="Personal loans explained: fast, unsecured and expensive if misused",
  facts=[("Security", "None (unsecured)"), ("Typical tenure", "1–5 years"), ("Credit score that helps", "750+"), ("Must-read document", "Key Fact Statement (APR)")],
  related=[("For salaried", "/loans/personal-loan-for-salaried/"), ("For self-employed", "/loans/personal-loan-for-self-employed/"), ("Low CIBIL score", "/loans/personal-loan-low-cibil-score/"),
           ("Interest rates", "/loans/personal-loan-interest-rates/"), ("Debt consolidation", "/loans/debt-consolidation-loan/"), ("Improve credit score", "/credit-score/improve-credit-score/")],
  tabs=[
   ("Overview", """
A personal loan is an unsecured loan you can use for almost any legitimate purpose: medical bills, a wedding, home repairs, education fees, travel or consolidating expensive debt. Because there is no collateral, the lender relies on your income and credit history, and the interest rate is higher than on home, car or gold loans.
""" + REPO + """
## Good uses and bad uses
| Sensible | Think twice |
| Medical emergency without insurance | Holidays and gadgets |
| Replacing credit card debt at a lower rate | Investing in shares or crypto |
| Essential home repairs | Paying another EMI you can't afford |
"""),
   ("Eligibility", """
| Factor | What lenders usually look for |
| Age | 21–60 (salaried), up to 65 (self-employed) at maturity |
| Income | Stable monthly income; minimums vary by lender and city |
| Job / business | 1–2 years in job; 2–3 years in business with ITRs |
| Credit score | 750+ for the best rates; 650–700 possible at higher cost |
| FOIR | Total EMIs usually within 40–55% of net monthly income |
## Ways to improve your chances
- Check your credit report first and fix errors
- Close small outstanding dues; keep card usage under 30% of limit
- Apply to one or two lenders at a time; many hard enquiries in a short period hurt your score
- Apply with your salary-account bank, which may offer pre-approved loans
"""),
   ("Interest & charges", """
Your rate depends on your credit score, income, employer category, existing EMIs and the lender's cost of funds.
| Charge | What to check |
| Interest rate | Fixed for most personal loans; compare the APR, not just the rate |
| Processing fee | Often a percentage of the loan, plus GST |
| Prepayment | Free on floating-rate loans to individuals sanctioned from 2026; fixed-rate loans may charge |
| Late payment | Penal charges (not penal interest) as disclosed |
| Insurance | Credit life cover is optional; you can refuse it or buy your own |
""" + PREPAY + EMI),
   ("Documents", """
- **Identity and address**: PAN (mandatory), Aadhaar or passport or voter ID
- **Income (salaried)**: last 3 salary slips, 6 months' bank statements, Form 16
- **Income (self-employed)**: 2–3 years' ITRs with computation, business proof (GST, Udyam, shop licence), 12 months' bank statements
- **Photographs** and signed application
> Share documents only through the lender's official app, website or branch. Never send Aadhaar or bank statements to unknown WhatsApp numbers.
"""),
   ("How to apply", """
1. Work out the amount you truly need and an EMI that fits within your budget.
2. Check your credit score and report.
3. Compare 3–4 regulated lenders on APR, fees and prepayment terms.
4. Read the Key Fact Statement before signing.
5. Repay on time; set up auto-debit.
""" + RED_FLAGS + """
> """ + NOTE_LOAN + """
"""),
  ],
  faqs=[("What CIBIL score do I need for a personal loan?", "750 or above gets the best terms at most lenders. Some lenders approve 650–700 scores at higher rates or for smaller amounts."),
        ("Can I prepay a personal loan without penalty?", "For floating-rate loans to individuals sanctioned or renewed from 1 January 2026, RBI rules bar prepayment charges. Most personal loans are fixed-rate, where the agreement may allow a fee; check the Key Fact Statement."),
        ("How quickly can I get a personal loan?", "Pre-approved loans can be disbursed the same day; others take 2–7 working days after documents."),
        ("Is it safe to take a loan through an app?", "Only if the app belongs to or partners with an RBI-regulated bank or NBFC, shows a Key Fact Statement and does not ask for fees upfront."),
        ("Does Kakani Wealth give personal loans?", "No. We are not a lender or loan agent. We help you understand eligibility, costs and documents before you approach lenders.")])

# =========================================================================================== HOME LOAN
P("loans/home-loan/index.html",
  title="Home Loan Guide 2026: Eligibility, LTV, EMI, Tax Benefits, Prepayment | Kakani Wealth",
  desc="Home loan explained: how much you can borrow (RBI LTV limits), floating vs fixed rates after the Dec 2026 repo hike, documents, PMAY, tax benefits and prepayment rules.",
  h2="Home loans explained: from eligibility to the last EMI",
  facts=[("Max loan (RBI LTV)", "90% / 80% / 75% of value by loan size"), ("Repo rate", "6.00% (4 Dec 2026)"), ("Tenure", "Up to 30 years"), ("Prepayment (floating)", "No charges for individuals")],
  related=[("Home loan interest rates", "/loans/home-loan-interest-rates/"), ("Balance transfer", "/loans/home-loan-balance-transfer/"), ("Self-employed", "/loans/home-loan-for-self-employed/"),
           ("For women", "/loans/home-loan-for-women/"), ("Plot loan", "/loans/plot-loan/"), ("Construction loan", "/loans/home-construction-loan/"), ("Top-up loan", "/loans/top-up-home-loan/")],
  tabs=[
   ("Overview", """
A home loan finances the purchase, construction, extension or renovation of a residential property. It is usually the largest and longest loan a family takes, so small differences in the rate, fees and tenure add up to lakhs over the years.
""" + REPO + """
## How much can you borrow?
RBI caps the loan-to-value (LTV) ratio, so you need a down payment:
| Loan amount | Maximum LTV | Your minimum contribution |
| Up to ₹30 lakh | 90% | 10% |
| ₹30 lakh – ₹75 lakh | 80% | 20% |
| Above ₹75 lakh | 75% | 25% |
Stamp duty and registration are usually not funded, so budget for them separately (in Maharashtra, stamp duty is typically 5–7% of the agreement value depending on location, plus registration).
"""),
   ("Eligibility", """
Lenders size the loan so that all EMIs stay within about 50–60% of net monthly income (FOIR), and the loan ends before retirement or age 65–70.
| Monthly net income | EMI capacity at 50% FOIR | Indicative loan for 20 years |
| ₹40,000 | ₹20,000 | Roughly ₹23–25 lakh |
| ₹75,000 | ₹37,500 | Roughly ₹43–46 lakh |
| ₹1,50,000 | ₹75,000 | Roughly ₹86–92 lakh |
(Illustration at about 8.5–9% interest; actual eligibility depends on the lender, rate and your obligations.)
## Boost eligibility
- Add an earning co-applicant (spouse or parent)
- Close small loans and card dues first
- Choose a longer tenure (higher total interest, lower EMI)
- Women borrowers sometimes get slightly lower rates and stamp duty concessions in some states
"""),
   ("Interest rates", """
## Floating vs fixed
| | Floating | Fixed |
| Linked to | Repo rate (EBLR) or MCLR | Lender's fixed rate |
| When rates rise | EMI or tenure rises | No change for the fixed period |
| Prepayment | Free for individuals | May attract charges |
| Typical choice | Most borrowers | Those who need certainty for a few years |
## Reset and spread
Your rate = benchmark (e.g. repo 6.00%) + spread. The spread depends on your credit score, loan size and profile. When rates rise, lenders usually extend your tenure first; ask to increase the EMI instead to avoid paying much more interest.
"""),
   ("Documents", """
- KYC: PAN, Aadhaar/passport, photographs
- Income: salary slips (3–6 months), Form 16, bank statements; or 2–3 years' ITRs and financials for self-employed
- Property: agreement for sale, title documents, approved plan, NOC from builder/society, RERA registration for new projects, chain of title, latest tax receipt
- Own contribution proof
> The lender's legal and technical check protects you too: it verifies clear title and approvals. Never buy property that a bank refuses to finance without understanding why.
"""),
   ("Tax benefits", """
| Benefit | Limit | Regime |
| Principal repayment (Section 80C, 1961 Act) | ₹1.5 lakh within 80C | Old regime only |
| Interest on self-occupied home (Section 24(b)) | ₹2 lakh a year | Old regime only |
| Interest on let-out home | Against rental income | Both regimes (loss set-off rules differ) |
| Pre-construction interest | Claimed in 5 instalments after completion | Old regime, within the ₹2 lakh limit |
The Income-tax Act, 2025 carries corresponding provisions from tax year 2026-27. A joint loan with joint ownership lets each co-owner claim within their own limits.
"""),
   ("Prepayment & transfer", PREPAY + """
## Balance transfer
If another lender offers a meaningfully lower rate, a balance transfer can save lakhs, especially in the first half of the tenure. Count processing fees, legal and stamp costs. See [home loan balance transfer](/loans/home-loan-balance-transfer/).
## Prepay or invest?
Prepaying is a guaranteed 'return' equal to your loan rate (after tax benefits). Many borrowers do both: keep an emergency fund, invest for goals and prepay surplus bonuses.
""" + EMI),
   ("How to apply", """
1. Get your credit report and fix errors.
2. Fix a budget: down payment, stamp duty, registration, interiors and an emergency reserve.
3. Get in-principle sanctions from 2–3 lenders.
4. Compare the Key Fact Statement: rate, spread, fees, insurance and prepayment terms.
5. Complete legal and technical verification, sign, and register the property.
""" + RED_FLAGS + """
> """ + NOTE_LOAN + """
"""),
  ],
  faqs=[("How much home loan can I get on a ₹50,000 salary?", "Typically around ₹28–32 lakh over 20 years, if you have no other EMIs and a good credit score. Lenders use 50–60% of net income for all EMIs."),
        ("Will my home loan EMI go up after the December 2026 repo hike?", "If your loan is floating and linked to the repo rate, the rate resets at the next reset date, usually within three months. Lenders typically extend the tenure; you can ask to raise the EMI instead."),
        ("Can I prepay my home loan without charges?", "Yes, for floating-rate home loans to individuals. Fixed-rate loans may carry a charge as per the agreement."),
        ("Is stamp duty included in the home loan?", "Usually not. Plan to pay stamp duty and registration from your own funds."),
        ("Does Kakani Wealth arrange home loans?", "No. We explain the process, eligibility and costs; you apply directly with banks or housing finance companies.")])

# =========================================================================================== BUSINESS LOAN
P("loans/business-loan/index.html",
  title="Business Loan Guide 2026: MSME, Mudra, CGTMSE, Eligibility | Kakani Wealth",
  desc="Business loans for MSMEs explained: term loans, working capital, Mudra up to ₹20 lakh, collateral-free CGTMSE loans, eligibility, documents and prepayment rules.",
  h2="Business loans explained for small businesses and MSMEs",
  facts=[("Mudra (PMMY)", "Up to ₹20 lakh, collateral-free"), ("CGTMSE", "Credit guarantee for collateral-free MSE loans"), ("Udyam registration", "Free, online"), ("Prepayment (floating)", "No charges for individuals & MSEs*")],
  related=[("Mudra loan", "/loans/mudra-loan/"), ("CGTMSE loan", "/loans/cgtmse-loan/"), ("Working capital", "/loans/working-capital-loan/"), ("Machinery loan", "/loans/machinery-loan/"),
           ("PMEGP", "/loans/pmegp-loan/"), ("Low CIBIL business loan", "/loans/business-loan-low-cibil/"), ("Loan against property", "/loans/loan-against-property/")],
  tabs=[
   ("Overview", """
Businesses borrow for two broad needs: **working capital** (stock, receivables, day-to-day expenses) and **term funding** (machinery, vehicles, premises, expansion). Matching the loan type to the need is the first step: funding long-term assets with short-term money, or the other way round, causes cash-flow trouble.
""" + REPO),
   ("Types", """
| Loan | Use | Typical security |
| Cash credit / overdraft | Working capital; pay interest on what you use | Stock and receivables |
| Term loan | Machinery, expansion | Asset financed, sometimes property |
| Mudra (PMMY) | Micro and small units up to ₹20 lakh | No collateral required |
| CGTMSE-backed loan | MSE loans with a government-backed guarantee | No collateral; guarantee fee applies |
| Loan against property | Large needs at lower rates | Residential or commercial property |
| Machinery / equipment finance | Specific equipment | The equipment |
| Invoice / bill discounting, TReDS | Receivables from large buyers | The invoices |
| Unsecured business loan (NBFC) | Quick needs | None; higher rate |
| Government schemes (PMEGP, Stand-Up India) | New units, subsidy-linked | Varies |
"""),
   ("Mudra & CGTMSE", """
## Pradhan Mantri MUDRA Yojana (PMMY)
| Category | Loan amount |
| Shishu | Up to ₹50,000 |
| Kishore | Above ₹50,000 up to ₹5 lakh |
| Tarun | Above ₹5 lakh up to ₹10 lakh |
| Tarun Plus | Above ₹10 lakh up to ₹20 lakh, for borrowers who took and repaid a Tarun loan |
Mudra loans are for income-generating non-farm activities in manufacturing, trading and services, and activities allied to agriculture (dairy, poultry, fisheries). Apply at a bank branch, or online through the JanSamarth or Udyamimitra portals. See [Mudra loan](/loans/mudra-loan/).
## CGTMSE
The Credit Guarantee Fund Trust for Micro and Small Enterprises guarantees eligible collateral-free loans, so lenders can lend without property security. The borrower usually bears an annual guarantee fee. See [CGTMSE loan](/loans/cgtmse-loan/).
"""),
   ("Eligibility & documents", """
## What lenders assess
- 2–3 years of business vintage (new units: project report and promoter experience)
- Turnover and profit trends in ITRs and GST returns
- Banking conduct: inward credits, cheque bounces, average balance
- Credit score of promoters and the business (CIBIL MSME rank)
- Debt service coverage ratio (DSCR), typically above 1.25–1.5
## Documents
- KYC of business and promoters; Udyam registration; GST registration
- 2–3 years' ITRs, audited financials (balance sheet, P&L), GST returns
- 12 months' bank statements
- Project report, quotations for machinery
- Property papers if offering collateral
"""),
   ("Costs & repayment", PREPAY + """
| Cost | Note |
| Interest | Linked to repo / MCLR or fixed; NBFCs higher than banks |
| Processing fee | Percentage of loan + GST |
| Guarantee fee | For CGTMSE cover |
| Stock audit / inspection | For larger working capital limits |
| Penal charges | Disclosed in the KFS |
""" + EMI),
   ("How to apply", """
1. Write a one-page need statement: how much, for what, and how it will be repaid.
2. Get Udyam registration if you don't have it.
3. Keep GST returns and ITRs filed on time; lenders weigh them heavily.
4. Approach your existing bank first; it knows your account conduct.
5. Compare the Key Fact Statements before choosing.
""" + RED_FLAGS + """
> """ + NOTE_LOAN + """
"""),
  ],
  faqs=[("What is the maximum Mudra loan?", "₹20 lakh under the Tarun Plus category, for borrowers who have taken and repaid a Tarun loan. Shishu is up to ₹50,000, Kishore up to ₹5 lakh and Tarun up to ₹10 lakh."),
        ("Can I get a business loan without collateral?", "Yes, through Mudra, CGTMSE-backed loans and unsecured NBFC loans. Rates and limits depend on your financials and credit history."),
        ("Is there a prepayment penalty on business loans?", "For floating-rate business loans to individuals and micro and small enterprises sanctioned or renewed from 1 January 2026, RBI rules bar prepayment charges, subject to limits by lender type. Fixed-rate loans follow the agreement."),
        ("Do I need GST registration for a business loan?", "Not always for small loans, but GST returns and ITRs make approval much easier and larger limits possible.")])

# =========================================================================================== LAP
P("loans/loan-against-property/index.html",
  title="Loan Against Property 2026: LTV, Eligibility, Rates, Risks | Kakani Wealth",
  desc="Loan against property explained: how much you can borrow on residential or commercial property, eligibility, documents, uses, prepayment rules and the risk to your property.",
  h2="Loan against property (LAP) explained",
  facts=[("Security", "Residential, commercial or (rarely) industrial property"), ("Typical LTV", "50–70% of market value"), ("Tenure", "Up to 15–20 years"), ("Main risk", "Property can be sold on default")],
  related=[("Business loan", "/loans/business-loan/"), ("Home loan", "/loans/home-loan/"), ("Debt consolidation", "/loans/debt-consolidation-loan/"), ("Working capital", "/loans/working-capital-loan/")],
  tabs=[
   ("Overview", """
A loan against property (LAP) lets you borrow against a property you own, while you continue to use it. Because it is secured, rates are lower and tenures longer than personal or unsecured business loans. Common uses: business expansion, working capital, children's education abroad, medical costs and consolidating expensive debt.
""" + REPO),
   ("How much & eligibility", """
| Property type | Typical LTV |
| Self-occupied residential | Up to 60–70% |
| Commercial | Up to 50–60% |
| Industrial / special use | Lower, lender-specific |
Eligibility also depends on income (FOIR), the property's legal and technical status, and your credit score. Co-owners must be co-applicants.
"""),
   ("Documents", """
- KYC of all applicants and co-owners
- Income proof: salary slips or ITRs and financials, bank statements
- Property: title deeds, chain of title, approved plan, occupancy/completion certificate, latest tax receipts, encumbrance certificate, society NOC
"""),
   ("Risks & costs", PREPAY + """
- **Your property is at risk**: under the SARFAESI Act, lenders can take possession of the property after default and notices.
- Lenders may value the property conservatively.
- Costs: processing fee, legal and valuation fees, stamp duty on the mortgage, and possibly a memorandum of deposit of title deeds (MODT) charge.
> Use LAP for productive or essential needs, and size the EMI for a bad year, not an average one.
"""),
   ("How to apply", """
1. Get the property's papers in order first; missing title documents cause most delays.
2. Compare 3–4 lenders on rate, LTV and fees.
3. Read the Key Fact Statement and the mortgage terms.
""" + RED_FLAGS + """
> """ + NOTE_LOAN + """
"""),
  ],
  faqs=[("Can I get a loan against a property that has a home loan?", "Some lenders offer a top-up or LAP after part repayment, typically through the same lender."),
        ("What happens if I don't repay LAP?", "The lender can, after due notices, take possession and sell the property under the SARFAESI Act to recover dues."),
        ("Is LAP cheaper than a personal loan?", "Usually yes, because it is secured, but fees and the risk to the property must be weighed.")])

# =========================================================================================== GOLD LOAN
P("loans/gold-loan/index.html",
  title="Gold Loan Guide 2026: RBI LTV 85/80/75%, Rates, Repayment Rules | Kakani Wealth",
  desc="Gold loans explained with RBI's 2025 directions: LTV up to 85% for loans up to ₹2.5 lakh, bullet repayment rules, valuation, auction safeguards and how to compare lenders.",
  h2="Gold loans explained",
  facts=[("LTV up to ₹2.5 lakh", "85%"), ("LTV ₹2.5–5 lakh", "80%"), ("LTV above ₹5 lakh", "75%"), ("Disbursal", "Often same day")],
  related=[("Loan against FD", "/fixed-deposits/loan-against-fd/"), ("Personal loan", "/loans/personal-loan/"), ("Sovereign gold bonds", "/bonds/sovereign-gold-bonds/"), ("Short-term loan", "/loans/short-term-loan/")],
  tabs=[
   ("Overview", """
A gold loan lets you pledge gold jewellery or coins and get money quickly, often within an hour, with little paperwork. Because the loan is secured by gold, the rate is usually lower than a personal loan, and a credit score matters less.
"""),
   ("RBI rules", """
Under the RBI (Lending Against Gold and Silver Collateral) Directions, 2025, the maximum loan-to-value for consumption gold loans depends on the total loan:
| Total loan (including interest) | Maximum LTV |
| Up to ₹2.5 lakh | 85% |
| ₹2.5 lakh – ₹5 lakh | 80% |
| Above ₹5 lakh | 75% |
- For loans above ₹2.5 lakh, lenders must assess your repayment capacity.
- Lenders cannot lend to you for buying gold.
- Limits apply on how much gold can be pledged (for example, ornaments up to 1 kg and coins up to 50 g per borrower).
- After full repayment, the lender must return your gold promptly; delays attract compensation under the directions.
- Before an auction for non-repayment, lenders must give notice, and must pay you any surplus after recovering dues.
"""),
   ("Repayment options", """
| Option | How it works | Watch out |
| Regular EMI | Principal + interest monthly | Lowest total interest |
| Interest-only + bullet | Pay interest monthly, principal at end | Principal remains due |
| Bullet | Principal and interest at the end (short tenure) | Interest builds up; LTV must stay within limits |
If gold prices fall and the LTV breaches the limit, the lender may ask you to repay part of the loan or pledge more gold.
"""),
   ("How to choose", """
1. Prefer banks and large regulated NBFCs; get the purity and weight written on the pledge receipt.
2. Compare the rate, processing fee, valuation charges and penal charges in the KFS.
3. Borrow only what you need, even if the gold supports more.
4. Keep the receipt safe and note the due date.
> """ + NOTE_LOAN + """
"""),
  ],
  faqs=[("How much gold loan can I get per gram?", "It depends on the gold's purity and the lender's reference price. For total loans up to ₹2.5 lakh, the maximum is 85% of the gold's value; 80% up to ₹5 lakh; 75% above."),
        ("Do I need a CIBIL score for a gold loan?", "Not for small loans in most cases, but for loans above ₹2.5 lakh lenders must assess your repayment capacity."),
        ("What happens if I can't repay a gold loan?", "The lender sends notices and can auction the gold. Any amount above your dues must be returned to you.")])

# =========================================================================================== CAR LOAN
P("loans/car-loan/index.html",
  title="Car Loan Guide 2026: Eligibility, Down Payment, Tenure, Costs | Kakani Wealth",
  desc="Car loan explained: how much to borrow, down payment and tenure, new vs used car loans, insurance and hypothecation, prepayment and the true cost of financing a car.",
  h2="Car loans explained",
  facts=[("Funding", "Up to 80–100% of on-road price (lender-specific)"), ("Tenure", "Usually up to 7 years"), ("Security", "Hypothecation of the car"), ("Rule of thumb", "Total car EMIs ≤ 10–15% of income")],
  related=[("Used car loan", "/loans/used-car-loan/"), ("Loan against car", "/loans/loan-against-car/"), ("Car insurance", "/insurance/car-insurance/"), ("Two-wheeler loan", "/loans/two-wheeler-loan/")],
  tabs=[
   ("Overview", """
A car loan finances a new or used car; the car is **hypothecated** to the lender until the loan is repaid and the hypothecation is removed from the RC. Dealers often arrange loans, but your own bank may offer a better rate.
""" + REPO),
   ("How much to borrow", """
- Pay at least 20% down; it lowers interest and reduces the chance of owing more than the car is worth.
- Keep the tenure to 4–5 years; long tenures lower EMIs but raise total interest on a depreciating asset.
- Keep all car-related EMIs within roughly 10–15% of take-home income.
""" + EMI),
   ("Costs", """
| Cost | Note |
| Interest | Fixed or floating; compare APR |
| Processing and documentation | Fixed or percentage |
| Insurance | Comprehensive cover required; you may buy from any insurer |
| Prepayment | No charges on floating-rate loans to individuals (from 2026); fixed-rate per agreement |
| NOC and RC update | After closure, get the NOC and remove hypothecation at the RTO |
"""),
   ("How to apply", """
1. Ask your own bank for its rate and terms before visiting the dealer.
2. Compare the dealer's financing APR, including any 'file charges'.
3. Don't let insurance or accessories be bundled into the loan without comparing.
4. After the last EMI, collect the NOC and Form 35 and update the RC.
> """ + NOTE_LOAN + """
"""),
  ],
  faqs=[("Is a 0% car loan really free?", "Usually the cost is built into the car price, fees or a lost cash discount. Compare the total amount paid."),
        ("Can I prepay a car loan?", "Floating-rate loans to individuals sanctioned from 1 January 2026 carry no prepayment charges. Most car loans are fixed-rate; check the agreement.")])

# =========================================================================================== EDUCATION LOAN
P("loans/education-loan/index.html",
  title="Education Loan Guide 2026: India & Abroad, Collateral, Tax 80E | Kakani Wealth",
  desc="Education loans explained: study in India or abroad, what's covered, collateral thresholds, moratorium, interest subsidy schemes, co-applicants and the Section 80E deduction.",
  h2="Education loans explained",
  facts=[("Covers", "Tuition, hostel, travel, books, laptop"), ("Moratorium", "Course period + 6–12 months"), ("Tax (old regime)", "Interest deduction for up to 8 years"), ("Co-applicant", "Usually a parent")],
  related=[("Loan for students", "/loans/loan-for-students/"), ("Children's education planner", "/calculators/children-education-planner/"), ("SIP", "/services/sip-investment/")],
  tabs=[
   ("Overview", """
An education loan funds higher studies in India or abroad. Repayment starts after a **moratorium** (the course period plus usually 6–12 months), although interest accrues during that time unless you pay it.
""" + REPO),
   ("What's covered", """
- Tuition and exam fees, hostel and living costs
- Travel for studies abroad, books, equipment, a laptop
- Caution deposits and building fund (as per lender)
- Insurance for the student
"""),
   ("Collateral & eligibility", """
| Loan size | Typical security |
| Small loans | Parent co-applicant only |
| Medium loans | Co-applicant + third-party guarantee or CGFSEL cover (lender-specific) |
| Large loans (esp. abroad) | Property, FD or other collateral, or an NBFC unsecured loan at a higher rate |
Lenders weigh the institution's reputation and course employability. Government interest subsidy schemes exist for students from lower-income families; check eligibility on the Vidya Lakshmi / PM-Vidyalaxmi portal.
"""),
   ("Tax benefit", """
Interest paid on an education loan from a bank or approved institution for yourself, your spouse, children or a student for whom you are the legal guardian is deductible **without limit** for up to 8 years under Section 80E of the 1961 Act, under the **old regime** only. The Income-tax Act, 2025 has a corresponding deduction from tax year 2026-27.
"""),
   ("How to apply", """
1. Apply after admission or conditional admission; some lenders give pre-admission sanction letters for visas.
2. Compare rates, margin money, collateral thresholds and processing fees.
3. Consider paying simple interest during the moratorium to reduce the total cost.
4. Keep the loan documents for 80E claims.
> """ + NOTE_LOAN + """
"""),
  ],
  faqs=[("Is collateral needed for an education loan?", "Not for smaller loans; for larger amounts, especially abroad, banks often need collateral. Some NBFCs offer unsecured loans at higher rates."),
        ("When does repayment start?", "Usually after the course plus 6–12 months, but interest accrues from disbursement."),
        ("Can I claim 80E under the new tax regime?", "No. The education loan interest deduction is available only under the old regime.")])

# =========================================================================================== MUDRA (standalone pillar on existing page)
P("loans/mudra-loan/index.html",
  title="Mudra Loan 2026: Shishu, Kishore, Tarun, Tarun Plus up to ₹20 Lakh | Kakani Wealth",
  desc="PM Mudra Yojana explained: the four categories up to ₹20 lakh, who can apply, documents, interest, how to apply on JanSamarth and how to avoid Mudra loan scams.",
  h2="Mudra loans (PMMY) explained",
  facts=[("Maximum", "₹20 lakh (Tarun Plus)"), ("Collateral", "Not required"), ("Lenders", "Banks, RRBs, SFBs, NBFCs, MFIs"), ("Apply", "Branch, JanSamarth or Udyamimitra")],
  related=[("Business loan", "/loans/business-loan/"), ("CGTMSE", "/loans/cgtmse-loan/"), ("PMEGP", "/loans/pmegp-loan/"), ("Dairy farming loan", "/loans/dairy-farming-loan/"), ("Small business loan", "/loans/small-business-loan/")],
  tabs=[
   ("Overview", """
The Pradhan Mantri MUDRA Yojana (PMMY), launched in April 2015, provides collateral-free loans to non-corporate, non-farm micro and small enterprises for income-generating activities in manufacturing, trading and services, and for activities allied to agriculture such as dairy, poultry and fisheries.
| Category | Loan amount |
| Shishu | Up to ₹50,000 |
| Kishore | Above ₹50,000 up to ₹5 lakh |
| Tarun | Above ₹5 lakh up to ₹10 lakh |
| Tarun Plus | Above ₹10 lakh up to ₹20 lakh (repeat borrowers who repaid a Tarun loan) |
"""),
   ("Who can apply", """
- Shopkeepers, traders, vendors and small manufacturers
- Service businesses: salons, repair shops, tailors, transport operators, small restaurants
- Allied agriculture: dairy, poultry, beekeeping, fisheries
- Proprietorships, partnerships and other non-corporate units
A good repayment record and a clear business plan matter more than collateral.
"""),
   ("Documents", """
- KYC of applicant(s) and business address proof
- Udyam registration (recommended), GST registration if applicable
- Quotations for machinery or stock
- For Kishore and above: bank statements, ITRs or financial statements, a simple project report
- Caste certificate if claiming any category-specific benefit under other schemes
"""),
   ("How to apply", """
1. Prepare a short business plan: what you'll buy, expected sales and how you'll repay.
2. Visit your bank branch, or apply online on **JanSamarth** (jansamarth.in) or **Udyamimitra**.
3. The bank appraises the proposal; interest rates are set by the lender within RBI rules.
4. Use the money only for the stated purpose and keep bills.
## Avoid Mudra scams
Mudra loans are given only by banks and regulated lenders. Anyone charging a 'Mudra registration fee', promising guaranteed approval, or claiming to be a Mudra agent on social media is likely a fraud.
> """ + NOTE_LOAN + """
"""),
  ],
  faqs=[("What is Tarun Plus?", "A Mudra category introduced on 24 October 2024 for loans above ₹10 lakh up to ₹20 lakh, available to borrowers who took and successfully repaid a Tarun loan."),
        ("Is collateral needed for a Mudra loan?", "No collateral is required under PMMY."),
        ("Can I get a Mudra loan for farming?", "Not for crop farming, but for allied activities such as dairy, poultry and fisheries.")])
