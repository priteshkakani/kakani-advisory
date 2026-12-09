"""Business loan offers listing (temporary / indicative).

Replace these lender-category rows with real lenders once DSA tie-ups are signed.
Fields: name, kind, time (Instant | 1-2 | 3-7 | 7+), rate (lowest % p.a.), fee_text, fee (max % for sorting; 0 = zero fee),
max_amt (₹), max_text, collateral (True/False), note.
"""

BUSINESS_OFFERS = [
    dict(name="Public sector bank", kind="Secured term loan / cash credit", time="7+", rate=9.5, fee_text="Up to 1%", fee=1.0,
         max_amt=100000000, max_text="₹10 Crore", collateral=True, note="Lowest rates; needs collateral, 2–3 years of ITRs and audited financials."),
    dict(name="Private bank", kind="Secured business loan / LAP", time="7+", rate=9.75, fee_text="Up to 1%", fee=1.0,
         max_amt=100000000, max_text="₹10 Crore", collateral=True, note="Loan against property used for business; long tenures up to 15 years."),
    dict(name="CGTMSE-backed bank loan", kind="Collateral-free MSME loan", time="7+", rate=9.5, fee_text="Up to 1% + CGTMSE fee", fee=1.5,
         max_amt=100000000, max_text="₹10 Crore", collateral=False, note="Government credit guarantee for eligible micro and small enterprises."),
    dict(name="Mudra loan (banks / NBFCs)", kind="PMMY micro-enterprise loan", time="7+", rate=9.0, fee_text="Nil – 0.5%", fee=0.0,
         max_amt=2000000, max_text="₹20 Lakh", collateral=False, note="Shishu, Kishore, Tarun and Tarun Plus categories; processing fee often waived for small loans."),
    dict(name="Private bank", kind="Unsecured business loan", time="3-7", rate=14.0, fee_text="Up to 2.5%", fee=2.5,
         max_amt=7500000, max_text="₹75 Lakh", collateral=False, note="For businesses with 3+ years' vintage and steady banking turnover."),
    dict(name="Small finance bank", kind="MSME term loan", time="3-7", rate=15.0, fee_text="Up to 2%", fee=2.0,
         max_amt=5000000, max_text="₹50 Lakh", collateral=False, note="Flexible on documentation for small traders and service businesses."),
    dict(name="NBFC", kind="Unsecured business loan", time="1-2", rate=16.0, fee_text="Up to 3%", fee=3.0,
         max_amt=5000000, max_text="₹50 Lakh", collateral=False, note="Faster approval based on GST returns and bank statements."),
    dict(name="Gold loan (bank / NBFC)", kind="Business gold loan", time="Instant", rate=9.0, fee_text="Up to 1%", fee=1.0,
         max_amt=5000000, max_text="₹50 Lakh", collateral=True, note="Same-day funds against gold; bullet repayment options."),
    dict(name="Digital lender (NBFC partner)", kind="Working capital line", time="Instant", rate=18.0, fee_text="Up to 3%", fee=3.0,
         max_amt=1000000, max_text="₹10 Lakh", collateral=False, note="App-based credit line for small merchants; check the RBI-regulated lender and KFS."),
]
