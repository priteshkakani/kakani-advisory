"""Extra loan and FD pages modelled on large Indian loan marketplaces' menus.
Loans are information-only (no lender tie-ups yet); bank deposits are information-only."""
from data_guides import G, INFO_ONLY_DEP
from data_loans import LOAN_NOTE

L = dict(form="loan", note=LOAN_NOTE)
PRE = "No prepayment charges on floating-rate loans to individuals (RBI, loans from 1 Jan 2026)"


def LG(slug, *a, **k):
    return G(slug, "loans", *a, **{**L, **k})


def emi(p, rate, yrs):
    r, n = rate / 1200, yrs * 12
    return p * r * (1 + r) ** n / ((1 + r) ** n - 1)


def inr(x):
    x = int(round(x))
    s = str(x)
    if len(s) <= 3:
        return "₹" + s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    if head:
        parts.insert(0, head)
    return "₹" + ",".join(parts + [tail])


def amt_label(a):
    return f"₹{a // 10000000} crore" if a >= 10000000 else f"₹{a // 100000} lakh" if a >= 100000 else f"₹{a // 1000},000"


# ======================================================================== PERSONAL LOANS
PL = [
LG("pre-approved-personal-loan", "Pre-approved personal loan",
   "Pre-approved personal loans: instant money from your own bank",
   "Banks and NBFCs offer pre-approved loans to existing customers with a good repayment and banking record, often disbursed in minutes with little or no paperwork.",
   [("Who gets it", "Existing customers with good history"), ("Paperwork", "Minimal; often fully digital"), ("Disbursal", "Minutes to a few hours"), ("Check", "Rate, fees, and that it's from your real bank")],
   ["Lenders use your salary credits, account balance, card usage and credit score to pre-assess how much they can lend you.",
    "A pre-approved offer is not a final approval. The lender still checks your credit report before disbursing, and the rate may differ from the headline offer.",
    "Beware of fake 'pre-approved' messages and links. Only accept offers inside your bank's official app or net banking."],
   [("Speed", "Funds in minutes for urgent needs."), ("Fewer documents", "Your bank already has your KYC."), ("Compare anyway", "A pre-approved rate isn't always the lowest."), ("Credit impact", "It's a normal loan on your credit report.")],
   [("Does a pre-approved offer guarantee approval?", "No, it's subject to final checks."), ("Can I negotiate the rate?", "Sometimes, especially with a strong credit score and another lender's offer."), ("Is it safe to click SMS links?", "No. Use only your bank's official app or website.")],
   ["personal-loan", "instant-personal-loan", "credit-score"]),

LG("personal-loan-interest-rates", "Personal loan interest rates",
   "Personal loan interest rates: what decides your rate",
   "Personal loan rates in India start at around 10%–11% a year at banks for strong profiles and go much higher at NBFCs and lending apps. Your credit score, income and employer matter most.",
   [("Banks (strong profiles)", "From about 10%–11% p.a."), ("NBFCs / apps", "Often 14%–30%+"), ("Fees", "Processing fee up to a few %"), ("Prepayment", "Rules depend on fixed vs floating rate")],
   ["Lenders price personal loans on risk: a credit score above 750, a stable salaried job with a reputed employer, and a low existing EMI burden get the best rates.",
    "Compare the annual percentage rate (APR), which includes fees, not just the headline interest rate. RBI requires lenders to share a Key Fact Statement (KFS) with the APR before you sign.",
    "Rates in this page are indicative ranges, not offers. Check each lender's current rates."],
   [("Improve your score", "Pay dues on time, keep card usage low."), ("Use your bank", "Existing customers often get better rates."), ("Shorter tenure", "Less total interest, higher EMI."), ("Read the KFS", "Shows APR and all charges.")],
   [("What is a good personal loan rate?", "For strong profiles at banks, low double digits; anything far above that deserves comparison."), ("Fixed or floating?", "Most personal loans are fixed-rate."), ("Can I lower my rate later?", "Through a balance transfer to a cheaper lender.")],
   ["personal-loan", "credit-score", "loan-balance-transfer"]),

LG("personal-loan-app", "Personal loan apps",
   "Personal loan apps: borrow digitally, safely",
   "Digital lending apps can disburse small loans in minutes, but only use apps linked to an RBI-regulated bank or NBFC. Here's how to check and what rules protect you.",
   [("Must be linked to", "An RBI-regulated bank or NBFC"), ("Disclosure", "Key Fact Statement with APR"), ("Cooling-off", "Exit early without penalty (proportionate APR)"), ("Red flags", "Contacts access, harassment, upfront fees")],
   ["RBI's digital lending rules require that loans are disbursed directly to your bank account by the regulated lender, that fees are shown upfront, and that you get a cooling-off period to exit the loan.",
    "Check the lending partner's name in the app and confirm it on RBI's website. Avoid apps that ask for access to your contacts or photos, charge 'processing fees' before disbursal, or threaten you.",
    "Report illegal loan apps on the Sachet portal (sachet.rbi.org.in) or the cybercrime helpline 1930."],
   [("Verify the lender", "Bank or NBFC registered with RBI."), ("Read the KFS", "APR and all charges upfront."), ("Use the cooling-off period", "Exit within it if you change your mind."), ("Protect data", "Deny unnecessary permissions.")],
   [("How do I know if a loan app is legal?", "Check the lending partner's RBI registration and avoid apps without one."), ("Can apps access my contacts?", "Legitimate apps shouldn't need contacts or photos to lend."), ("Where do I complain?", "To the lender, then RBI's complaint portal, Sachet, or 1930 for fraud.")],
   ["instant-personal-loan", "personal-loan", "credit-score"]),

LG("personal-loan-low-cibil-score", "Personal loan with low CIBIL score",
   "Personal loan with a low CIBIL score: your options",
   "With a score below about 650, banks may decline or charge more. Secured loans, a co-applicant, or a smaller amount from an NBFC can work while you rebuild your score.",
   [("Bank comfort zone", "Usually 700–750+"), ("Better options", "Gold loan, loan against FD or mutual funds"), ("Co-applicant", "Strengthens the application"), ("Avoid", "Multiple applications in a short time")],
   ["Every loan application creates a hard enquiry. Applying to many lenders at once lowers your score further, so check your eligibility before applying.",
    "Secured loans against gold, fixed deposits or mutual funds depend on the collateral, so they're easier to get and cheaper even with a weak score.",
    "Rebuild your score: pay every EMI and card bill on time, keep credit card usage below 30% of the limit, and correct any errors in your credit report."],
   [("Secured loans", "Lower rates, easier approval."), ("Smaller amount", "Easier to approve."), ("Co-applicant", "Spouse or parent with good score."), ("Fix report errors", "Dispute wrong entries with the bureau.")],
   [("What's the minimum CIBIL for a personal loan?", "Many banks look for 700–750; some NBFCs lend lower at higher rates."), ("Can I get a loan with no credit history?", "Yes, some lenders serve new-to-credit borrowers, often with smaller limits."), ("How fast can I improve my score?", "Several months of on-time payments usually show results.")],
   ["credit-score", "gold-loan", "loan-against-mutual-funds"]),

LG("loan-on-credit-card", "Loan on credit card",
   "Loan on credit card: pre-approved, instant, but check the rate",
   "Card issuers offer loans against your credit card limit, disbursed instantly to your bank account without documents. Rates are usually lower than card revolving interest but higher than personal loans.",
   [("Paperwork", "None for eligible cardholders"), ("Disbursal", "Instant to bank account"), ("Limit", "Blocks part of your card limit"), ("Cost", "Interest + processing fee")],
   ["A loan on credit card converts part of your available limit into a fixed-EMI loan. It doesn't need a new credit check in most cases.",
    "Don't confuse it with a cash advance (cash withdrawal on a card), which is very expensive and charges interest from day one.",
    "Compare its APR with a personal loan from your bank; a regular personal loan may be cheaper for larger amounts."],
   [("Instant money", "No documents."), ("Fixed EMIs", "Clear repayment schedule."), ("Limit blocked", "Card limit reduces until repaid."), ("Avoid cash advances", "Much costlier.")],
   [("Is a loan on credit card the same as a cash advance?", "No. The loan has EMIs and lower interest; a cash advance is costlier."), ("Does it affect my credit score?", "It's reported like any loan; pay EMIs on time."), ("Can I prepay?", "Usually yes; check charges.")],
   ["personal-loan", "credit-score", "instant-personal-loan"]),

LG("personal-loan-for-salaried", "Personal loan for salaried",
   "Personal loans for salaried employees",
   "Salaried borrowers with a steady income and a good credit score get the fastest approvals and lowest rates, especially from the bank where their salary is credited.",
   [("Income proof", "Salary slips, Form 16, bank statement"), ("Typical eligibility", "Min. net salary set by lender"), ("Employer category", "Affects rate"), ("Tenure", "Usually 1–5 years (some up to 7)")],
   ["Lenders check your net monthly income, employer, job stability and existing EMIs. Many limit total EMIs to about 50%–60% of take-home pay.",
    "Your salary-account bank often offers pre-approved loans at better rates.",
    "Keep the loan amount and tenure to what you need; longer tenure lowers EMI but raises total interest."],
   [("Salary-account offers", "Often the best rates."), ("Top employers", "Better pricing for listed or large firms."), ("Quick approval", "Digital KYC and income checks."), ("Use EMI calculator", "Check affordability first.")],
   [("How much personal loan can I get on my salary?", "Often 10–25 times your net monthly salary, depending on lender and existing EMIs."), ("Do I need a guarantor?", "Usually not for salaried borrowers."), ("Can I get a loan after changing jobs?", "Some lenders want a minimum period with your current employer.")],
   ["personal-loan", "calc-emi", "pre-approved-personal-loan"]),

LG("personal-loan-for-self-employed", "Personal loan for self-employed",
   "Personal loans for self-employed people and professionals",
   "Business owners, freelancers and professionals can get personal loans by showing income through ITRs, bank statements and business proof.",
   [("Income proof", "2–3 years' ITRs, bank statements"), ("Business vintage", "Often 2–3 years"), ("Rate", "Can be higher than salaried"), ("Alternatives", "Business loan, LAP, gold loan")],
   ["Lenders assess the stability of your income from ITRs, GST returns and bank statements, plus how long the business has run.",
    "If your declared income is low, a secured loan against property, gold, FDs or mutual funds may give a better rate and higher amount.",
    "For business needs, a business loan can be more suitable and may qualify for government guarantee schemes."],
   [("ITR-based eligibility", "Declared income matters."), ("Professional programmes", "Doctors and CAs get special terms."), ("Secured options", "Better rates with collateral."), ("Keep records clean", "Regular bank credits help.")],
   [("Can I get a personal loan without ITR?", "Hard from banks; some NBFCs use bank statements, at higher rates."), ("Is a business loan better?", "For business use, yes, often with longer tenures."), ("Do I need collateral?", "Not for a personal loan.")],
   ["business-loan", "loan-against-property", "loan-for-doctors"]),

LG("loan-for-senior-citizens", "Loan for senior citizens",
   "Loans for senior citizens and pensioners",
   "Pensioners can get personal loans from banks where their pension is credited, and seniors with property can use loans against property or reverse mortgage.",
   [("Pension loans", "From pension-account banks"), ("Age limits", "Loan must end by a set age (often 75–80)"), ("Secured options", "LAP, gold, FD, mutual funds"), ("Reverse mortgage", "Income from your home, no EMIs")],
   ["Many public sector banks offer pension loans to central/state government and defence pensioners, with EMIs deducted from the pension.",
    "Loans against FDs, gold or mutual funds are often the cheapest and simplest option for seniors.",
    "Reverse mortgage lets homeowners aged 60+ receive income against their house without selling it; the loan is settled from the property later."],
   [("Pension-linked loans", "Lower rates for pensioners."), ("Loan against FD", "Keep your FD earning interest."), ("Reverse mortgage", "Monthly income from home equity."), ("Co-applicant", "A working child can help eligibility.")],
   [("Can a 65-year-old get a personal loan?", "Yes, especially pensioners, but tenure is limited by maximum age."), ("What is reverse mortgage?", "A loan for seniors against their home, paid out to them, repaid later from the property."), ("Is loan against FD better?", "Usually cheaper, with no credit score stress.")],
   ["loan-against-fd", "loan-against-property", "gold-loan"]),

LG("loan-for-students", "Loans for students",
   "Loans for students: education loans and more",
   "Students can borrow for tuition, living costs and study abroad through education loans, usually with a parent as co-applicant, plus government interest subsidy schemes for eligible students.",
   [("Main product", "Education loan"), ("Co-applicant", "Parent or guardian"), ("Moratorium", "Course period + 6–12 months"), ("Tax", "Interest deduction (old regime) for 8 years")],
   ["Education loans cover tuition, hostel, books, laptop and travel. Banks lend without collateral up to a limit; larger loans need security.",
    "Repayment usually starts after the course plus a moratorium. Interest paid on an education loan can be deducted under the old tax regime for up to 8 years.",
    "Personal loans to students without income are rare; avoid unregulated apps targeting students."],
   [("Study in India or abroad", "Different limits and security rules."), ("Moratorium", "No EMIs while studying."), ("Interest subsidy", "Government schemes for eligible students."), ("Build credit", "Repay on time to start a good score.")],
   [("Can students get a loan without a co-applicant?", "Rarely; most lenders need a parent or guardian."), ("Is collateral needed?", "Not for smaller loans; larger ones need security."), ("When do repayments start?", "After the moratorium ends.")],
   ["education-loan", "credit-score", "personal-loan"]),

LG("loan-for-doctors", "Loans for doctors",
   "Loans for doctors: personal and professional loans for medical practitioners",
   "Doctors get special loan programmes for personal needs, clinic set-up, equipment and working capital, often with higher limits and lower rates because of stable professional income.",
   [("Eligibility", "Medical degree + registration"), ("Uses", "Clinic, equipment, personal needs"), ("Amounts", "Often higher than standard loans"), ("Security", "Many are collateral-free")],
   ["Lenders treat doctors as low-risk borrowers. Programmes exist for MBBS, MD/MS, BDS and other registered practitioners, including those just starting out.",
    "Equipment loans can be secured on the equipment itself. Clinic loans may qualify for MSME guarantee schemes.",
    "Doctors should also consider professional indemnity insurance to protect against claims."],
   [("Clinic set-up", "Interiors and initial costs."), ("Medical equipment", "Funding for machines."), ("Working capital", "Overdraft for running costs."), ("Quick approval", "Minimal documents.")],
   [("Can a newly qualified doctor get a loan?", "Yes, many lenders have programmes for new practitioners."), ("Is collateral needed?", "Often not, up to certain amounts."), ("What documents are needed?", "Degree, registration certificate, ID, income or practice proof.")],
   ["business-loan", "professional-loan", "professional-indemnity-insurance"]),

LG("personal-loan-for-women", "Personal loan for women",
   "Loans for women: personal, home and business loans",
   "Many lenders and government schemes offer women borrowers lower rates or special terms, especially for home loans and business loans.",
   [("Home loans", "Some lenders offer slightly lower rates"), ("Stamp duty", "Concession for women in some states"), ("Business", "Schemes like Stand-Up India, Mudra"), ("Personal loans", "Standard eligibility")],
   ["Women borrowers can benefit from lower home loan rates at some lenders and reduced stamp duty on property registered in their name in several states.",
    "For entrepreneurs, Stand-Up India supports greenfield enterprises by women and SC/ST borrowers, and Mudra loans finance small businesses.",
    "Being a co-applicant on a home loan also lets women build their own credit history."],
   [("Home loan benefits", "Lower rates and stamp duty in some cases."), ("Business schemes", "Stand-Up India, Mudra, state schemes."), ("Credit history", "Build your own score."), ("Insurance", "Term cover protects the loan.")],
   [("Do women get cheaper personal loans?", "Rarely; benefits are more common in home and business loans."), ("What is Stand-Up India?", "A scheme for bank loans between ₹10 lakh and ₹1 crore for greenfield enterprises by women and SC/ST entrepreneurs."), ("Should I be a co-applicant?", "It can improve eligibility and give tax benefits on home loans.")],
   ["home-loan-for-women", "mudra-loan", "term-insurance-for-women"]),
]

