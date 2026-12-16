"""Credit score guides (standalone pages)."""
from pillar import P

CR = [("Credit score", "/credit-score/")]
REL = [("CIBIL score", "/credit-score/cibil-score/"), ("Free credit report", "/credit-score/free-credit-report/"), ("Improve your score", "/credit-score/improve-credit-score/"),
       ("Credit health check", "/credit-score/#score-check"), ("Personal loan", "/loans/personal-loan/"), ("Low CIBIL loans", "/loans/personal-loan-low-cibil-score/")]
SAFE = "> Kakani Wealth never asks for your PAN, Aadhaar, OTP or bank passwords on its website. Check your score only on a credit bureau's own website or app, or through your bank's app."

P("credit-score/cibil-score-check-by-pan/index.html", standalone=True, eyebrow="Credit score", h1="Checking your CIBIL score with your PAN: how it works and how to do it safely",
  lede="Your PAN is the key credit bureaus use to find your credit file. Here is how to pull your own score and report for free, what the bureau asks for, and how to avoid fake score sites that harvest PAN and OTPs.",
  crumbs=CR + [("Check by PAN", None)], form="loan", interest="General Enquiry", form_h="Ask about your credit report",
  title="CIBIL Score Check by PAN: Free, Safe Steps (2026) | Kakani Wealth",
  desc="How to check your CIBIL score with your PAN for free, what details bureaus ask for, why checking your own score does not lower it, and how to avoid PAN and OTP scams.",
  h2="Checking your score with PAN",
  facts=[("Cost", "Free full report once a year from each bureau"), ("You need", "PAN, name, date of birth, mobile, OTP"), ("Effect on score", "None (your own check is a soft enquiry)"), ("Score range", "300–900")],
  related=REL,
  tabs=[
   ("Overview", """
Every lender reporting to a credit bureau tags your loans and cards to your PAN. When you ask for your score, the bureau uses your PAN, name, date of birth and mobile number to find your file, then sends a one-time password to the mobile number to confirm it is you.
India has four credit bureaus licensed by the RBI: **TransUnion CIBIL**, **Experian**, **Equifax** and **CRIF High Mark**. Each holds its own copy of your history, so the four scores can differ a little.
""" + SAFE + """
"""),
   ("Steps", """
1. Go to the bureau's own website (for CIBIL, cibil.com) or open your bank's app, which often shows a free score.
2. Choose the free annual report, not a paid plan, unless you want monthly updates.
3. Enter your name exactly as on your PAN, date of birth, PAN and mobile number.
4. Enter the OTP sent to your mobile, then answer any identity questions about your existing loans.
5. Download the report and check every account, address and enquiry listed.
## What if no score appears?
- **NH or -1**: no credit history yet. This is not a bad score; start with a secured card or a small loan you repay on time.
- **Mismatch**: if your name or date of birth differs between PAN and lender records, the bureau may not find you. Correct the lender's record first.
"""),
   ("Read the report", """
| Section | What to check |
| Personal details | Name, date of birth, PAN and addresses are yours |
| Accounts | Every loan and card is yours; closed loans show closed with zero balance |
| Payment history | Days past due (DPD) are correct month by month |
| Enquiries | You recognise every lender that pulled your report |
If anything is wrong, see [how to raise a CIBIL dispute](/credit-score/cibil-dispute/).
"""),
   ("Stay safe", """
- Type the bureau's address yourself; do not follow links in messages promising a free score.
- A real bureau sends an OTP to confirm your identity but never asks you to read that OTP to a caller.
- Never share your PAN with apps that also ask for contact list or photo-gallery access.
- From January 2025, the RBI requires lenders to alert you by SMS or email when they pull your report, so an unexpected alert is worth checking.
""")],
  faqs=[("Does checking my own CIBIL score reduce it?", "No. Checking your own score is a soft enquiry and has no effect. Only enquiries made by lenders when you apply for credit are counted."),
        ("Can I check my CIBIL score without PAN?", "Bureaus can sometimes match you using another ID such as a passport or voter ID, but PAN is the most reliable way, since lenders report against it."),
        ("Is the free annual report really free?", "Yes. RBI rules let you get one free full credit report a year from each of the four bureaus. Paid plans add frequent refreshes and alerts.")])

