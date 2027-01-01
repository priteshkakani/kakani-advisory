"""Blog: articles that answer real customer questions, each linked to a calculator and the enquiry form.
Written for Kakani Wealth; facts reviewed 25 December 2026. No return promises, no 'best' claims, loans information-only."""
import html as H, json, re
from urllib.parse import quote

def re_id(h):
    return re.sub(r"[^a-z0-9]+", "-", h.lower()).strip("-")[:60]
import build as B
import market as M

DATE = "2026-12-25"
EMI_HREF = "/calculators/emi-calculator/"
CALC_TEXT = "58 free calculators: EMI, eligibility, SIP, FD, tax →"
HUB = dict(title="Blog: Loans, EMIs, Investing, Tax and KYC Guides | Kakani Wealth", desc="Plain-language guides on EMIs, loan costs, credit scores, mutual fund KYC, PAN-Aadhaar, EPF, AIS, SIPs and FD safety, with worked examples and calculators.", lede="Loans, EMIs, investing, deposits, tax and KYC, explained by Pritesh Kakani with worked examples and calculators. General information, not personalised advice.", site="Kakani Wealth")
AUTHOR = "Pritesh Kakani"
CATS = [("mf", "Mutual funds"), ("ins-life", "Term and life insurance"), ("ins-health", "Health insurance"), ("ins-motor", "Car and bike insurance"), ("ins-other", "Travel, home and other insurance"), ("personal", "Personal loans"), ("loans", "Loans and EMIs"), ("business", "Business loans"), ("credit", "Credit score and cards"), ("money", "Money tips"), ("investing", "Investing"), ("deposits", "Deposits and safety"), ("gold", "Gold"), ("schemes", "Saving schemes"), ("tax", "Tax"), ("kyc", "KYC and documents"), ("epf", "EPF and PF"), ("gst", "GST")]