# ======================================================================== BY NEED
NEED = [
LG("medical-loan", "Medical loan",
   "Medical loans: funding treatment when insurance falls short",
   "A personal loan for hospital bills, surgery, IVF, dental or cosmetic treatment, often disbursed within a day. Health insurance should be the first line of defence.",
   [("Speed", "Same day to 48 hours"), ("Uses", "Treatment, deductibles, non-covered costs"), ("Alternatives", "Loan against FD, gold, mutual funds"), ("Better plan", "Adequate health insurance")],
   ["Medical loans are usually personal loans; some hospitals have tie-ups for EMI-based payment plans.",
    "Secured options against gold, FDs or mutual funds are quicker and cheaper if you hold them.",
    "Review your health cover after any big medical expense; a super top-up is a cheap way to raise cover."],
   [("Fast disbursal", "Pay the hospital quickly."), ("No collateral", "Unsecured personal loan."), ("Hospital EMI plans", "Check the effective cost."), ("Insurance first", "Raise cover to avoid future loans.")],
   [("Is a medical loan different from a personal loan?", "Usually it's a personal loan used for treatment."), ("Can I get a loan for IVF?", "Yes, via personal loans or clinic EMI plans."), ("What if my insurer rejected the claim?", "Escalate through grievance channels while you arrange funds.")],
   ["personal-loan", "health-insurance", "super-top-up-health-insurance"]),

LG("travel-loan", "Travel loan",
   "Travel loans: plan the trip, not the debt",
   "A personal loan used for holidays, honeymoons or travel abroad. Convenient, but interest adds to the trip's cost, so saving ahead is usually better.",
   [("Product", "Personal loan"), ("Tenure", "Typically 1–3 years"), ("Watch", "Total interest + fees"), ("Alternative", "A short-term RD or SIP for travel")],
   ["A ₹2 lakh trip financed over 2 years can cost tens of thousands more in interest. Use the EMI calculator before booking.",
    "Travel 'no-cost EMI' offers often add the interest to the price or charge processing fees.",
    "For planned trips, a recurring deposit or a liquid fund SIP builds the money without interest."],
   [("Quick funds", "For time-sensitive bookings."), ("Short tenure", "Keep interest low."), ("Insure the trip", "Travel insurance protects bookings."), ("Save next time", "RD or SIP for future trips.")],
   [("Is a travel loan a good idea?", "Only if you can repay quickly; saving first is cheaper."), ("Are no-cost EMIs free?", "Check for processing fees and price markups."), ("Do I need travel insurance?", "For international trips, strongly advised; sometimes mandatory.")],
   ["personal-loan", "international-travel-insurance", "recurring-deposit"]),

LG("debt-consolidation-loan", "Debt consolidation loan",
   "Debt consolidation: replace costly debts with one cheaper EMI",
   "Use one lower-rate loan to repay credit card dues and multiple small loans, so you pay less interest and manage a single EMI.",
   [("Works when", "New rate < average of old debts"), ("Common use", "Credit card outstanding"), ("Options", "Personal loan, top-up, gold, LAP"), ("Risk", "Running up the cards again")],
   ["Credit card revolving interest can exceed 40% a year. Moving that balance to a personal loan or a secured loan can cut interest sharply.",
    "Calculate total cost including processing fees and any prepayment charges on the old loans before switching.",
    "Close or limit the cards you consolidated, or the debt can build up again."],
   [("Lower interest", "Big savings on card debt."), ("One EMI", "Simpler to manage."), ("Credit score", "Lower card usage can help your score."), ("Discipline", "Don't re-borrow on cleared cards.")],
   [("Will consolidation hurt my credit score?", "A new enquiry has a small effect; lower card usage usually helps over time."), ("Which loan is cheapest?", "Secured loans (home top-up, gold, LAP) are usually cheapest."), ("Can I consolidate with a balance transfer?", "Yes, moving loans to a cheaper lender is a form of consolidation.")],
   ["personal-loan", "loan-balance-transfer", "credit-score"]),

LG("wedding-loan", "Wedding loan",
   "Wedding loans: financing a marriage sensibly",
   "Personal loans used for wedding expenses such as venue, jewellery, catering and travel. Plan a budget and keep borrowing to what you can repay comfortably.",
   [("Product", "Personal loan"), ("Typical tenure", "1–5 years"), ("Alternatives", "Gold loan, savings, family contributions"), ("Plan", "Budget before borrowing")],
   ["Wedding costs often overshoot. Fix a budget, list what's essential, and borrow only the gap.",
    "A gold loan can be cheaper if the family holds gold, and it doesn't need income proof.",
    "Starting married life with a large EMI can strain finances; keep EMIs well within income."],
   [("Quick funds", "For bookings and advances."), ("Budget control", "Borrow only the gap."), ("Gold loan option", "Often cheaper."), ("Short tenure", "Clear it quickly.")],
   [("How much can I borrow for a wedding?", "Depends on income and existing EMIs; lenders usually cap EMIs at 50%–60% of income."), ("Is a gold loan better?", "Usually cheaper and quicker if gold is available."), ("Can parents take the loan?", "Yes, if they meet eligibility.")],
   ["personal-loan", "gold-loan", "calc-emi"]),

LG("overdraft-loan", "Overdraft loan",
   "Overdraft facility: pay interest only on what you use",
   "An overdraft lets you withdraw up to a sanctioned limit and pay interest only on the amount used, for the days it's used. It suits uneven cash needs for individuals and businesses.",
   [("Interest", "Only on the amount used"), ("Types", "Against salary, FD, property, business"), ("Repay", "Any time; limit re-usable"), ("Renewal", "Usually yearly")],
   ["Overdrafts against FDs are cheap and quick, usually 1%–2% above the FD rate. Businesses use overdrafts and cash credit for working capital.",
    "Unlike a term loan, there's no fixed EMI; you repay when cash comes in and can draw again.",
    "Discipline matters: a permanently maxed-out overdraft costs more than a term loan."],
   [("Flexibility", "Draw and repay as needed."), ("Low cost against FD", "Keeps your FD intact."), ("Business use", "Smooths working capital."), ("Interest daily", "Charged on outstanding balance.")],
   [("What is the difference between overdraft and loan?", "A loan is a lump sum with EMIs; an overdraft is a revolving limit with interest on usage."), ("Can salaried people get an overdraft?", "Some banks offer salary overdrafts to account holders."), ("Is an overdraft against FD a good idea?", "Yes for short-term needs; it's cheaper than breaking the FD in many cases.")],
   ["loan-against-fd", "working-capital-loan", "flexi-loan"]),

LG("flexi-loan", "Flexi loan",
   "Flexi personal loans: withdraw as needed, pay interest on use",
   "A flexi loan gives a sanctioned limit you can draw from and repay any time, often with interest-only EMIs in the early period.",
   [("Interest", "On amount withdrawn"), ("EMIs", "Often interest-only initially"), ("Prepay", "Usually free of charge"), ("Watch", "Annual / maintenance fees")],
   ["Flexi loans suit people with irregular needs, such as staged home renovation or business expenses, who don't want to borrow the full amount at once.",
    "Interest-only EMIs are low at first but the principal still has to be repaid; plan for higher EMIs later.",
    "Compare the effective cost including fees against a normal personal loan."],
   [("Draw any time", "Within your limit."), ("Repay freely", "Reduce interest quickly."), ("Lower early EMIs", "Interest-only phase."), ("Fees", "Check annual charges.")],
   [("How is a flexi loan different from an overdraft?", "Similar concept; flexi loans are usually unsecured personal products with a set tenure."), ("Is a flexi loan cheaper?", "It can be if you use only part of the limit."), ("Does it affect my credit score?", "Yes, like any credit line.")],
   ["overdraft-loan", "personal-loan", "home-renovation-loan"]),

LG("short-term-loan", "Short-term loan",
   "Short-term loans: borrowing for weeks or months",
   "Short-term loans of a few weeks to 12 months cover temporary cash gaps. The best options are secured or from your own bank; payday-style apps can be very expensive.",
   [("Tenure", "Weeks to 12 months"), ("Cheapest", "Loan against FD, gold, mutual funds"), ("Costliest", "Unregulated payday apps"), ("Check", "APR, not just monthly rate")],
   ["A '2% a month' loan is over 26% a year once compounding and fees are counted. Always compare the annual percentage rate.",
    "If you hold FDs, gold or mutual funds, a secured short-term loan is cheap and doesn't disturb your investments.",
    "Businesses use working capital loans and overdrafts for short-term needs."],
   [("Use secured options", "Lower rates."), ("Repay quickly", "Interest stays small."), ("Avoid illegal apps", "Check RBI registration."), ("Know the APR", "Compare true cost.")],
   [("What is the cheapest short-term loan?", "Usually loans against FDs, gold or mutual funds."), ("Are payday loans legal?", "Only from RBI-regulated lenders; many apps are illegal."), ("Can I prepay?", "Most short-term loans allow it; check charges.")],
   ["gold-loan", "loan-against-mutual-funds", "personal-loan-app"]),

LG("term-loan", "Term loan",
   "Term loans: fixed repayment schedules for big needs",
   "A term loan is a lump sum repaid over a fixed period through EMIs, used by individuals (home, car, personal) and businesses (machinery, expansion).",
   [("Repayment", "Fixed EMIs over a set tenure"), ("Business uses", "Machinery, expansion, premises"), ("Secured / unsecured", "Both available"), ("Prepayment", "Free on floating rate for individuals & MSEs (RBI, from 2026)")],
   ["Term loans suit one-time needs with a clear repayment plan, unlike overdrafts that suit fluctuating needs.",
    "Business term loans may be secured on the asset financed or guaranteed under CGTMSE for micro and small enterprises.",
    "From 1 January 2026, RBI rules bar prepayment charges on floating-rate loans to individuals, and to MSEs for business use, for loans sanctioned or renewed from that date."],
   [("Predictable EMIs", "Plan cash flows."), ("Longer tenures", "For large investments."), ("Asset-backed", "Lower rates when secured."), ("Prepay freely", "On eligible floating-rate loans.")],
   [("What's the difference between a term loan and working capital?", "Term loans fund long-term assets; working capital funds day-to-day operations."), ("Can I get a term loan without collateral?", "Yes, for smaller amounts or under guarantee schemes."), ("Are term loans fixed or floating?", "Both exist; business loans are often floating.")],
   ["business-loan", "working-capital-loan", "cgtmse-loan"]),

LG("consumer-durable-loan", "Consumer durable loan",
   "Consumer durable loans and no-cost EMI",
   "Short loans to buy phones, appliances, electronics or furniture, often marketed as 'no-cost EMI' at stores and online.",
   [("Tenure", "3–24 months"), ("No-cost EMI", "Interest offset by discount or built into price"), ("Fees", "Processing fee may apply"), ("Credit report", "Reported like any loan")],
   ["In a 'no-cost EMI' deal, the interest is usually covered by a discount from the brand or seller. You may still pay a processing fee and GST on interest.",
    "Check whether you lose a cash discount by choosing EMI. Sometimes paying upfront is cheaper.",
    "Missed EMIs hurt your credit score like any other loan."],
   [("Quick decision", "Usually at checkout, by the lender."), ("Spread the cost", "Small monthly EMIs."), ("Hidden costs", "Processing fees, lost discounts."), ("Repay on time", "Protect your credit score.")],
   [("Is no-cost EMI really free?", "Often nearly, but check fees and whether you lose a cash discount."), ("Does it affect my credit score?", "Yes, it is reported as a loan."), ("Can I prepay?", "Usually yes; the no-cost benefit may be lost.")],
   ["personal-loan", "credit-score", "loan-on-credit-card"]),
]

