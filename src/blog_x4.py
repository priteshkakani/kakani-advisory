"""Depth for business, credit, KYC, EMI and salary-advance articles (reviewed 25 Dec 2026)."""
X = {
"business-loan-documents-checklist": dict(secs=[
  ("How lenders read your financials", ["tbl:What they check|Why;;Turnover trend|Growing or stable business;;Net profit and margins|Ability to pay EMIs;;Bank inflows vs reported turnover|Consistency and genuine sales;;Existing debt and EMIs|Room for a new loan;;GST filing regularity|Compliance and transparency"]),
  ("Example: matching numbers", ["A trader reports ₹1.2 crore turnover in GST returns and ITR, and bank statements show about ₹1 crore of credits with the rest from card settlements. A short note explaining card settlement timing avoids questions and delays."]),
  ("Prepare a one-page business summary", ["ul:What the business does and since when|Main customers and suppliers|Why the loan is needed and how it will be repaid|Key numbers: turnover, profit, existing loans"])],
  faqs=[("Do lenders visit the business?", "Many do a site visit or video verification, especially for larger loans."), ("How long does approval take?", "From a few days for small unsecured loans to a few weeks for secured loans.")]),
"mudra-loan-explained": dict(secs=[
  ("Example uses by category", ["tbl:Category|Example;;Shishu|A tailor buying a new sewing machine;;Kishore|A small grocery shop adding a freezer and stock;;Tarun|A workshop buying machinery;;Tarun Plus|An established small manufacturer expanding after repaying a Tarun loan"]),
  ("Preparing a simple business plan", ["ul:What you sell and to whom|Costs: equipment, stock, rent|Expected monthly sales and expenses|How the EMI will be paid from profits"]),
  ("After you get the loan", ["Use the money for the stated purpose, keep records, and repay on time; a good Mudra repayment history helps you qualify for larger loans later."])],
  faqs=[("What is a Mudra card?", "A debit card linked to a working capital Mudra limit, issued by some lenders."), ("Can existing businesses apply?", "Yes, both new and existing eligible businesses can apply.")]),
"working-capital-vs-term-loan": dict(secs=[
  ("Example: interest on an overdraft versus a term loan", ["tbl:|Overdraft limit ₹10 lakh at 11%|Term loan ₹10 lakh at 11%;;Average amount used|₹4 lakh|₹10 lakh from day one;;Annual interest (approx.)|₹44,000|₹1,10,000 in year one, falling as repaid",
    "For fluctuating needs, paying interest only on what you use saves a lot."]),
  ("Working capital cycle", ["Money goes out to buy stock, comes back when customers pay. The longer this cycle, the more working capital you need. Faster collection and better supplier terms reduce borrowing."]),
  ("Signs you are using the wrong loan", ["ul:Overdraft always fully used for months|Term loan EMIs paid by drawing on the overdraft|Asset purchases funded with short-term money"])],
  faqs=[("Does working capital need annual renewal?", "Yes, most limits are reviewed yearly based on financials."), ("Can GST returns support a working capital limit?", "Many lenders use GST data to assess turnover for limits.")]),
"cgtmse-collateral-free-business-loan": dict(secs=[
  ("Who pays what", ["tbl:Party|Role;;Borrower|Repays loan; usually bears the annual guarantee fee;;Lender|Assesses and lends; claims from CGTMSE on default;;CGTMSE|Guarantees a share of the lender's loss"]),
  ("Questions to ask your bank", ["ul:Is my loan eligible for CGTMSE cover?|What is the guarantee fee and is it charged every year?|Will you need any personal guarantee?|What happens to the cover if I prepay?"]),
  ("Improve your chances", ["A clear repayment plan, clean credit history and Udyam registration help lenders approve CGTMSE-covered loans."])],
  faqs=[("Are NBFCs part of CGTMSE?", "Many eligible NBFCs and banks are member lending institutions."), ("Is CGTMSE available for retail traders?", "Retail trade has been included within scheme limits; ask your lender.")]),
"business-loan-for-women-entrepreneurs": dict(secs=[
  ("Preparing to apply", ["ul:Register your business (Udyam, GST if applicable)|Open a current account and route business payments through it|Prepare a simple project report with costs and returns|Keep KYC of all partners ready"]),
  ("Other support to explore", ["ul:State industrial and women's development corporations|Incubators and startup programmes|SIDBI-supported schemes through banks|Training through government skill programmes"]),
  ("Avoid these pitfalls", ["Agents promising 'guaranteed scheme approval' for a fee, and loans larger than the business can repay in a slow season."])],
  faqs=[("Can a woman co-founder in a partnership apply under Stand-Up India?", "Scheme rules require a woman or SC/ST entrepreneur to hold at least 51% stake in non-individual enterprises."), ("Do women get lower rates?", "Some lenders offer small concessions; compare total cost.")]),
"how-long-to-improve-credit-score": dict(secs=[
  ("Example: from 640 to 740", ["tbl:Month|Action|Likely effect;;1|Paid two overdue cards; disputed one error|Error corrected, overdue cleared;;2–3|Utilisation cut from 80% to 25%|Score begins to rise;;4–9|All payments on time, no new applications|Steady improvement;;10–12|Clean year of history|Score in the 720–750 range is realistic for many",
    "Results differ by history; this is an illustration, not a promise."]),
  ("Track progress", ["Check one bureau report every three months (each gives one free full report a year), and keep a simple log of actions taken."]),
  ("Keep it high", ["Once improved, maintain on-time payments and low utilisation; scores can fall faster than they rise."])],
  faqs=[("Does income affect my score?", "Not directly; scores are based on credit behaviour."), ("Will closing a loan early raise my score?", "Closing in full is positive, but it may slightly reduce credit mix.")]),
"hard-vs-soft-credit-enquiry": dict(secs=[
  ("Example: what lenders see", ["tbl:Date|Enquiry|Type;;5 Mar|Bank A personal loan|Hard;;7 Mar|Bank B credit card|Hard;;9 Mar|App lender loan|Hard;;12 Mar|NBFC loan|Hard",
    "Four applications in a week can suggest urgent need for credit, which makes some lenders cautious even if your score is good."]),
  ("Smart loan shopping", ["ul:Use calculators and published rate ranges first.|Check pre-approved offers in your bank app (soft).|Apply to the one or two best fits.|Wait a few months before applying again if rejected."]),
  ("Unknown enquiries", ["If you see an enquiry you did not authorise, contact the lender and the bureau; it may signal identity misuse."])],
  faqs=[("Do insurance quotes create hard enquiries?", "Generally no, unless a credit product is applied for."), ("Does a loan pre-check by an app count?", "If it is a soft check, no; read the consent screen carefully.")]),
"credit-utilisation-ratio": dict(secs=[
  ("Statement date trick", ["If you spend ₹60,000 on a ₹1 lakh limit but pay ₹40,000 before the statement date, the bureau sees ₹20,000 (20% utilisation) instead of 60%, even though you spent the same."]),
  ("Limit increases: help or harm?", ["A higher limit lowers utilisation if spending stays the same. It harms only if it leads to more spending or carrying balances."]),
  ("Utilisation targets", ["tbl:Utilisation|Typical effect;;Under 10%|Very positive;;10–30%|Positive;;30–50%|Neutral to slightly negative;;Above 50%|Negative, especially if persistent"])],
  faqs=[("Does each card's utilisation matter, or only the total?", "Both can matter; avoid maxing any single card."), ("Do personal loans count in utilisation?", "Utilisation mainly applies to revolving credit like cards.")]),
"credit-score-for-home-loan": dict(secs=[
  ("Before you apply: a 6-month checklist", ["ul:Month 1: download reports from two bureaus; fix errors.|Months 1–2: pay down card balances.|Months 1–6: no new loans or cards.|Month 5: gather income documents and property papers.|Month 6: compare lenders' current rates and apply to one or two."]),
  ("Joint applicants", ["If one applicant has a weaker score, lenders may price on the weaker profile. Sometimes applying with only the stronger applicant, if income allows, gets a better rate."]),
  ("Repricing later", ["If your score improves after the loan starts, ask your lender to reprice the loan, or consider a balance transfer."])],
  faqs=[("Do lenders use CIBIL only?", "Many use CIBIL, others check more than one bureau."), ("Can I get a better rate after a year of payments?", "Yes, many lenders reprice existing loans on request for a fee.")]),
"update-mobile-number-in-aadhaar": dict(secs=[
  ("Checking which mobile is linked", ["On the myAadhaar portal or UIDAI's verification service you can see whether a mobile is linked and its last few digits, without revealing the full number."]),
  ("Common problems", ["tbl:Problem|Fix;;Update rejected|Check biometrics matched; revisit centre;;Status pending for weeks|Check URN status and contact UIDAI helpline 1947;;Still no OTP after update|Wait for the update to complete; check SMS settings and DND"]),
  ("After updating", ["Update the new mobile with your bank, mutual fund KRA and insurers so all OTPs reach you."])],
  faqs=[("Is there a fee?", "A small update fee applies at centres; check UIDAI for the current amount."), ("Can I link the same mobile to multiple Aadhaar numbers?", "Families sometimes share, but having your own mobile avoids KYC problems.")]),
"masked-aadhaar-and-safety": dict(secs=[
  ("Lock and unlock biometrics", ["ul:Log in to myAadhaar.|Choose 'Lock/Unlock Biometrics'.|Lock; unlock temporarily only when you need biometric authentication.|Relock afterwards."]),
  ("Check authentication history", ["The portal shows when and how your Aadhaar was used for authentication. Review it occasionally and report anything you do not recognise."]),
  ("Virtual ID", ["A Virtual ID is a temporary 16-digit number linked to Aadhaar that can be used instead of the Aadhaar number for some authentications, and can be regenerated."])],
  faqs=[("Should I share Aadhaar on WhatsApp?", "Avoid sending copies over chat; if you must, use masked Aadhaar."), ("Can someone withdraw money with just my Aadhaar number?", "Biometric locks and OTP protections reduce risk; never share OTPs.")]),
"pan-card-correction-online": dict(secs=[
  ("Which service provider?", ["You can use either Protean (formerly NSDL e-Gov) or UTIITSL for corrections, regardless of which issued the PAN. Fees differ slightly for Indian and foreign addresses."]),
  ("Common mismatches and fixes", ["tbl:Mismatch|Fix;;Name spelling differs from Aadhaar|Correct whichever is wrong so both match;;Father's name missing|Add via correction form with proof;;Old photo or signature|Update along with any correction"]),
  ("Tracking", ["Use the acknowledgement number on the provider's website to track status; e-PAN usually arrives by email."])],
  faqs=[("Can a married woman update her surname?", "Yes, with a marriage certificate or gazette notification."), ("Do I need to surrender the old card?", "The new card replaces it; keep or destroy the old card safely.")]),
"instant-e-pan-download": dict(secs=[
  ("Where to use e-PAN", ["ul:Bank and mutual fund KYC|Filing income tax returns|Opening demat accounts|High-value transactions that require PAN"]),
  ("If instant e-PAN fails", ["Common reasons: Aadhaar mobile not working, details mismatched, or you already have a PAN. Fix the Aadhaar mobile or apply through a service provider with documents."]),
  ("Keep it safe", ["Store e-PAN in DigiLocker and avoid sharing copies on chat apps."])],
  faqs=[("Is e-PAN accepted everywhere?", "It is a valid PAN document; some offices may still ask for a physical card."), ("Can I get instant e-PAN for a minor?", "Instant e-PAN is for individuals meeting the conditions; minors usually apply through service providers.")]),
"reduce-emi-or-tenure-after-prepayment": dict(secs=[
  ("Another way: raise EMI each year", ["Increasing your EMI by 5% every year on a 20-year home loan can finish it many years early and save a large share of interest, without large lump sums."]),
  ("When reducing EMI is smarter", ["ul:A new baby or a job change is coming.|You have high-cost debt elsewhere to clear.|Your emergency fund is thin."]),
  ("How to ask the lender", ["When making a part-prepayment, state in writing whether you want EMI or tenure reduced, and check the revised schedule they issue."])],
  faqs=[("Can I switch from reduced EMI to reduced tenure later?", "Usually by making another prepayment or increasing the EMI on request."), ("Does prepayment affect tax benefits?", "Lower interest means a smaller 24(b) deduction, but you still save more interest than tax.")]),
"car-loan-emi-and-down-payment": dict(secs=[
  ("Total cost of ownership", ["tbl:Cost|Yearly estimate (example);;EMI (₹6 lakh, 4 years)|₹1.8 lakh;;Fuel|₹60,000–₹1 lakh;;Insurance|₹15,000–₹30,000;;Service and repairs|₹10,000–₹20,000;;Parking and tolls|Varies",
    "A car can cost much more than its EMI; budget for everything before choosing the model."]),
  ("New or used?", ["Used cars avoid steep early depreciation, but used car loans often carry higher rates and shorter tenures. Get an inspection before buying."]),
  ("Insurance at purchase", ["Compare the dealer's insurance quote with direct quotes; you are not obliged to buy insurance from the dealer."])],
  faqs=[("Is zero down payment a good idea?", "It raises EMI and interest and can leave you owing more than the car's value."), ("Can I transfer a car loan if I sell?", "Usually the loan is closed before transfer; some lenders allow buyer takeover.")]),
"how-to-reduce-loan-emi": dict(secs=[
  ("Example: repricing a home loan", ["tbl:|Before|After repricing;;Outstanding|₹40 lakh|₹40 lakh;;Rate|9.25%|8.5%;;Remaining tenure|18 years|18 years;;EMI|About ₹38,100|About ₹36,200",
    "A conversion fee may apply; compare it with the yearly saving."]),
  ("Avoid these traps", ["ul:Extending tenure without understanding total cost|Balance transfers with high fees for small rate gaps|Taking a top-up while reducing EMI"]),
  ("Talk to your lender", ["Ask what its current rate is for new borrowers with your profile; many lenders offer existing customers the same rate for a fee."])],
  faqs=[("Does a balance transfer reduce EMI immediately?", "Yes, once the new lender takes over at a lower rate."), ("Can I reduce personal loan EMI?", "Through part-prepayment or refinancing; fixed rates do not change otherwise.")]),
"earned-wage-access-explained": dict(secs=[
  ("EWA vs alternatives", ["tbl:Option|Cost|Speed;;Employer salary advance|Often free|Depends on HR;;EWA app|Flat fees|Minutes;;Credit card within interest-free period|Free if paid in full|Immediate;;Personal loan|Interest and fees|Hours to days"]),
  ("Questions to ask your employer", ["ul:Who provides the money: employer or a lender?|What fees apply per withdrawal?|Is it reported to credit bureaus?|What data is shared with the provider?"]),
  ("Break the cycle", ["If you use EWA every month, adjust your budget or build a one-month buffer so salary covers the coming month."])],
  faqs=[("Can my employer see how often I use EWA?", "Possibly, depending on the arrangement; ask about data policies."), ("Is there a limit?", "Usually a share of earned salary, often up to about half.")]),
"manage-money-till-payday": dict(secs=[
  ("Example weekly split (take-home ₹50,000)", ["tbl:Item|Amount;;Rent, EMI, SIP, bills (paid at start)|₹32,000;;Week 1 spending|₹4,500;;Week 2 spending|₹4,500;;Week 3 spending|₹4,500;;Week 4 spending|₹4,500"]),
  ("Building the one-month buffer", ["Save ₹3,000–₹5,000 a month in a separate account until it equals one month's expenses, then pay this month's bills from last month's salary."]),
  ("Reduce fixed costs", ["Look at rent, subscriptions and EMIs; fixed costs that leave little room for variable spending are the usual cause of payday gaps."])],
  faqs=[("What if I have irregular income?", "Budget on your lowest typical month and keep a larger buffer."), ("Should I use a credit card to bridge the gap?", "Only if you can pay in full by the due date.")]),
}