A = [
 dict(slug="flat-vs-reducing-interest-rate", popular=True, cat="loans", calcs=["flat", "apr", "emi"], pick=("loan", "Personal loan"),
  title="Flat vs Reducing Interest Rate: Which Loan Is Cheaper?",
  desc="A flat rate looks lower but usually costs far more. See how flat and reducing-balance interest work, with a worked example and a converter.",
  h1="Flat vs reducing interest rate: why the lower-looking rate can cost more",
  intro="Two lenders quote 8% and 14% on the same ₹5 lakh, three-year loan. The 8% offer can be the more expensive one. The difference is whether interest is charged on the full original amount (flat) or only on what you still owe (reducing balance).",
  secs=[("How a flat rate works", ["Interest is worked out on the original loan for the whole tenure, even though you repay part of it every month. On ₹5 lakh at 8% flat for 3 years, interest is ₹5,00,000 × 8% × 3 = ₹1,20,000, so the EMI is (₹5,00,000 + ₹1,20,000) ÷ 36 = about ₹17,222."]),
        ("How a reducing rate works", ["Each month, interest is charged only on the outstanding balance. Most home, car and bank personal loans in India use this method, and RBI requires lenders to disclose the annualised rate on a reducing basis in the Key Fact Statement."]),
        ("Converting one into the other", ["The 8% flat loan above has the same EMI as a reducing-balance loan at about 14.5%. A rough rule: a flat rate is close to 1.8 to 1.9 times its reducing equivalent for 2–5 year loans. Use the converter below rather than the rule for an actual offer."]),
        ("What to ask the lender", ["ul:Is the quoted rate flat or reducing?|What is the APR including processing fee and insurance?|Please share the Key Fact Statement before I sign."])],
  faqs=[("Which loans in India still use flat rates?", "Some consumer-durable, two-wheeler, used-vehicle and small-ticket loans are quoted on a flat basis. Always check the Key Fact Statement."), ("Is a flat rate ever better?", "Only if its reducing-balance equivalent is lower than the other offer's. Compare EMIs and total cost, not headline rates.")]),
 dict(slug="how-emi-is-calculated", popular=True, cat="loans", calcs=["emi", "hlemi", "plemi"], pick=("loan", "Home loan"),
  title="How Is EMI Calculated? Formula, Example and What Changes It",
  desc="The EMI formula explained in plain words, with a worked example, why early EMIs are mostly interest, and how rate, tenure and prepayment change your EMI.",
  h1="How your EMI is calculated, and what you can change",
  intro="An EMI is a fixed monthly payment that covers that month's interest plus a slice of the principal. The formula is standard across lenders, so once you know three numbers (amount, rate and tenure) you can check any offer yourself.",
  secs=[("The formula", ["EMI = P × r × (1 + r)ⁿ ÷ ((1 + r)ⁿ − 1), where P is the loan amount, r is the monthly rate (annual rate ÷ 12 ÷ 100) and n is the number of months.", "Example: ₹25 lakh at 9% for 15 years gives r = 0.0075 and n = 180, so the EMI is about ₹25,357. Over 15 years you pay about ₹20.6 lakh in interest."]),
        ("Why early EMIs are mostly interest", ["In month one of that loan, interest is ₹25,00,000 × 0.75% = ₹18,750, so only about ₹6,600 of the EMI reduces the principal. The principal share grows every month. This is why prepaying early saves the most interest."]),
        ("What changes your EMI", ["ul:A higher rate raises the EMI and total interest.|A longer tenure lowers the EMI but raises total interest sharply.|On a floating-rate loan, lenders often extend the tenure instead of raising the EMI when rates rise; ask which option you are on."])],
  faqs=[("Does a longer tenure always cost more?", "Yes, in total interest at the same rate, though it lowers the monthly EMI."), ("Is EMI the same for every month?", "For a fixed-rate loan, yes. On floating-rate loans the EMI or tenure can change when the benchmark rate changes.")]),
 dict(slug="apr-vs-interest-rate", cat="loans", calcs=["apr", "flat", "intrate"], pick=("loan", "Personal loan"),
  title="APR vs Interest Rate: The True Cost of a Loan Explained",
  desc="Why a loan's APR is higher than its interest rate, which fees it includes, and how to use the Key Fact Statement to compare loan offers fairly.",
  h1="APR vs interest rate: compare the real cost, not the headline",
  intro="The interest rate tells you what is charged on the balance. The annual percentage rate (APR) adds the processing fee and other charges you pay to get the loan, so it shows what borrowing really costs per year.",
  secs=[("Why APR is higher", ["If you borrow ₹5 lakh at 12% for 3 years but pay a ₹10,000 fee, you receive only ₹4.9 lakh while repaying EMIs on ₹5 lakh. That pushes the effective annual rate to about 13.4%."]),
        ("Where to find it", ["RBI requires regulated lenders to give a Key Fact Statement (KFS) for retail and MSME loans before you sign, showing the APR and all charges. If an app or agent cannot show a KFS, treat that as a warning sign."]),
        ("Charges that often hide outside the rate", ["ul:Processing and documentation fees (plus GST)|Compulsory insurance bundled into the loan|Foreclosure or part-prepayment charges|Late-payment and bounce charges"])],
  faqs=[("Should I always pick the lowest APR?", "Usually, if tenure and features are similar. Also check prepayment terms if you may close early."), ("Do digital loan apps show APR?", "RBI's digital lending rules require it. Borrow only through apps linked to an RBI-regulated bank or NBFC.")]),
 dict(slug="credit-score-for-personal-loan", cat="loans", calcs=["elig", "plemi"], pick=("loan", "Personal loan"),
  title="What Credit Score Do You Need for a Personal Loan in India?",
  desc="Credit score ranges lenders look at for personal loans, why the score changes your rate, and practical ways to improve a CIBIL score before applying.",
  h1="What credit score do you need for a personal loan?",
  intro="There is no single cut-off, but many banks and large NBFCs look for a CIBIL score of around 700–750 or more for their better rates. Below that, you may still get a loan, usually at a higher rate or a lower amount.",
  secs=[("Why the score matters", ["Personal loans are unsecured, so lenders price risk mainly from your repayment history, how much of your credit limits you use, and how many recent applications you have made."]),
        ("Ways to improve it", ["ul:Pay every EMI and the full card bill on time; set auto-debit.|Keep card usage below about 30% of the limit.|Avoid applying with many lenders in a short period.|Check your report from each bureau once a year and dispute errors."]),
        ("If your score is low", ["A smaller secured loan (against gold, an FD or mutual funds) or a co-applicant can help, and costs less than a high-rate unsecured loan."])],
  faqs=[("Does checking my own score reduce it?", "No. Checking your own report is a soft enquiry. Lender checks after you apply are hard enquiries."), ("How quickly can a score improve?", "Errors can be fixed within weeks once disputed; better habits usually show over 3–6 months.")]),
 dict(slug="prepay-home-loan-or-invest", cat="loans", calcs=["hlemi", "sip"], pick=("invest", "Mutual Funds"),
  title="Prepay Your Home Loan or Invest the Money? How to Decide",
  desc="Compare the guaranteed saving from prepaying a home loan with investing in mutual funds, including tax, risk, liquidity and your emergency fund.",
  h1="Should you prepay your home loan or invest the money?",
  intro="Prepaying a home loan gives a certain saving equal to your loan rate. Investing could earn more over long periods, but with risk. The right answer depends on your rate, tax position, time horizon and how much you value being debt-free.",
  secs=[("The case for prepaying", ["Every rupee prepaid on an 8.5% loan saves 8.5% a year, with no market risk. Individuals usually pay no penalty to prepay floating-rate home loans. Prepaying early in the tenure saves the most interest."]),
        ("The case for investing", ["Equity mutual funds held for 10 years or more have historically outpaced home loan rates in many periods, but returns are not guaranteed and can be negative over shorter spells. Tax on gains also reduces what you keep."]),
        ("A practical split", ["ul:Build an emergency fund of six months' expenses first.|If you use the old regime and claim Section 24(b) interest, the effective loan cost is lower, which favours investing slightly.|Many people split: a step-up SIP plus a fixed yearly prepayment."])],
  faqs=[("Should I reduce EMI or tenure when I prepay?", "Reducing tenure saves more interest; reducing EMI improves monthly cash flow."), ("Can I use mutual fund gains to prepay later?", "Yes. Investing now and prepaying later keeps flexibility, but you carry market risk in between.")]),
 dict(slug="home-loan-balance-transfer", cat="loans", calcs=["hlemi", "apr"], pick=("loan", "Home loan"),
  title="Home Loan Balance Transfer: When Is It Worth It?",
  desc="When moving your home loan to another lender saves money: rate gap, remaining tenure, fees and the questions to ask before a balance transfer.",
  h1="Home loan balance transfer: when it is worth switching",
  intro="A balance transfer moves your outstanding home loan to a new lender at a lower rate. It saves money when the rate gap is meaningful and enough tenure remains to recover the switching costs.",
  secs=[("A quick test", ["ul:Rate gap of about 0.5% or more|At least 5–7 years of tenure left|Total switching costs (processing, legal, valuation, stamp duty on the new mortgage) recovered within 1–2 years of savings"]),
        ("Ask your current lender first", ["Many lenders will reprice your loan for a small conversion fee if you ask, which avoids paperwork and new charges."]),
        ("Watch for", ["A top-up loan bundled with the transfer can wipe out the saving. Compare the APR of the whole package, not just the rate."])],
  faqs=[("Does a balance transfer affect my credit score?", "The new application is a hard enquiry, but closing the old loan normally does not hurt your score."), ("Do you arrange balance transfers?", "Not at present. Kakani Financial Services has no lender tie-ups; this guide is information only.")]),
 dict(slug="gold-loan-vs-personal-loan", cat="loans", calcs=["goldloan", "plemi"], pick=("loan", "Gold loan"),
  title="Gold Loan vs Personal Loan: Which Costs Less for Short-Term Needs?",
  desc="Compare gold loans and personal loans on interest rate, speed, loan-to-value, repayment options and the risk of losing your gold.",
  h1="Gold loan vs personal loan: choosing for short-term money",
  intro="For a few months of borrowing, a gold loan is often cheaper and faster than a personal loan, because the gold secures it. The trade-off is that your jewellery is at risk if you cannot repay.",
  secs=[("How much you can borrow", ["RBI limits the loan-to-value on gold loans, with higher limits for small loans. Lenders value only the gold content at the current price, not stones or making charges."]),
        ("Cost and repayment", ["Gold loan rates are usually lower than unsecured personal loans, and many allow bullet repayment (interest and principal at the end). Personal loans need a fixed EMI from the first month."]),
        ("When a personal loan fits better", ["ul:You need money for several years|You do not want to pledge family jewellery|Your credit score qualifies you for a competitive rate"])],
  faqs=[("Does a gold loan need a credit score?", "Lenders may check it, but the gold is the main security, so approval is easier."), ("What if gold prices fall?", "The lender may ask you to repay part of the loan or add gold; unpaid loans can lead to auction after notice.")]),
 dict(slug="loan-against-mutual-funds", cat="loans", calcs=["lamf", "intrate"], pick=("invest", "Mutual Funds"),
  title="Loan Against Mutual Funds: How It Works, Limits and Risks",
  desc="Borrow against mutual fund units without selling them: typical loan-to-value for equity and debt funds, interest, the margin-call risk and when it makes sense.",
  h1="Loan against mutual funds: borrow without selling your investments",
  intro="You can pledge mutual fund units with a bank or NBFC and get an overdraft-style limit. Your money stays invested, and you pay interest only on what you use.",
  secs=[("How much you can get", ["Lenders typically offer about 45–50% of the value of equity funds and around 75–80% of debt funds, subject to their own lists of approved schemes."]),
        ("Why people use it", ["ul:Avoid selling during a market fall|Avoid triggering capital gains tax|Pay interest only on the amount drawn"]),
        ("The main risk", ["If fund values fall, the limit shrinks. The lender may ask for more security or sell pledged units. Keep usage well below the limit."])],
  faqs=[("Do I keep earning returns on pledged units?", "Yes. You remain the owner; only redemption is blocked until the pledge is released."), ("Can ELSS units be pledged?", "Usually not during the three-year lock-in.")]),
 dict(slug="home-loan-tax-benefits", popular=True, cat="tax", calcs=["hlemi", "tax", "hra"], pick=("loan", "Home loan"),
  title="Home Loan Tax Benefits 2026: Section 24(b), 80C, Old vs New Regime",
  desc="Home loan tax benefits explained: interest deduction under Section 24(b), principal under 80C, joint loans, let-out property and what the new regime allows.",
  h1="Home loan tax benefits: what you can claim in 2026",
  intro="A home loan can reduce your tax, but most of the benefit is available only under the old tax regime. Here is what each section allows and how the new regime differs.",
  secs=[("Old regime", ["ul:Section 24(b): interest up to ₹2 lakh a year on a self-occupied home, once construction is complete.|Section 80C: principal repaid, within the overall ₹1.5 lakh 80C limit, along with stamp duty and registration in the year paid.|Joint borrowers who are also co-owners can each claim their own share."]),
        ("New regime", ["The new regime does not allow interest deduction on a self-occupied home or the 80C principal deduction. Interest on a let-out property can still be set off against its rental income."]),
        ("Choosing a regime", ["If your home loan interest and other deductions are large, the old regime may still save more. Use the income tax calculator to compare both with your own numbers, and confirm with a tax professional."])],
  faqs=[("Can I claim both HRA and home loan interest?", "Under the old regime, yes, if you live in a rented home in a different city from the property or meet other conditions."), ("Is pre-construction interest deductible?", "Yes, under the old regime, in five equal parts from the year construction completes, within the ₹2 lakh limit.")]),
 dict(slug="how-much-home-loan-can-i-get", cat="loans", calcs=["hlelig", "ltv", "hlemi"], pick=("loan", "Home loan"),
  title="How Much Home Loan Can I Get on My Salary? FOIR and LTV Explained",
  desc="How lenders size a home loan: share of income for EMIs (FOIR), loan-to-value limits set by RBI, age, credit score and how a co-applicant helps.",
  h1="How much home loan can you get on your salary?",
  intro="Lenders work out two limits and lend the lower one: what your income can repay, and what share of the property's value RBI allows them to lend.",
  secs=[("Income limit (FOIR)", ["Most lenders keep all EMIs, including the new one, within about 40–60% of take-home income depending on income level. At ₹1 lakh a month, 8.5% and 20 years, a 50% limit supports a loan of roughly ₹57 lakh."]),
        ("Property limit (LTV)", ["RBI caps home loans at 90% of the property value up to ₹30 lakh, 80% for ₹30–75 lakh and 75% above ₹75 lakh. The rest is your down payment."]),
        ("Ways to qualify for more", ["ul:Add an earning co-applicant|Close small loans or card dues first|Choose a longer tenure (within your retirement age)|Keep your credit score high"])],
  faqs=[("Is stamp duty included in the loan?", "Usually not; plan it separately along with registration."), ("Can self-employed people get the same amount?", "Yes, based on ITR income, though lenders may ask for more documents.")]),
 dict(slug="sip-vs-lump-sum", cat="investing", calcs=["sip", "lumpsum", "elss"], pick=("invest", "SIP"),
  title="SIP vs Lump Sum: Which Is Better When Markets Are High?",
  desc="SIP vs lump sum investing in mutual funds: how each works, what history suggests, the role of an STP, and how to choose based on your cash flow and comfort with risk.",
  h1="SIP vs lump sum: how to choose, especially when markets feel high",
  intro="If you earn monthly, a SIP is the natural way to invest. If you already have a large amount, the choice is between investing now or staggering it. Neither is always better.",
  secs=[("What a lump sum does", ["Investing at once keeps more money in the market for longer, which has tended to help over long periods, but you carry the full impact of any fall right after you invest."]),
        ("What a SIP or STP does", ["Spreading purchases buys more units when prices are low and fewer when high, which reduces the regret of bad timing. A systematic transfer plan (STP) parks the lump sum in a debt fund and moves it into equity over 6–12 months."]),
        ("How to decide", ["ul:Money needed within 3 years: equity is usually not suitable either way.|Comfortable with short-term falls: lump sum or a short STP.|Worried about timing: STP over 6–12 months."])],
  faqs=[("Is SIP return higher than lump sum?", "Not necessarily; it depends on the market path. SIPs reduce timing risk rather than raising returns."), ("Can I start with as little as ₹500?", "Many schemes allow SIPs from ₹100–₹500.")]),
 dict(slug="are-small-finance-bank-fds-safe", cat="deposits", calcs=["fd", "rd"], pick=("invest", "Fixed Deposits"),
  title="Are Small Finance Bank FDs Safe? DICGC Cover Explained",
  desc="How safe small finance bank FDs are: RBI regulation, DICGC insurance up to ₹5 lakh per depositor per bank, and how to spread larger deposits.",
  h1="Are small finance bank FDs safe?",
  intro="Small finance banks often pay more on FDs than large banks. They are scheduled commercial banks regulated by RBI, and their deposits carry the same DICGC insurance as any other bank.",
  secs=[("What DICGC covers", ["DICGC insures up to ₹5 lakh per depositor per bank, covering principal and interest together, across all branches of that bank. Accounts held in different capacities (for example single and joint) are counted separately."]),
        ("Above ₹5 lakh", ["Amounts above the cover depend on the bank's own health. Spreading deposits across banks keeps each within the insured limit."]),
        ("What to check", ["ul:The bank's latest capital ratio and asset quality in its annual report|Premature withdrawal rules and penalty|Whether the rate is for a specific special tenure"])],
  faqs=[("Are NBFC and company FDs covered by DICGC?", "No. Only bank deposits are insured. Corporate FDs depend on the company's credit rating."), ("How quickly does DICGC pay?", "Under the current law, depositors of a bank under certain RBI restrictions can receive insured amounts within about 90 days.")]),
 dict(slug="how-to-check-credit-score-free", cat="loans", calcs=["elig", "plemi"], pick=("loan", "Personal loan"),
  title="How to Check Your Credit Score for Free in India",
  desc="Where to get your free credit report from CIBIL, Experian, Equifax and CRIF, what to look for, and how to dispute errors before you apply for a loan.",
  h1="How to check your credit score for free, and what to look for",
  intro="Every person can get a free full credit report once a year from each of India's four credit bureaus. Checking your own report is a soft enquiry and does not lower your score.",
  secs=[("Where to get it", ["ul:TransUnion CIBIL, Experian, Equifax and CRIF High Mark each give one free full report a year on their own websites.|Many banks and card apps also show a score; use the bureau's own report when you want to dispute something."]),
        ("What to check", ["ul:Every loan and card listed is actually yours|Closed loans show as 'closed', not 'settled' or 'written off'|No late payments you did not make|Your name, PAN and address are correct"]),
        ("Fixing errors", ["Raise a dispute on the bureau's website; it checks with the lender. If the bureau or lender does not resolve it within the time RBI allows, you can complain to the RBI Ombudsman."])],
  faqs=[("How often is my score updated?", "Lenders now report to bureaus at least every fortnight, so changes show faster than before."), ("Is a 'settled' loan bad?", "Yes; it tells lenders you did not repay in full. Paying the balance and getting it marked 'closed' helps.")]),
 dict(slug="no-cost-emi-explained", cat="loans", calcs=["ccemi", "apr"], pick=("loan", "Personal loan"),
  title="No-Cost EMI Explained: Is It Really Free?",
  desc="How no-cost EMI works on cards and shopping apps, where the hidden costs are (GST on interest, processing fees, lost discounts) and how to check before you buy.",
  h1="No-cost EMI: how it works and what it can still cost you",
  intro="No-cost EMI splits a purchase into instalments that add up to the price. The interest still exists; the seller or brand gives it back to you as an upfront discount.",
  secs=[("Where the cost hides", ["ul:GST at 18% is charged on the interest portion each month, even though the interest is offset by the discount.|Some banks add a processing fee.|You may lose a cash-payment discount that was larger than the 'free' interest."]),
        ("When it makes sense", ["If there is no processing fee, you would not get a better cash price, and you can pay every instalment on time, a no-cost EMI can be close to free."]),
        ("Watch your card limit", ["The full purchase amount is blocked on your credit limit at once and frees up as you pay, which can raise your card utilisation and briefly affect your score."])],
  faqs=[("Does no-cost EMI affect my credit score?", "Only through higher card utilisation, and late payments if you miss one."), ("Can I prepay a no-cost EMI?", "Usually yes, but the discount may be reversed. Check the terms.")]),
 dict(slug="how-to-spot-fake-loan-apps", cat="loans", calcs=["apr", "plemi"], pick=("loan", "Personal loan"),
  title="How to Spot a Fake Loan App: 8 Warning Signs and What to Do",
  desc="Warning signs of illegal digital loan apps, how to check that a lender is RBI-regulated, and where to report harassment or fraud.",
  h1="How to spot a fake loan app before it costs you",
  intro="Illegal loan apps lure people with instant money, then charge huge fees and harass borrowers. RBI's digital lending rules give you clear ways to check a lender before you share anything.",
  secs=[("Warning signs", ["ul:No bank or NBFC name, or one you cannot find on RBI's website|No Key Fact Statement showing APR and all charges|Asks for access to your contacts, photos or gallery|Deducts large 'fees' before disbursal|Pressure to decide in minutes|Loan offered by WhatsApp or SMS from an unknown number|Upfront payment asked before the loan is released|Threats or messages to your contacts"]),
        ("How to check", ["Every legitimate digital loan must come from an RBI-regulated bank or NBFC, named in the app and on the KFS. You can verify NBFCs on RBI's website."]),
        ("If something has gone wrong", ["ul:Report financial fraud to the cybercrime helpline 1930 or cybercrime.gov.in|Report unregistered lenders on RBI's Sachet portal|Complain about a regulated lender to the RBI Ombudsman"])],
  faqs=[("Is a loan from an illegal app legally recoverable?", "Speak to a lawyer; but never ignore threats. Report them to the police and cybercrime portal."), ("Does Kakani Wealth offer instant loans?", "No. We do not lend or arrange loans, and we never ask for OTPs, PAN or bank details.")]),
 dict(slug="personal-loan-foreclosure-charges", cat="loans", calcs=["prepay", "plemi"], pick=("loan", "Personal loan"),
  title="Personal Loan Foreclosure and Prepayment Charges Explained",
  desc="When you can close a personal loan early, typical foreclosure charges on fixed-rate loans, RBI's rules for floating-rate loans, and how to work out if it saves money.",
  h1="Closing a personal loan early: charges and whether it pays",
  intro="Most personal loans are fixed-rate, and lenders may charge a foreclosure fee (often a few percent of the outstanding amount, plus GST) if you close early. Prepaying still usually saves money if plenty of tenure remains.",
  secs=[("What the rules say", ["RBI does not allow prepayment charges on floating-rate loans taken by individuals for non-business purposes. Fixed-rate loans can carry charges, which must be stated in the Key Fact Statement."]),
        ("Does it pay?", ["Compare the interest you will save over the remaining tenure with the foreclosure charge and GST. Early in the loan, savings are larger because most of each EMI is still interest."]),
        ("Steps", ["ul:Ask the lender for a foreclosure statement|Pay through the official channel only|Collect a no-dues certificate|Check your credit report a month later shows the loan as closed"])],
  faqs=[("Is there a lock-in before foreclosure?", "Many lenders allow foreclosure only after 6–12 EMIs; check your agreement."), ("Will closing early lower my score?", "No; a loan closed in full is positive. 'Settled' status is what hurts.")]),
 dict(slug="credit-card-vs-personal-loan", cat="loans", calcs=["ccemi", "plemi", "apr"], pick=("loan", "Personal loan"),
  title="Credit Card or Personal Loan for an Emergency: Which Costs Less?",
  desc="Compare a credit card, card EMI and a personal loan for urgent expenses: interest, fees, speed and the impact on your credit score.",
  h1="Credit card or personal loan for an emergency?",
  intro="For a few weeks, a credit card within the interest-free period is the cheapest option. For anything longer, card interest (often 36–45% a year) is far costlier than a personal loan or a card EMI.",
  secs=[("Under 50 days", ["Pay with the card and clear the full bill by the due date: no interest at all. Avoid cash withdrawals on a card; they charge interest from day one plus a fee."]),
        ("A few months", ["Converting the spend to a card EMI, or a pre-approved loan on the card, usually costs much less than revolving the balance, but check processing fees and GST."]),
        ("A year or more", ["A personal loan at a fixed rate with a clear EMI is usually cheapest for larger amounts, and keeps your card utilisation low."])],
  faqs=[("Does paying only the minimum due hurt?", "It avoids a late fee but interest runs on the whole balance at high rates."), ("Which is faster?", "Both can be instant if pre-approved; otherwise a card is immediate.")]),
 dict(slug="emergency-fund-fd-or-liquid-fund", cat="deposits", calcs=["fd", "rd"], pick=("invest", "Fixed Deposits"),
  title="Emergency Fund: Savings Account, FD or Liquid Fund?",
  desc="How much to keep in an emergency fund and where: savings account, sweep-in FD or liquid mutual fund, compared on access, safety, returns and tax.",
  h1="Where to keep your emergency fund",
  intro="An emergency fund of about six months' expenses stops a job loss or hospital bill from turning into high-interest debt. Where you keep it matters less than keeping it safe and quick to reach.",
  secs=[("Three good places", ["ul:Savings account: instant access, lowest return.|Sweep-in or flexi FD: earns FD interest, breaks automatically when needed.|Liquid mutual fund: usually redeemed within one business day; not guaranteed, but low risk."]),
        ("A simple split", ["Keep one month's expenses in savings, and the rest in a sweep-in FD or liquid fund. Do not keep it in equity funds; they can fall exactly when you need the money."]),
        ("Tax", ["FD and liquid fund gains are both taxed at your slab rate, so choose on access and safety rather than tax."])],
  faqs=[("Is a liquid fund safe?", "It holds very short-term debt and is low risk, but not insured like a bank deposit."), ("How big should the fund be?", "Six months of essential expenses is a common target; more if income is irregular.")]),
 dict(slug="cibil-vs-experian-vs-equifax-vs-crif", cat="loans", calcs=["elig", "plemi"], pick=("loan", "Personal loan"), popular=True,
  title="CIBIL vs Experian vs Equifax vs CRIF: Why Your Scores Differ",
  desc="India's four credit bureaus compared: why your CIBIL, Experian, Equifax and CRIF scores differ, which one lenders use, and how to keep all four healthy.",
  h1="CIBIL vs Experian vs Equifax vs CRIF: why your credit scores are different",
  take=["India has four RBI-licensed credit bureaus; each builds its own score from the data lenders send it.", "Differences of 20–50 points between bureaus are normal and usually come from timing or missing accounts.", "Lenders choose which bureau to check; many check more than one.", "Fix errors at the bureau that shows them; one free full report a year from each."],
  intro="You check your score on one app and see 780, then a lender tells you it is 742. Neither is wrong. India has four credit information companies, and each calculates its own score from the data it holds.",
  secs=[("The four bureaus", ["tbl:Bureau|Score range|What to know;;TransUnion CIBIL|300–900|The oldest and most widely quoted; many banks check it first;;Experian|300–900|Common with NBFCs and fintech lenders;;Equifax|300–900|Used by many banks and microfinance lenders;;CRIF High Mark|300–900|Strong in microfinance and small-ticket loans",
         "All four are licensed by RBI under the Credit Information Companies (Regulation) Act, 2005, and every regulated lender must report to all of them."]),
        ("Why the scores differ", ["ul:Timing: lenders report on different dates, so one bureau may have last month's payment and another may not yet.|Missing accounts: a small loan or card may reach one bureau before the others.|Different models: each bureau weighs repayment history, utilisation, credit age and enquiries in its own way.|Errors: a mismatched PAN or a wrongly reported default can sit with only one bureau."]),
        ("Which score matters", ["The one your lender pulls. Banks often use CIBIL, but many lenders check two bureaus. Rather than chasing one number, keep all four reports clean."]),
        ("How to check all four for free", ["Each bureau gives one free full credit report a year on its own website. Spread them through the year, roughly one every three months, to keep a regular eye on your record."]),
        ("If one bureau shows an error", ["ul:Raise a dispute directly with that bureau online; it must check with the lender.|Keep the lender's no-dues or closure letter ready.|If the issue is not resolved within RBI's time limits, complain to the RBI Ombudsman. RBI rules also provide compensation when bureaus or lenders delay corrections beyond the deadline."]),
        ("Keeping every score healthy", ["ul:Pay all EMIs and the full card bill on time; set auto-debit.|Keep card use below about 30% of the limit.|Do not close your oldest card without reason; it lengthens your credit history.|Space out loan applications."])],
  faqs=[("Is a 50-point difference a problem?", "Usually not. Check both reports for missing payments or accounts if the gap is larger."), ("Does checking my own score lower it?", "No. Only lender enquiries after you apply count as hard enquiries."), ("What is a good score?", "750 or more is generally treated as good by most lenders, though each sets its own cut-offs.")]),
 dict(slug="debt-funds-vs-fd", cat="investing", calcs=["fd", "lumpsum"], pick=("invest", "Mutual Funds"), popular=True,
  title="Debt Funds vs FD: Which Is Better for You in 2026?",
  desc="Debt mutual funds vs fixed deposits compared on returns, risk, liquidity, tax after the 2023 change and safety, with a table and examples of when each fits.",
  h1="Debt funds vs fixed deposits: which suits your money?",
  take=["FDs give a fixed, known return; debt fund returns move with interest rates and credit quality.", "Since 1 April 2023, gains on most new debt fund investments are taxed at your slab rate, like FD interest.", "Debt funds still defer tax until you sell and allow partial withdrawals without breaking anything.", "Bank FDs carry DICGC cover up to ₹5 lakh per bank; debt funds have no such insurance."],
  intro="For years debt funds had a clear tax edge over FDs. That changed in 2023. Today the choice is mostly about predictability, liquidity and when you pay tax.",
  secs=[("Side by side", ["tbl:Feature|Fixed deposit|Debt mutual fund;;Return|Fixed for the tenure|Varies with rates and holdings;;Safety|DICGC cover up to ₹5 lakh per bank|No insurance; depends on the fund's portfolio;;Liquidity|Premature withdrawal with penalty|Redeem any business day; exit load in some funds;;Tax|Interest taxed every year at slab rate|Gains taxed at slab rate, only when you sell;;TDS|Deducted above the threshold|No TDS for resident investors;;Minimum|Often ₹1,000–₹10,000|Often ₹100–₹5,000"]),
        ("How the 2023 tax change affects you", ["Debt funds bought on or after 1 April 2023 no longer get indexation or a lower long-term rate; gains are added to income and taxed at your slab rate whatever the holding period. Units bought before that date keep their older treatment."]),
        ("Where debt funds still help", ["ul:Tax only when you redeem, so interest compounds untaxed meanwhile.|Withdraw any amount without breaking a whole deposit.|Liquid and overnight funds suit emergency money that may be needed at short notice."]),
        ("Where FDs win", ["ul:You want a guaranteed number on a fixed date.|Senior citizens wanting regular interest at a higher senior rate.|You are uncomfortable seeing even small value changes."]),
        ("Choosing", ["Use FDs for fixed-date goals and for money you never want to see fall. Consider short-duration or liquid funds for flexible money you may need at any time. Read the scheme's riskometer and portfolio before investing."])],
  faqs=[("Can a debt fund lose money?", "Yes, occasionally, when rates rise sharply or a holding defaults. Short-duration funds move less."), ("Are debt funds good for senior citizens?", "Some seniors combine both: FDs for income, a liquid fund for flexibility.")]),
 dict(slug="tax-saver-fd-vs-regular-fd", cat="deposits", calcs=["fd", "tax"], pick=("invest", "Fixed Deposits"),
  title="Tax Saver FD vs Regular FD: Differences, Lock-in and Tax",
  desc="Tax saver FD vs regular FD: the 5-year lock-in, Section 80C deduction under the old regime, interest tax, rates and who each one suits.",
  h1="Tax saver FD vs regular FD: which one should you choose?",
  take=["A tax saver FD gives a Section 80C deduction of up to ₹1.5 lakh, but only under the old tax regime.", "It has a 5-year lock-in: no premature withdrawal and no loan against it.", "Interest on both is taxable at your slab rate.", "Under the new regime, a regular FD is usually the more flexible choice."],
  intro="A tax saver FD is a 5-year bank deposit that lets you claim a deduction under Section 80C. The deduction helps only if you file under the old regime and have room left in your ₹1.5 lakh 80C limit.",
  secs=[("Key differences", ["tbl:Feature|Tax saver FD|Regular FD;;Tenure|Exactly 5 years|7 days to 10 years;;Premature withdrawal|Not allowed|Allowed with penalty;;Loan against it|Not allowed|Usually allowed;;Tax deduction|Up to ₹1.5 lakh under 80C (old regime)|None;;Interest tax|Slab rate, yearly|Slab rate, yearly;;Maximum|₹1.5 lakh a year|No limit"]),
        ("Who it suits", ["ul:Old-regime taxpayers in the 20% or 30% slab with unused 80C room|Savers who want a guaranteed, low-risk 80C option|People who will not need the money for five years"]),
        ("Compare it with other 80C options", ["PPF (15 years, tax-free interest), ELSS (3-year lock-in, market-linked) and principal repaid on a home loan all share the same ₹1.5 lakh limit. Tax saver FDs have the advantage of a fixed return but the disadvantage of taxable interest."]),
        ("If you use the new regime", ["Section 80C does not apply, so a tax saver FD only adds a lock-in. A regular FD at a similar rate gives the same return with flexibility."])],
  faqs=[("Can a joint holder claim the deduction?", "Only the first holder can claim 80C."), ("Is TDS deducted on tax saver FDs?", "Yes, on interest above the threshold, unless you submit Form 15G or 15H if eligible.")]),
 dict(slug="std-in-cibil-report-meaning", cat="loans", calcs=["elig"], pick=("loan", "Personal loan"), popular=True,
  title="STD, SMA, SUB, DBT, LSS in CIBIL: What Each Status Means",
  desc="What STD, SMA, SUB, DBT, LSS, XXX and days-past-due numbers mean in your CIBIL report, how lenders read them, and how to move back to STD.",
  h1="STD in your CIBIL report: what it means, and the other status codes",
  take=["STD (standard) means the account is paid on time, which is what you want on every line.", "SMA, SUB, DBT and LSS show increasing levels of overdue payment.", "Days past due (DPD) shows exactly how late each month's payment was.", "Paying overdue amounts moves the account back to STD, but the history stays for a time."],
  intro="Your credit report shows a payment history grid for every loan and card. Each month carries either a number of days past due or a short status code. Knowing what they mean tells you exactly what a lender will see.",
  secs=[("Status codes explained", ["tbl:Code|Meaning|How lenders view it;;STD / 000|Standard: paid on time|Positive;;SMA-0|1–30 days overdue|Early warning;;SMA-1|31–60 days overdue|Concern;;SMA-2|61–90 days overdue|Serious concern;;SUB|Sub-standard: non-performing for up to 12 months|Major negative;;DBT|Doubtful: non-performing for over 12 months|Major negative;;LSS|Loss: considered unrecoverable|Most severe;;XXX|No data reported for that month|Neutral, but check why"]),
        ("Reading days past due", ["A number such as 030 means the payment was 30 days late that month. A run of 000 or STD across 36 months is the strongest signal of reliability."]),
        ("Getting back to STD", ["ul:Clear the overdue amount and any penalty with the lender.|Ask the lender to update the bureaus and get written confirmation.|Keep paying on time; recent months weigh more than old ones.|Avoid 'settling' for less than the dues if you can; 'settled' status hurts for years."]),
        ("If a wrong code appears", ["Dispute it on the bureau's website with proof of payment. The bureau checks with the lender and corrects confirmed errors."])],
  faqs=[("Does one SMA-0 month matter?", "It is a small negative, especially if recent, but a long clean history outweighs it."), ("How long does a default stay?", "Payment history is shown for several years; its impact fades as clean months add up.")]),
 dict(slug="salary-advance-vs-personal-loan", cat="loans", calcs=["plemi", "apr"], pick=("loan", "Personal loan"),
  title="Salary Advance vs Personal Loan: Cost, Limits and Risks",
  desc="Salary advance from your employer, earned-wage apps and personal loans compared on cost, limit, repayment and credit score impact, with when each fits.",
  h1="Salary advance or personal loan: which should you use?",
  take=["An employer salary advance is often interest-free but limited to one or two months' pay.", "App-based salary advances are short-term loans from lenders and can be expensive once fees are counted.", "Personal loans cost more upfront but spread repayment over months or years.", "Check the APR and lender name on any app before borrowing."],
  intro="A salary advance means getting part of your pay before payday. It can come from your employer, from an app linked to a lender, or be replaced by a short personal loan. The costs are very different.",
  secs=[("Three options compared", ["tbl:Option|Who lends|Typical cost|Repayment;;Employer advance|Your company|Often no interest|Deducted from next salaries;;Salary advance app|An RBI-regulated bank or NBFC through the app|Fees and interest; check the APR|Usually on next payday;;Personal loan|Bank or NBFC|Interest plus processing fee|EMIs over months or years"]),
        ("When an advance makes sense", ["For a one-off, small gap of a few weeks, an employer advance or a credit card within its interest-free period usually costs least."]),
        ("When a personal loan fits", ["For larger amounts or needs that will take months to repay, an EMI-based loan avoids rolling one advance into the next."]),
        ("Warning signs", ["ul:Repeated advances every month signal a budget gap, not a timing gap.|Apps that do not name the regulated lender or show a Key Fact Statement.|Small loan amounts with very large flat 'convenience fees'."])],
  faqs=[("Does an app salary advance affect my credit score?", "Yes, it is usually a loan reported to the bureaus; late repayment hurts."), ("Can my employer refuse an advance?", "Yes; it is at the company's discretion and policy.")]),
 dict(slug="key-fact-statement-loan", cat="loans", calcs=["apr", "flat"], pick=("loan", "Personal loan"),
  title="Key Fact Statement (KFS) for Loans: What It Shows and Why It Matters",
  desc="RBI's Key Fact Statement explained: APR, all fees, repayment schedule, recovery and grievance details, and how to use it to compare loan offers.",
  h1="The Key Fact Statement: the one page to read before any loan",
  take=["RBI requires lenders to give a Key Fact Statement before you sign a retail or MSME loan.", "It shows the APR, every fee, the repayment schedule and grievance contacts in a standard format.", "Charges not in the KFS cannot be charged later without your consent.", "Ask for the KFS from every lender and compare APRs side by side."],
  intro="The Key Fact Statement, or KFS, is a short standard sheet that summarises the real cost and terms of a loan. Because every regulated lender uses the same format, it is the easiest way to compare offers honestly.",
  secs=[("What the KFS contains", ["ul:Loan amount, tenure and number of instalments|Interest rate type (fixed or floating) and the APR|All fees: processing, insurance, documentation, valuation|Repayment schedule|Penal charges for late payment|Recovery agent and grievance officer details|Cooling-off period for digital loans"]),
        ("How to use it", ["Line up KFSs from two or three lenders and compare APR, total amount payable and prepayment terms. A lower rate with higher fees can cost more than a slightly higher rate with no fees."]),
        ("Your rights", ["Lenders cannot charge fees that were not disclosed in the KFS without your explicit consent. Digital loans come with a cooling-off period in which you can exit by repaying the principal and proportionate APR, without penalty."])],
  faqs=[("Is a KFS needed for credit cards?", "Cards have their own Most Important Terms and Conditions document; the KFS rules cover loans."), ("What if a lender refuses to give a KFS?", "That is a red flag. Complain to the lender's grievance officer and then the RBI Ombudsman.")]),
 dict(slug="credit-card-against-fd", cat="deposits", calcs=["fd", "ccemi"], pick=("invest", "Fixed Deposits"),
  title="Credit Card Against FD: How It Works, Limits and Who It Suits",
  desc="How a secured credit card against a fixed deposit works: credit limit, interest on the FD, building a credit score from scratch, and the risks.",
  h1="Credit card against an FD: building credit with a deposit",
  take=["Banks issue a secured card with a limit of roughly 75–90% of your FD.", "Your FD keeps earning interest but is under lien while the card is active.", "It is one of the easiest ways to build a credit history from scratch.", "Unpaid card dues can be recovered from the FD."],
  intro="If you are new to credit or rebuilding a low score, a secured card backed by a fixed deposit is often easy to get. You use it like any credit card, and on-time payments build your credit history.",
  secs=[("How it works", ["ul:Open an FD with the issuing bank, often from ₹10,000–₹20,000.|The bank marks a lien on it and issues a card with a limit as a share of the deposit.|The FD continues to earn its normal interest.|Close the card and the lien is removed."]),
        ("Who it suits", ["ul:Students and first-time earners with no credit history|People rebuilding a score after defaults|Anyone who cannot meet unsecured card income criteria"]),
        ("Risks", ["Interest on unpaid balances is as high as on regular cards. If you do not pay, the bank can recover dues from the FD and report the default to the bureaus."])],
  faqs=[("Can I break the FD while using the card?", "Not without closing or reducing the card limit."), ("Does it really improve my score?", "Yes, it is reported like any card, so on-time payments build history.")]),
 dict(slug="how-to-change-emi-date", cat="loans", calcs=["emi", "plemi"], pick=("loan", "Personal loan"),
  title="How to Change the EMI Date of a Loan: Steps and Charges",
  desc="How to change your loan EMI date: the request, broken-period interest, new mandate setup, typical charges and what to check before you ask.",
  h1="How to change your loan's EMI date",
  take=["Most lenders allow an EMI date change on request, though some limit how often.", "Expect broken-period interest for the extra days between the old and new dates.", "A new auto-debit mandate may be needed.", "Avoid missing the current EMI while the change is processed."],
  intro="If your EMI falls a few days before your salary arrives, moving the date can prevent bounces and late fees. Most lenders allow it, with some cost and paperwork.",
  secs=[("Steps", ["ul:Check your loan agreement or app for an EMI date change option.|Raise a request through the lender's app, website or branch.|Confirm the broken-period interest and any fee.|Sign a new NACH or UPI AutoPay mandate if asked.|Keep paying on the old date until the lender confirms the change."]),
        ("What it costs", ["When the date moves later, you pay interest for the extra days, called broken-period interest, usually added to the next EMI. Some lenders also charge a small fee plus GST."]),
        ("Alternatives", ["Ask your employer to shift salary credit, or keep a small buffer in the EMI account so a short gap never causes a bounce."])],
  faqs=[("Will changing the EMI date affect my credit score?", "No, as long as no EMI is missed during the change."), ("Can I change it more than once?", "Lenders often limit changes to once or twice over the loan.")]),
 dict(slug="mutual-fund-kyc-status", cat="kyc", calcs=["sip", "lumpsum"], pick=("invest", "Mutual Funds"), popular=True,
  title="Mutual Fund KYC Status: Validated, Registered, On Hold – What to Do",
  desc="What KYC Validated, KYC Registered and On Hold mean for mutual fund investors, how to check your KYC status online, and how to fix it so you can invest with any fund house.",
  h1="Mutual fund KYC status: what Validated, Registered and On Hold mean",
  take=["Your mutual fund KYC is held by a KYC Registration Agency (KRA) and shared with every fund house.", "'KYC Validated' lets you invest with any fund house without further checks.", "'KYC Registered' usually lets you continue with fund houses you already use, but new ones may ask you to redo KYC.", "'On Hold' or 'Rejected' blocks new investments until you fix the flagged detail."],
  intro="Before you can start a SIP or buy any mutual fund, your KYC (know your customer) record must be in order. Since 2024, KRAs check records against official databases and show one of a few statuses. Each status tells you what you can do next.",
  secs=[("What each status means", ["tbl:Status|What it means|What you can do;;KYC Validated|Details verified against official records (for example Aadhaar or Income Tax data)|Invest with any fund house;;KYC Registered|KYC done with officially valid documents but not validated against source records|Continue with existing fund houses; a new fund house may ask you to redo KYC;;On Hold|A detail could not be verified, such as mobile, email or address|Fix the flagged detail, then invest;;Rejected|Documents or details did not match|Redo KYC with correct documents"]),
        ("How to check your KYC status", ["ul:Visit the website of any KRA (CVL KRA, NDML, CAMS KRA, KFintech KRA or DotEx) and enter your PAN.|You see the status and which KRA holds your record.|Check that your mobile number and email are the ones you use, because they are verified by OTP."]),
        ("Why records go 'On Hold'", ["ul:Mobile number or email not verified, or shared with another investor|PAN not linked with Aadhaar|Address proof that cannot be validated against its source|Old paper KYC from before digital verification"]),
        ("How to fix it", ["Most fixes are online. Update and verify your mobile and email through the KRA or a fund house; link PAN with Aadhaar on the Income Tax portal if not done; or complete a fresh Aadhaar-based e-KYC. If you used a non-Aadhaar document for address, redoing KYC with Aadhaar usually moves the status to Validated."]),
        ("Keep it clean", ["ul:Use your own mobile and email, not a family member's.|Update address and contact details whenever they change.|Keep your bank account and nominee details current with each fund house."]),
        ("Need help?", ["Kakani Wealth helps clients check KYC status and complete fresh KYC with the fund house's or KRA's own online process. We never ask you to share OTPs."])],
  faqs=[("Do I need separate KYC for each fund house?", "No. One KYC record with a KRA is shared across fund houses."), ("Is CKYC the same as mutual fund KYC?", "Central KYC (CKYC) is a separate national registry; many fund houses check both."), ("Can NRIs complete KYC online?", "Many fund houses allow it with overseas address proof and video verification; rules vary.")]),
 dict(slug="link-pan-with-aadhaar", cat="kyc", calcs=["tax"], pick=("invest", "Mutual Funds"), popular=True,
  title="How to Link PAN with Aadhaar Online and Check Link Status",
  desc="Step-by-step: check whether your PAN is linked with Aadhaar, link it on the Income Tax portal, pay the late fee if needed, and what an inoperative PAN means for investments.",
  h1="How to link PAN with Aadhaar, and what happens if you don't",
  take=["Most PAN holders must link PAN with Aadhaar; an unlinked PAN becomes inoperative.", "Check your status free on the Income Tax e-filing portal without logging in.", "A late fee applies for linking after the deadline, paid through the portal before you submit the request.", "With an inoperative PAN, refunds stop, TDS can be higher and KYC-dependent investments can be blocked."],
  intro="Linking your PAN with Aadhaar is required for most taxpayers. If they are not linked, the PAN becomes inoperative, which affects tax refunds, TDS and investments such as mutual funds.",
  secs=[("Check your link status", ["ul:Go to the Income Tax e-filing portal.|Under Quick Links, choose 'Link Aadhaar Status'.|Enter PAN and Aadhaar numbers to see whether they are linked."]),
        ("Link them online", ["ul:On the portal, choose 'Link Aadhaar' under Quick Links.|Enter PAN, Aadhaar and your name as on Aadhaar, and verify with the OTP sent to your Aadhaar-linked mobile.|If the deadline has passed, first pay the late fee through 'e-Pay Tax' on the portal, then submit the link request.|Linking usually reflects within a few days; check the status again."]),
        ("If the names or dates do not match", ["Linking fails when your name, date of birth or gender differ between PAN and Aadhaar. Correct the record that is wrong (PAN through the PAN service provider, Aadhaar through UIDAI), then try again."]),
        ("Effects of an inoperative PAN", ["tbl:Area|What happens;;Income tax refunds|Not issued while PAN is inoperative;;TDS and TCS|Can be deducted at a higher rate;;Mutual funds and demat|KYC may go on hold, blocking new investments;;Bank and high-value transactions|PAN-based checks can fail"]),
        ("Who is exempt", ["Some categories, such as certain non-residents, people above a set age and residents of specified states, are exempt from linking. Check the current list on the Income Tax portal before assuming an exemption."])],
  faqs=[("Does linking need any documents?", "No. Only PAN, Aadhaar and the OTP sent to your Aadhaar-linked mobile."), ("How long does it take to reflect?", "Usually a few working days after a successful request."), ("Will my investments be affected while it is unlinked?", "Mutual fund KYC can go on hold, so new SIPs or purchases may be blocked until you link.")]),
 dict(slug="ais-form-26as-explained", cat="tax", calcs=["tax", "fd"], pick=("invest", "Mutual Funds"),
  title="AIS and Form 26AS Explained: How to Download and Check Them",
  desc="What the Annual Information Statement and Form 26AS show, how to download them from the Income Tax portal, and how to check FD interest, dividends and mutual fund sales before filing.",
  h1="AIS and Form 26AS: what they show and how to use them before filing",
  take=["Form 26AS shows tax deducted or collected against your PAN and taxes you paid.", "The Annual Information Statement (AIS) is wider: interest, dividends, securities and mutual fund transactions, and more.", "Both are free on the Income Tax e-filing portal.", "Match them with your own records before filing; give feedback on any wrong entry."],
  intro="The Income Tax Department already knows a lot about your income: FD interest, dividends, salary TDS, share and mutual fund sales. AIS and Form 26AS show you what it knows, so you can file a return that matches and avoid notices.",
  secs=[("What each statement contains", ["tbl:Statement|Main contents;;Form 26AS|TDS and TCS against your PAN, advance and self-assessment tax paid, refunds;;AIS|Everything in 26AS plus savings and FD interest, dividends, mutual fund and share transactions, rent received, foreign remittances and more;;TIS (Taxpayer Information Summary)|A summary of AIS by income category, used to pre-fill returns"]),
        ("How to download", ["ul:Log in to the Income Tax e-filing portal.|For AIS: open the 'Annual Information Statement (AIS)' section and download AIS or TIS as PDF or JSON (the PDF password is usually your PAN in lower case plus date of birth).|For Form 26AS: choose 'View Form 26AS' under the e-File menu, which opens the TRACES site."]),
        ("What to check before filing", ["ul:Interest from every bank and post office account, including FDs you forgot|Dividends from shares and mutual funds|Capital gains from mutual fund redemptions and share sales|Salary and TDS from each employer if you changed jobs"]),
        ("If something is wrong", ["Use the feedback option against the entry in AIS to say it is duplicate, not yours or a different amount. The source (bank, fund house, company) is asked to confirm, and your feedback is recorded."])],
  faqs=[("Is AIS available for all past years?", "AIS covers recent financial years; 26AS covers earlier years too."), ("Do I pay tax on everything in AIS?", "Not necessarily; AIS shows gross figures. Your return should reflect the correct taxable amount with exemptions and costs.")]),
 dict(slug="how-to-check-epf-balance", cat="kyc", calcs=["epf", "retire"], pick=("invest", "Mutual Funds"), popular=True,
  title="How to Check EPF Balance: UAN Passbook, UMANG, SMS and Missed Call",
  desc="Four ways to check your EPF balance with your UAN: EPFO passbook portal, UMANG app, SMS and missed call, plus how to fix a missing contribution or wrong details.",
  h1="How to check your EPF balance: four simple ways",
  take=["Your Universal Account Number (UAN) is the key to checking EPF online.", "Use the EPFO member passbook portal or the UMANG app for a full passbook.", "SMS and missed-call services give a quick balance if your UAN is activated and KYC-linked.", "Report missing employer contributions to your employer first, then through EPFO's grievance portal."],
  intro="Your EPF balance grows every month with your and your employer's contributions plus interest credited yearly. Checking it regularly helps you spot missing contributions early and plan retirement savings.",
  secs=[("Before you start", ["Activate your UAN on the EPFO member portal and link Aadhaar, PAN and your bank account. Many services work only after KYC is approved by your employer."]),
        ("Four ways to check", ["tbl:Method|How|What you see;;EPFO passbook portal|Log in with UAN and password, choose the member ID|Month-wise contributions and interest;;UMANG app|Search EPFO, then 'View Passbook', verify with OTP|Passbook for each employer;;SMS|Send 'EPFOHO UAN' to 7738299899 from your registered mobile|Latest balance and last contribution;;Missed call|Give a missed call to 9966044425 from your registered mobile|Balance by SMS"]),
        ("Reading the passbook", ["ul:Employee share: 12% of basic plus DA|Employer share to EPF: usually 3.67%, with 8.33% going to the pension scheme (EPS)|Interest: credited once a year at the rate EPFO declares"]),
        ("If something is missing", ["ul:Ask your employer's HR or payroll team with your salary slip.|If unresolved, raise a complaint on EPFO's grievance portal (EPFiGMS).|When you change jobs, transfer the old account online so balances are combined under one UAN."]),
        ("Use it in your plan", ["EPF is a strong, low-risk base for retirement. Try the EPF calculator to project your corpus, and the retirement calculator to see whether you need to invest more alongside it."])],
  faqs=[("Can I check EPF without UAN?", "Not reliably; ask your employer for your UAN, or find it on the EPFO member portal."), ("Is EPF interest taxable?", "Interest on employee contributions above ₹2.5 lakh a year (₹5 lakh where the employer does not contribute) is taxable.")]),
 dict(slug="aadhaar-address-update-online", cat="kyc", calcs=["sip"], pick=("invest", "Mutual Funds"),
  title="How to Update Address in Aadhaar Online: Documents and Status",
  desc="Update your Aadhaar address online on myAadhaar: accepted documents, the head-of-family option, fees, tracking the request, and updating your mutual fund and bank KYC afterwards.",
  h1="How to update your address in Aadhaar online",
  take=["Address can be updated online on the myAadhaar portal with an accepted proof of address.", "Without your own proof, you can update using the head of family's Aadhaar with their consent.", "Track the request with the Update Request Number (URN).", "After the update, refresh your KYC with banks and fund houses so records match."],
  intro="Your Aadhaar address is used for e-KYC by banks, fund houses and insurers. If you have moved, updating it online takes a few minutes and avoids mismatches in later KYC checks.",
  secs=[("Update online", ["ul:Log in to the myAadhaar portal with your Aadhaar number and OTP.|Choose 'Document Update' or 'Address Update'.|Enter the new address exactly as on your proof document.|Upload a clear scan of the proof and pay any fee shown.|Note the Update Request Number (URN) to track the request."]),
        ("Accepted proofs (examples)", ["ul:Passport|Bank passbook or statement with photo|Electricity, water or gas bill (recent)|Registered rent or lease agreement|Voter ID or driving licence with address"]),
        ("No proof in your name?", ["Use the head-of-family option: a family member whose Aadhaar shows the new address can approve your update with a relationship document."]),
        ("Fees", ["UIDAI has at times offered free online document updates for limited periods; otherwise a small fee applies. The portal shows the current fee before payment."]),
        ("After the update", ["ul:Download the updated e-Aadhaar.|Update your address with your bank and fund houses; many accept Aadhaar e-KYC.|Check your mutual fund KYC status so it stays 'Validated'."])],
  faqs=[("How long does an address update take?", "Often a few days to a few weeks; track it with the URN."), ("Can I change my name online too?", "Minor corrections may be possible online; larger changes usually need an enrolment centre visit.")]),
 dict(slug="mutual-fund-nominee-update", cat="kyc", calcs=["sip", "swp"], pick=("invest", "Mutual Funds"),
  title="How to Add or Change a Nominee in Mutual Funds Online",
  desc="Why mutual fund nomination matters, how to add or change a nominee online with each fund house or through MF Central, how many nominees you can add, and what happens without one.",
  h1="How to add or change a nominee in your mutual funds",
  take=["A nominee receives your units smoothly if something happens to you; without one, your family faces a long legal process.", "You can add or change nominees online through the fund house, its registrar or MF Central.", "You may add multiple nominees and set each one's share.", "Opting out of nomination requires a formal declaration."],
  intro="Nomination is one of the simplest and most important steps in investing. It tells the fund house who should receive your units, and it saves your family months of paperwork.",
  secs=[("Why it matters", ["Without a nominee, legal heirs usually need a succession certificate or other legal documents to claim the units, which can take months. With a nominee, the transfer is far simpler."]),
        ("How to add or change", ["ul:Log in to MF Central, the fund house's website, or the registrar's portal (CAMS or KFintech).|Choose the folio and the 'Nomination' option.|Add nominee names, relationship, date of birth and share percentage.|Verify with OTP or e-sign; you get a confirmation by email."]),
        ("Rules to know", ["ul:Several nominees can be added, with percentage shares that add up to 100%.|A minor nominee needs a guardian named.|Joint folios: all holders sign the nomination.|Nomination can be changed any number of times."]),
        ("Also check", ["Keep the same nominees across bank accounts, demat, insurance and EPF where it suits your plan, and tell your nominees where your investments are held. A will remains important; nomination makes the transfer easy but legal heirs' rights still follow succession law."])],
  faqs=[("Does a nominee become the owner?", "The nominee receives the units; legal heirs' claims are governed by succession law and any will."), ("Can I nominate someone who is not a relative?", "Yes, nomination does not need to be a relative.")]),
]