# ======================================================================== BUSINESS
BIZ = [
LG("business-loan-interest-rates", "Business loan interest rates",
   "Business loan interest rates: what you'll pay and why",
   "Unsecured business loans usually cost more than secured ones. Rates depend on business vintage, turnover, profitability, credit score, collateral and guarantee cover.",
   [("Secured / guaranteed", "Lower rates"), ("Unsecured NBFC loans", "Often high-teens to 20%+"), ("Key factors", "Vintage, turnover, CIBIL, GST record"), ("Prepayment", "Free on floating-rate MSE loans (RBI, from 2026)")],
   ["Banks price business loans off an external benchmark plus a spread for risk. NBFCs and fintech lenders are faster but usually costlier.",
    "Collateral or a CGTMSE guarantee can lower your rate. Clean GST filings, banking history and a strong personal and business credit score help too.",
    "Ask for the Key Fact Statement and compare APR including processing fees."],
   [("Use guarantees", "CGTMSE for micro and small enterprises."), ("Show clean books", "GST, ITR and bank statements."), ("Compare lenders", "Banks vs NBFCs vs fintechs."), ("Negotiate", "With competing offers.")],
   [("What is a good business loan rate?", "It varies widely; secured bank loans are cheapest, unsecured NBFC loans much costlier."), ("Does my personal CIBIL matter?", "Yes, especially for proprietors and small firms."), ("Can I reduce my rate later?", "Through a balance transfer or by adding collateral.")],
   ["business-loan", "cgtmse-loan", "business-loan-offers"]),

LG("business-loan-low-cibil", "Business loan with low CIBIL",
   "Business loan with a low CIBIL score: what still works",
   "A weak personal or business credit score narrows your options but doesn't close them. Collateral, a co-applicant, smaller ticket sizes and steady bank credits help.",
   [("Helps", "Collateral, gold, FDs, property"), ("Also helps", "Strong GST and bank turnover"), ("Lenders", "Some NBFCs, at higher rates"), ("Fix", "Clear overdues and correct errors")],
   ["Lenders look at both the promoter's credit score and the business's credit report (CMR for companies).",
    "Secured loans against property, gold or FDs rely mainly on collateral. Invoice discounting on platforms such as TReDS depends on your buyers' credit quality.",
    "Settle overdue accounts, keep current EMIs on time, and correct errors to rebuild your score."],
   [("Secured borrowing", "Easier approval."), ("Invoice financing", "TReDS for receivables from large buyers."), ("Smaller loans", "Build a repayment record."), ("Repair credit", "Clear overdues first.")],
   [("Can I get a business loan with a 600 score?", "Possibly from NBFCs or with collateral, at higher cost."), ("What is TReDS?", "An RBI-regulated platform for MSMEs to discount invoices on large buyers."), ("Does settling a loan hurt?", "'Settled' status hurts more than 'closed'; pay in full where possible.")],
   ["business-loan", "credit-score", "loan-against-property"]),

LG("msme-loan", "MSME loan",
   "MSME loans: finance for micro, small and medium enterprises",
   "Udyam-registered MSMEs can access term loans, working capital, government guarantee cover and priority-sector lending from banks and NBFCs.",
   [("Micro", "Investment ≤₹2.5 cr, turnover ≤₹10 cr"), ("Small", "Investment ≤₹25 cr, turnover ≤₹100 cr"), ("Medium", "Investment ≤₹125 cr, turnover ≤₹500 cr"), ("Register", "Free on the Udyam portal")],
   ["MSME classification was revised from April 2025 with higher investment and turnover limits. Udyam registration is free and online.",
    "MSE loans are priority-sector lending for banks, and collateral-free loans can be covered under CGTMSE, whose ceiling was raised from ₹5 crore to ₹10 crore from 1 April 2025.",
    "From January 2026, RBI bars prepayment charges on floating-rate loans to MSEs sanctioned or renewed from that date."],
   [("Udyam registration", "Unlocks schemes and priority lending."), ("CGTMSE", "Collateral-free cover up to ₹10 crore."), ("Working capital", "Cash credit, OD, invoice finance."), ("Delayed payments", "MSMEs have legal protection on buyer payments.")],
   [("How do I register as an MSME?", "Free online registration on the Udyam portal with Aadhaar and PAN."), ("Do MSMEs get cheaper loans?", "Priority-sector status and guarantees can lower cost and collateral needs."), ("Can traders register?", "Retail and wholesale traders can register on Udyam for priority-sector lending.")],
   ["cgtmse-loan", "mudra-loan", "working-capital-loan"]),

LG("small-business-loan", "Small business loan",
   "Small business loans for shops, traders and service businesses",
   "Loans from a few lakh to a few crore for shops, traders, restaurants and small service firms, as term loans, overdrafts or under schemes like Mudra and CGTMSE.",
   [("Amounts", "From ₹50,000 to several crore"), ("Schemes", "Mudra (up to ₹20 lakh), CGTMSE"), ("Documents", "KYC, GST, ITR, bank statements"), ("Security", "Collateral-free options exist")],
   ["Lenders look at business vintage (often 1–3 years), turnover, banking track record and the owner's credit score.",
    "Mudra loans fund micro businesses in Shishu, Kishore, Tarun and Tarun Plus categories, up to ₹20 lakh.",
    "Keep business and personal accounts separate and file GST/ITR on time; it strengthens every application."],
   [("Mudra loans", "For micro enterprises."), ("Collateral-free", "Under CGTMSE."), ("Overdraft", "For daily cash needs."), ("Fast NBFC loans", "Quick but costlier.")],
   [("Can a new shop get a loan?", "Mudra Shishu/Kishore loans and some NBFC products serve new businesses."), ("Do I need GST registration?", "Not always, but GST records help."), ("What is the maximum Mudra loan?", "₹20 lakh under Tarun Plus, for borrowers who repaid an earlier Tarun loan.")],
   ["mudra-loan", "business-loan", "msme-loan"]),

LG("startup-loan", "Startup loan",
   "Startup loans and funding options in India",
   "Early-stage startups can use bank loans with credit guarantees, government seed support and Mudra loans, alongside equity funding from angels and VCs.",
   [("Recognition", "DPIIT-recognised startups get scheme benefits"), ("Guarantee", "Credit Guarantee Scheme for Startups (CGSS)"), ("Seed support", "Startup India Seed Fund via incubators"), ("Micro", "Mudra loans for small ventures")],
   ["Banks hesitate to lend to startups without revenue, so guarantee schemes, collateral and founders' credit history matter.",
    "The Startup India Seed Fund Scheme gives grants and convertible debt through selected incubators. Some states run their own startup funds.",
    "Venture debt from specialised lenders suits startups that already have VC backing."],
   [("DPIIT recognition", "Unlocks benefits and schemes."), ("Guarantees", "CGSS for eligible loans."), ("Incubator support", "Seed funding and mentoring."), ("Venture debt", "For funded startups.")],
   [("Can a startup get a loan without collateral?", "Possibly, under credit guarantee schemes or Mudra, depending on size."), ("What is DPIIT recognition?", "Government recognition that gives startups access to scheme benefits."), ("Is equity better than debt?", "Early ventures often use equity; debt suits predictable revenues.")],
   ["mudra-loan", "msme-loan", "cgtmse-loan"]),

LG("professional-loan", "Professional loan",
   "Professional loans for doctors, CAs, architects and consultants",
   "Loans for self-employed professionals to set up or expand a practice, buy equipment or office space, or meet personal needs, often at better terms than general business loans.",
   [("For", "Doctors, CAs, CS, architects, lawyers"), ("Uses", "Office, equipment, working capital"), ("Security", "Often collateral-free up to a limit"), ("Documents", "Degree, registration, ITRs")],
   ["Professionals have stable earning potential, so lenders offer them dedicated products with higher limits.",
    "Newly qualified professionals may get loans based on qualification with smaller limits.",
    "Keep practice income flowing through a dedicated account; it improves future eligibility."],
   [("Practice set-up", "Office and interiors."), ("Equipment", "Medical and technical equipment."), ("Working capital", "Overdraft limits."), ("Personal needs", "Higher limits for professionals.")],
   [("Who qualifies for a professional loan?", "Practising professionals with valid degrees and registration."), ("Is it cheaper than a business loan?", "Often, because the risk is lower."), ("Can I get one in my first year?", "Some lenders lend to newly registered professionals.")],
   ["loan-for-doctors", "loan-for-ca", "business-loan"]),

LG("loan-for-ca", "Loan for CA",
   "Loans for chartered accountants",
   "Practising CAs can borrow for office set-up, technology, working capital or personal needs through professional loan programmes.",
   [("Eligibility", "ICAI certificate of practice"), ("Uses", "Office, software, working capital"), ("Security", "Often unsecured up to a limit"), ("Proof", "ITRs, practice proof")],
   ["Lenders consider years of practice, income from ITRs and banking. Some products also serve CAs in employment.",
    "Overdraft facilities suit CA firms with seasonal cash flows around tax deadlines.",
    "CA firms can also consider professional indemnity insurance."],
   [("Firm expansion", "New office or branch."), ("Technology", "Software and hardware."), ("Seasonal cash flow", "Overdraft for peaks."), ("Personal needs", "Higher limits.")],
   [("Do I need collateral?", "Often not for moderate amounts."), ("Can a newly qualified CA borrow?", "Some lenders lend based on qualification."), ("Is a firm loan different?", "Partnership firms are assessed on firm financials.")],
   ["professional-loan", "business-loan", "professional-indemnity-insurance"]),

LG("pmegp-loan", "PMEGP loan",
   "PMEGP: subsidy-linked loans for new micro enterprises",
   "The Prime Minister's Employment Generation Programme gives a capital subsidy on bank loans for new micro enterprises in manufacturing and services, implemented by KVIC.",
   [("Max project cost", "₹50 lakh manufacturing, ₹20 lakh service"), ("Subsidy", "15%–35% depending on category and location"), ("Own contribution", "10% general, 5% special category"), ("Apply", "Online on the KVIC PMEGP portal")],
   ["PMEGP supports new units, not existing businesses. Applicants above 18 can apply; for larger projects, a minimum education qualification applies.",
    "The subsidy (margin money) is higher for special categories (SC/ST, OBC, women, minorities, ex-servicemen, differently abled, NER, hill and border areas) and rural areas.",
    "The scheme runs in phases; check the current scheme period and rules on the KVIC PMEGP portal."],
   [("Capital subsidy", "Reduces loan burden."), ("Rural boost", "Higher subsidy in rural areas."), ("EDP training", "Entrepreneurship training required."), ("Bank loan", "Balance financed by the bank.")],
   [("Who can apply for PMEGP?", "Individuals above 18, SHGs, trusts and some societies for new projects."), ("Is PMEGP for existing businesses?", "Mainly for new units; a second loan scheme supports upgrades of successful PMEGP units."), ("How long does approval take?", "It varies; the application moves from the agency to the bank for sanction.")],
   ["mudra-loan", "msme-loan", "small-business-loan"]),

LG("cgtmse-loan", "CGTMSE loan",
   "CGTMSE: collateral-free loans for micro and small enterprises",
   "The Credit Guarantee Fund Trust for Micro and Small Enterprises guarantees bank and NBFC loans to MSEs, so lenders can lend without collateral or third-party guarantees.",
   [("Ceiling", "₹10 crore per borrower (from Apr 2025)"), ("Who", "Udyam-registered micro & small enterprises"), ("Cover", "Typically 75%–85% of the loan"), ("Fee", "Annual guarantee fee, usually passed on")],
   ["CGTMSE was set up by the Ministry of MSME and SIDBI. The guarantee ceiling was raised from ₹5 crore to ₹10 crore from 1 April 2025.",
    "You don't apply to CGTMSE directly; your bank or NBFC (a member lending institution) covers your loan under the scheme.",
    "Both term loans and working capital can be covered, for manufacturing, services and retail trade."],
   [("No collateral", "Guarantee replaces security."), ("Higher limits", "Up to ₹10 crore."), ("Through lenders", "Ask your bank to cover under CGTMSE."), ("Fees", "Check who pays the annual fee.")],
   [("How do I get a CGTMSE loan?", "Ask your lender to sanction the loan under CGTMSE cover."), ("Is CGTMSE for medium enterprises?", "No, only micro and small enterprises."), ("Can startups use CGTMSE?", "Eligible startups registered as MSEs can.")],
   ["msme-loan", "business-loan", "working-capital-loan"]),

LG("working-capital-loan", "Working capital loan",
   "Working capital loans: cash for day-to-day business",
   "Funding for inventory, receivables, salaries and running costs, through cash credit, overdraft, short-term loans or invoice discounting.",
   [("Forms", "Cash credit, OD, short-term loan, invoice finance"), ("Based on", "Stock, receivables, turnover"), ("Renewal", "Usually yearly"), ("Guarantee", "CGTMSE for MSEs")],
   ["Banks set working capital limits based on your operating cycle and turnover. Cash credit is drawn against stock and receivables, with regular stock statements.",
    "Invoice discounting on TReDS lets MSMEs get paid early on invoices raised to large buyers.",
    "Keep limits utilised sensibly and route turnover through the account; lenders review usage at renewal."],
   [("Cash credit", "Against stock and receivables."), ("Overdraft", "Flexible limit."), ("Invoice discounting", "TReDS for MSMEs."), ("Seasonal limits", "Extra funds in peak season.")],
   [("What is the difference between CC and OD?", "Cash credit is linked to stock and receivables; overdraft is often against deposits or property."), ("How is the limit decided?", "From turnover and working capital cycle."), ("Can NBFCs give working capital?", "Yes, often faster, at higher cost.")],
   ["overdraft-loan", "msme-loan", "cgtmse-loan"]),

LG("letter-of-credit", "Letter of credit",
   "Letter of credit: bank-backed payment security for trade",
   "A letter of credit (LC) is a bank's undertaking to pay a seller once specified documents are presented, widely used in import and export trade.",
   [("Parties", "Buyer, seller, issuing and advising banks"), ("Rules", "UCP 600 (ICC)"), ("Types", "Sight, usance, confirmed, revolving"), ("Cost", "Commission + document charges")],
   ["An LC protects the seller (they get paid if documents comply) and the buyer (payment only against shipment documents).",
    "Banks issue LCs against non-fund-based limits, often with margin money or collateral.",
    "Most LC disputes arise from document discrepancies, so check terms and documents carefully."],
   [("Trade security", "Reduces payment risk."), ("Usance LCs", "Credit period for buyers."), ("Confirmed LC", "Extra security from a second bank."), ("Domestic LCs", "Also used within India.")],
   [("Who issues an LC?", "The buyer's bank."), ("What is a sight LC?", "Payment on presentation of compliant documents."), ("Is an LC a loan?", "It's a non-fund-based facility that becomes funded if the bank pays and the buyer hasn't.")],
   ["working-capital-loan", "marine-insurance", "business-loan"]),

LG("dairy-farming-loan", "Dairy farming loan",
   "Dairy farming loans: finance for cattle, sheds and equipment",
   "Banks lend for buying milch animals, building sheds, chilling and milking equipment, with Kisan Credit Card limits for working capital and government support schemes.",
   [("Uses", "Animals, sheds, equipment, feed"), ("Working capital", "KCC for animal husbandry"), ("Support", "NABARD refinance, state schemes, AHIDF"), ("Insurance", "Cattle insurance often required")],
   ["Dairy loans are priority-sector lending. Project reports showing animals, feed, milk yield and sale arrangements (often with a cooperative) help approval.",
    "Kisan Credit Cards for animal husbandry give short-term credit with interest subvention for prompt repayment.",
    "Larger dairy processing projects may qualify for the Animal Husbandry Infrastructure Development Fund (AHIDF) interest subvention."],
   [("Project report", "Animals, feed, yield, market."), ("KCC", "Working capital with subvention."), ("Cooperative tie-up", "Assured milk sale."), ("Cattle insurance", "Protects the asset.")],
   [("Do I need land for a dairy loan?", "Space for sheds is needed; ownership rules vary by lender."), ("What is KCC for animal husbandry?", "A Kisan Credit Card for livestock working capital."), ("Are subsidies available?", "Through central and state schemes; check with your bank or district animal husbandry office.")],
   ["goat-farming-loan", "poultry-farm-loan", "msme-loan"]),

LG("goat-farming-loan", "Goat farming loan",
   "Goat and sheep farming loans",
   "Loans for buying goats or sheep, sheds and feed, supported by the National Livestock Mission's entrepreneurship programme and bank credit.",
   [("Uses", "Animals, shed, feed, equipment"), ("Scheme", "National Livestock Mission (NLM)"), ("Support", "Capital subsidy for eligible projects"), ("Credit", "Bank loans and KCC")],
   ["Goat farming has low start-up costs and quick returns, making it popular in rural areas.",
    "Under the National Livestock Mission, entrepreneurs, FPOs, SHGs and others can get capital subsidy on eligible breeding farm projects financed by banks; check the NLM portal for current limits.",
    "A clear project plan with breed, numbers, feed and market is key to approval."],
   [("Low entry cost", "Small herds to start."), ("NLM subsidy", "For breeding farm projects."), ("KCC", "Working capital."), ("Livestock insurance", "Protects your animals.")],
   [("How much can I borrow for goat farming?", "It depends on the project size and lender."), ("Is there a subsidy?", "Yes, under NLM for eligible projects."), ("Do I need training?", "Training helps and may be required for some schemes.")],
   ["dairy-farming-loan", "poultry-farm-loan", "small-business-loan"]),

LG("poultry-farm-loan", "Poultry farm loan",
   "Poultry farm loans: broiler and layer farms",
   "Finance for sheds, birds, feed and equipment for broiler or layer poultry farms, with bank loans and National Livestock Mission support for eligible projects.",
   [("Uses", "Sheds, chicks, feed, equipment"), ("Models", "Broiler, layer, hatchery"), ("Scheme", "National Livestock Mission"), ("Key risk", "Disease, price swings")],
   ["Lenders look at your experience, land and shed plans, integrator tie-ups (common for broilers), and cash-flow projections.",
    "Poultry entrepreneurship projects may get capital subsidy under the National Livestock Mission when financed by banks.",
    "Bird flu and feed price swings are real risks; plan biosecurity and insurance."],
   [("Integrator tie-ups", "Assured inputs and buy-back."), ("NLM support", "For eligible projects."), ("Working capital", "Feed and operating costs."), ("Insurance", "Covers bird mortality.")],
   [("Can I get a poultry loan without experience?", "Training and an integrator tie-up improve chances."), ("Is collateral needed?", "For larger loans, usually; smaller ones may be covered by guarantees."), ("What's the repayment period?", "Usually 5–7 years for project loans.")],
   ["dairy-farming-loan", "goat-farming-loan", "msme-loan"]),
]

