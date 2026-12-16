"""Comparator data. Every row carries its source and check date.

Personal loan rates are lenders' published ranges as reported by secondary comparison sites (the banks' own pages could not
be fetched from our workspace), so every row is marked verified=False until checked on the lender's site. Most were collected
before the RBI repo rate rise to 6.00% on 4 Dec 2026; new-loan rates may since have risen.
Insurer figures are from IRDAI's Handbook on Indian Insurance Statistics 2024-25 and Annual Report 2024-25 (FY2024-25),
as tabulated by the secondary sources named in each row.
"""

PL_NOTE = "Published rate ranges, not offers. Your rate depends on your credit score, income, employer and the lender's policy. Most figures were collected before the RBI raised the repo rate on 4 Dec 2026. Always read the lender's Key Fact Statement."

MV = ("MoneyView rate table (Sep 2026)", "https://moneyview.in/loans/personal-loan-interest-rates-in-all-banks", "2026-09")
EC = lambda d: ("EMICalculator.app lender cards", "https://emicalculator.app/personal-loan/interest-rates/", d)
UNI = ("Univest, from bank pages read 11 Dec 2026", "https://univest.in/blogs/personal-loan-interest-rates-emi-eligibility", "2026-12-11")
UM = ("UrbanMoney SBI rate page (Dec 2026)", "https://www.urbanmoney.com/personal-loan/state-bank-of-india/interest-rate", "2026-12-11")
AD = ("Anika Digital rate table (Aug–Oct 2026)", "https://invest.anikadigital.in/personal-loan/", "2026-10")

# lender, type, rate_min, rate_max, fee text, fee on ₹5 lakh (₹, for sorting), max amount (₹ lakh), max tenure (months), source
PERSONAL_LOANS = [
    ("State Bank of India", "Public sector bank", 10.00, 15.00, "Up to 1.5% (min ₹1,000, max ₹15,000) + GST", 7500, 20, 72, UM, "/loans/personal-loan/"),
    ("Union Bank of India", "Public sector bank", 9.05, 12.65, "1% of loan amount", 5000, None, None, MV, None),
    ("Canara Bank", "Public sector bank", 9.95, 14.95, "0.5%, max ₹2,500", 2500, None, None, EC("2026-10-13"), None),
    ("Bank of Baroda", "Public sector bank", 10.40, 15.75, "Up to ₹10,000", 10000, 20, 84, EC("2026-10-10"), None),
    ("Punjab National Bank", "Public sector bank", 10.50, None, "Up to 1%", 5000, None, None, EC("2026-10-10"), None),
    ("HDFC Bank", "Private bank", 10.25, 24.00, "Up to ₹6,500 + GST", 6500, 100, 84, UNI, None),
    ("ICICI Bank", "Private bank", 9.99, 16.50, "Up to 2% of loan amount", 10000, 50, 72, MV, None),
    ("Axis Bank", "Private bank", 9.99, 22.00, "Up to 2% + GST", 10000, 40, 84, UNI, None),
    ("Kotak Mahindra Bank", "Private bank", 10.99, None, "Up to 5% + taxes", 25000, 100, 72, MV, None),
    ("IDFC FIRST Bank", "Private bank", 9.99, None, "0% to 3.5%", 17500, 15, 60, MV, None),
    ("IndusInd Bank", "Private bank", 10.49, None, "Up to 3.5%", 17500, 5, 48, MV, None),
    ("Bajaj Finance", "NBFC", 10.00, 30.50, "Up to about 4%", 20000, 55, 96, EC("2026-10-22"), None),
    ("Tata Capital", "NBFC", 10.99, None, "Up to 5% + GST", 25000, 35, 72, AD, None),
]

IRDAI_HB = "IRDAI Handbook on Indian Insurance Statistics 2024-25 (FY2024-25), via rakshitinsurance.com tables"
IRDAI_URL = "https://www.rakshitinsurance.com/insurer-claim-settlement-ratio"
AR_URL = "https://www.bestworstinsurance.com/in/documents/irdai-annual-report-2024-25"
CHECKED_INS = "2026-12-16"

# Standalone health insurers: claims paid % of decided (by number), health incurred claims ratio %, complaints (CIO 2024-25)
HEALTH = [
    ("Care Health Insurance", 96.85, 64.53, 4423),
    ("Aditya Birla Health Insurance", 95.94, 71.50, 2354),
    ("ManipalCigna Health Insurance", 93.71, 74.81, None),
    ("Niva Bupa Health Insurance", 92.55, 61.22, 3983),
    ("Star Health and Allied Insurance", 86.42, 70.30, 12186),
]

# Life insurers: individual death claims paid % by number, by amount, claims count (FY2024-25)
LIFE = [
    ("Bandhan Life", 99.73, 99.80, 365), ("Axis Max Life", 99.70, 97.39, 20225), ("HDFC Life", 99.68, 97.96, 19729),
    ("PNB MetLife", 99.57, 99.30, 5639), ("Canara HSBC Life", 99.43, 99.08, 2787), ("Tata AIA Life", 99.41, 98.38, 8577),
    ("ICICI Prudential Life", 99.31, 98.06, 12405), ("Bajaj Life", 99.29, 93.04, 14094), ("Edelweiss Life", 99.29, 98.34, 560),
    ("Bharti AXA Life", 99.18, 98.41, 2085), ("Pramerica Life", 99.18, 97.87, 728), ("Aviva Life", 99.07, 98.46, 754),
    ("Reliance Nippon Life", 98.93, 92.04, 8376), ("Star Union Dai-ichi Life", 98.84, 96.93, 2413), ("Aditya Birla Sun Life", 98.65, 96.22, 6361),
    ("Kotak Mahindra Life", 98.61, 95.88, 4678), ("Ageas Federal Life", 98.52, 95.83, 1145), ("SBI Life", 98.34, 95.26, 44949),
    ("Shriram Life", 98.31, 81.71, 4852), ("IndiaFirst Life", 98.22, 95.98, 3706), ("Generali Central Life", 98.08, 96.25, 938),
    ("LIC of India", 97.59, 96.08, 869086),
]