import blog_p1, blog_p2, blog_p3, blog_p4, blog_p5, blog_mf, blog_ins, blog_gold, blog_fd, blog_fd2, blog_tax, blog_tax2, blog_tax3, blog_tax4
A = A + blog_fd.ARTS + blog_fd2.ARTS + blog_tax.ARTS + blog_tax2.ARTS + blog_tax3.ARTS + blog_tax4.ARTS + blog_mf.ARTS + blog_ins.ARTS + blog_gold.ARTS + blog_p1.ARTS + blog_p2.ARTS + blog_p3.ARTS + blog_p4.ARTS + blog_p5.ARTS

CALCN = None

def _calcs():
    global CALCN
    if CALCN is None:
        CALCN = dict(B.CALCS + [(k, n) for k, n, *_ in B.CALCS2])
    return CALCN

def _para(x):
    if x.startswith("tbl:"):
        rows = [r.split("|") for r in x[4:].split(";;")]
        return ('<div class="table-wrap"><table class="mk-table"><thead><tr>' + "".join(f"<th>{H.escape(c)}</th>" for c in rows[0]) + "</tr></thead><tbody>"
                + "".join("<tr>" + "".join(f"<td>{H.escape(c)}</td>" for c in r) + "</tr>" for r in rows[1:]) + "</tbody></table></div>")
    if x.startswith("ol:"):
        return "<ol class=\"steps-ol\">" + "".join(f"<li>{H.escape(i)}</li>" for i in x[3:].split("|")) + "</ol>"
    if x.startswith("ul:"):
        return "<ul>" + "".join(f"<li>{H.escape(i)}</li>" for i in x[3:].split("|")) + "</ul>"
    return f"<p>{H.escape(x)}</p>"

