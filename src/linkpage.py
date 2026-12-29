"""Linktree-style /links/ page (link-in-bio) for Kakani Wealth and Kakani Homes.
Standalone, mobile-first, no site header. Links carry UTM tags so bio traffic shows in GA4 and the CRM."""
import os, re

WA = "https://wa.me/918618302179?text="
U = "utm_source=instagram&utm_medium=social&utm_campaign=link_in_bio"

SITES = {
 "wealth": dict(
  host="https://kakaniwealth.com", name="Kakani Wealth", handle="@kakaniwealth",
  tag="Mutual funds, PMS, loans and insurance guidance. AMFI-registered MF distributor ARN-373766 · APMI APRN10835",
  logo="/assets/icons/icon-512.png", color="#0b3d91", priv="/legal/privacy-policy/",
  links=[
   ("Book a free consultation", "/expert-call/", "Talk to Pritesh Kakani about your goals", True),
   ("Free portfolio review", "/portfolio-review/", "Check overlap, costs and risk in your funds", False),
   ("Personalise your financial plan", "/financial-plan/", "A goal-based plan in 3 minutes, no PAN needed", False),
   ("Goal-based investment plans", "/investment-plans/", "Retirement, child education, home and more", False),
   ("Compare loans", "/loans/", "Personal, home and business loan guides", False),
   ("58 free calculators", "/calculators/", "SIP, EMI, FD, tax, retirement", False),
   ("Guides and articles", "/blog/", "Plain-language money guides", False),
   ("Kakani Homes", "https://kakanihomes.com/", "Property search and tools, our group website", False),
  ],
  wa="Hi, I found Kakani Wealth on Instagram and want to talk about investments.",
  social=[("LinkedIn", "https://www.linkedin.com/company/144237225/"), ("Instagram", "https://www.instagram.com/kakaniwealth/")],
  note="Mutual fund investments are subject to market risks, read all scheme-related documents carefully. Kakani is a distributor, not a SEBI-registered investment adviser.",
 ),
 "homes": dict(
  host="https://kakanihomes.com", name="Kakani Homes", handle="kakanihomes.com",
  tag="Owner-posted homes for sale and rent across India. Post property free, no brokerage.",
  logo="/assets/kh-icon.svg", color="#0f766e", priv="/privacy/",
  links=[
   ("Search homes for sale", "/sale/", "Flats, houses and plots from owners", True),
   ("Homes for rent", "/rent/", "Rentals with list and map view", False),
   ("Post your property free", "/post/", "Reach buyers and tenants directly", False),
   ("Property calculators", "/tools/", "Home loan EMI, stamp duty, rent vs buy", False),
   ("Property guides", "/blog/", "Buying, renting, loans and legal checks", False),
   ("Home loan guidance", "https://kakaniwealth.com/loans/home-loan/", "From our group website Kakani Wealth", False),
  ],
  wa="Hi, I found Kakani Homes on Instagram and need help with a property.",
  social=[],
  note="Kakani Homes is a listing platform, not a RERA-registered agent. Verify every property and its documents before paying.",
 ),
}

def _u(host, href):
    if href.startswith("/"): href = host + href
    return href + ("&" if "?" in href else "?") + U if "#" not in href else href

def page(key):
    s = SITES[key]; host = s["host"]
    btn = "".join(
        f'<a class="lk{" lk-hi" if hi else ""}" href="{_u(host, h)}" data-l="{t}"><b>{t}</b><span>{d}</span></a>'
        for t, h, d, hi in s["links"])
    from urllib.parse import quote
    soc = "".join(f'<a href="{h}" target="_blank" rel="noopener noreferrer" data-l="{n}">{n}</a>' for n, h in s["social"])
    dom = host.replace("https://", "")
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8" />
<script>if(location.protocol==="http:"&&/{re.escape(dom)}$/.test(location.hostname)){{location.replace("https://{dom}"+location.pathname+location.search)}}</script>
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{s["name"]} | Links</title>
<meta name="description" content="{s["tag"]}" />
<meta name="robots" content="noindex, follow" />
<link rel="canonical" href="{host}/links/" />
<meta property="og:title" content="{s["name"]}" /><meta property="og:description" content="{s["tag"]}" /><meta property="og:url" content="{host}/links/" />
<link rel="icon" href="{s["logo"]}" />
<link rel="stylesheet" href="/styles.css" />
<style>
*{{box-sizing:border-box}}body{{margin:0 !important;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:linear-gradient(160deg,{s["color"]},#111827) !important;min-height:100vh;color:#111;}}
main{{max-width:560px;margin:0 auto;padding:40px 18px 32px;text-align:center}}
.av{{width:96px;height:96px;border-radius:50%;background:#fff;object-fit:contain;padding:10px;box-shadow:0 6px 20px rgba(0,0,0,.25)}}
h1{{color:#fff !important;font-family:inherit !important;font-size:22px;margin:14px 0 2px}}.hd{{color:#cbd5e1;font-size:14px;margin:0 0 8px}}.tg{{color:#e5e7eb;font-size:14px;line-height:1.5;margin:0 auto 24px;max-width:440px}}
.lk{{display:block;background:#fff;border-radius:14px;padding:14px 16px;margin:0 0 12px;text-decoration:none;color:#111;box-shadow:0 2px 8px rgba(0,0,0,.15);transition:transform .15s}}
.lk:hover{{transform:translateY(-2px)}}.lk b{{display:block;font-size:16px}}.lk span{{display:block;font-size:13px;color:#555;margin-top:3px}}
.lk-hi{{background:#facc15}}.lk-wa{{background:#25d366;color:#fff}}.lk-wa span{{color:#eafff1}}
.soc{{margin:18px 0 6px}}.soc a{{color:#fff;margin:0 10px;font-size:14px}}
.nt{{color:#9ca3af;font-size:12px;line-height:1.5;margin-top:20px}}.nt a{{color:#cbd5e1}}
</style>
<script src="/assets/analytics.js"></script>
</head><body><main>
<img class="av" src="{s["logo"]}" alt="{s["name"]} logo" width="96" height="96" />
<h1>{s["name"]}</h1><p class="hd">{s["handle"]}</p><p class="tg">{s["tag"]}</p>
{btn}
<a class="lk lk-wa" href="{WA}{quote(s["wa"])}" data-l="WhatsApp"><b>Chat on WhatsApp</b><span>+91 86183 02179</span></a>
<a class="lk" href="tel:+918618302179" data-l="Call"><b>Call us</b><span>+91 86183 02179</span></a>
<div class="soc">{soc}</div>
<p class="nt">{s["note"]}<br /><a href="{host}/">{dom}</a> · <a href="{host}{s["priv"]}">Privacy</a></p>
</main>
<script>document.querySelectorAll("[data-l]").forEach(function(a){{a.addEventListener("click",function(){{try{{var l=a.getAttribute("data-l");if(window.kwEvent)kwEvent(l==="WhatsApp"?"whatsapp_click":l==="Call"?"phone_click":"link_click",{{label:l,link_type:"link_in_bio",page:"/links/"}});}}catch(e){{}}}});}});</script>
</body></html>"""

def write(root, key):
    os.makedirs(os.path.join(root, "links"), exist_ok=True)
    open(os.path.join(root, "links", "index.html"), "w").write(page(key))
    return root + "/links/"