# ======================================================================== HOME LOANS
HOME = [
LG("home-loan-interest-rates", "Home loan interest rates",
   "Home loan interest rates: how they're set and how to get the best one",
   "Floating home loan rates are linked to an external benchmark such as the RBI repo rate. In December 2026, public sector banks' published starting rates begin around 7.25%–7.5% for strong profiles.",
   [("PSU banks (starting)", "Around 7.25%–7.5% (Dec 2026, indicative)"), ("Private banks", "Usually a little higher"), ("Benchmark", "Repo-linked (EBLR) for most banks"), ("Prepayment", "Free on floating-rate loans to individuals")],
   ["Your rate = benchmark + spread. The spread depends on your credit score, income, loan amount, loan-to-value and employment.",
    "When the repo rate changes, repo-linked loans reset at set intervals. Check that your old loan isn't still on the older MCLR or base rate; switching can save a lot.",
    "Rates shown here are indicative published starting rates, not offers. Confirm with the lender."],
   [("Credit score 750+", "Best rates."), ("Women borrowers", "Small concessions at some lenders."), ("Lower LTV", "Larger down payment helps."), ("Review yearly", "Ask for a spread reduction or switch.")],
   [("Fixed or floating?", "Most borrowers choose floating; fixed rates are higher and often reset later."), ("Why is my rate higher than advertised?", "Advertised rates are for top profiles; your spread depends on risk."), ("Can I switch to a lower rate?", "Ask your lender for a conversion or do a balance transfer.")],
   ["home-loan", "home-loan-balance-transfer", "calc-emi"]),

LG("home-loan-balance-transfer", "Home loan balance transfer",
   "Home loan balance transfer: move to a lower rate",
   "Shift your outstanding home loan to another lender offering a lower rate, often with a top-up. For floating-rate loans, there's no prepayment penalty from your old lender.",
   [("Worth it when", "Rate gap ≥ ~0.5% and long tenure left"), ("Costs", "Processing fee, legal, stamp duty (state)"), ("Top-up", "Often offered with transfer"), ("Old lender", "No prepayment charge on floating loans")],
   ["Savings are biggest early in the loan, when most of the EMI is interest. Calculate total interest saved minus switching costs.",
    "Before switching, ask your current lender to reduce your rate; many will match to keep you.",
    "The new lender will re-check your credit, income and property documents."],
   [("Lower EMI or tenure", "Choose how to use savings."), ("Top-up loan", "Extra funds at home loan rates."), ("Negotiate first", "Your bank may match."), ("Count all costs", "Fees and stamp duty.")],
   [("When is a balance transfer worth it?", "When the rate gap and remaining tenure make savings exceed costs."), ("Will my credit score drop?", "A new enquiry has a small, temporary effect."), ("Can I transfer a fixed-rate loan?", "Yes, but prepayment charges may apply.")],
   ["home-loan", "home-loan-interest-rates", "loan-balance-transfer"]),

LG("home-loan-low-cibil", "Home loan with low CIBIL",
   "Home loan with a low CIBIL score",
   "A score below about 700 can mean higher rates or rejection at banks. Housing finance companies, a co-applicant with a good score, or a bigger down payment can help.",
   [("Bank sweet spot", "750+"), ("Options", "HFCs, co-applicant, higher down payment"), ("Cost", "Higher spread for lower scores"), ("Later", "Refinance once score improves")],
   ["Lenders price home loans by credit risk. A low score may still get approval from some HFCs at a higher rate.",
    "Adding a co-applicant with strong credit and income improves eligibility. A lower loan-to-value (bigger down payment) also reduces risk.",
    "Improve your score and then transfer the loan to a cheaper lender."],
   [("Co-applicant", "Spouse or parent with good credit."), ("Bigger down payment", "Lower risk for lender."), ("HFCs", "More flexible criteria."), ("Refinance later", "When your score improves.")],
   [("What is the minimum CIBIL for a home loan?", "Many banks prefer 700–750+; some HFCs accept lower."), ("Can I get a home loan with a 600 score?", "Possibly, with a co-applicant and higher rate."), ("How do I improve my score fast?", "Clear overdues, lower card usage, fix errors.")],
   ["home-loan", "credit-score", "home-loan-balance-transfer"]),

LG("home-renovation-loan", "Home renovation loan",
   "Home renovation and improvement loans",
   "Loans to repair, renovate or upgrade your home, such as flooring, painting, kitchen, plumbing or waterproofing, at rates close to home loans.",
   [("Product", "Home improvement loan or top-up"), ("Rate", "Close to home loan rates"), ("Security", "The property"), ("Tax", "Interest deduction within limits (old regime)")],
   ["Existing home loan borrowers can often take a top-up loan for renovation, which is quicker and cheaper than a personal loan.",
    "Lenders may fund a share of the estimated cost and disburse in stages.",
    "Under the old regime, interest on loans for repairs or renovation is deductible within the home loan interest limit."],
   [("Top-up option", "Quick for existing borrowers."), ("Lower rate", "Than personal loans."), ("Staged disbursal", "Pay as work progresses."), ("Insure your home", "After renovating.")],
   [("Is a renovation loan cheaper than a personal loan?", "Usually yes, because it's secured."), ("Can I get one without a home loan?", "Yes, as a home improvement loan secured on the property."), ("Is furniture covered?", "Usually not; check lender rules.")],
   ["top-up-home-loan", "home-loan", "home-insurance"]),

LG("plot-loan", "Plot loan",
   "Plot loans: buy land to build your home",
   "Loans to buy a residential plot, often combined with a construction loan. LTV is lower than home loans and tax benefits apply only after construction.",
   [("LTV", "Often up to 70%–75% of value"), ("Plot type", "Residential, within approved limits"), ("Tax", "No deduction until construction completes"), ("Combo", "Plot + construction loan")],
   ["Lenders finance plots in approved layouts within municipal or development-authority limits. Agricultural land is generally not financed.",
    "Plot + construction loans let you buy the land and build within a set period, often 2–3 years, which can unlock tax benefits once the house is complete.",
    "Check title, approvals and encumbrances carefully; lenders do too."],
   [("Approved layouts", "Clear title and approvals."), ("Combo loans", "Plot plus construction."), ("Construction timeline", "Lenders may set a deadline."), ("Tax", "Benefits after completion.")],
   [("Can I get a plot loan for agricultural land?", "Generally no."), ("Are plot loans tax-deductible?", "Not until a house is built on the plot."), ("What's the maximum tenure?", "Usually shorter than home loans, often up to 15–20 years.")],
   ["home-construction-loan", "home-loan", "calc-emi"]),

LG("top-up-home-loan", "Top-up home loan",
   "Top-up home loans: extra funds on your existing home loan",
   "Existing home loan borrowers can borrow more on top of their outstanding loan, at rates close to the home loan rate, for almost any purpose.",
   [("Eligibility", "Good repayment record on home loan"), ("Rate", "Slightly above home loan rate"), ("Use", "Renovation, education, business, etc."), ("Tenure", "Up to remaining home loan tenure")],
   ["Top-ups are among the cheapest ways to borrow if you have a home loan, much cheaper than personal loans.",
    "The total loan (existing + top-up) must stay within the lender's loan-to-value limit on the property's current value.",
    "Tax deduction applies only if the top-up is used for buying, building or repairing a house, with proof."],
   [("Low rate", "Close to home loan pricing."), ("Quick", "Minimal fresh paperwork."), ("Flexible use", "Most purposes allowed."), ("Long tenure", "Lower EMIs.")],
   [("How much top-up can I get?", "Depends on property value, LTV limits and repayment capacity."), ("Is a top-up better than a personal loan?", "Usually cheaper."), ("Is interest tax-deductible?", "Only if used for house purchase, construction or repair.")],
   ["home-loan", "home-renovation-loan", "debt-consolidation-loan"]),

LG("home-construction-loan", "Home construction loan",
   "Home construction loans: build on your own plot",
   "Loans to construct a house on land you own, disbursed in stages as construction progresses.",
   [("Disbursal", "In stages, after inspections"), ("Needs", "Approved plan, cost estimate"), ("Interest", "Pre-EMI on disbursed amount"), ("Tax", "Pre-construction interest deductible in 5 instalments (old regime)")],
   ["Lenders release funds at stages such as foundation, slab and finishing, after their engineer inspects progress.",
    "Until full disbursal, you may pay only interest (pre-EMI) on the amount released, or start full EMIs early to reduce total interest.",
    "Under the old regime, interest paid before completion can be claimed in five equal parts from the year construction completes, within the overall limit."],
   [("Stage-wise funds", "Pay as you build."), ("Approved plans", "Needed for sanction."), ("Pre-EMI vs EMI", "Choose to save interest."), ("Plot + construction", "Combined products available.")],
   [("Can I get a construction loan without owning the plot?", "No; consider a plot + construction combo."), ("What documents are needed?", "Title deeds, approved plan, cost estimate, KYC, income proof."), ("Is there a time limit to build?", "Lenders often expect completion within a set period.")],
   ["plot-loan", "home-loan", "home-extension-loan"]),

LG("nri-home-loan", "NRI home loan",
   "Home loans for NRIs: buy property in India from abroad",
   "NRIs and OCI holders can take home loans from Indian lenders to buy residential property in India, repaying from NRE, NRO or FCNR accounts.",
   [("Who", "NRIs, OCIs, PIOs"), ("Property", "Residential and commercial (not agricultural)"), ("Repay from", "NRE / NRO / FCNR accounts"), ("Paperwork", "Passport, visa, overseas income proof")],
   ["Under FEMA, NRIs can buy residential and commercial property in India but not agricultural land, plantation or farmhouse.",
    "Lenders may need a local co-applicant or power of attorney holder to handle the process in India.",
    "Rates and LTV may differ from resident loans; some lenders have country-specific rules."],
   [("Remote process", "Power of attorney in India."), ("Rupee loan", "Repay in INR from NRE/NRO."), ("Tax benefits", "If you have taxable income in India."), ("Repatriation", "Rules apply on sale.")],
   [("Can NRIs get a home loan in India?", "Yes, from banks and HFCs, to buy residential property."), ("Can NRIs buy farmland?", "No, agricultural land is not allowed under FEMA."), ("Do I need a co-applicant?", "Some lenders require a resident co-applicant or POA.")],
   ["home-loan", "nri-term-insurance", "home-loan-interest-rates"]),

LG("home-extension-loan", "Home extension loan",
   "Home extension loans: add a room or floor",
   "Loans to extend an existing home, such as adding a room, floor or balcony, with approved plans and staged disbursal.",
   [("Use", "Adding built-up area"), ("Needs", "Approved extension plan"), ("Disbursal", "Stage-wise"), ("Tax", "Interest within home loan limits (old regime)")],
   ["Extensions need sanction from the local authority. Lenders finance a share of the estimated cost and inspect progress.",
    "Existing borrowers can sometimes combine with a top-up loan.",
    "Update your home insurance sum insured after the extension."],
   [("Approved plans", "Needed for sanction."), ("Staged disbursal", "As work completes."), ("Top-up route", "For existing borrowers."), ("Re-insure", "For the larger home.")],
   [("Is an extension loan different from renovation?", "Extension adds space; renovation improves existing space."), ("Do I need approvals?", "Yes, approved plans are usually required."), ("Can I combine with my home loan?", "Often via a top-up.")],
   ["home-construction-loan", "home-renovation-loan", "home-insurance"]),

LG("home-loan-for-self-employed", "Home loan for self-employed",
   "Home loans for self-employed people and business owners",
   "Self-employed borrowers can get home loans based on ITRs, business financials and bank statements, often with a co-applicant to boost eligibility.",
   [("Income proof", "2–3 years' ITRs, P&L, balance sheet"), ("Business vintage", "Usually 3+ years"), ("Rates", "Can be slightly higher"), ("Co-applicant", "Helps eligibility")],
   ["Lenders average your income over recent years and look at business stability, GST filings and bank credits.",
    "If declared income is modest, consider a larger down payment, a co-applicant or a lender with banking-surplus based programmes.",
    "Keep personal and business finances separate and file returns on time."],
   [("ITR-based", "Declared income drives eligibility."), ("Co-applicant", "Adds income."), ("HFC options", "More flexible assessments."), ("Prepay freely", "On floating-rate loans.")],
   [("Can I get a home loan with one year's ITR?", "Some lenders accept it with other proofs; most want 2–3 years."), ("Is GST registration needed?", "Not always, but GST records help."), ("Are rates higher?", "Sometimes slightly, depending on profile.")],
   ["home-loan", "home-loan-low-cibil", "loan-against-property"]),

LG("home-loan-for-women", "Home loan for women",
   "Home loans for women: lower rates and stamp duty benefits",
   "Many lenders offer women borrowers a small rate concession, and several states charge lower stamp duty when property is registered in a woman's name.",
   [("Rate concession", "Often ~0.05% at some lenders"), ("Stamp duty", "Lower in some states"), ("Co-ownership", "Joint loans give both tax benefits"), ("PMAY", "Women ownership was encouraged under PMAY")],
   ["Making a woman the primary applicant or co-owner can reduce the rate and stamp duty, depending on lender and state.",
    "Joint home loans let each co-borrower claim tax benefits separately under the old regime, within limits.",
    "Protect the loan with term insurance on each earning borrower."],
   [("Lower rate", "At several lenders."), ("Stamp duty savings", "In some states."), ("Joint tax benefits", "Each co-borrower can claim."), ("Own credit history", "Build your score.")],
   [("Do women get cheaper home loans?", "Several lenders offer a small concession."), ("Which states give stamp duty concession?", "Several states do; check your state's current rules."), ("Can a husband and wife both claim tax benefits?", "Yes, as co-owners and co-borrowers, under the old regime.")],
   ["home-loan", "personal-loan-for-women", "term-insurance-for-women"]),
]

