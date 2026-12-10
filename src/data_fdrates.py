"""Bank FD rate comparison (highest card rates for deposits below ₹3 crore).

Compiled in early December 2026 from public comparison sources (Upstox, Paisabazaar, Policybazaar and Stable Money). This is a dated reference snapshot, not a live feed or an issuer quote. Rates change often: verify the exact depositor category, tenure, amount and effective date on the bank's own rate card before booking.
type: "Public sector" | "Private" | "Small finance bank"
"""
AS_OF = "Early December 2026 (reference snapshot)"

FD_RATES = [
    dict(bank="SBI", type="Public sector", general=6.40, senior=7.05, tenure="Selected tenures; senior note: 5–10 years", note="Senior rate under the We-care scheme for 5–10 years."),
    dict(bank="HDFC Bank", type="Private", general=6.60, senior=7.20, tenure="Selected tenures", note="Highest rate on select tenures."),
    dict(bank="ICICI Bank", type="Private", general=6.60, senior=7.20, tenure="Selected tenures", note="Highest rate on select tenures."),
    dict(bank="Axis Bank", type="Private", general=6.60, senior=7.10, tenure="Selected tenures", note="Highest rate on select tenures; reported rates vary by source."),
    dict(bank="Suryoday Small Finance Bank", type="Small finance bank", general=8.25, senior=8.50, tenure="5 years (regular 8.25%)", note="Highest regular rate in this snapshot, reported on the 5-year tenure."),
    dict(bank="Jana Small Finance Bank", type="Small finance bank", general=8.10, senior=8.60, tenure="Rate depends on tenure", note="Tenures from 7 days to 10 years."),
    dict(bank="slice Small Finance Bank", type="Small finance bank", general=7.75, senior=7.75, tenure="Rate depends on tenure", note="Tenures from 7 days to 120 months."),
    dict(bank="Capital Small Finance Bank", type="Small finance bank", general=7.40, senior=7.90, tenure="Rate depends on tenure", note="Senior rates up to 7.90%."),
]
