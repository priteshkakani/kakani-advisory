"""Standard product sections for guide pages: who it suits, eligibility, risks and limitations, how it works,
regulatory status. General, qualified facts only (reviewed 25 December 2026). No returns, no rankings, no
invented tie-ups. Insurance and loans are information-only until licences and lender tie-ups exist."""
import html as H

REVIEWED = "25 December 2026"
HEADS = [("who", "Who it may suit"), ("elig", "Eligibility"), ("risk", "Risks and limitations"), ("how", "How it works"), ("reg", "Regulatory status")]

INS_REG = ("Kakani Financial Services is not registered with IRDAI as an insurance intermediary and does not sell or solicit insurance. "
           "This page is general information. Buy only from an insurer or an IRDAI-licensed intermediary, and read the policy wording before you pay.")
LOAN_REG = ("Kakani Financial Services is not a bank, NBFC or registered loan agent, and has no lender tie-ups at present. "
            "Loans are sanctioned only by RBI-regulated lenders on their own terms. Submitting a form only registers your interest.")
MF_REG = ("Mutual fund distribution by Pritesh Kakani (AMFI ARN-373766, EUIN E717134). Mutual fund investments are subject to market risks; "
          "read all scheme-related documents carefully. We are a distributor, not a SEBI-registered investment adviser.")

