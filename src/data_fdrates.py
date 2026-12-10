"""Default deposit-rate data for the FD comparison (build-time fallback).

The live table is read from Firestore (collection `rates`), which the founder edits in /admin/ > Rates;
every change is audit-logged. These defaults are shown only until the first rates are saved there.

Rules for every entry:
- `checked` is the date the rate was last confirmed; `source`/`sourceUrl` say where it came from.
- `verified` is True only when checked on the issuer's own website or an official notification.
- `validUntil` (optional) is when the rate stops applying, e.g. a Post Office quarter end.
The website hides a rate and shows "Please verify with the issuer" once it is past validUntil
or more than 45 days old. Never type a rate that was not taken from a source.
"""
AS_OF = "Early December 2026 (reference snapshot)"
STALE_DAYS = 45

_BANK_SRC = "Secondary sources (rate roundups by Upstox, Paisabazaar, Policybazaar, Stable Money)"
_DICGC = "Yes, up to ₹5 lakh per depositor per bank (principal + interest)"
_PO_SRC = "Ministry of Finance small savings notification for Oct–Dec 2026, as reported by Business Today"
_PO_URL = "https://www.businesstoday.in/personal-finance/story/small-savings-scheme-interest-rates-unchanged-for-q3-fy27-check-ppf-scss-ssy-rates-558892-2026-09-30"


def _bank(issuer, cat, g, s, note, tenure="Rate depends on tenure"):
    return dict(issuer=issuer, category=cat, tenure=tenure, general=g, senior=s, minDeposit="Set by the bank",
                payout="Monthly, quarterly or at maturity (bank-specific)", premature="Usually allowed with a penalty; check the bank's terms",
                dicgc=_DICGC, source=_BANK_SRC, sourceUrl="", checked="2026-12-05", validUntil="", verified=False, note=note)


def _po(tenure, rate):
    return dict(issuer="Post Office Time Deposit", category="Post Office", tenure=tenure, general=rate, senior=rate, minDeposit="₹1,000",
                payout="Interest paid annually", premature="Not before 6 months; lower interest if closed early",
                dicgc="Not DICGC; Government of India small savings scheme", source=_PO_SRC, sourceUrl=_PO_URL,
                checked="2026-12-10", validUntil="2026-12-31", verified=True, note="Rate set quarterly by the Government; fixed for the deposit's term once opened.")


FD_RATES = [
    _bank("SBI", "Public sector bank", 6.40, 7.05, "Senior rate under the We-care scheme for 5–10 years.", "Selected tenures; senior note: 5–10 years"),
    _bank("HDFC Bank", "Private bank", 6.60, 7.20, "Rate applies to select tenures.", "Selected tenures"),
    _bank("ICICI Bank", "Private bank", 6.60, 7.20, "Rate applies to select tenures.", "Selected tenures"),
    _bank("Axis Bank", "Private bank", 6.60, 7.10, "Rate applies to select tenures; reported rates vary by source.", "Selected tenures"),
    _bank("Suryoday Small Finance Bank", "Small finance bank", 8.25, 8.50, "Highest regular rate in this snapshot, reported on the 5-year tenure.", "5 years (regular 8.25%)"),
    _bank("Jana Small Finance Bank", "Small finance bank", 8.10, 8.60, "Tenures from 7 days to 10 years."),
    _bank("slice Small Finance Bank", "Small finance bank", 7.75, 7.75, "Tenures from 7 days to 120 months."),
    _bank("Capital Small Finance Bank", "Small finance bank", 7.40, 7.90, "Senior rates up to 7.90%."),
    _po("1 year", 6.90), _po("2 years", 7.00), _po("3 years", 7.10), _po("5 years", 7.50),
]
