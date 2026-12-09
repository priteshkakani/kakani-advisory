"""Bank FD rate comparison (highest card rates for deposits below ₹3 crore).

Compiled in early December 2026 from public sources (bank rate cards as reported by Upstox, Paisabazaar,
Policybazaar and Stable Money). Rates change often: re-check each bank's website and update AS_OF.
type: "Public sector" | "Private" | "Small finance bank"
"""
AS_OF = "December 2026"

FD_RATES = [
    dict(bank="SBI", type="Public sector", general=6.40, senior=7.05, note="Senior rate under the We-care scheme for 5–10 years."),
    dict(bank="HDFC Bank", type="Private", general=6.60, senior=7.20, note="Highest rate on select tenures."),
    dict(bank="ICICI Bank", type="Private", general=6.60, senior=7.20, note="Highest rate on select tenures."),
    dict(bank="Axis Bank", type="Private", general=6.60, senior=7.10, note="Highest rate on select tenures; reported rates vary by source."),
    dict(bank="Suryoday Small Finance Bank", type="Small finance bank", general=8.25, senior=8.50, note="Highest rate reported on the 5-year tenure."),
    dict(bank="Jana Small Finance Bank", type="Small finance bank", general=8.10, senior=8.60, note="Tenures from 7 days to 10 years."),
    dict(bank="slice Small Finance Bank", type="Small finance bank", general=7.75, senior=7.75, note="Tenures from 7 days to 120 months."),
    dict(bank="Capital Small Finance Bank", type="Small finance bank", general=7.40, senior=7.90, note="Senior rates up to 7.90%."),
]
