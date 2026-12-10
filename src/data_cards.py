"""Credit card facts for the card explorer, card pages, issuer pages and compare tool.

Kakani Wealth does not issue, distribute, refer or earn from credit cards (status: INFORMATION_ONLY).
Every entry carries its source and the date it was checked. Card terms change often (several cards were revised
in 2026), so re-check each card on the issuer's site at least every 60 days and update `checked`.
The site shows a warning on any card whose `checked` date is more than 60 days old.
Fees are before GST (18%). Never add ratings, "best" claims or apply links.
"""
CHECKED = "2026-12-10"
STALE_DAYS = 60

ISSUERS = {
    "hdfc-bank": "HDFC Bank", "sbi-card": "SBI Card", "axis-bank": "Axis Bank", "icici-bank": "ICICI Bank",
    "idfc-first-bank": "IDFC FIRST Bank", "american-express": "American Express",
}

# category slugs match the existing guide pages under /credit-cards/
CARDS = [
    dict(slug="hdfc-millennia", name="HDFC Bank Millennia Credit Card", issuer="hdfc-bank", network="Visa / Mastercard / Diners",
         joining=1000, annual=1000, waiver="Renewal fee waived on ₹1 lakh spend in the year before renewal",
         headline="5% cashback on select online partner brands; 1% on other eligible spends",
         benefits=["5% cashback (as CashPoints) on select online brands such as Amazon, Flipkart, Swiggy and Zomato", "1% cashback on other eligible spends", "Cashback caps and exclusions apply; check the issuer's terms"],
         best_for="Online shoppers who use several of the partner brands", lounge="Spend-based; check issuer terms",
         cats=["cashback-credit-cards", "shopping-credit-cards"],
         source="HDFC Bank: Millennia fees and charges", url="https://www.hdfc.bank.in/credit-cards/millennia-credit-card/fees-and-charges", verified=True),
    dict(slug="hdfc-regalia-gold", name="HDFC Bank Regalia Gold Credit Card", issuer="hdfc-bank", network="Visa / Mastercard",
         joining=2500, annual=2500, waiver="Renewal fee waived on ₹4 lakh spend within the anniversary year",
         headline="Travel and lifestyle rewards card with memberships and spend-linked lounge access",
         benefits=["Complimentary Swiggy One and MMT Black Gold memberships (per issuer)", "From July 2026, 3 domestic lounge visits per quarter only after ₹60,000 spend in the previous quarter", "2% foreign currency markup", "Benefits revised by HDFC Bank effective 15 May 2026"],
         best_for="Frequent travellers who can meet the ₹4 lakh annual spend", lounge="Domestic (spend-linked) and international",
         cats=["travel-credit-cards", "premium-credit-cards", "rewards-credit-cards"],
         source="HDFC Bank: Regalia Gold fees and charges, and product change notice", url="https://www.hdfc.bank.in/credit-cards/regalia-gold-credit-card/fees-and-charges", verified=True),
    dict(slug="tata-neu-infinity-hdfc", name="Tata Neu Infinity HDFC Bank Credit Card", issuer="hdfc-bank", network="RuPay / Visa",
         joining=1499, annual=1499, waiver="Renewal fee waived on ₹3 lakh spend in a year",
         headline="5% back as NeuCoins on Tata Neu and partner Tata brands; 1.5% on other eligible spends",
         benefits=["5% back as NeuCoins on non-EMI spends on Tata Neu and partner Tata brands", "1.5% back as NeuCoins on eligible non-Tata spends", "RuPay variant can be linked to UPI", "From 25 Nov 2026 NeuCoins must be claimed in the Tata Neu app"],
         best_for="Households that buy regularly from Tata brands (BigBasket, Croma, Westside and others)", lounge="Spend-linked; check issuer terms",
         cats=["rewards-credit-cards", "shopping-credit-cards", "rupay-upi-credit-cards"],
         source="HDFC Bank: Tata Neu Infinity fees and charges", url="https://www.hdfc.bank.in/credit-cards/tata-neu-infinity-hdfc-bank-credit-card/fees-and-charges", verified=True),
    dict(slug="sbi-cashback", name="Cashback SBI Card", issuer="sbi-card", network="Visa / RuPay",
         joining=999, annual=999, waiver="Renewal fee reversed on ₹2 lakh spend in the previous year",
         headline="5% cashback on online spends and 1% offline, with monthly caps",
         benefits=["5% cashback on online spends, capped at ₹2,000 per statement cycle (cap reduced in April 2026)", "1% cashback on offline spends, capped separately", "Excludes categories such as rent, fuel and some government payments", "1% fuel surcharge waiver within limits"],
         best_for="People who shop online across many websites", lounge="None",
         cats=["cashback-credit-cards", "shopping-credit-cards"],
         source="Secondary sources (BankBazaar fee table; reviews describing the April 2026 cap change)", url="", verified=False),
    dict(slug="sbi-simplyclick", name="SimplyCLICK SBI Card", issuer="sbi-card", network="Visa / Mastercard",
         joining=499, annual=499, waiver="Renewal fee reversed on ₹1 lakh annual spend",
         headline="10X reward points with partner online merchants and 5X on other online spends",
         benefits=["10X reward points on online spends with partner merchants", "5X reward points on other online spends", "E-vouchers on annual online spend milestones", "Reward points redemption rules revised by SBI Card in April 2026"],
         best_for="Entry-level card for online shoppers", lounge="None",
         cats=["rewards-credit-cards", "shopping-credit-cards"],
         source="Secondary sources (BankBazaar)", url="", verified=False),
    dict(slug="bpcl-sbi-octane", name="BPCL SBI Card OCTANE", issuer="sbi-card", network="Visa",
         joining=1499, annual=1499, waiver="Renewal fee waived on ₹2 lakh spend in the previous year",
         headline="Up to 7.25% value back on fuel at BPCL pumps, including the 1% surcharge waiver",
         benefits=["Up to 7.25% value back (25X reward points plus 1% surcharge waiver) on BPCL fuel, within monthly limits", "6.25% value back on Bharatgas through BPCL's website and app", "4 complimentary domestic lounge visits a year"],
         best_for="Drivers who refuel mostly at BPCL", lounge="4 domestic visits a year",
         cats=["fuel-credit-cards"],
         source="Bharat Petroleum: BPCL SBI Card page", url="https://www.bharatpetroleum.in/our-businesses/fuels-and-services/bpcl-sbi-card", verified=True),
    dict(slug="flipkart-axis", name="Flipkart Axis Bank Credit Card", issuer="axis-bank", network="Visa / Mastercard",
         joining=500, annual=500, waiver="Annual fee waived on spends above ₹3.5 lakh; joining fee waived under a limited-period offer (check issuer)",
         headline="Accelerated cashback on Flipkart, Myntra and Cleartrip; 1% on other eligible spends",
         benefits=["Higher cashback on Flipkart and its partner brands, with quarterly caps", "1% cashback on other eligible spends", "Domestic lounge access was removed in 2025 (per reviews)", "Terms revised several times; check the issuer's current cashback terms"],
         best_for="Regular Flipkart and Myntra shoppers", lounge="None",
         cats=["cashback-credit-cards", "shopping-credit-cards"],
         source="Axis Bank: Flipkart Axis Bank Credit Card fees", url="https://www.axisbank.com/retail/cards/credit-card/axis-bank-flipkart", verified=True),
    dict(slug="airtel-axis", name="Airtel Axis Bank Credit Card", issuer="axis-bank", network="Visa / RuPay",
         joining=500, annual=500, waiver="Annual fee waived on ₹2 lakh spend in the previous year",
         headline="Up to 25% cashback on Airtel bills and 10% on utilities paid through the Airtel Thanks app",
         benefits=["25% cashback on Airtel mobile, broadband and DTH via the Airtel Thanks app, within limits", "10% cashback on utility bills via the Airtel Thanks app, within limits", "From 12 April 2026 these limits depend on your 1% cashback earned on other spends", "Complimentary lounge access discontinued from 12 April 2026"],
         best_for="Airtel subscribers who also use the card for other spends", lounge="Discontinued (April 2026)",
         cats=["cashback-credit-cards", "rupay-upi-credit-cards"],
         source="Axis Bank: Airtel Axis Bank cashback terms effective 12 April 2026; Paisabazaar for fees", url="https://www.axis.bank.in/docs/default-source/default-document-library/credit-cards/terms-and-conditions-for-cashback-for-airtel-axis-bank-credit-card.pdf", verified=False),
    dict(slug="amazon-pay-icici", name="Amazon Pay ICICI Bank Credit Card", issuer="icici-bank", network="Visa",
         joining=0, annual=0, waiver="Lifetime free: no joining or annual fee",
         headline="5% back on Amazon for Prime members (3% otherwise), 2% on Amazon Pay partners, 1% on other eligible spends",
         benefits=["5% back on Amazon.in for Prime members; 3% for non-Prime members", "2% back at Amazon Pay partner merchants", "1% back on other eligible spends", "Rewards are credited as Amazon Pay balance; some categories earn nothing"],
         best_for="Regular Amazon shoppers who want a no-fee card", lounge="None",
         cats=["cashback-credit-cards", "lifetime-free-credit-cards", "shopping-credit-cards"],
         source="ICICI Bank: Amazon Pay ICICI Bank Credit Card (fees); BankBazaar (reward rates)", url="https://www.icicibank.com/personal-banking/cards/credit-card/amazon-pay-index", verified=True),
    dict(slug="idfc-first-classic", name="IDFC FIRST Classic Credit Card", issuer="idfc-first-bank", network="Visa",
         joining=0, annual=0, waiver="Lifetime free: no joining or annual fee and no spend condition",
         headline="Lifetime-free rewards card with zero forex markup",
         benefits=["No joining or annual fee", "Zero forex markup on IDFC FIRST Bank credit cards (per issuer)", "Reward points on spends, earned up to your credit limit per cycle", "Optional RuPay add-on for UPI"],
         best_for="First-time card users and everyday spenders", lounge="Check issuer terms",
         cats=["lifetime-free-credit-cards", "rewards-credit-cards", "travel-credit-cards"],
         source="IDFC FIRST Bank: FIRST Classic and lifetime-free card pages", url="https://www.idfcfirst.bank.in/credit-card/classic", verified=True),
    dict(slug="amex-membership-rewards", name="American Express Membership Rewards Credit Card", issuer="american-express", network="American Express",
         joining=1000, annual=4500, waiver="Renewal fee fully waived on ₹1.5 lakh spend in the previous membership year; 50% waived on lower qualifying spend",
         headline="Membership Rewards points with monthly spend bonuses; new applications currently paused",
         benefits=["First-year fee ₹1,000; ₹4,500 from the second year", "Renewal fee waived on ₹1.5 lakh annual spend", "American Express has temporarily paused new proprietary card applications in India", "Acceptance is narrower than Visa or Mastercard at some merchants"],
         best_for="Existing cardholders who value points transfers", lounge="None",
         cats=["rewards-credit-cards"],
         source="American Express India: Membership Rewards Credit Card page and application notice", url="https://www.americanexpress.com/in/credit-cards/membership-rewards-card/", verified=True),
]

for c in CARDS:
    c.setdefault("checked", CHECKED)