OTHER = [
LG("loan-against-car", "Loan against car",
   "Loan against car: borrow on a car you already own",
   "Refinance or borrow against your existing car, typically up to a share of its current value, with the car as security.",
   [("Amount", "Up to a share of car's value"), ("Security", "Car hypothecated to lender"), ("Use", "Any personal or business need"), ("Tenure", "Usually 1–5 years")],
   ["Car refinance suits people who need funds and own a car free of loans or with a small outstanding balance.",
    "The lender values the car and lends a percentage, often higher for newer models.",
    "Rates are usually lower than personal loans because the loan is secured."],
   [("Quick funds", "Against an existing asset."), ("Keep driving", "Car stays with you."), ("Lower rate", "Than unsecured loans."), ("Insurance", "Comprehensive cover often required.")],
   [("Can I get a loan on a car with an existing loan?", "Some lenders refinance and top up."), ("How much can I get?", "A share of the car's current market value."), ("Does the RC change?", "The lender's hypothecation is recorded on the RC.")],
   ["car-loan", "used-car-loan", "comprehensive-car-insurance"]),

LG("machinery-loan", "Machinery loan",
   "Machinery and equipment finance: fund plant, tools and machines for your business",
   "Buy new or used machinery with the machine itself as security, from banks, NBFCs and manufacturer-linked financiers. Eligibility, documents and costs explained.",
   [("Amount", "Often a large share of the invoice value"), ("Security", "The machine (hypothecation)"), ("Tenure", "Usually 1–7 years"), ("Who", "MSMEs, manufacturers, contractors, clinics")],
   ["Machinery loans let a business spread the cost of equipment over its working life instead of paying upfront from working capital.",
    "The lender usually funds part of the invoice value and asks for a margin from you; the machine is hypothecated until the loan is repaid.",
    "Eligible MSMEs may also get collateral-free cover under the CGTMSE scheme, through the lender. Rates and margins depend on your business vintage, turnover, credit history and the machine."],
   [("Keep cash for operations", "Working capital stays free."), ("Asset-backed", "The machine secures the loan."), ("Documents", "Quotation, 2 years' ITR and financials, 12 months' bank statements, GST returns, KYC."), ("Check costs", "Processing fee, insurance and pre-payment terms in the Key Fact Statement.")],
   [("Can I finance used machinery?", "Some lenders do, after a valuation, usually for a shorter tenure."), ("Do I need collateral?", "The machine is the main security; some lenders ask for more. CGTMSE cover may help eligible MSMEs."), ("Can Kakani Wealth arrange it?", "Not yet. We have no lender agreements; you can register interest and we explain eligibility.")],
   ["business-loan", "cgtmse-loan", "term-loan"]),

LG("commercial-vehicle-loan", "Commercial vehicle loan",
   "Commercial vehicle finance: trucks, tippers, pickups, buses and tractors for business",
   "Finance new or used commercial vehicles with the vehicle as security. How lenders assess you, documents, tenure and the costs to check.",
   [("Amount", "A large share of on-road or valuation price"), ("Security", "Vehicle hypothecated to lender"), ("Tenure", "Usually 3–5 years"), ("Who", "Transporters, fleet owners, first-time buyers with a contract")],
   ["Commercial vehicle loans are offered by banks and specialist NBFCs to transport operators, contractors and businesses that move goods or people.",
    "Lenders look at your driving or fleet experience, existing contracts or route income, credit history and the vehicle's resale value. First-time buyers may need a guarantor or a larger down payment.",
    "Repayments are sometimes structured around seasonal income, for example for tractors and tippers. Always compare the full cost, including insurance and fees, in the Key Fact Statement."],
   [("Grow the fleet", "Pay from vehicle earnings."), ("Used vehicles", "Possible after valuation."), ("Documents", "Quotation, KYC, licence, bank statements, ITR or income proof, existing fleet RCs if any."), ("Insurance", "Comprehensive commercial vehicle cover is required.")],
   [("Can a first-time buyer get a commercial vehicle loan?", "Yes, with some lenders, usually with a guarantor, a contract or a higher margin."), ("Is the rate fixed?", "Many CV loans are fixed-rate; check the KFS."), ("Can Kakani Wealth arrange it?", "Not yet. We have no lender agreements; you can register interest and we explain eligibility.")],
   ["machinery-loan", "used-car-loan", "commercial-vehicle-insurance"]),

LG("micro-loan", "Micro loan",
   "Microfinance loans: small, collateral-free loans for low-income households",
   "Microfinance loans under RBI's 2022 framework serve households with annual income up to ₹3 lakh, without collateral, with repayments capped at 50% of household income.",
   [("Household income", "Up to ₹3 lakh a year"), ("Collateral", "None"), ("Repayment cap", "50% of monthly household income"), ("Lenders", "Banks, NBFC-MFIs, small finance banks")],
   ["Microfinance often works through joint liability groups, where small groups of borrowers support each other's repayment.",
    "RBI rules require lenders to assess household income, cap total repayment obligations, disclose pricing clearly and avoid coercive recovery.",
    "Borrowers should avoid taking loans from many lenders at once; over-indebtedness is the biggest risk."],
   [("No collateral", "Income-based lending."), ("Repayment cap", "Protects households."), ("Fair practices", "No coercive recovery."), ("Build credit", "Repayment history is reported.")],
   [("Who can get a microfinance loan?", "Households with annual income up to ₹3 lakh."), ("Is collateral needed?", "No, microfinance loans are collateral-free."), ("Where to complain?", "To the lender, then RBI's complaint portal.")],
   ["mudra-loan", "small-business-loan", "credit-score"]),
]

