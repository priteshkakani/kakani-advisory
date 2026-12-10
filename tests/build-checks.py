from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

required = [
    "index.html",
    "product-availability/index.html",
    "bonds/index.html",
    "bonds/corporate-bonds/index.html",
    "fixed-deposits/index.html",
    "fixed-deposits/corporate-fd/index.html",
    "fixed-deposits/compare-fd-rates/index.html",
    "legal/privacy-policy/index.html",
    "legal/cookie-policy/index.html",
    "legal/data-retention/index.html",
    "services/mutual-funds/index.html",
]
for rel in required:
    assert (ROOT / rel).is_file(), f"Missing generated page: {rel}"

# A page may discuss bonds; it must not advertise an unnamed partner transaction route.
for rel in ["bonds/index.html", "bonds/bonds-in-india/index.html",
            "bonds/corporate-bonds/index.html", "bonds/government-bonds/index.html",
            "bonds/tax-free-bonds/index.html", "bonds/zero-coupon-bonds/index.html",
            "bonds/floating-rate-bonds/index.html", "bonds/capital-gain-bonds/index.html",
            "bonds/sovereign-gold-bonds/index.html", "bonds/how-to-invest-in-bonds/index.html"]:
    html = (ROOT / rel).read_text(encoding="utf-8")
    assert 'data-pkey="bonds"' in html, f"Missing bond status marker: {rel}"
    ribbon = re.search(r'<div class="avail[^"]*" role="note" data-pkey="bonds">.*?</div></div>', html)
    assert ribbon, f"Missing bond availability ribbon: {rel}"
    assert "avail-enquiry" in ribbon.group(0), f"Bond page not enquiry-only: {rel}"
    assert "Available via an authorised partner" not in ribbon.group(0), f"Stale partner claim: {rel}"

corporate = (ROOT / "fixed-deposits/corporate-fd/index.html").read_text(encoding="utf-8")
assert 'data-pkey="cfd"' in corporate and "avail-enquiry" in corporate
availability = (ROOT / "product-availability/index.html").read_text(encoding="utf-8")
assert "Enquiry only" in availability and "[OBPP PARTNER NAME TO BE CONFIRMED]" not in availability

privacy = (ROOT / "legal/privacy-policy/index.html").read_text(encoding="utf-8")
cookies = (ROOT / "legal/cookie-policy/index.html").read_text(encoding="utf-8")
retention = (ROOT / "legal/data-retention/index.html").read_text(encoding="utf-8")
assert "Version v1.2" in privacy and "seven days" in privacy
assert "Up to 7 days or until saved" in cookies
assert "Unsent website enquiries stored in the browser" in retention
assert "up to seven days" in privacy.lower() or "after seven days" in privacy.lower()

fd = (ROOT / "fixed-deposits/index.html").read_text(encoding="utf-8")
assert "Dated snapshot" in fd
assert "8.25% top regular rate" not in fd
assert "not a live feed" in fd.lower() or "not live quotes" in fd.lower()

mf = (ROOT / "services/mutual-funds/index.html").read_text(encoding="utf-8")
assert 'name="consent" required' in mf, "Mutual fund enquiry form must require explicit consent"
home = (ROOT / "index.html").read_text(encoding="utf-8")
assert "formal review every quarter" not in home, "Homepage should not imply independent periodic portfolio advice"

# The generated site has no dangling local page links for these critical journeys.
for rel, html in [("home", home), ("bonds", (ROOT / "bonds/index.html").read_text(encoding="utf-8")),
                  ("fixed deposits", fd), ("availability", availability)]:
    for href in re.findall(r'href="(/[^"#?]*)"', html):
        if href.endswith(("/", ".html")):
            target = ROOT / href.lstrip("/")
            if href.endswith("/"):
                target = target / "index.html"
            assert target.exists(), f"Dangling local link in {rel}: {href}"

print("Build/content checks passed.")

bot = (ROOT / "assets/bot.js").read_text(encoding="utf-8")
assert "Yes, I consent" in bot, "Kakani Bot must ask for explicit contact consent"
assert "consent: d.consent === true" in bot, "Kakani Bot must pass explicit consent to Firebase"

print("Build/content checks passed.")