C = {
  "mf": dict(
    who="Investors with a goal and a time horizon who want diversified, professionally managed exposure. Equity funds suit goals five or more years away; debt and liquid funds suit shorter goals.",
    elig="Resident Indians, NRIs (with some AMC restrictions for US and Canada residents) and minors through a guardian. Completed KYC, PAN and a bank account in your name are required.",
    risk="Market, interest-rate, credit and liquidity risk depending on the scheme. Returns are not guaranteed and can be negative. Exit loads and taxes reduce what you receive; ELSS has a three-year lock-in.",
    how="Choose a scheme after reading its documents, then invest by SIP or lump sum. Money goes from your bank account straight to the fund house; units are allotted at that day's NAV. You can track, switch or redeem any time.",
    reg=MF_REG),
  "fd": dict(
    who="Savers who want a fixed rate for a fixed term and capital stability, such as emergency money beyond savings, near-term goals and senior citizens wanting regular interest.",
    elig="Resident individuals, minors through a guardian, HUFs and others as the bank allows. NRIs use NRE or NRO deposits. KYC is required by the bank.",
    risk="Bank and small finance bank deposits are insured by DICGC up to ₹5 lakh per depositor per bank, including interest; amounts above that depend on the bank. Rates are fixed but may not beat inflation after tax. Breaking early usually costs a penalty.",
    how="You open the deposit directly with the bank (online or at a branch), choose the tenure and payout (cumulative or monthly/quarterly interest) and fund it from your account. Rates shown here are indicative; the bank's own rate on the day applies.",
    reg="Kakani Wealth does not take deposits and is not paid by any bank for deposits. Rates are copied from each bank's site with a check date; confirm with the bank before booking."),
  "bonds": dict(
    who="Investors who want known interest payments, can hold to maturity and understand that a company can default.",
    elig="Usually a demat account, PAN and KYC. Some issues are open only to certain investor categories; 54EC bonds suit those with long-term capital gains on property.",
    risk="Default, rating downgrade, interest-rate and liquidity risk. Many listed bonds trade rarely, so selling before maturity may mean a lower price. A credit rating is an opinion, not a guarantee.",
    how="Listed bonds are bought through a SEBI-registered Online Bond Platform Provider or a stockbroker, and government securities through RBI Retail Direct. Interest is paid to your bank account; principal is repaid at maturity.",
    reg="No bond transaction is offered through Kakani Wealth at present. Information and enquiry only; we never hold your money and do not show live bond prices."),
  "ins_life": dict(
    who="Anyone whose family depends on their income, or who has loans that would pass to the family. Pure term cover is the simplest and lowest-cost way to protect them.",
    elig="Typically ages 18–65 at entry, with income proof that supports the cover asked for. Medical tests and honest disclosure of health and habits are usually required.",
    risk="Non-disclosure can lead to a rejected claim. Term plans pay nothing if you outlive the term (unless you choose a return-of-premium variant, which costs much more). Savings-linked plans often give low returns and have long lock-ins.",
    how="You compare plans, apply with the insurer, complete medicals, and pay premiums. If the insured person dies during the term, the nominee claims the sum assured from the insurer.",
    reg=INS_REG),
  "ins_health": dict(
    who="Everyone, ideally bought young and healthy. Families can share a floater; senior parents usually need their own policy.",
    elig="Entry ages vary by insurer (often 91 days to 65 years, some with no upper limit). Pre-existing conditions are covered after a waiting period, usually two to three years.",
    risk="Waiting periods, room-rent caps, co-payment, disease sub-limits and exclusions can reduce a claim. Non-disclosure of existing illness can lead to rejection. Premiums rise with age.",
    how="You buy a policy for a sum insured. At a network hospital the insurer settles cashless; elsewhere you pay and claim reimbursement with bills. Premiums are paid each year to keep cover and waiting-period credit.",
    reg=INS_REG),
  "ins_motor": dict(
    who="Every vehicle owner. Third-party cover is compulsory by law; own-damage cover protects your vehicle.",
    elig="A registered vehicle and its owner. Renewal discounts (no-claim bonus) need a valid previous policy.",
    risk="Depreciation, deductibles and exclusions (drunk driving, invalid licence, commercial use of a private vehicle) reduce or void claims. Lapsed policies may need inspection.",
    how="You choose third-party only or comprehensive cover plus any add-ons, pay the premium and keep the policy in the vehicle. After an accident you inform the insurer, it surveys the damage and settles at a network garage or by reimbursement.",
    reg=INS_REG),
  "ins_travel": dict(
    who="Anyone travelling abroad, and those whose visa requires medical cover.",
    elig="Usually up to age 70–80 depending on the plan; buy before departure.",
    risk="Pre-existing illness, adventure sports and some countries may be excluded. Claims need documents from abroad.",
    how="You buy a policy for the trip dates and destination. In an emergency you call the insurer's assistance line, which arranges cashless treatment or you claim on return.",
    reg=INS_REG),
  "ins_general": dict(
    who="Households and businesses that want to protect property, stock, liability or income against defined events.",
    elig="Depends on the policy. Insurers assess the property, business activity and claims history.",
    risk="Under-insurance reduces claims proportionately. Exclusions and deductibles apply; read the wording carefully.",
    how="You declare what is to be covered and its value, the insurer quotes a premium, and claims are surveyed and settled under the policy wording.",
    reg=INS_REG),
  "loan_secured": dict(
    who="Borrowers with a stable income buying or using property who want a long tenure at a lower rate than unsecured credit.",
    elig="Usually age 21–65 at loan end, steady income (salary slips or two to three years of ITRs), a clear property title and a credit score lenders accept (often 700+).",
    risk="Your property is security: missed payments can lead to the lender taking it. Floating rates can rise. Processing fees, insurance bundling and prepayment terms add to cost.",
    how="You apply to a lender with income, KYC and property documents. The lender checks credit, values the property and sanctions an amount; you sign and the loan is disbursed to the seller or to you, repaid by monthly EMIs.",
    reg=LOAN_REG),
  "loan_unsecured": dict(
    who="Borrowers with a short-term, clearly defined need and a reliable income to repay it. Expensive for long or open-ended needs.",
    elig="Usually age 21–60, minimum monthly income set by the lender, employment or business stability and a good credit score.",
    risk="High interest rates; late payment hurts your credit score and adds penalties. Borrowing to invest or to repay other debt can worsen finances.",
    how="You apply with KYC and income proof; the lender assesses your credit and offers an amount, rate and tenure. Once you accept, money is credited to your account and repaid by EMIs.",
    reg=LOAN_REG),
  "loan_business": dict(
    who="Businesses with regular turnover that need working capital, equipment or expansion funding.",
    elig="Usually two to three years of business vintage, ITRs and GST returns, bank statements and a good credit score for the business and its owners. Government schemes have their own criteria.",
    risk="Personal guarantees and collateral may be required. Cash-flow shortfalls can make EMIs hard to pay; check all fees and covenants.",
    how="You apply with business and KYC documents; the lender reviews financials and offers a term loan, overdraft or credit line. Repayment is by EMI or on use of the limit.",
    reg=LOAN_REG),
  "loan_against": dict(
    who="Borrowers who hold gold, deposits, mutual funds or shares and need short-term money without selling them.",
    elig="Ownership of the pledged asset and KYC. Lenders lend a percentage of its value (loan-to-value).",
    risk="If the asset's value falls, the lender can ask for more security or sell the pledged asset. Unpaid interest compounds.",
    how="You pledge the asset, the lender sanctions a limit based on its value, and you repay interest and principal to release it.",
    reg=LOAN_REG),
  "loan_education": dict(
    who="Students (with a co-borrower) funding studies in India or abroad.",
    elig="Admission to a recognised course, a co-borrower with income, and collateral above certain amounts as the lender requires.",
    risk="Interest usually accrues during the course. Repayment starts after a moratorium; delays hurt both borrowers' credit scores.",
    how="You apply with the admission letter and cost estimate; the lender pays fees to the institution in stages and repayment begins after the moratorium.",
    reg=LOAN_REG),
}