# ======================================================================== BY AMOUNT (generated)
def pl_amount(a):
    rates, tenures = (11, 13, 16), (2, 3, 5)
    rows = [(f"{t} years",) + tuple(inr(emi(a, r, t)) for r in rates) for t in tenures]
    inc = emi(a, 13, 5) / 0.5
    lab = amt_label(a)
    return LG(f"{a // 100000}-lakh-personal-loan" if a >= 100000 else f"{a}-personal-loan", f"{lab} personal loan",
       f"{lab} personal loan: EMI, eligibility and how to get it",
       f"See the EMI on a {lab} personal loan at different rates and tenures, the income you'd typically need, and how to improve your chances of approval.",
       [("EMI at 13%, 5 yrs", inr(emi(a, 13, 5))), ("Typical income needed*", f"{inr(inc)}+ a month"), ("Tenure", "Usually 1–5 years"), ("Prepayment", "Check terms for fixed-rate loans")],
       [f"A {lab} personal loan is unsecured, so approval depends on your credit score, income, employer and existing EMIs.",
        "*Income needed assumes your total EMIs stay within about 50% of net monthly income and you have no other loans. Lenders use their own formulas.",
        "For larger amounts at lower rates, consider secured options such as a top-up home loan or a loan against property, mutual funds or FDs."],
       [("Credit score 750+", "Best rates."), ("Lower existing EMIs", "Higher eligibility."), ("Co-applicant", "Some lenders allow it."), ("Compare APR", "Include processing fees.")],
       [(f"What is the EMI for a {lab} personal loan?", f"At 13% for 5 years, about {inr(emi(a, 13, 5))} a month; see the table for other rates and tenures."),
        (f"What salary do I need for a {lab} loan?", f"Roughly {inr(inc)} a month or more if you have no other EMIs, but lenders differ."),
        ("Can I get it without collateral?", "Yes, personal loans are unsecured.")],
       ["personal-loan", "calc-emi", "personal-loan-interest-rates"],
       table=(f"EMI on a {lab} personal loan (illustrative)", ["Tenure"] + [f"{r}% p.a." for r in rates], rows))