P("credit-score/cibil-score-for-personal-loan/index.html", standalone=True, eyebrow="Credit score", h1="CIBIL score needed for a personal loan",
  lede="What score bands usually mean for approval and pricing, what else lenders weigh, and what to do if your score is below where you need it.",
  crumbs=CR + [("Score for personal loan", None)], form="loan", interest="Personal Loan", form_h="Ask about your loan options",
  title="CIBIL Score for Personal Loan: What Score You Need (2026) | Kakani Wealth",
  desc="Minimum CIBIL score for a personal loan, how score bands affect approval and interest rates, other factors lenders check, and steps if your score is low.",
  h2="Score and personal loans",
  facts=[("Comfortable", "750 and above"), ("Possible, costlier", "700–749"), ("Difficult", "Below 650"), ("Also checked", "Income, FOIR, employer, enquiries")],
  related=REL,
  tabs=[
   ("Score bands", """
Lenders set their own cut-offs, but these bands describe what most borrowers experience:
| Score | What usually happens |
| 750–900 | Wide choice of lenders and their better rates |
| 700–749 | Approval is common, often at a higher rate or lower amount |
| 650–699 | Fewer lenders; NBFCs may lend at higher rates |
| Below 650 | Unsecured loans are hard; consider secured options |
| No history | Some lenders accept new-to-credit applicants with strong income |
Compare published rate ranges in our [personal loan comparison](/loans/personal-loan/#pl-compare).
"""),
   ("Beyond the score", """
- **FOIR**: most lenders want total EMIs within roughly 40–55% of net monthly income.
- **Employer and job stability**: salaried applicants at listed companies or government jobs often get better terms.
- **Recent enquiries**: many applications in a short time suggest credit hunger. Apply selectively.
- **Card utilisation**: using over 30% of card limits pulls scores down and worries lenders.
"""),
   ("If your score is low", """
1. Pull your report and correct errors first; see [CIBIL disputes](/credit-score/cibil-dispute/).
2. Clear overdue amounts and avoid new applications for a few months.
3. Consider a secured loan (gold, FD, mutual funds) for urgent needs; see [low CIBIL loan options](/loans/personal-loan-low-cibil-score/).
4. Use a card lightly and pay in full; scores usually recover over 6–12 months of clean repayment.
""" + SAFE)],
  faqs=[("What is the minimum CIBIL score for a personal loan?", "There is no single minimum. Many banks look for around 700–750; some NBFCs lend below that at higher rates."),
        ("Can I get a personal loan with a 650 score?", "It is possible with some NBFCs, usually at a higher rate and lower amount. A co-applicant or a secured loan may work better."),
        ("Will applying lower my score?", "Each lender enquiry can lower your score slightly for a while. Several applications close together have a larger effect.")])

P("credit-score/cibil-dispute/index.html", standalone=True, eyebrow="Credit score", h1="How to raise and resolve a CIBIL dispute",
  lede="Wrong late payments, loans that aren't yours or a closed loan still showing open can cost you approvals. This is how to get errors corrected, the timelines lenders and bureaus must meet, and what to do if they don't.",
  crumbs=CR + [("CIBIL dispute", None)], form="loan", interest="General Enquiry", form_h="Ask about a report error",
  title="CIBIL Dispute: How to Correct Errors in Your Credit Report | Kakani Wealth",
  desc="Step-by-step CIBIL dispute process, RBI timelines (30 days, ₹100 a day compensation for delays), documents to keep ready, and how to escalate to the RBI Ombudsman.",
  h2="Fixing credit report errors",
  facts=[("Where", "Bureau's online dispute form"), ("Deadline", "30 days to resolve"), ("Delay compensation", "₹100 per day after 30 days"), ("Escalation", "RBI Ombudsman (cms.rbi.org.in)")],
  related=REL,
  tabs=[
   ("Common errors", """
| Error | Usual cause |
| Loan you never took | Identity misuse or mixed-up records |
| Closed loan shown as open | Lender did not report closure |
| Late payment you didn't make | Wrong reporting or a payment posted late |
| Settled instead of closed | Settlement recorded; may need lender correction if you paid in full |
| Wrong name, date of birth or address | Data entry errors at a lender |
"""),
   ("Steps", """
1. Download your report and note the account and the exact error.
2. Raise a dispute on the bureau's website (for CIBIL, its online dispute resolution section), choosing the account and the field that is wrong.
3. Upload proof: no-dues certificate, closure letter, bank statement showing payment.
4. Also write to the lender's grievance officer, since only the lender can change the data it reported.
5. Track the dispute ID; the bureau will show the outcome and update the report if the lender agrees.
"""),
   ("Timelines and rights", """
Under RBI rules in force from 2024–25:
- Lenders and bureaus together must resolve a complaint within **30 calendar days**.
- If they take longer, you are entitled to **₹100 per day** of delay, paid by whichever of them caused it.
- Lenders now report credit data every 15 days, so corrected information shows up sooner.
- If you're not satisfied, complain to the [RBI Ombudsman](https://cms.rbi.org.in), which covers lenders and credit bureaus.
""" + SAFE)],
  faqs=[("How long does a CIBIL dispute take?", "Lenders and bureaus must resolve it within 30 days under RBI rules; many are closed sooner."),
        ("Is raising a dispute free?", "Yes. Bureaus do not charge to raise a dispute. Be wary of companies that charge to 'repair' your score."),
        ("Can a settled account be changed to closed?", "Only if the settlement was reported wrongly, for example if you actually paid in full. Otherwise you can pay the waived amount and ask the lender to update the status.")])