PSU_GEN = {"New India Assurance", "United India Insurance", "Oriental Insurance", "National Insurance"}
# General insurers (motor, travel, home, health and others combined): claims paid % of decided, repudiated %, claims decided
GENERAL = [
    ("New India Assurance", 98.44, 1.56, 13025449), ("HDFC ERGO General Insurance", 97.37, 1.66, 3260531), ("IndusInd General Insurance", 96.03, 2.24, 4300526),
    ("United India Insurance", 95.11, 4.44, 4230974), ("Universal Sompo General Insurance", 94.33, 1.82, 1772785), ("Bajaj General Insurance", 94.28, 1.85, 6780295),
    ("Go Digit General Insurance", 94.27, 3.08, 971316), ("Oriental Insurance", 93.33, 0.37, 2344537), ("Generali Central Insurance", 93.25, 3.30, 730828),
    ("Acko General Insurance", 92.95, 2.00, 427715), ("Liberty General Insurance", 92.56, 3.23, 340314), ("SBI General Insurance", 92.14, 1.47, 1603087),
    ("Royal Sundaram General Insurance", 90.25, 5.53, 371925), ("IFFCO Tokio General Insurance", 90.17, 3.36, 851922), ("National Insurance", 89.49, 5.45, 2652723),
    ("Zuno General Insurance", 89.41, 8.00, 121068), ("Magma General Insurance", 89.36, 4.38, 303702), ("Shriram General Insurance", 87.50, 4.31, 216166),
    ("Cholamandalam MS General Insurance", 87.08, 6.73, 621734), ("ICICI Lombard General Insurance", 85.82, 8.77, 3272809), ("Raheja QBE General Insurance", 85.53, 3.00, 30689),
    ("Zurich Kotak General Insurance", 85.07, 3.94, 257311), ("Tata AIG General Insurance", 84.07, 2.93, 2323605), ("Navi General Insurance", 80.34, 19.03, 9390),
]

# Home loans: published rate ranges as tabulated by secondary sites in Dec 2026. Not verified on lenders' pages.
PV = ("Propvate home loan rate table (Dec 2026)", "https://propvate.com/home-loan-interest-rates", "2026-12-16")
UMH = ("UrbanMoney home loan rates (Dec 2026)", "https://www.urbanmoney.com/home-loan/interest-rate", "2026-12-16")
FP = ("FinancePaisa rate comparison (Nov 2026)", "https://www.financepaisa.com/home-loan/interest-rates", "2026-12-16")
# lender, type, min, max, fee text, max tenure (yrs), source
HOME_LOANS = [
    ("State Bank of India", "Public sector bank", 7.50, 8.70, "0.35% (min ₹2,000, max ₹10,000) + GST", 30, PV),
    ("Bank of Baroda", "Public sector bank", 7.45, 9.20, None, 30, PV),
    ("Punjab National Bank", "Public sector bank", 7.40, 11.35, None, None, UMH),
    ("HDFC Bank", "Private bank", 7.90, 9.40, "Up to 0.50% or ₹3,000, whichever is higher, + GST", 30, PV),
    ("ICICI Bank", "Private bank", 7.70, 9.80, "0.50%–2.00% + GST", 30, PV),
    ("Axis Bank", "Private bank", 8.00, 9.40, None, 30, PV),
    ("Kotak Mahindra Bank", "Private bank", 7.60, 12.00, "0.5% salaried, 1% self-employed", None, FP),
    ("LIC Housing Finance", "Housing finance company", 7.50, 9.50, "0.25%–0.50% (max ₹15,000) + GST", 30, PV),
    ("PNB Housing Finance", "Housing finance company", 7.75, 9.95, None, None, UMH),
]
HL_NOTE = "Published rate ranges, not offers. Home loan rates are linked to an external benchmark (mostly the repo rate), so they move when the RBI changes the repo rate; the RBI raised it on 4 Dec 2026 and some ranges above may be older. Your rate depends on your credit score, income, loan-to-value and property."

KT = ("Keiritech rate tracker, read from lender sites (26 Oct 2026)", "https://keiritech.com/funding-desk/rates/business-loan", "2026-10-26")
# lender, type, min, max, max amount (₹ lakh), source
BIZ_LOANS = [
    ("HDFC Bank", "Private bank", 10.75, 22.50, 75, KT),
    ("ICICI Bank", "Private bank", 13.00, 17.50, 100, KT),
    ("Kotak Mahindra Bank", "Private bank", 9.50, None, None, KT),
    ("Tata Capital", "NBFC", 12.00, 30.00, 75, KT),
    ("Bajaj Finance", "NBFC", 14.00, 23.50, 80, KT),
    ("Lendingkart", "NBFC", 15.00, 30.00, 200, KT),
]
BL_NOTE = "Unsecured (collateral-free) business loan ranges, not offers. Your rate depends on turnover, business vintage, ITRs, GST filings and credit score. Processing fees on business loans are often 1%–3% plus GST; check the Key Fact Statement."