def hl_amount(a):
    rates, tenures = (7.5, 8.5, 9.5), (15, 20, 25, 30)
    rows = [(f"{t} years",) + tuple(inr(emi(a, r, t)) for r in rates) for t in tenures]
    ltv = 0.9 if a <= 3000000 else 0.8 if a <= 7500000 else 0.75
    inc = emi(a, 8.5, 20) / 0.5
    lab = amt_label(a)
    slug = f"{a // 10000000}-crore-home-loan" if a >= 10000000 else f"{a // 100000}-lakh-home-loan"
    return LG(slug, f"{lab} home loan",
       f"{lab} home loan: EMI, down payment and eligibility",
       f"EMI on a {lab} home loan at different rates and tenures, the minimum property value and down payment under RBI loan-to-value rules, and the income typically needed.",
       [("EMI at 8.5%, 20 yrs", inr(emi(a, 8.5, 20))), ("Max LTV (RBI)", f"{int(ltv * 100)}% of property value"), ("Min. property value", inr(a / ltv)), ("Typical income needed*", f"{inr(inc)}+ a month")],
       [f"RBI caps home loans at 90% of property value for loans up to ₹30 lakh, 80% for ₹30–75 lakh, and 75% above ₹75 lakh. So a {lab} loan needs a property worth at least {inr(a / ltv)}, and you pay the rest plus stamp duty and registration yourself.",
        "*Income needed assumes EMIs within about 50% of net monthly income and no other loans. A co-applicant's income can be added.",
        "Rates in the table are illustrations; published starting rates in December 2026 begin around 7.25%–7.5% at public sector banks for strong profiles."],
       [("Add a co-applicant", "Raises eligibility."), ("Longer tenure", "Lower EMI, more interest."), ("Prepay freely", "No charges on floating-rate loans."), ("Insure the loan", "Term cover ≥ loan amount.")],
       [(f"What is the EMI for a {lab} home loan?", f"About {inr(emi(a, 8.5, 20))} a month at 8.5% for 20 years; see the table for other combinations."),
        (f"What salary do I need for a {lab} home loan?", f"Roughly {inr(inc)} a month or more (combined with co-applicant), with no other EMIs."),
        ("How much down payment do I need?", f"At least {100 - int(ltv * 100)}% of the property value, plus stamp duty and registration.")],
       ["home-loan", "calc-emi", "home-loan-interest-rates"],
       table=(f"EMI on a {lab} home loan (illustrative)", ["Tenure"] + [f"{r}% p.a." for r in rates], rows))


PL_AMTS = [50000, 100000, 200000, 300000, 500000, 1000000, 2000000, 3000000, 4000000, 5000000]
HL_AMTS = [2000000, 4000000, 6000000, 10000000, 20000000, 50000000]
AMOUNTS_PL = [pl_amount(a) for a in PL_AMTS]
AMOUNTS_HL = [hl_amount(a) for a in HL_AMTS]

LOANG2 = PL + NEED + BIZ + HOME + OTHER + AMOUNTS_PL + AMOUNTS_HL


# ======================================================================== BY SALARY (generated)
def pl_salary(sal):
    rates, tenures = (12, 14, 16), (2, 3, 5)
    cap = lambda r, t: (sal * 0.5) * ((1 + r / 1200) ** (t * 12) - 1) / ((r / 1200) * (1 + r / 1200) ** (t * 12))
    rows = [(f"{t} years",) + tuple(inr(cap(r, t)) for r in rates) for t in tenures]
    lab = inr(sal)
    k = f"{sal // 1000}k" if sal < 100000 else "1-lakh"
    lo = sal < 25000
    return LG(f"personal-loan-on-{k}-salary", f"Personal loan on {lab} salary",
       f"Personal loan on a {lab} salary: how much you can get",
       f"How much personal loan you may get on a {lab} monthly salary, with EMI limits by rate and tenure, eligibility tips and documents. Illustrative figures, not an offer.",
       [("Affordable EMI (50% of salary)*", inr(sal * 0.5)), ("Loan at 14%, 3 yrs*", inr(cap(14, 3))), ("Loan at 14%, 5 yrs*", inr(cap(14, 5))), ("Typical minimum salary", "₹15,000–₹25,000 a month, varies by lender")],
       [f"With a take-home salary of {lab} and no other EMIs, lenders that allow about 50% of income for EMIs could support an EMI of about {inr(sal * 0.5)}. The table shows what that EMI repays at different rates and tenures.",
        "*Lenders use their own share-of-income limits (often 40–60%), and existing EMIs or card dues reduce eligibility rupee for rupee. Your employer category and credit score also change the rate offered.",
        ("Many banks set minimum salaries above this level, so smaller NBFCs or a secured loan (against gold or an FD) may be more practical. " if lo else "") + "Borrow only what you need: a smaller loan over a shorter tenure costs far less interest."],
       [("Credit score 750+", "Better rates and limits."), ("Salary account lender", "Often faster approval."), ("Clear card dues", "Raises eligibility."), ("Compare the KFS", "APR and all fees in one sheet.")],
       [(f"How much personal loan can I get on a {lab} salary?", f"Roughly {inr(cap(14, 3))} over 3 years or {inr(cap(14, 5))} over 5 years at 14%, if you have no other EMIs and the lender allows 50% of income for EMIs."),
        ("Do I need a salary slip?", "Usually the last three months' slips and six months' bank statements. Some lenders accept bank statements alone."),
        ("Can Kakani Wealth get me this loan?", "Not at present. We have no lender tie-ups; this page is information only.")],
       ["personal-loan", "calc-emi", "personal-loan-interest-rates"],
       table=(f"Indicative loan on a {lab} salary (EMI at 50% of salary)", ["Tenure"] + [f"{r}% p.a." for r in rates], rows))


SALARIES = [15000, 20000, 25000, 30000, 40000, 50000, 75000, 100000]
BY_SALARY = [pl_salary(x) for x in SALARIES]

GUIDES_PL = [
LG("personal-loan-eligibility-criteria", "Personal loan eligibility criteria",
   "Personal loan eligibility criteria: age, income, credit score and job",
   "The eligibility criteria most lenders use for personal loans in India: age, minimum income, credit score, work experience and existing EMIs, and how to improve each.",
   [("Age", "Usually 21–60 at loan end"), ("Income", "Minimum set by lender, often ₹15,000–₹25,000 a month"), ("Credit score", "Often 700–750+ for better rates"), ("Work history", "Usually 1 year total, 6 months current job")],
   ["Personal loans are unsecured, so lenders rely on your ability and record of repaying. Each lender publishes its own minimums, and many vary them by city and employer category.",
    "Self-employed applicants are usually assessed on two to three years of ITRs and business vintage instead of salary slips.",
    "If you fall short on one criterion, a co-applicant, a smaller amount or a secured loan can help."],
   [("Check your score first", "Free once a year from each bureau."), ("Reduce existing EMIs", "Raises eligibility."), ("Stable job", "Avoid applying right after a switch."), ("One application at a time", "Too many hard enquiries hurt.")],
   [("What is the minimum salary for a personal loan?", "It depends on the lender; many banks start around ₹25,000 a month, some NBFCs lower."), ("Can I get a loan with a 650 score?", "Possibly, from some lenders, at a higher rate or lower amount."), ("Do students qualify?", "Usually not for personal loans; education loans suit studies.")],
   ["personal-loan", "personal-loan-documents-required", "credit-score"]),
LG("personal-loan-documents-required", "Personal loan documents required",
   "Documents required for a personal loan: salaried and self-employed",
   "Checklist of documents lenders usually ask for a personal loan: identity, address, income proof and bank statements, for salaried and self-employed applicants.",
   [("Identity", "PAN (mandatory), plus Aadhaar, passport or voter ID"), ("Address", "Aadhaar, passport, utility bill or rent agreement"), ("Income (salaried)", "Last 3 salary slips, Form 16"), ("Income (self-employed)", "2–3 years' ITR, business proof")],
   ["Most lenders now verify identity through Aadhaar-based e-KYC or video KYC, so physical copies are rarely needed.",
    "Bank statements for the last six months, showing salary credits or business income, are almost always required.",
    "Share documents only through the lender's own app, website or branch. Never send PAN, Aadhaar or bank details to unknown agents or WhatsApp numbers."],
   [("Salaried", "PAN, Aadhaar, 3 salary slips, 6 months' bank statement."), ("Self-employed", "PAN, Aadhaar, ITRs, GST or shop registration, bank statements."), ("Photo", "Recent photograph or live selfie."), ("Stay safe", "Only on official lender channels.")],
   [("Is Aadhaar mandatory?", "PAN is required; Aadhaar is the most common KYC, but other officially valid documents are accepted."), ("Do I need Form 16?", "Some lenders ask for it; salary slips and bank statements are more common."), ("Do you collect documents?", "No. Kakani Wealth never asks for PAN, Aadhaar or bank details in its enquiry forms.")],
   ["personal-loan", "personal-loan-eligibility-criteria", "check-eligibility"]),
]

LOANG2 = LOANG2 + BY_SALARY + GUIDES_PL