def kind(folder, slug):
    s = slug.lower()
    if folder == "mutual-funds": return "mf"
    if folder == "fixed-deposits": return None if "corporate" in s else "fd"
    if folder == "bonds": return "bonds"
    if folder == "insurance":
        if any(k in s for k in ("term", "life", "endowment", "ulip", "child", "retirement", "pension", "annuity", "whole", "money-back", "savings")): return "ins_life"
        if any(k in s for k in ("health", "mediclaim", "critical", "opd", "floater", "top-up", "maternity", "cancer", "diabet", "senior", "hospital", "accident", "covid", "dental", "arogya")): return "ins_health"
        if any(k in s for k in ("car", "bike", "motor", "two-wheeler", "vehicle", "truck", "taxi")): return "ins_motor"
        if "travel" in s or "student" in s: return "ins_travel"
        return "ins_general"
    if folder == "loans":
        if any(k in s for k in ("gold", "against-fd", "against-mutual", "against-shares", "against-securities", "against-insurance", "against-lic")): return "loan_against"
        if "education" in s or "study" in s: return "loan_education"
        if any(k in s for k in ("home", "property", "plot", "construction", "lap", "mortgage", "renovation", "balance-transfer", "nri-home")): return "loan_secured"
        if any(k in s for k in ("business", "msme", "mudra", "working", "machinery", "equipment", "startup", "invoice", "overdraft", "commercial", "doctor", "ca-", "trade")): return "loan_business"
        return "loan_unsecured"
    return None

def block(folder, slug, name):
    k = kind(folder, slug)
    if not k: return ""
    d = C[k]
    cards = "".join(f'<div class="ess-item ess-{key}"><h3>{t}</h3><p>{H.escape(d[key])}</p></div>' for key, t in HEADS)
    return f'''
      <section class="section essentials" id="essentials">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Before you decide</p><h2>Suitability, eligibility and risks</h2></div>
          <div class="ess-grid">{cards}</div>
          <p class="small-note">General information about {H.escape(name)}, reviewed {REVIEWED}. Not a recommendation; check the provider's own terms. <a href="#apply">Ask a question →</a></p>
        </div>
      </section>
'''