def thumb(cat, eager=False):
    return f'<img class="blog-thumb" src="/assets/blog/{cat}.svg" width="640" height="336" alt="" {"" if eager else 'loading="lazy" '}decoding="async" />'


def card(a, e=H.escape):
    return (f'<a class="blog-card" href="/blog/{a["slug"]}/">{thumb(a["cat"])}<span class="blog-cat">{dict(CATS)[a["cat"]]}</span><h3>{e(a["h1"])}</h3>'
            f'<p>{e(a["desc"])}</p><span class="blog-cm">25 Dec 2026 · {a.get("_rt", 3)} min read · Read more →</span></a>')


def sidebar(pkey="blog", current=None):
    import products as P
    e = H.escape
    cats = "".join(f'<li><a href="/blog/category/{k}/"{" aria-current=\"page\"" if k == current else ""}>{n}</a><span>{sum(1 for a in A if a["cat"] == k)}</span></li>' for k, n in CATS)
    pop = "".join(f'<li><a href="/blog/{a["slug"]}/">{e(a["h1"])}</a></li>' for a in [x for x in A if x.get("popular")][:8])
    return f'''<aside class="blog-side">
          <div class="bs-card bs-lead">
            <form class="qb-form qb-side" data-kind="quick-callback" data-pkey="{pkey}" novalidate>
              <p class="qb-h">Questions about loans or investing?</p>
              <p class="bs-sub">Get a free call back from Pritesh within one working day.</p>
              <div class="qb-row"><input name="phone" type="tel" inputmode="numeric" autocomplete="tel" maxlength="14" placeholder="Enter mobile number" aria-label="Mobile number" required /><button class="qb-btn" type="submit">Call me</button></div>
              <div class="qb-step2" hidden><input name="name" autocomplete="name" maxlength="80" placeholder="Your name" aria-label="Your name" />{P.CONSENT_HTML}{P.HONEYPOT}<input type="hidden" name="product" value="Blog enquiry" /></div>
              <p class="qb-note">No fee. We never ask for OTPs, PAN or bank details.</p>
            </form>
          </div>
          <a class="bs-card bs-emi" href="{EMI_HREF}" data-cta="blog-emi"><b>Check your EMI now</b><span>{CALC_TEXT}</span></a>
          <div class="bs-card"><p class="bs-t">Categories</p><ul class="bs-cats">{cats}</ul></div>
          <div class="bs-card"><p class="bs-t">Popular guides</p><ul class="bs-pop">{pop}</ul></div>
        </aside>'''


