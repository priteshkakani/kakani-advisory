"""Blog: articles that answer real customer questions, each linked to a calculator and the enquiry form.
Written for Kakani Wealth; facts reviewed 25 December 2026. No return promises, no 'best' claims, loans information-only."""
import html as H, json
import build as B
import market as M

DATE = "2026-12-25"
AUTHOR = "Pritesh Kakani"
CATS = [("loans", "Loans and EMIs"), ("investing", "Investing"), ("deposits", "Deposits and safety"), ("tax", "Tax")]

A = [
 dict(slug="flat-vs-reducing-interest-rate", cat="loans", calcs=["flat", "apr", "emi"], pick=("loan", "Personal loan"),
  title="Flat vs Reducing Interest Rate: Which Loan Is Cheaper?",
  desc="A flat rate looks lower but usually costs far more. See how flat and reducing-balance interest work, with a worked example and a converter.",
  h1="Flat vs reducing interest rate: why the lower-looking rate can cost more",
  intro="Two lenders quote 8% and 14% on the same ₹5 lakh, three-year loan. The 8% offer can be the more expensive one. The difference is whether interest is charged on the full original amount (flat) or only on what you still owe (reducing balance).",
  secs=[("How a flat rate works", ["Interest is worked out on the original loan for the whole tenure, even though you repay part of it every month. On ₹5 lakh at 8% flat for 3 years, interest is ₹5,00,000 × 8% × 3 = ₹1,20,000, so the EMI is (₹5,00,000 + ₹1,20,000) ÷ 36 = about ₹17,222."]),
        ("How a reducing rate works", ["Each month, interest is charged only on the outstanding balance. Most home, car and bank personal loans in India use this method, and RBI requires lenders to disclose the annualised rate on a reducing basis in the Key Fact Statement."]),
        ("Converting one into the other", ["The 8% flat loan above has the same EMI as a reducing-balance loan at about 14.5%. A rough rule: a flat rate is close to 1.8 to 1.9 times its reducing equivalent for 2–5 year loans. Use the converter below rather than the rule for an actual offer."]),
        ("What to ask the lender", ["ul:Is the quoted rate flat or reducing?|What is the APR including processing fee and insurance?|Please share the Key Fact Statement before I sign."])],
  faqs=[("Which loans in India still use flat rates?", "Some consumer-durable, two-wheeler, used-vehicle and small-ticket loans are quoted on a flat basis. Always check the Key Fact Statement."), ("Is a flat rate ever better?", "Only if its reducing-balance equivalent is lower than the other offer's. Compare EMIs and total cost, not headline rates.")]),
 dict(slug="how-emi-is-calculated", cat="loans", calcs=["emi", "hlemi", "plemi"], pick=("loan", "Home loan"),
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
 dict(slug="home-loan-tax-benefits", cat="tax", calcs=["hlemi", "tax", "hra"], pick=("loan", "Home loan"),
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
]

CALCN = None

def _calcs():
    global CALCN
    if CALCN is None:
        CALCN = dict(B.CALCS + [(k, n) for k, n, *_ in B.CALCS2])
    return CALCN

def _para(x):
    if x.startswith("ul:"):
        return "<ul>" + "".join(f"<li>{H.escape(i)}</li>" for i in x[3:].split("|")) + "</ul>"
    return f"<p>{H.escape(x)}</p>"

def article(a):
    e = H.escape
    url = f"https://kakaniwealth.com/blog/{a['slug']}/"
    body = "".join(f"<h2>{e(h)}</h2>" + "".join(_para(p) for p in ps) for h, ps in a["secs"])
    calcs = "".join(f'<a class="other-link" href="/calculators/{B.CALC_SLUG[c]}/">{_calcs()[c]} →</a>' for c in a["calcs"])
    cat = dict(CATS)[a["cat"]]
    rel = [x for x in A if x["cat"] == a["cat"] and x["slug"] != a["slug"]][:3]
    more = "".join(f'<a class="blog-card" href="/blog/{x["slug"]}/"><span class="blog-cat">{dict(CATS)[x["cat"]]}</span><h3>{e(x["h1"])}</h3></a>' for x in rel)
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": a["h1"], "description": a["desc"], "datePublished": DATE, "dateModified": DATE,
          "author": {"@type": "Person", "name": AUTHOR, "url": "https://kakaniwealth.com/about/"}, "publisher": {"@type": "Organization", "name": "Kakani Wealth", "logo": {"@type": "ImageObject", "url": "https://kakaniwealth.com/assets/kakani-wealth-logo.png"}},
          "mainEntityOfPage": url, "image": "https://kakaniwealth.com/assets/og-image.jpg"}
    kind, pick = a["pick"]
    main = f'''    <main class="blog-article">
      <section class="page-hero page-hero-sm">
        <div class="wrap narrow">
          <p class="crumbs"><a href="/">Home</a> / <a href="/blog/">Blog</a> / <a href="/blog/#{a["cat"]}">{cat}</a></p>
          <h1>{e(a["h1"])}</h1>
          <p class="blog-meta">By {AUTHOR}, AMFI-registered mutual fund distributor · Updated 25 December 2026</p>
        </div>
      </section>
      <article class="section"><div class="wrap narrow blog-body">
        <p class="blog-lede">{e(a["intro"])}</p>
        {body}
        <div class="blog-tools"><h2>Try the numbers</h2><div class="other-grid">{calcs}</div></div>
        <p class="small-note">General information, not personalised advice. Rules and rates change; check the lender's or product's current terms.</p>
      </div></article>
{M.faq_block(a["faqs"])}
      <section class="section process" id="apply"><div class="wrap split split-top">
        <div><p class="eyebrow eyebrow-light">Have a question?</p><h2>Ask Pritesh directly</h2><p>Tell us what you are deciding and we will call or WhatsApp you within one working day. No fee, no obligation.</p></div>
        {M.lead_form(kind, pick, title="Request a call back").replace('class="contact-form lead-form"', 'class="contact-form lead-form" data-pkey="blog"', 1)}
      </div></section>
      {('<section class="section alt"><div class="wrap"><div class="section-head center"><h2>Read next</h2></div><div class="blog-grid">' + more + '</div></div></section>') if more else ''}
{B.disclaimer()}
    </main>'''
    html = B.page(a["title"] + " | Kakani Wealth" if len(a["title"]) < 50 else a["title"], a["desc"], main)
    html = html.replace("</head>", '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n</head>", 1)
    B.write(f"blog/{a['slug']}/index.html", html)

def hub():
    e = H.escape
    secs = ""
    for k, n in CATS:
        cards = "".join(f'<a class="blog-card" href="/blog/{a["slug"]}/"><span class="blog-cat">{n}</span><h3>{e(a["h1"])}</h3><p>{e(a["desc"])}</p></a>' for a in A if a["cat"] == k)
        if cards: secs += f'<h2 class="calc-group" id="{k}">{n}</h2><div class="blog-grid">{cards}</div>'
    main = f'''    <main>
{M.hero("Blog", "Plain answers to money questions", "Loans, EMIs, investing, deposits and tax, explained by Pritesh Kakani with worked examples and calculators. General information, not personalised advice.", [("Blog", None)], "#articles", "Read the articles")}
      <section class="section" id="articles"><div class="wrap">{secs}</div></section>
{B.disclaimer()}
    </main>'''
    B.write("blog/index.html", B.page("Blog: Loans, EMIs, Investing and Tax Explained | Kakani Wealth", "Plain-language articles on EMIs, loan costs, credit scores, home loan tax benefits, SIPs and FD safety, with worked examples and calculators.", main))

def build_all():
    for a in A:
        article(a)
    hub()