# ======================================================================== FD extras
D = dict(form="invest", note=INFO_ONLY_DEP)
FDG2 = [
G("small-finance-bank-fd", "fixed-deposits", "Small finance bank FDs",
  "Small finance bank FDs: higher rates, same deposit insurance",
  "Small finance banks often pay 1–2 percentage points more than large banks on FDs. They are RBI-licensed banks, and deposits are insured by DICGC up to ₹5 lakh per depositor per bank.",
  [("Typical edge", "1–2% above large banks"), ("Regulator", "RBI (scheduled banks)"), ("Insurance", "DICGC up to ₹5 lakh per bank"), ("Tip", "Stay within ₹5 lakh per bank")],
  ["Small finance banks were set up to serve under-banked customers and raise deposits at higher rates to fund their lending.",
   "Because DICGC insures up to ₹5 lakh per depositor per bank (principal and interest together), many investors spread FDs across several banks to stay within the limit.",
   "Check the bank's financial health and keep large sums with larger banks or in diversified debt funds."],
  [("Higher interest", "Especially on 1–5 year tenures."), ("DICGC cover", "Up to ₹5 lakh per bank."), ("Senior rates", "Extra 0.25%–0.5% at many."), ("Spread deposits", "Across banks.")],
  [("Are small finance bank FDs safe?", "They are RBI-regulated and DICGC-insured up to ₹5 lakh per depositor per bank."), ("Why do they pay more?", "To attract deposits; their lending is to riskier segments."), ("Can I open one online?", "Many offer video-KYC FDs, or through FD platforms.")],
  ["compare-fd-rates", "dicgc-fd-insurance", "senior-citizen-fd"], **D),

G("nri-fd", "fixed-deposits", "NRI fixed deposits",
  "NRI fixed deposits: NRE, NRO and FCNR explained",
  "NRIs can hold rupee FDs in NRE (tax-free, repatriable) and NRO (taxable, limited repatriation) accounts, or foreign-currency FDs in FCNR(B) accounts.",
  [("NRE FD", "Interest tax-free in India; repatriable"), ("NRO FD", "Interest taxable (TDS); limited repatriation"), ("FCNR(B)", "Foreign currency; no rupee risk"), ("Tenure", "NRE/FCNR usually 1–5 years")],
  ["NRE FDs hold money earned abroad. Interest is exempt from Indian tax while you're an NRI, and both principal and interest are fully repatriable.",
   "NRO FDs hold income earned in India (rent, dividends). Interest is taxable in India with TDS; DTAA may reduce tax.",
   "FCNR(B) deposits are kept in foreign currencies such as USD, GBP or EUR, avoiding rupee depreciation risk."],
  [("Tax-free NRE interest", "While you're NRI."), ("Currency choice", "FCNR avoids rupee risk."), ("Repatriation", "Full for NRE/FCNR."), ("On return to India", "Convert to resident or RFC accounts.")],
  [("Is NRE FD interest taxable?", "Not in India while you remain an NRI; check your country of residence's rules."), ("Which is better, NRE or FCNR?", "NRE if you expect to use rupees; FCNR to avoid currency risk."), ("What happens when I return to India?", "Accounts must be redesignated; FCNR can continue till maturity.")],
  ["compare-fd-rates", "nri-investment-plans", "fd-interest-rates"], **D),

G("fd-laddering", "fixed-deposits", "FD laddering",
  "FD laddering: spread deposits for liquidity and better rates",
  "Split your money into FDs of different tenures (e.g. 1, 2, 3, 4 and 5 years) so one matures every year, giving regular liquidity and averaging out interest-rate changes.",
  [("How", "Equal FDs across tenures"), ("Benefit", "Liquidity every year"), ("Rate risk", "Averaged over time"), ("Reinvest", "Matured FD into longest tenure")],
  ["When an FD matures, reinvest it at the longest tenure in your ladder. Over time, all FDs earn long-term rates while one still matures each year.",
   "Laddering reduces the regret of locking everything at low rates or breaking FDs (and paying a penalty) for emergencies.",
   "Spread FDs across banks to stay within DICGC's ₹5 lakh insurance limit per bank."],
  [("Yearly liquidity", "No premature penalties."), ("Rate averaging", "Less timing risk."), ("Multiple banks", "Insurance-friendly."), ("Simple", "Easy to automate with renewals.")],
  [("How many FDs should a ladder have?", "Often 3–5, depending on amount and needs."), ("Is laddering better than one big FD?", "It gives flexibility and reduces rate timing risk."), ("Can I ladder with debt funds?", "Yes, target maturity funds can play a similar role.")],
  ["compare-fd-rates", "calc-fd", "small-finance-bank-fd"], **D),
]

# ======================================================================== DIRECTORIES
LU = lambda s: f"/loans/{s}/"
C = "/calculators/"
LOAN_DIRECTORY = [
  ("Personal Loan", "cash", [
    ("Personal Loan", LU("personal-loan")), ("Pre-Approved Personal Loan", LU("pre-approved-personal-loan")), ("Personal Loan Interest Rates", LU("personal-loan-interest-rates")),
    ("Instant Personal Loan", LU("instant-personal-loan")), ("Personal Loan App", LU("personal-loan-app")), ("Personal Loan Low CIBIL Score", LU("personal-loan-low-cibil-score")),
    ("Personal Loan Balance Transfer", LU("loan-balance-transfer")), ("Loan on Credit Card", LU("loan-on-credit-card"))]
    + [(f"{amt_label(a)[1:]} Personal Loan".replace(" lakh", " Lakh"), LU(f"{a // 100000}-lakh-personal-loan" if a >= 100000 else f"{a}-personal-loan")) for a in PL_AMTS] + [(f"Loan on {inr(x)[1:]} Salary", LU(f"personal-loan-on-{x // 1000}k-salary" if x < 100000 else "personal-loan-on-1-lakh-salary")) for x in SALARIES] + [("Eligibility Criteria", LU("personal-loan-eligibility-criteria")), ("Documents Required", LU("personal-loan-documents-required"))]),
  ("Loans By Profile", "users", [
    ("Loan for Salaried Employees", LU("personal-loan-for-salaried")), ("Loan for Self Employed", LU("personal-loan-for-self-employed")), ("Loan for Senior Citizens", LU("loan-for-senior-citizens")),
    ("Loan for Students", LU("loan-for-students")), ("Loan for Doctors", LU("loan-for-doctors")), ("Loan for Women", LU("personal-loan-for-women")), ("Loan for CA", LU("loan-for-ca")),
    ("Professional Loan", LU("professional-loan"))]),
  ("Loans By Need", "target", [
    ("Medical Loan", LU("medical-loan")), ("Travel Loan", LU("travel-loan")), ("Debt Consolidation Loan", LU("debt-consolidation-loan")), ("Wedding Loan", LU("wedding-loan")),
    ("Overdraft Loan", LU("overdraft-loan")), ("Flexi Loan", LU("flexi-loan")), ("Short Term Loan", LU("short-term-loan")), ("Term Loan", LU("term-loan")), ("Consumer Durable Loan", LU("consumer-durable-loan"))]),
  ("Business Loan", "briefcase", [
    ("Business Loan", LU("business-loan")), ("Business Loan Types", LU("business-loan-offers")), ("Business Loan Interest Rates", LU("business-loan-interest-rates")),
    ("Business Loan Low CIBIL Score", LU("business-loan-low-cibil")), ("MSME Loan", LU("msme-loan")), ("Small Business Loan", LU("small-business-loan")), ("Startups Loan", LU("startup-loan")),
    ("Mudra Loan", LU("mudra-loan")), ("PMEGP Loan", LU("pmegp-loan")), ("CGTMSE Loan", LU("cgtmse-loan")), ("Working Capital Loan", LU("working-capital-loan")),
    ("Letter of Credit", LU("letter-of-credit")), ("Dairy Farming Loan", LU("dairy-farming-loan")), ("Goat Farming Loan", LU("goat-farming-loan")), ("Poultry Farm Loan", LU("poultry-farm-loan"))]),
  ("Home Loan", "home", [
    ("Home Loan", LU("home-loan")), ("Home Loan Interest Rates", LU("home-loan-interest-rates")), ("Home Loan Balance Transfer", LU("home-loan-balance-transfer")),
    ("Home Loan Low CIBIL Score", LU("home-loan-low-cibil")), ("Home Renovation Loan", LU("home-renovation-loan")), ("Plot Loan", LU("plot-loan")), ("Top up Home Loan", LU("top-up-home-loan")),
    ("Home Construction Loan", LU("home-construction-loan")), ("NRI Home Loan", LU("nri-home-loan")), ("Home Extension Loan", LU("home-extension-loan")),
    ("Home Loan for Self Employed", LU("home-loan-for-self-employed")), ("Home Loan for Women", LU("home-loan-for-women"))]
    + [((amt_label(a)[1:] + " Home Loan").replace(" lakh", " Lakh").replace(" crore", " Crore"), LU(f"{a // 10000000}-crore-home-loan" if a >= 10000000 else f"{a // 100000}-lakh-home-loan")) for a in HL_AMTS]),
  ("Other Loans", "grid", [
    ("Loan Against Property", LU("loan-against-property")), ("Machinery Loan", LU("machinery-loan")), ("Commercial Vehicle Loan", LU("commercial-vehicle-loan")), ("Loan Against Car", LU("loan-against-car")), ("Car Loan", LU("car-loan")), ("Used Car Loan", LU("used-car-loan")),
    ("Two Wheeler Loan", LU("two-wheeler-loan")), ("Gold Loan", LU("gold-loan")), ("Education Loan", LU("education-loan")), ("Micro Loan", LU("micro-loan")),
    ("Loan Against Mutual Funds", LU("loan-against-mutual-funds")), ("Loan Against Shares", LU("loan-against-shares")), ("Loan Against FD", "/fixed-deposits/loan-against-fd/"),
    ("EMI Calculator", C + "emi-calculator/"), ("Home Loan Insurance Calculator", C + "home-loan-insurance-calculator/"), ("Check Credit Score", "/credit-score/")]),
]

FU = lambda s: f"/fixed-deposits/{s}/"
FD_DIRECTORY = [
  ("Fixed Deposits", "bank", [
    ("Compare FD Rates", FU("compare-fd-rates")), ("Fixed Deposit Interest Rates", FU("fd-interest-rates")), ("Senior Citizen FD Rates", FU("senior-citizen-fd")),
    ("Small Finance Bank FDs", FU("small-finance-bank-fd")), ("Corporate FDs", FU("corporate-fd")), ("Tax Saver FD", FU("tax-saver-fd")), ("NRI FDs (NRE / NRO / FCNR)", FU("nri-fd")),
    ("DICGC Deposit Insurance", FU("dicgc-fd-insurance")), ("FD Laddering", FU("fd-laddering"))]),
  ("Deposits &amp; Comparisons", "layers", [
    ("Post Office FD Rates", FU("post-office-fd")), ("Recurring Deposit", FU("recurring-deposit")), ("Loan Against Fixed Deposit", FU("loan-against-fd")),
    ("FD vs Mutual Funds", FU("fd-vs-mutual-funds")), ("FD vs RD", FU("fd-vs-rd")), ("Bonds", "/bonds/"), ("Debt Mutual Funds", "/mutual-funds/debt-mutual-funds/")]),
  ("Calculators &amp; Help", "calc", [
    ("Fixed Deposit Calculator", C + "fd-calculator/"), ("RD Calculator", C + "rd-calculator/"), ("SIP Calculator", C + "sip-calculator/"), ("Income Tax Calculator", C + "income-tax-calculator/"),
    ("Ask Kakani Bot", "/kakani-bot/"), ("Book Free Expert Call", "/expert-call/")]),
]
