"""Tenure-wise FD rates per issuer, copied from each issuer's own rate page on the date shown.
Deposits below ₹3 crore (Bajaj: ₹15,000 to ₹3 crore; Shriram: up to ₹10 crore), resident individuals, cumulative/regular FDs.
Each row: (bucket as published, calculator label, days used in the calculator, general %, senior %).
Re-check every 30 days; never type a rate that is not on the issuer's page."""
CHECKED = "2026-12-16"

ISSUERS = [
  dict(slug="ujjivan-small-finance-bank", name="Ujjivan Small Finance Bank", short="Ujjivan SF Bank", kind="Small finance bank", color="#0f5c4f", accent="#f39c34",
       tags=["RBI-regulated", "Publicly listed"], dicgc=True, comp="Quarterly", eff="24 Oct 2026", min="₹1,000",
       url="https://www.ujjivansfb.bank.in/personal/deposits/latest-fixed-deposit-interest-rates", popular="3Y 6M",
       rows=[("7 to 29 days", "29D", 29, 3.50, 4.00), ("30 to 89 days", "89D", 89, 4.15, 4.65), ("90 to 179 days", "179D", 179, 4.65, 5.15), ("180 days", "180D", 180, 6.00, 6.50),
             ("6 months to < 1 year", "11M", 334, 5.50, 6.00), ("1 year to < 2 years", "1Y 11M", 699, 7.25, 7.75), ("2 years", "2Y", 730, 7.55, 8.05), ("2 years 1 day to 3 years", "3Y", 1095, 7.25, 7.75),
             ("3 years 1 day to 3 years 6 months", "3Y 6M", 1277, 8.10, 8.60), ("> 3 years 6 months to 5 years", "5Y", 1825, 7.20, 7.70), ("5 years 1 day", "5Y 1D", 1826, 7.30, 7.80), ("5 years 2 days to 10 years", "10Y", 3650, 6.50, 7.00)]),
  dict(slug="jana-small-finance-bank", name="Jana Small Finance Bank", short="Jana SF Bank", kind="Small finance bank", color="#1f3c88", accent="#f05a28",
       tags=["RBI-regulated", "Publicly listed"], dicgc=True, comp="Quarterly", eff="1 Dec 2026", min="₹1,000",
       url="https://www.jana.bank.in/interest-rates", popular="3Y",
       rows=[("7 to 14 days", "14D", 14, 3.50, 3.50), ("15 to 60 days", "60D", 60, 4.25, 4.25), ("61 to 90 days", "90D", 90, 4.75, 4.75), ("91 to 120 days", "120D", 120, 5.00, 5.00),
             ("121 to 180 days", "180D", 180, 7.00, 7.00), ("181 to 270 days", "270D", 270, 7.30, 7.80), ("271 days to 1 year", "1Y", 365, 7.30, 7.80), ("> 1 year to 2 years", "2Y", 730, 7.30, 7.80),
             ("> 2 years to < 3 years", "2Y 11M", 1064, 8.00, 8.50), ("3 years (1,095 days)", "3Y", 1095, 8.10, 8.60), ("> 3 years to 5 years", "5Y", 1825, 7.77, 8.00), ("> 5 years to 10 years", "10Y", 3650, 6.50, 7.00)]),
  dict(slug="unity-small-finance-bank", name="Unity Small Finance Bank", short="Unity SF Bank", kind="Small finance bank", color="#5b2a86", accent="#e8a33d",
       tags=["RBI-regulated"], dicgc=True, comp="Quarterly", eff="7 Nov 2026 disclosure", min="₹1,000",
       url="https://unity.bank.in/docs/policies/new-interest-rate-disclosure.pdf", popular="501D",
       rows=[("7 to 45 days", "45D", 45, 4.00, 4.00), ("46 to 60 days", "60D", 60, 4.75, 5.25), ("61 to 164 days", "164D", 164, 5.00, 5.50), ("165 days to 6 months", "6M", 182, 5.50, 6.00),
             ("> 6 months to 364 days", "364D", 364, 6.25, 6.75), ("12 months", "1Y", 365, 7.50, 8.00), ("> 12 months to 500 days", "500D", 500, 6.50, 7.00), ("501 days", "501D", 501, 8.00, 8.50),
             ("502 days to 36 months", "3Y", 1095, 6.75, 7.25), ("> 36 to 60 months", "5Y", 1825, 6.75, 7.25), ("> 60 to 120 months", "10Y", 3650, 6.00, 6.50)]),
  dict(slug="au-small-finance-bank", name="AU Small Finance Bank", short="AU SF Bank", kind="Small finance bank", color="#6a1b4d", accent="#f4a300",
       tags=["RBI-regulated", "Publicly listed"], dicgc=True, comp="Quarterly", eff="1 Sep 2026 (senior: 10 Jun 2026)", min="₹1,000",
       url="https://www.au.bank.in/interest-rates/fixed-deposit-interest-rates", popular="2Y 6M",
       rows=[("7 days to 1 month 15 days", "45D", 45, 3.50, 4.00), ("1 month 16 days to 3 months", "3M", 91, 4.75, 5.25), ("3 months 1 day to 6 months", "6M", 182, 5.25, 5.75),
             ("6 months 1 day to 12 months", "1Y", 365, 6.35, 6.85), ("12 months 1 day to 15 months", "1Y 3M", 456, 7.10, 7.60), ("15 months 1 day to 24 months", "2Y", 730, 7.00, 7.50),
             ("24 months 1 day to 30 months", "2Y 6M", 912, 7.10, 7.60), ("30 months 1 day to 36 months", "3Y", 1095, 7.40, 7.90), ("36 months 1 day to 45 months", "3Y 9M", 1369, 7.00, 7.50),
             ("45 months 1 day to 120 months", "5Y", 1825, 6.75, 7.25)]),
  dict(slug="bajaj-finance", name="Bajaj Finance", short="Bajaj Finance", kind="NBFC", color="#0b3d91", accent="#00a3e0",
       tags=["RBI-regulated NBFC", "Publicly listed"], dicgc=False, comp="Yearly (cumulative)", eff="12 Dec 2026", min="₹15,000",
       url="https://www.bajajfinserv.in/investments/fixed-deposit-interest-rates", popular="3Y",
       rows=[("12 to 17 months", "1Y", 365, 7.10, 7.50), ("18 to 30 months", "2Y", 730, 7.35, 7.75), ("31 to 60 months", "3Y", 1095, 8.10, 8.50), ("31 to 60 months", "5Y", 1825, 8.10, 8.50)]),
  dict(slug="shriram-finance", name="Shriram Finance", short="Shriram Finance", kind="NBFC", color="#13294b", accent="#e4202e",
       tags=["RBI-regulated NBFC", "Publicly listed"], dicgc=False, comp="Yearly (cumulative)", eff="15 Dec 2026", min="₹5,000",
       url="https://www.shriramfinance.in/fixed-deposit", popular="3Y", seniorAdd=0.50,
       rows=[("12 months", "1Y", 365, 7.25, 7.75), ("15 months (digital only)", "1Y 3M", 456, 7.65, 8.15), ("18 to 23 months", "1Y 6M", 547, 7.50, 8.00), ("24 to 35 months", "2Y", 730, 7.75, 8.25),
             ("36 to 60 months", "3Y", 1095, 8.25, 8.75), ("36 to 60 months", "5Y", 1825, 8.25, 8.75)]),
]