def article(a):
    import blog_extra as BX
    if a['slug'] in BX.X and not a.get('_x'):
        x = BX.X[a['slug']]; a['secs'] = a['secs'] + x['secs']; a['faqs'] = a['faqs'] + x.get('faqs', []); a['_x'] = True
    e = H.escape
    url = f"https://kakaniwealth.com/blog/{a['slug']}/"
    ids = [re_id(h) for h, _ in a["secs"]]
    mid = f'<aside class="blog-cta"><p><b>Deciding right now?</b> Ask Pritesh: a free call or WhatsApp reply within one working day.</p><a class="btn btn-accent btn-sm" href="#apply" data-cta="blog-mid">Request a call back</a> <a class="btn btn-wa btn-sm" target="_blank" rel="noopener" href="https://wa.me/918618302179?text={quote("Hi Pritesh, I read your article " + chr(34) + a["h1"] + chr(34) + " and have a question.")}">WhatsApp</a></aside>'
    body = "".join(f'<h2 id="{ids[i]}">{e(h)}</h2>' + "".join(_para(p) for p in ps) + (mid if i == 1 else "") for i, (h, ps) in enumerate(a["secs"]))
    words = len(re.sub(r"\||;;|^tbl:|^ul:", " ", " ".join([a["intro"]] + [" ".join(ps) for _, ps in a["secs"]] + [q + " " + x for q, x in a["faqs"]])).split())
    rt = max(2, round(words / 200))
    a["_rt"] = rt
    toc = '<nav class="blog-toc" aria-label="In this article"><p>In this article</p><ol>' + "".join(f'<li><a href="#{ids[i]}">{e(h)}</a></li>' for i, (h, _) in enumerate(a["secs"])) + '<li><a href="#faq">FAQs</a></li></ol></nav>'
    take = ('<div class="blog-summary"><p class="bs-h">Summary</p><ul>' + "".join(f"<li>{e(t)}</li>" for t in a.get("take", [])) + "</ul></div>") if a.get("take") else f'<div class="blog-summary"><p class="bs-h">Summary</p><p>{e(a["desc"])}</p></div>'
    share_u = quote(url, safe="")
    share = (f'<div class="blog-share"><span>Share:</span><a target="_blank" rel="noopener" href="https://wa.me/?text={quote(a["h1"] + " " + url)}">WhatsApp</a>'
             f'<a target="_blank" rel="noopener" href="https://www.linkedin.com/sharing/share-offsite/?url={share_u}">LinkedIn</a>'
             f'<a target="_blank" rel="noopener" href="https://twitter.com/intent/tweet?url={share_u}&text={quote(a["h1"])}">X</a></div>')
    author = ('<div class="blog-author"><p><b>About the author</b></p><p>Pritesh Kakani (IIT Kharagpur, B.Tech + M.Tech) is an AMFI-registered mutual fund distributor (ARN-373766) and APMI-registered PMS distributor (APRN10835). '
              'He writes plain-language guides so readers can make their own informed decisions. Kakani Financial Services is not an investment adviser, lender or insurer.</p></div>')
    calcs = "".join(f'<a class="other-link" href="/calculators/{B.CALC_SLUG[c]}/">{_calcs()[c]} →</a>' for c in a["calcs"])
    cat = dict(CATS)[a["cat"]]
    rel = [x for x in A if x["cat"] == a["cat"] and x["slug"] != a["slug"]][:3]
    more = "".join(card(x) for x in rel)
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": a["h1"], "description": a["desc"], "datePublished": DATE, "dateModified": DATE,
          "author": {"@type": "Person", "name": AUTHOR, "url": "https://kakaniwealth.com/about/"}, "publisher": {"@type": "Organization", "name": "Kakani Wealth", "logo": {"@type": "ImageObject", "url": "https://kakaniwealth.com/assets/kakani-wealth-logo.png"}},
          "mainEntityOfPage": url, "image": "https://kakaniwealth.com/assets/og-image.jpg"}
    kind, pick = a["pick"]
    main = f'''    <main class="blog-article">
      <section class="page-hero page-hero-sm">
        <div class="wrap narrow">
          <p class="crumbs"><a href="/">Home</a> / <a href="/blog/">Blog</a> / <a href="/blog/category/{a["cat"]}/">{cat}</a></p>
          <h1>{e(a["h1"])}</h1>
          <p class="blog-meta"><span class="blog-cat">{cat}</span> · By {AUTHOR} · Updated 25 December 2026 · {rt} min read</p>
        </div>
      </section>
      <div class="section"><div class="wrap blog-layout"><article class="blog-body">
        {thumb(a["cat"], True)}
        {take}
        <p class="blog-lede">{e(a["intro"])}</p>
        {toc}
        {body}
        <div class="blog-tools"><h2>Try the numbers</h2><div class="other-grid">{calcs}</div></div>
        <p class="small-note">General information, not personalised advice. Rules and rates change; check the lender's or product's current terms.</p>
        {share}
        {author}
      </article>
      {sidebar("blog-" + a["cat"], a["cat"])}
      </div></div>
{M.faq_block(a["faqs"]).replace('<section class="section faq">', '<section class="section faq" id="faq">', 1)}
      <section class="section process" id="apply"><div class="wrap split split-top">
        <div><p class="eyebrow eyebrow-light">Have a question?</p><h2>Ask Pritesh directly</h2><p>Tell us what you are deciding and we will call or WhatsApp you within one working day. No fee, no obligation.</p></div>
        {M.lead_form(kind, pick, title="Request a call back").replace('class="contact-form lead-form"', 'class="contact-form lead-form" data-pkey="blog"', 1)}
      </div></section>
      {('<section class="section alt"><div class="wrap"><div class="section-head center"><h2>Read next</h2></div><div class="blog-grid">' + more + '</div></div></section>') if more else ''}
{B.disclaimer()}
    </main>'''
    html = B.page(a["title"] + " | " + HUB["site"] if len(a["title"]) < 50 else a["title"], a["desc"], main)
    html = html.replace("</head>", '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n</head>", 1)
    B.write(f"blog/{a['slug']}/index.html", html)

def hub():
    e = H.escape
    chips = '<nav class="blog-chips" aria-label="Categories">' + "".join(f'<a href="/blog/category/{k}/">{n}</a>' for k, n in CATS) + '</nav>'
    latest = A[::-1]
    secs = chips + '<h2 class="calc-group">Popular guides</h2><div class="blog-grid">' + "".join(card(a) for a in [x for x in A if x.get("popular")][:12]) + '</div>'
    for k, n in CATS:
        its = [a for a in latest if a["cat"] == k][:6]
        secs += f'<h2 class="calc-group"><a href="/blog/category/{k}/">{n}</a></h2><div class="blog-grid">' + "".join(card(a) for a in its) + f'</div><p class="blog-more"><a href="/blog/category/{k}/">All {sum(1 for a in A if a["cat"] == k)} {n.lower()} articles →</a></p>'
    main = f'''    <main>
{M.hero("Blog", "Plain answers to money questions" if HUB["site"] == "Kakani Wealth" else "Property guides in plain language", HUB["lede"], [("Blog", None)], "#articles", "Read the articles")}
      <section class="section" id="articles"><div class="wrap blog-layout"><div>{secs}</div>{sidebar("blog")}</div></section>
{B.disclaimer()}
    </main>'''
    B.write("blog/index.html", B.page(HUB["title"], HUB["desc"], main))
    for k, n in CATS:
        items = [a for a in A if a["cat"] == k]
        main = f'''    <main>
{M.hero("Blog", n, f"{len(items)} guides on {n.lower()}, written in plain language with worked examples and free calculators.", [("Blog", "/blog/"), (n, None)], "#articles", "Read the guides")}
      <section class="section" id="articles"><div class="wrap blog-layout"><div>{chips}<div class="blog-grid">{"".join(card(a) for a in items)}</div></div>{sidebar("blog-" + k, k)}</div></section>
{B.disclaimer()}
    </main>'''
        B.write(f"blog/category/{k}/index.html", B.page(f"{n}: Guides and Explainers | {HUB['site']} Blog", f"{len(items)} plain-language guides on {n.lower()} from {HUB['site']}, with worked examples, calculators and a free call back.", main))


def build_all():
    for a in A:
        article(a)
    hub()
