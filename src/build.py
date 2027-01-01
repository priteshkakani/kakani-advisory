"""Static site generator for kakaniwealth.com.

Run:  python3 src/build.py   (from repo root)
Edits go in this file / src/home-main.html; generated HTML is committed for GitHub Pages.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "Kakani Wealth"
LEGAL = "Pritesh Kakani (trading as Kakani Financial Services)"
import products as _PR
PRODUCT_DEFAULTS = _PR.defaults_js()
REG = "AMFI-Registered MFD · ARN-373766 · EUIN E717134 · APMI-Registered PMS Distributor · APRN10835"
PHONE = "+91 86183 02179"
WA = "https://wa.me/918618302179"
EMAIL = "priteshkakani@outlook.com"
# Store listings: paste URLs here once the apps are live (see app/STORE_RELEASE.md)
PLAY_URL = ""
APPSTORE_URL = ""

SERVICES = [
    ("mutual-funds", "Mutual Funds"),
    ("sif", "Specialised Investment Funds (SIF)"),
    ("pms", "Portfolio Management Services"),
    ("aif", "Alternative Investment Funds"),
    ("bonds-fds", "Bonds & Fixed Deposits"),
]
CALCS = [
    ("sip", "SIP Calculator"),
    ("stepup", "Step-Up SIP Calculator"),
    ("lumpsum", "Lump Sum Calculator"),
    ("lumptarget", "Lump Sum Target Calculator"),
    ("goal", "Goal Planner"),
    ("education", "Children Education Planner"),
    ("retire", "Retirement Calculator"),
    ("swp", "SWP Calculator"),
    ("emi", "EMI Calculator"),
    ("fd", "FD Calculator"),
    ("rd", "RD Calculator"),
    ("term", "Term Insurance Calculator"),
    ("health", "Health Insurance Calculator"),
    ("homeloanins", "Home Loan Insurance Calculator"),
    ("idv", "IDV Calculator"),
    ("car", "Car Insurance Calculator"),
    ("bike", "Bike Insurance Calculator"),
    ("tax", "Income Tax Calculator"),
    ("elig", "Loan Eligibility Calculator"),
]
CALC_SLUG = {"sip": "sip-calculator", "stepup": "step-up-sip-calculator", "lumpsum": "lumpsum-calculator",
             "lumptarget": "lumpsum-target-calculator", "goal": "goal-planner", "education": "children-education-planner",
             "retire": "retirement-calculator", "swp": "swp-calculator",
             "emi": "emi-calculator", "fd": "fd-calculator", "rd": "rd-calculator", "term": "term-insurance-calculator",
             "health": "health-insurance-calculator", "homeloanins": "home-loan-insurance-calculator", "idv": "idv-calculator",
             "car": "car-insurance-calculator", "bike": "bike-insurance-calculator", "tax": "income-tax-calculator", "elig": "loan-eligibility-calculator"}

CALCS2 = [
    ("hlemi", "Home Loan EMI Calculator", "home-loan-emi-calculator", "Loans", "Work out the EMI, total interest and total payable on a home loan for any amount, rate and tenure up to 30 years."),
    ("plemi", "Personal Loan EMI Calculator", "personal-loan-emi-calculator", "Loans", "See the monthly EMI and full interest cost of a personal loan before you accept an offer."),
    ("caremi", "Car Loan EMI Calculator", "car-loan-emi-calculator", "Loans", "Calculate the EMI and interest on a new or used car loan."),
    ("bikeemi", "Two-Wheeler Loan EMI Calculator", "two-wheeler-loan-emi-calculator", "Loans", "Calculate the EMI and total interest on a bike or scooter loan."),
    ("bizemi", "Business Loan EMI Calculator", "business-loan-emi-calculator", "Loans", "Estimate the EMI and interest cost of a business term loan, machinery or commercial vehicle loan."),
    ("eduemi", "Education Loan EMI Calculator", "education-loan-emi-calculator", "Loans", "Estimate the EMI on an education loan once the moratorium ends."),
    ("lapemi", "Loan Against Property EMI Calculator", "loan-against-property-emi-calculator", "Loans", "Calculate the EMI on a loan against residential or commercial property (mortgage loan)."),
    ("goldloan", "Gold Loan Calculator", "gold-loan-calculator", "Loans", "Estimate how much you can borrow against gold jewellery from its weight, purity, today's gold price and the lender's loan-to-value."),
    ("lamf", "Loan Against Mutual Funds Calculator", "loan-against-mutual-funds-calculator", "Loans", "Estimate the credit limit you could get by pledging equity and debt mutual fund units, and its monthly interest."),
    ("hlelig", "Home Loan Eligibility Calculator", "home-loan-eligibility-calculator", "Loans", "Estimate the home loan you may qualify for from your income, existing EMIs, rate and tenure."),
    ("mfret", "Mutual Fund Returns Calculator", "mutual-fund-returns-calculator", "Investing and goals", "Estimate the returns on a mutual fund SIP or lump sum at an assumed rate, with invested amount and gains."),
    ("sipret", "SIP Return (XIRR) Calculator", "xirr-calculator", "Investing and goals", "Find the annualised return (XIRR) on your SIP from the monthly amount, months invested and current value."),
    ("stockavg", "Stock Average Calculator", "stock-average-calculator", "Investing and goals", "Work out your average buy price and break-even after buying the same share at different prices."),
    ("brokerage", "Brokerage Calculator", "brokerage-calculator", "Investing and goals", "Estimate brokerage, STT, exchange charges, stamp duty, GST and DP charges on an equity delivery trade, and your net profit."),
    ("roi", "ROI Calculator", "roi-calculator", "Interest", "Calculate return on investment and the annualised return (CAGR) from the amount invested, amount returned and period."),
    ("inflation", "Inflation Calculator", "inflation-calculator", "Interest", "See what today's costs will be in future years, and how much today's money will be worth, at any inflation rate."),
    ("salary", "Salary Calculator (CTC to In-Hand)", "salary-calculator", "Tax and savings", "Convert CTC to monthly take-home salary after bonus, employer and employee PF, professional tax and other deductions."),
    ("tds", "TDS on FD Interest Calculator", "tds-calculator", "Tax and savings", "Estimate TDS a bank may deduct on FD and RD interest, with the threshold for regular and senior citizen depositors."),
    ("nps", "NPS Calculator", "nps-calculator", "Tax and savings", "Estimate your National Pension System corpus at 60, the lump sum you can withdraw and the monthly pension from the annuity."),
    ("apy", "Atal Pension Yojana Calculator", "apy-calculator", "Tax and savings", "Find the monthly APY contribution for a guaranteed pension of ₹1,000 to ₹5,000 from age 60, based on your joining age."),
    ("nsc", "NSC Calculator", "nsc-calculator", "Tax and savings", "Calculate the 5-year maturity value of National Savings Certificates at the current rate."),
    ("scss", "Senior Citizens Savings Scheme Calculator", "scss-calculator", "Tax and savings", "Calculate quarterly and total interest from the Senior Citizens Savings Scheme (SCSS) over 5 years."),
    ("pomis", "Post Office Monthly Income Scheme Calculator", "post-office-mis-calculator", "Tax and savings", "Calculate monthly income from the Post Office Monthly Income Scheme (POMIS) for single or joint accounts."),
    ("prepay", "Loan Prepayment Calculator", "loan-prepayment-calculator", "Loan costs", "See how much interest a one-time or yearly prepayment saves on a home, car or personal loan, and how much sooner the loan ends."),
    ("flat", "Flat vs Reducing Rate Calculator", "flat-vs-reducing-rate-calculator", "Loan costs", "Convert a flat interest rate into its true reducing-balance equivalent, so you can compare loan offers fairly."),
    ("apr", "APR Calculator", "apr-calculator", "Loan costs", "Find the annual percentage rate of a loan once processing and other upfront fees are included."),
    ("intrate", "Loan Interest Rate Calculator", "interest-rate-calculator", "Loan costs", "Work out the real interest rate from a loan amount, EMI and tenure."),
    ("ccemi", "Credit Card EMI Calculator", "credit-card-emi-calculator", "Loan costs", "See the EMI, interest, processing fee and GST when you convert a card purchase into EMIs."),
    ("ltv", "Loan to Value Calculator", "loan-to-value-calculator", "Loan costs", "Calculate the loan-to-value ratio for a home, property, gold or securities loan, with RBI home loan LTV caps."),
    ("si", "Simple Interest Calculator", "simple-interest-calculator", "Interest", "Calculate simple interest and the total amount for any principal, rate and period."),
    ("ci", "Compound Interest Calculator", "compound-interest-calculator", "Interest", "Calculate compound interest with yearly, half-yearly, quarterly or monthly compounding."),
    ("cagr", "CAGR Calculator", "cagr-calculator", "Interest", "Find the compound annual growth rate between a starting and ending value."),
    ("elss", "ELSS Calculator", "elss-calculator", "Tax and savings", "Estimate what an ELSS SIP could grow to and the Section 80C tax it may save under the old regime."),
    ("ppf", "PPF Calculator", "ppf-calculator", "Tax and savings", "Calculate the PPF maturity value and tax-free interest for yearly deposits over 15 years or more."),
    ("ssy", "Sukanya Samriddhi Yojana Calculator", "sukanya-samriddhi-yojana-calculator", "Tax and savings", "Estimate the Sukanya Samriddhi account's maturity value for your daughter."),
    ("epf", "EPF Calculator", "epf-calculator", "Tax and savings", "Estimate your EPF balance at retirement from basic pay, age, salary growth and the EPF rate."),
    ("hra", "HRA Exemption Calculator", "hra-calculator", "Tax and savings", "Calculate how much of your house rent allowance is tax-exempt under the old regime."),
    ("gratuity", "Gratuity Calculator", "gratuity-calculator", "Tax and savings", "Calculate gratuity under the Payment of Gratuity Act from last salary and years of service."),
    ("gst", "GST Calculator", "gst-calculator", "Tax and savings", "Add or remove GST at 0%, 5%, 18% or 40%, with the CGST and SGST split."),
]
for _k, _n, _s, _g, _d in CALCS2:
    CALC_SLUG[_k] = _s


def esc(t):
    return t.replace("&", "&amp;")


def header():
    import market as M
    import nav as N
    dd = lambda label, items: (f'<div class="nav-dd"><button class="nav-link dd-toggle" type="button" aria-expanded="false">{label} <span class="caret">▾</span></button>'
                               f'<div class="dd-menu">' + "".join(f'<a href="{u}">{t}</a>' for u, t in items) + '</div></div>')
    calc = [(f"/calculators/{CALC_SLUG[c]}/", n) for c, n in CALCS]
    mega = lambda label: (f'<div class="nav-dd mega-dd"><button class="nav-link dd-toggle" type="button" aria-expanded="false">{label} <span class="caret">▾</span></button>'
                          f'<div class="dd-menu mega cols-{len(M.MEGA[label])}">' + "".join(
                              f'<div class="mega-col"><p class="mega-h">{g}</p>' + "".join(f'<a href="{u}">{t}</a>' for u, t in items) + '</div>'
                              for g, items in M.MEGA[label]) + '</div></div>')
    return f"""    <div class="topbar">
      <div class="wrap topbar-inner">
        <div class="topbar-contact">
          <a href="tel:+918618302179">{PHONE}</a>
          <a href="mailto:{EMAIL}">{EMAIL}</a>
          <a href="/support/" class="tb-strong">Support</a>
          <a href="/account/#claims">Track claim</a>
          <a href="/blog/">Blog</a>
          <a href="/expert-call/" class="tb-strong">Talk to an Expert</a>
          <div class="tb-pt"><a href="/partners/" class="tb-partner" aria-haspopup="true">🤝 Become a Partner</a>
            <div class="tb-pt-menu"><a href="/partners/loan-partner/">💳 Loan partner</a><a href="/partners/insurance-partner/">🛡️ Insurance partner</a><a href="/partner/">📈 Mutual fund partner</a></div></div>
          <div class="tb-app"><a href="/app/" class="tb-app-btn" aria-haspopup="true" aria-expanded="false"><span aria-hidden="true">📲</span> Get the App</a>
            <div class="tb-app-pop" role="dialog" aria-label="Get the Kakani Wealth app">
              <div class="tb-app-art" aria-hidden="true"><div class="tb-phone"><div class="tb-ph-top">Hi there 👋</div><div class="tb-ph-hero">Your money,<br>one place</div><div class="tb-ph-grid"><span>📈<i>SIP</i></span><span>🏦<i>FDs</i></span><span>🛡️<i>Insure</i></span><span>💳<i>Loans</i></span></div></div></div>
              <div class="tb-app-txt"><h2>Get the <b>Kakani Wealth</b> app</h2><p>Track your enquiries and claims, book a call and use every calculator, in one place.</p>
                <img src="/assets/app-qr.svg" width="170" height="170" alt="QR code to open the Kakani Wealth app page">
                <p class="tb-app-scan">Scan with your phone camera, then tap <b>Install</b> or <b>Add to Home Screen</b>.</p>
                <a class="btn btn-accent btn-sm" href="/app/">Open app page</a></div>
            </div></div>
        </div>
        <p class="topbar-reg">{REG}</p>
      </div>
    </div>

    <header class="site-header" id="top">
      <div class="wrap header-inner">
        <a class="brand" href="/">
          <span class="brand-mark">K</span>
          <span class="brand-text">
            <span class="brand-name">{SITE}</span>
            <span class="brand-tag">Your Financial Distribution Partner</span>
          </span>
        </a>

        <nav class="nav" id="primary-nav" aria-label="Primary">
          {N.header_nav()}
        </nav>

        <a class="hdr-btn header-cta" href="/expert-call/" aria-label="Talk to Expert" title="Talk to Expert"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a1 1 0 01-1 1A16 16 0 014 5a1 1 0 011-1z"/></svg><span class="hdr-t">Talk to Expert</span></a>
        <a class="hdr-btn nav-signin" href="/account/" aria-label="My Account" title="My Account"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0116 0"/></svg><span class="hdr-t">My Account</span></a>

        <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-nav" aria-label="Open menu">
          <span></span><span></span><span></span>
        </button>
      </div>
    </header>
"""


def footer():
    svc = "".join(f'<a href="/services/{s}/">{esc(n)}</a>' for s, n in SERVICES)
    import market as M
    calc = "".join(f'<a href="/calculators/{CALC_SLUG[c]}/">{n}</a>' for c, n in CALCS)
    mk = lambda sec: "".join(f'<a href="{u}">{t}</a>' for u, t in M.section_nav(sec)[1:7])
    return f"""
    <footer class="site-footer">
      <div class="wrap footer-grid footer-grid-6">
        <div>
          <a class="brand brand-light" href="/">
            <span class="brand-mark">K</span>
            <span class="brand-text">
              <span class="brand-name">{SITE}</span>
              <span class="brand-tag">{REG}</span>
            </span>
          </a>
          <p class="footer-about">Your financial distribution partner. Mutual funds, PMS, bonds and corporate FDs through an AMFI-Registered Mutual Fund Distributor, plus information on loans, insurance and cards, with transparent disclosures and personal assistance.</p>
          <div class="social">
            <a href="https://www.linkedin.com/company/144237225/" target="_blank" rel="noopener noreferrer" aria-label="Kakani Wealth on LinkedIn"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4v11H3zM9.5 9.75h3.8v1.5h.06c.53-1 1.83-2.06 3.77-2.06 4.03 0 4.77 2.65 4.77 6.1v5.46h-4v-4.84c0-1.16-.02-2.64-1.6-2.64-1.62 0-1.86 1.26-1.86 2.56v4.92h-4z"/></svg></a>
            <a href="https://www.instagram.com/kakaniwealth/" target="_blank" rel="noopener noreferrer" aria-label="Kakani Wealth on Instagram"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M12 2.2c3.2 0 3.6 0 4.8.07 3.25.15 4.77 1.69 4.92 4.92.06 1.27.07 1.65.07 4.85s-.01 3.58-.07 4.85c-.15 3.23-1.66 4.77-4.92 4.92-1.27.06-1.64.07-4.8.07s-3.6-.01-4.85-.07c-3.26-.15-4.77-1.7-4.92-4.92C2.17 15.58 2.16 15.2 2.16 12s.01-3.58.07-4.85C2.38 3.92 3.9 2.38 7.15 2.23 8.42 2.17 8.8 2.2 12 2.2zm0 4.86a4.94 4.94 0 1 0 0 9.88 4.94 4.94 0 0 0 0-9.88zm0 8.15a3.2 3.2 0 1 1 0-6.42 3.2 3.2 0 0 1 0 6.42zm5.13-9.5a1.15 1.15 0 1 0 0 2.3 1.15 1.15 0 0 0 0-2.3z"/></svg></a>
            <a href="https://wa.me/918618302179" target="_blank" rel="noopener noreferrer" aria-label="WhatsApp Kakani Wealth"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91S17.5 2 12.04 2zm5.8 14.1c-.24.68-1.42 1.3-1.96 1.38-.5.08-1.13.11-1.82-.11-.42-.13-.96-.31-1.65-.61-2.9-1.25-4.8-4.18-4.94-4.37-.14-.19-1.18-1.57-1.18-3s.75-2.13 1.02-2.42c.27-.29.58-.36.78-.36h.56c.18 0 .42-.07.66.5.24.58.82 2.01.89 2.15.07.15.12.32.02.51-.1.19-.14.31-.29.48-.14.17-.3.37-.43.5-.14.14-.29.3-.13.58.17.29.75 1.24 1.61 2 1.11.99 2.04 1.3 2.33 1.44.29.15.46.12.63-.07.17-.19.73-.85.92-1.14.19-.29.39-.24.65-.14.27.1 1.69.8 1.98.94.29.15.48.22.55.34.07.12.07.7-.17 1.38z"/></svg></a>
          </div>
        </div>
        <div>
          <h2 class="footer-h">Quick Links</h2>
          <a href="/portfolio-planning/">Goal-Based Investing</a>
          <a href="/product-availability/">What We Offer</a>
          <a href="/commission-disclosure/">Commission Disclosure</a>
          <a href="/investments/">Investments</a>
          <a href="/credit-score/">Credit Score</a>
          <a href="/learn/">Learn: All Guides</a>
          <a href="/expert-call/">Talk to Pritesh</a>
          <a href="/service-requests/">Service Requests &amp; Claims</a>
          <a href="/partner/">Partner With Us</a>
          <a href="/app/">Get The App</a>
          <a href="/about/">About</a>
          <a href="/investment-process/">Our Investment Process</a>
          <a href="/about/#philosophy">Intellect &amp; Integrity</a>
          <a href="/#risk-profiler">Risk Profiler</a>
          <a href="/#faq">FAQs</a>
          <a href="/legal/">Legal &amp; Disclosures</a>
          <a href="/legal/grievance-redressal/">Grievance Redressal</a>
          <a href="/legal/fair-practices/">Fair Practices</a>
          <a href="/legal/corporate-information/">Corporate Information</a>
          <a href="/sitemap/">Sitemap</a>
          <a href="/#contact">Contact</a>
        </div>
        <div>
          <h2 class="footer-h">Investments</h2>
          {svc}
          <a href="/mutual-funds/">All Mutual Funds</a>
          <a href="/services/sip-investment/">SIP Investment</a>
          <a href="/fixed-deposits/">Fixed Deposits</a>
          <a href="/bonds/">Bonds</a>
          <a href="/nps/">NPS (education)</a>
          <a href="/#nri">NRI Desk</a>
        </div>
        <div>
          <h2 class="footer-h">Loans &amp; Cards</h2>
          {mk("loans")}
          {mk("credit-cards")}
          <h4 style="margin-top:1.2rem">Insurance</h2>
          {mk("insurance")}
        </div>
        <div>
          <h2 class="footer-h">Calculators</h2>
          {calc}
        </div>
        <div>
          <h2 class="footer-h">Start here</h2>
          <a href="/investment-plans/">Goal-based investment plans</a>
          <a href="/portfolio-review/">Free portfolio review</a>
          <a href="/financial-plan/">Personalise your financial plan</a>
          <a href="/portfolio-health/">Check my portfolio health</a>
          <a href="/start-a-sip/">Start a SIP online</a>
          <a href="/invest-lump-sum/">Invest a lump sum</a>
          <a href="/explore-fixed-deposits/">Fixed deposit options</a>
          <a href="/invest-in-bonds/">Invest in bonds</a>
          <a href="/understand-pms/">Understand PMS</a>
          <a href="/wealth-management-services/">Wealth management services</a>
          <a href="/compare-home-loans/">Compare home loans</a>
          <a href="/blog/">Blog: money questions answered</a>
        </div>
        <div>
          <h2 class="footer-h">Group websites</h2>
          <a href="https://kakanihomes.com/" target="_blank" rel="noopener">Kakani Homes: property to buy, rent and manage</a>
          <a href="https://kakanimart.com/" target="_blank" rel="noopener">KakaniMart: industrial and business supplies</a>
          <h2 class="footer-h" style="margin-top:1.2rem">Contact</h2>
          <p>108, Bhagirathi, Renavikar Nagar,<br />Savedi, Ahilyanagar – 414003</p>
          <a href="tel:+918618302179">{PHONE}</a>
          <a href="mailto:{EMAIL}">{EMAIL}</a>
        </div>
      </div>
      <div class="wrap footer-bottom">
        <p>© 2026 {SITE} · a brand of {LEGAL} · ARN-373766 · APRN10835. All rights reserved. Mutual Fund investments are subject to market risks, read all scheme related documents carefully.</p>
        <div class="footer-legal">
          <a href="https://www.amfiindia.com/" target="_blank" rel="noopener noreferrer">AMFI</a>
          <a href="https://www.amfiindia.com/locate-distributor" target="_blank" rel="noopener noreferrer">Verify ARN</a>
          <a href="https://scores.sebi.gov.in/" target="_blank" rel="noopener noreferrer">SEBI SCORES</a>
          <a href="https://smartodr.in/" target="_blank" rel="noopener noreferrer">SMART ODR</a>
          <a href="/commission-disclosure/">Commission Disclosure</a>
          <a href="/legal/grievance-redressal/">Grievance Redressal</a>
          <a href="/legal/privacy-policy/">Privacy Policy</a>
          <a href="/legal/terms/">Terms</a>
          <a href="/legal/cookie-policy/">Cookies</a>
          <a href="/legal/risk-disclosure/">Risk Disclosure</a>
          <a href="/legal/">All Legal Pages</a>
          <a href="https://investor.sebi.gov.in/pdf/investor-charter/mf_amc_amfi.pdf" target="_blank" rel="noopener noreferrer">Investor Charter</a>
        </div>
      </div>
    </footer>

    <a class="wa-float" href="{WA}" target="_blank" rel="noopener noreferrer" aria-label="Chat on WhatsApp">
      <svg viewBox="0 0 24 24" width="28" height="28" fill="#fff" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.7-.8-2-.9-.3-.1-.5-.1-.7.1-.2.3-.8.9-.9 1.1-.2.2-.3.2-.6.1-.3-.1-1.2-.5-2.3-1.4-.9-.8-1.4-1.7-1.6-2-.2-.3 0-.5.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.7-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z"/></svg>
    </a>
"""


_VCACHE = {}


def _v(rel):
    """Short content hash for cache-busting static assets (styles, scripts)."""
    if rel not in _VCACHE:
        import hashlib
        _VCACHE[rel] = hashlib.md5(open(os.path.join(ROOT, rel), "rb").read()).hexdigest()[:8]
    return _VCACHE[rel]


def page(title, desc, main, body_attr=""):
    return f"""<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <script>if(location.protocol==="http:"&&/kakaniwealth[.]com$/.test(location.hostname)){{location.replace("https://kakaniwealth.com"+location.pathname+location.search+location.hash)}}</script>
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{title}</title>
    <meta name="description" content="{desc}" />
    <link rel="canonical" href="__PAGEURL__" />
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="Kakani Wealth" />
    <meta property="og:locale" content="en_IN" />
    <meta name="google-site-verification" content="c-WWZmkA6d7mGPMfeQZfq2tpjxftPoxfUqdYVQ3mANQ" />
    <meta property="og:url" content="__PAGEURL__" />
    <meta property="og:title" content="{title}" />
    <meta property="og:description" content="{desc}" />
    <meta property="og:image" content="https://kakaniwealth.com/assets/og-image.jpg" />
    <meta property="og:image:secure_url" content="https://kakaniwealth.com/assets/og-image.jpg" />
    <meta property="og:image:type" content="image/jpeg" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:image:alt" content="Kakani Wealth: Your Financial Distribution Partner" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{title}" />
    <meta name="twitter:description" content="{desc}" />
    <meta name="twitter:image" content="https://kakaniwealth.com/assets/og-image.jpg" />
    <link rel="preload" href="/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin />
    <link rel="preload" href="/assets/fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin />
    <link rel="stylesheet" href="/styles.css?v={_v('styles.css')}" />
    <link rel="manifest" href="/manifest.webmanifest" />
    <script type="application/ld+json">{{"@context":"https://schema.org","@type":"FinancialService","name":"Kakani Wealth","legalName":"Kakani Financial Services","url":"https://kakaniwealth.com/","logo":"https://kakaniwealth.com/assets/icons/icon-512.png","image":"https://kakaniwealth.com/assets/og-image.jpg","slogan":"Your Money. Your Goals. Better Financial Decisions.","telephone":"+91-8618302179","email":"priteshkakani@outlook.com","founder":{{"@type":"Person","name":"Pritesh Kakani"}},"address":{{"@type":"PostalAddress","addressLocality":"Ahilyanagar","addressRegion":"Maharashtra","addressCountry":"IN"}},"areaServed":{{"@type":"Country","name":"India"}},"sameAs":["https://www.linkedin.com/company/144237225/","https://www.instagram.com/kakaniwealth/"]}}</script>
    <meta name="theme-color" content="#0b2540" />
    <link rel="icon" type="image/png" sizes="32x32" href="/assets/icons/favicon-32.png" />
    <link rel="apple-touch-icon" href="/assets/icons/apple-touch-icon.png" />
    <meta name="apple-mobile-web-app-capable" content="yes" />
    <meta name="mobile-web-app-capable" content="yes" />
    <meta name="apple-mobile-web-app-title" content="Kakani Wealth" />
    <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
  </head>
  <body{body_attr}>
{header()}
{main}
{footer()}
    <script>window.KW_PRODUCT_DEFAULTS={PRODUCT_DEFAULTS};</script>
    <script src="/assets/analytics.js?v={_v('assets/analytics.js')}" defer></script>
    <script src="/script.js?v={_v('script.js')}" defer></script>
    <script src="/assets/firebase-config.js?v={_v('assets/firebase-config.js')}" defer></script>
    <script type="module" src="/assets/auth.js?v={_v('assets/auth.js')}"></script>
    <script src="/assets/bot.js?v={_v('assets/bot.js')}" defer></script>
    <script>if ("serviceWorker" in navigator) addEventListener("load", () => navigator.serviceWorker.register("/sw.js").catch(() => {{}}));</script>
  </body>
</html>
"""


def write(rel, html):
    url = "https://kakaniwealth.com/" + ("" if rel in ("index.html",) else rel.replace("index.html", ""))
    html = html.replace("__PAGEURL__", url)
    import compliance
    import seo
    import cards
    import pillar
    pillar.ensure()
    html = cards.enhance(rel, html)
    html = pillar.enhance(rel, html)
    import tools
    html = tools.enhance(rel, html)
    import compare
    html = compare.enhance(rel, html)
    import mfx
    html = mfx.enhance(rel, html)
    import pbui
    html = pbui.enhance(rel, html)
    import modern
    html = modern.enhance(rel, html)
    import bondpage
    html = bondpage.enhance(rel, html)
    import fdpages
    html = fdpages.enhance(rel, html)
    import fdtrust
    html = fdtrust.enhance(rel, html)
    import eligibility
    html = eligibility.enhance(rel, html)
    import support
    html = support.enhance(rel, html)
    html = compliance.apply(rel, html)
    html = seo.enhance(rel, html)
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(html)
    print("wrote", rel)


def page_hero(eyebrow, h1, lede, crumbs):
    crumb = " / ".join(crumbs)
    return f"""      <section class="page-hero">
        <div class="wrap">
          <p class="crumbs"><a href="/">Home</a> / {crumb}</p>
          <p class="eyebrow eyebrow-light">{eyebrow}</p>
          <h1>{h1}</h1>
          <p class="hero-lede">{lede}</p>
          <div class="hero-actions">
            <a class="btn btn-accent" href="/#contact" data-interest="Talk to Pritesh">Book A Portfolio Consultation</a>
            <a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener noreferrer">Chat On WhatsApp</a>
          </div>
        </div>
      </section>
"""


def cta_band(text="Have questions about whether this suits you?"):
    return f"""      <section class="closing">
        <div class="wrap closing-inner">
          <h2>{text}</h2>
          <a class="btn btn-accent" href="/#contact" data-interest="Talk to Pritesh">Book A Portfolio Consultation</a>
        </div>
      </section>
"""


def disclaimer(extra=""):
    return f"""      <section class="regulatory">
        <div class="wrap">
          <p class="risk-line">Mutual Fund investments are subject to market risks, read all scheme related documents carefully.</p>
          <p>{SITE} is the brand name of {LEGAL}, an AMFI-Registered Mutual Fund Distributor, ARN-373766, EUIN E717134, and an APMI-Registered PMS Distributor, APRN10835. We are not a
          SEBI-Registered Investment Adviser. Any guidance provided is incidental to distribution. {extra} Past performance is not
          indicative of future returns, and returns are not guaranteed.</p>
        </div>
      </section>
"""


INTELLECT_INTEGRITY = """      <section class="section ii" id="philosophy">
        <div class="wrap">
          <div class="section-head center">
            <p class="eyebrow">Our Philosophy</p>
            <h2>Built on Intellect &amp; Integrity</h2>
            <p class="lede">Most of an investor's long-term success comes from behaviour: staying disciplined, diversified and invested. Our job is to make that easier, and to add careful thinking where it matters.</p>
          </div>
          <div class="ii-grid">
            <article class="ii-card">
              <div class="ii-head"><span class="ii-icon">🧠</span><h3>Intellect</h3></div>
              <ul>
                <li><b>Requirements before products.</b> We start from what you tell us: your goals, time horizon, liquidity needs and comfort with risk.</li>
                <li><b>Clear information.</b> Riskometer, costs, exit loads, taxation and past volatility explained in plain language before you invest.</li>
                <li><b>Process discipline.</b> A structured, checklist-driven way of working, shaped by 8 years of software engineering and 9+ years in the markets.</li>
                <li><b>Risk awareness first.</b> Credit quality, concentration and liquidity are discussed before returns.</li>
              </ul>
            </article>
            <article class="ii-card ii-card-dark">
              <div class="ii-head"><span class="ii-icon">🤝</span><h3>Integrity</h3></div>
              <ul>
                <li><b>Transparent distribution. Your requirements come first.</b> We disclose the commissions we receive and explain the costs, risks and direct-plan alternatives. Our recommendations and product discussions are based on your stated requirements and eligibility. <a href="/commission-disclosure/">Commission disclosure →</a></li>
                <li><b>Honest about fit.</b> If a product doesn't match your stated requirements, we'll tell you, even if it means no transaction.</li>
                <li><b>No guarantees, tips or hype.</b> We never promise returns or share stock tips.</li>
                <li><b>Your instruction, your approval.</b> Every transaction is placed only on your instruction and authorised by you with an OTP.</li>
              </ul>
            </article>
          </div>
        </div>
      </section>
"""


# ---------------------------------------------------------------- Service pages
SVC = {
    "mutual-funds": dict(
        title="Mutual Funds",
        eyebrow="Service · Mutual Funds",
        lede="Professionally managed, SEBI-regulated pooled investments for every goal, from your first ₹100 SIP to a retirement income plan.",
        minimum="₹100 – ₹500 SIP / ₹1,000 – ₹5,000 lump sum (varies by scheme)",
        who="Every investor: salaried professionals, business owners, families, retirees and NRIs",
        horizon="From 1 day (liquid funds) to 7+ years (equity funds)",
        liquidity="High. Most open-ended schemes can be redeemed on any business day (exit loads may apply)",
        overview=[
            "A mutual fund pools money from many investors and invests it in equities, bonds, money-market instruments or gold, according to the objective stated in its Scheme Information Document. Each fund is managed by a SEBI-registered Asset Management Company (AMC), and investor money is held by an independent custodian and overseen by trustees.",
            "Mutual funds give you diversification, professional management and daily liquidity with very small ticket sizes. They are among the most transparent investment products in India: NAVs are published daily and portfolios monthly.",
        ],
        types=[
            ("Equity Funds", "Large, mid, small, flexi-cap, ELSS and sectoral funds for long-term growth."),
            ("Debt Funds", "Liquid, money-market, short-duration, corporate bond and gilt funds for stability and income."),
            ("Hybrid Funds", "Balanced advantage, aggressive and conservative hybrid, and multi-asset funds that mix asset classes."),
            ("Index Funds & ETFs", "Low-cost passive funds that track indices such as the Nifty 50 or Sensex."),
            ("Solution-Oriented", "Retirement and children's funds with a lock-in suited to long-term goals."),
            ("International / FoF", "Fund-of-funds giving exposure to global markets, within regulatory limits."),
        ],
        modes=[
            ("SIP", "Invest a fixed amount every month and benefit from rupee-cost averaging."),
            ("Lump Sum", "Invest a one-time amount, such as a bonus or the proceeds of a sale."),
            ("STP", "Park a lump sum in a debt fund and move it gradually into equity."),
            ("SWP", "Withdraw a fixed amount every month, which suits retirement income."),
        ],
        risks=["Market risk: equity NAVs move with stock prices.", "Interest-rate and credit risk in debt funds.",
               "Every scheme carries a SEBI riskometer from Low to Very High. Check it before investing.",
               "Exit loads and expense ratios vary by scheme."],
        how=["Understand your stated goals, time horizon and risk profile", "Explain scheme information, risks, costs and the commission we receive",
             "Complete KYC and set up SIPs online on your instruction", "Service your investments and check in when your requirements change"],
        extra="",
    ),
    "sif": dict(
        title="Specialised Investment Funds (SIF)",
        eyebrow="Service · SIF",
        lede="SEBI's new investment category, sitting between mutual funds and PMS, with more flexible strategies for investors putting in ₹10 lakh or more.",
        minimum="₹10 lakh per investor (PAN level, across the SIF strategies of an AMC)",
        who="Experienced investors seeking strategies beyond a regular mutual fund, without a PMS-sized ticket",
        horizon="Typically 3+ years, depending on the strategy",
        liquidity="Varies by strategy. Redemption may be daily, weekly or at other intervals, as stated in the strategy's offer document",
        overview=[
            "Specialised Investment Funds are a SEBI-regulated product category launched under the mutual fund framework. They are offered only by eligible AMCs, under a separate SIF brand, and are meant for investors who want differentiated strategies with the governance of a mutual fund.",
            "Unlike regular mutual funds, SIF strategies may take limited unhedged short positions through derivatives and follow long-short or more concentrated approaches, within the limits SEBI prescribes.",
        ],
        types=[
            ("Equity Long-Short", "Equity strategies that can take limited short positions to manage downside."),
            ("Equity Ex-Top 100 Long-Short", "Long-short strategies focused beyond the largest 100 stocks."),
            ("Sector Rotation Long-Short", "Rotation across sectors with limited short exposure."),
            ("Debt Long-Short", "Fixed-income strategies with interest-rate positioning."),
            ("Sectoral Debt Long-Short", "Debt strategies concentrated in chosen sectors."),
            ("Hybrid / Active Asset Allocator", "Multi-asset long-short strategies across equity, debt and other assets."),
        ],
        modes=[
            ("Lump Sum", "Invest the ₹10 lakh minimum, or more, in one go."),
            ("SIP / STP", "Where the strategy allows, after the minimum threshold is met."),
            ("Redemption", "As per the strategy's stated frequency and notice period."),
            ("Statements", "Reported through your CAS, like mutual funds."),
        ],
        risks=["Derivative and short-selling risk can amplify losses.", "Strategies are newer and have shorter track records.",
               "Liquidity may be restricted compared with open-ended mutual funds.", "Read each strategy's Investment Strategy Information Document carefully."],
        how=["Check eligibility and the ₹10 lakh threshold", "Compare available SIF strategies and their risk bands",
             "Explain redemption terms, costs and commission", "Complete the investment and track it with your mutual fund portfolio"],
        extra="SIFs carry higher risk than regular mutual funds, including derivative exposure.",
    ),
    "pms": dict(
        title="Portfolio Management Services (PMS)",
        eyebrow="Service · PMS",
        lede="Professionally managed, concentrated portfolios held in your own demat account, for investors with ₹50 lakh or more. Distributed by an APMI-Registered PMS Distributor (APRN10835).",
        minimum="₹50 lakh (SEBI minimum; in cash or securities)",
        who="HNIs and family offices comfortable with concentrated, higher-volatility portfolios",
        horizon="3 – 5+ years",
        liquidity="Moderate. Withdrawal is possible, subject to exit loads in the PMS agreement",
        overview=[
            "Portfolio Management Services are offered by SEBI-registered Portfolio Managers. Unlike a mutual fund, the securities are held directly in your own demat account, so you can see every stock and every transaction.",
            "PMS strategies are usually concentrated, often 15–30 stocks, and follow a defined investment approach such as growth, value, quality or small-cap. Fees may include a fixed management fee, a performance fee, or both, as set out in the PMS Disclosure Document.",
        ],
        types=[
            ("Discretionary", "The portfolio manager takes all investment decisions within the agreed strategy."),
            ("Non-Discretionary", "The portfolio manager suggests trades, which are executed only with your approval."),
            ("Advisory", "The manager only advises, and you execute the trades yourself."),
            ("Strategy Styles", "Large-cap, multi-cap, mid & small-cap, thematic, value and quality approaches."),
        ],
        modes=[
            ("Funding", "In cash, or by transferring existing stocks (subject to the manager's acceptance)."),
            ("Fees", "Fixed, performance-linked or hybrid, as disclosed upfront."),
            ("Reporting", "Regular statements, plus performance published on the APMI website."),
            ("Top-ups", "Additional investments as permitted by the agreement."),
        ],
        risks=["Concentrated portfolios can be more volatile than diversified funds.", "Fees and taxes on churn can affect net returns.",
               "Past performance of a strategy does not guarantee future results.", "Read the PMS Disclosure Document and agreement before investing."],
        how=["Confirm eligibility and suitability for a ₹50 lakh+ allocation", "Compare strategies, fees, track records (APMI data) and risk",
             "Explain the fee structure and our commission transparently", "Support onboarding and periodic review meetings with you"],
        extra="PMS is not a mutual fund product. It is offered by SEBI-registered portfolio managers and carries its own risks.",
    ),
    "aif": dict(
        title="Alternative Investment Funds (AIF)",
        eyebrow="Service · AIF",
        lede="Privately pooled funds investing in private equity, private credit, real estate, venture capital and hedge strategies, for investors with ₹1 crore or more.",
        minimum="₹1 crore (SEBI minimum for most investors)",
        who="HNIs, family offices and accredited investors with a long horizon and high risk appetite",
        horizon="Usually 3 – 10 years (closed-ended)",
        liquidity="Low. Most AIFs are closed-ended, with capital locked in for the fund's tenure",
        overview=[
            "Alternative Investment Funds are SEBI-registered, privately pooled investment vehicles. They give access to asset classes and strategies that aren't available through mutual funds, such as unlisted companies, structured private credit and long-short hedge strategies.",
            "AIFs are typically closed-ended, with capital drawn down over time as the manager deploys it, and returns distributed as investments are exited.",
        ],
        types=[
            ("Category I", "Venture capital, SME, social-impact and infrastructure funds."),
            ("Category II", "Private equity, private credit and real-estate funds. The largest category."),
            ("Category III", "Hedge-fund style strategies, including long-short and listed-equity funds that use leverage."),
        ],
        modes=[
            ("Commitment", "You commit capital, which is drawn down in tranches."),
            ("Distributions", "Paid out as underlying investments are exited."),
            ("Reporting", "Periodic NAV and portfolio reports from the manager."),
            ("Tenure", "Fixed fund life, sometimes with extensions."),
        ],
        risks=["Illiquidity: capital may be locked in for many years.", "Higher risk from unlisted, leveraged or concentrated exposures.",
               "Valuations are periodic and may be estimates.", "Read the Private Placement Memorandum (PPM) carefully."],
        how=["Assess suitability, liquidity needs and the ₹1 crore threshold", "Compare fund managers, strategy, track record and terms",
             "Walk you through the PPM, fees, drawdown schedule and commission", "Support documentation and track distributions"],
        extra="AIFs are not mutual fund products. They are illiquid, carry high risk and are suitable only for eligible investors.",
    ),
    "bonds-fds": dict(
        title="Bonds & Fixed Deposits",
        eyebrow="Service · Bonds & FDs",
        lede="Rated corporate fixed deposits and bonds for predictable income and the debt portion of your portfolio.",
        minimum="Corporate FDs from about ₹5,000 – ₹25,000; bonds from about ₹10,000 (varies by issue)",
        who="Conservative investors, retirees and anyone seeking regular interest income",
        horizon="12 months – 5+ years",
        liquidity="Varies. FDs allow premature withdrawal with a penalty, and listed bonds can be sold on the exchange subject to demand",
        overview=[
            "Corporate fixed deposits are offered by NBFCs and housing finance companies and are rated by credit-rating agencies such as CRISIL, ICRA and CARE. They often pay more than bank FDs, but they are not covered by DICGC deposit insurance.",
            "Bonds include corporate bonds, PSU bonds, government securities and tax-free bonds. Listed bonds are held in your demat account and pay interest (coupons) on a fixed schedule.",
        ],
        types=[
            ("Corporate FDs", "Fixed deposits from rated NBFCs and housing finance companies, with cumulative or payout options."),
            ("Corporate & PSU Bonds", "Rated, listed bonds held in demat form with fixed coupons."),
            ("Government Securities", "Central and state government bonds with sovereign backing."),
            ("Tax-Free Bonds", "Available in the secondary market from PSU issuers."),
        ],
        modes=[
            ("Interest Payout", "Monthly, quarterly, annual or cumulative options."),
            ("Laddering", "Spread maturities to balance liquidity and reinvestment risk."),
            ("Demat Holding", "Listed bonds held safely in your demat account."),
            ("Renewal", "Reminders before maturity to reinvest or redeem."),
        ],
        risks=["Credit risk: the issuer may delay or default. Check the rating.", "Interest-rate risk: bond prices fall when rates rise.",
               "Liquidity risk: some bonds trade thinly.", "Corporate FDs are not covered by DICGC insurance."],
        how=["Match tenure and payout options to your cash-flow needs", "Prefer highly rated issuers and diversify across them",
             "Explain ratings, risks and our commission transparently", "Track maturities and remind you before renewal"],
        extra="Bonds and fixed deposits are not mutual fund products and carry credit, interest-rate and liquidity risks.",
    ),
}


def service_page(slug):
    import market as M
    d = SVC[slug]
    cards = "".join(f'<article class="mini-card"><h3>{esc(t)}</h3><p>{p}</p></article>' for t, p in d["types"])
    modes = "".join(f'<article class="mode"><h4>{esc(t)}</h4><p>{p}</p></article>' for t, p in d["modes"])
    risks = "".join(f"<li>{r}</li>" for r in d["risks"])
    how = "".join(f"<li><span>{i+1:02d}</span>{h}</li>" for i, h in enumerate(d["how"]))
    ov = "".join(f'<p class="lede">{p}</p>' for p in d["overview"])
    others = "".join(f'<a class="other-link" href="/services/{s}/">{esc(n)} →</a>' for s, n in SERVICES + [("sip-investment", "SIP Investment"), ("elss-tax-saving", "ELSS Tax Saving")] if s != slug)
    main = f"""    <main>
{page_hero(d['eyebrow'], esc(d['title']), d['lede'], ['<a href="/investments/">Investments</a>', esc(d['title'])])}
      <section class="section">
        <div class="wrap split split-top">
          <div>
            <p class="eyebrow">Overview</p>
            <h2>What is {esc(d['title'].split(' (')[0])}?</h2>
            {ov}
          </div>
          <aside class="facts-card">
            <h3>At a glance</h3>
            <dl>
              <dt>Minimum investment</dt><dd>{d['minimum']}</dd>
              <dt>Suitable for</dt><dd>{d['who']}</dd>
              <dt>Typical horizon</dt><dd>{d['horizon']}</dd>
              <dt>Liquidity</dt><dd>{d['liquidity']}</dd>
            </dl>
            <a class="btn btn-accent" href="/#contact">Enquire Now</a>
          </aside>
        </div>
      </section>

      <section class="section alt">
        <div class="wrap">
          <div class="section-head center">
            <p class="eyebrow">Options</p>
            <h2>Types &amp; strategies</h2>
          </div>
          <div class="mini-grid">{cards}</div>
        </div>
      </section>

      <section class="section">
        <div class="wrap">
          <div class="section-head center">
            <p class="eyebrow">How It Works</p>
            <h2>Ways to invest</h2>
          </div>
          <div class="mode-grid">{modes}</div>
        </div>
      </section>

      <section class="section process">
        <div class="wrap split split-top">
          <div>
            <p class="eyebrow eyebrow-light">Our Role</p>
            <h2>How we help</h2>
            <ol class="how-list">{how}</ol>
          </div>
          <div class="risk-card">
            <h3>Key risks to understand</h3>
            <ul>{risks}</ul>
          </div>
        </div>
      </section>

{M.service_extras(slug)}
      <section class="section">
        <div class="wrap">
          <div class="section-head center">
            <p class="eyebrow">Explore</p>
            <h2>Other services</h2>
          </div>
          <div class="other-grid">{others}</div>
        </div>
      </section>
{cta_band()}
{disclaimer(d['extra'])}
    </main>"""
    t = f"{d['title']} | {SITE} (ARN-373766)"
    write(f"services/{slug}/index.html", page(esc(t), esc(d["lede"]), main))


# ---------------------------------------------------------------- Calculator pages
CALC_INFO = {
    "sip": "Estimate what a fixed monthly SIP could grow to over time at an assumed rate of return.",
    "stepup": "See how raising your SIP every year (for example, with each increment) could change the outcome.",
    "lumpsum": "Estimate the future value of a one-time investment at an assumed rate of return.",
    "lumptarget": "Find the one-time amount you'd need to invest today to reach a target corpus.",
    "goal": "Work out the monthly SIP needed for any goal, such as a home, a car or a wedding, after adjusting for inflation.",
    "education": "Plan for your child's higher education by projecting future costs and the SIP needed to fund them.",
    "retire": "Estimate the corpus you'll need at retirement and the monthly SIP to build it.",
    "swp": "See how long a corpus could last with fixed monthly withdrawals at an assumed return.",
    "emi": "Work out the monthly EMI, total interest and total amount payable on a home, car, personal or business loan.",
    "fd": "Calculate the maturity value and interest earned on a fixed deposit with quarterly compounding.",
    "rd": "See what a fixed monthly recurring deposit grows to at maturity, with quarterly compounding.",
    "term": "Estimate how much life cover your family needs, using your income, years to retirement, loans and existing cover (human life value method).",
    "health": "Work out how much health cover your family needs, based on city, family size, the eldest member's age and medical history, split into a base policy and a super top-up.",
    "homeloanins": "See how your home loan balance falls over time, and how much life cover you need to make sure your family can repay it.",
    "idv": "Calculate your vehicle's Insured Declared Value (IDV) using the standard depreciation schedule for motor insurance in India.",
    "car": "Estimate your car's IDV, your no-claim bonus discount, and the gap a return-to-invoice add-on would cover.",
    "bike": "Estimate your two-wheeler's IDV, your no-claim bonus discount, and the gap a return-to-invoice add-on would cover.",
    "elig": "Estimate how much you may be able to borrow from your take-home income, existing EMIs, interest rate and tenure, using the common rule that total EMIs stay within about half of net income.",
    "tax": "Compare your income tax under the new and old regimes for tax year 2026–27 (FY 2026–27) and see which one saves you more.",
}


def _calc_doc(key, name):
    import calc_docs, market as M, html as H
    d = calc_docs.D.get(key)
    if not d: return ""
    e = H.escape
    f = "".join(f"<li><code>{e(x)}</code></li>" for x in d["formula"])
    return (f'''      <section class="section"><div class="wrap narrow blog-body calc-doc">
        <h2>What is the {e(name)}?</h2><p>{e(d["what"])}</p>
        <h2>How to use it</h2><ol><li>Move the sliders to enter your numbers.</li><li>Read the result and breakdown; it updates instantly.</li><li>Tap "Discuss this on WhatsApp" to ask Pritesh about your result, or request a call back below.</li></ol>
        <h2>Formula</h2><ul>{f}</ul>
        <h2>Example</h2><p>{e(d["example"])}</p>
      </div></section>
''' + M.faq_block(d["faqs"]))


def calc_page(key):
    ALL = CALCS + [(k, n) for k, n, *_ in CALCS2]
    name = dict(ALL)[key]
    grp = {k: g for k, n, s_, g, d in CALCS2}
    sib = [(c, n) for c, n in ALL if c != key and (grp.get(c) == grp.get(key) if key in grp else c not in grp)][:12]
    others = "".join(f'<a class="other-link" href="/calculators/{CALC_SLUG[c]}/">{n} →</a>' for c, n in sib) + '<a class="other-link" href="/calculators/">All calculators →</a>'
    main = f"""    <main>
      <section class="page-hero page-hero-sm">
        <div class="wrap">
          <p class="crumbs"><a href="/">Home</a> / Calculators / {name}</p>
          <h1>{name}</h1>
          <p class="hero-lede">{CALC_INFO[key]}</p>
        </div>
      </section>
      <section class="section calculators">
        <div class="wrap">
          <div class="calc-card">
            <form class="calc-form" id="calc-form" autocomplete="off"></form>
            <div class="calc-result" id="calc-result" aria-live="polite"></div>
          </div>
          <p class="disclaimer">Calculators are for illustration only. Assumed rates of return are not guaranteed and do not reflect any scheme's past or future performance.</p>
        </div>
      </section>
{_calc_doc(key, name)}
      <section class="section alt">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">More Tools</p><h2>Other calculators</h2></div>
          <div class="other-grid">{others}</div>
        </div>
      </section>
{cta_band("Want to start investing towards this goal?")}
{disclaimer()}
    </main>"""
    write(f"calculators/{CALC_SLUG[key]}/index.html",
          page(f"{name} | {SITE}", CALC_INFO[key], main, f' data-calc="{key}"'))


# ---------------------------------------------------------------- About page
BIO_CARD = """<div class="founder-card founder-photo-card">
            <img class="founder-photo" src="/assets/pritesh-kakani-400.webp" srcset="/assets/pritesh-kakani-400.webp 400w, /assets/pritesh-kakani-768.webp 768w" sizes="(max-width: 600px) 80vw, 300px" alt="Pritesh Kakani, founder of Kakani Wealth" width="768" height="1024" loading="lazy" decoding="async" />
            <h3>Pritesh Kakani</h3>
            <p class="founder-role">Founder · AMFI-Registered Mutual Fund Distributor</p>
            <ul class="founder-facts">
              <li><b>ARN</b><span>373766</span></li>
              <li><b>EUIN</b><span>E717134</span></li>
              <li><b>APRN (PMS)</b><span>APRN10835</span></li>
              <li><b>Education</b><span>B.Tech + M.Tech, IIT Kharagpur</span></li>
              <li><b>Certifications</b><span>NISM V-A (MF), NISM XXI-A (PMS), NISM VIII (equity derivatives), NISM XVI (commodity derivatives)</span></li>
              <li><b>Experience</b><span>8 years software engineering (2014–2022); 9+ years in stock &amp; commodity markets</span></li>
              <li><b>Serves</b><span>Investors across India and NRIs, online</span></li>
            </ul>
          </div>"""

BIO_TEXT = """<p class="lede">Pritesh Kakani is the founder of Kakani Wealth (registered business name: Kakani Financial Services) and an AMFI-Registered Mutual Fund Distributor (ARN-373766, EUIN E717134) and an APMI-Registered PMS Distributor (APRN10835). He holds a B.Tech and an M.Tech in Electronics from IIT Kharagpur (2014).</p>
            <p class="lede">Before moving into financial services, he spent 8 years (2014–2022) as a software engineer, rising to Senior Software Engineer at companies including UnitedHealth Group, Nutanix, Qolsys, Vedantu and e-Zest Solutions. Alongside his engineering career, he has spent 9+ years actively following and participating in Indian stock and commodity markets. That background shapes how he works: structured, data-driven and process-first.</p>
            <p class="lede">He started Kakani Wealth to give families a distributor who explains products clearly and discloses costs openly. Today he helps resident and NRI investors with mutual funds (SIPs, lump sums, STP/SWP), PMS, bonds and rated corporate FDs: explaining products, completing KYC and transactions on their instruction, and servicing their investments. Loans, insurance and credit cards are covered on the website for information only. He is based in Ahilyanagar, Maharashtra, and works with clients across India and abroad.</p>"""


def about_page():
    main = f"""    <main>
      <section class="page-hero page-hero-sm">
        <div class="wrap">
          <p class="crumbs"><a href="/">Home</a> / About</p>
          <p class="eyebrow eyebrow-light">About Us</p>
          <h1>Meet the founder</h1>
          <p class="hero-lede">An IIT Kharagpur engineer bringing structure, data and transparency to family investing.</p>
        </div>
      </section>
      <section class="section about">
        <div class="wrap split split-top">
          {BIO_CARD.replace('loading="lazy"', 'fetchpriority="high"')}
          <div>
            <p class="eyebrow">Pritesh Kakani</p>
            <h2>Engineer by training. Distributor by choice.</h2>
            <p class="founder-help"><b>What I can help you with:</b> starting or reviewing mutual fund SIPs and lump sums, PMS (₹50 lakh+), bonds and rated corporate FDs, KYC, nominations and servicing. <b>Not offered yet:</b> SIF, AIF and bank FDs (coming soon); loans, insurance and cards (information only).</p>
            {BIO_TEXT}
            <div class="vm-grid">
              <div class="vm"><h4>Our Vision</h4><p>To be a trusted mutual fund distributor that makes a lasting, positive difference to the financial lives of the families we serve.</p></div>
              <div class="vm"><h4>Our Mission</h4><p>To give every investor a simple, transparent and disciplined investing experience, from the first SIP to retirement.</p></div>
            </div>
            <h3 class="sub-h">Our principles</h3>
            <ul class="checks">
              <li>Your stated requirements first, product second</li>
              <li>Full disclosure of commissions, and of direct-plan alternatives</li>
              <li>No return guarantees, tips or hype</li>
              <li>Diversification across categories and fund houses</li>
              <li>Responsive servicing, on your instruction</li>
            </ul>
            <a class="btn btn-primary" href="/expert-call/">Talk to Pritesh</a>
          </div>
        </div>
      </section>
{INTELLECT_INTEGRITY}
{cta_band("Let's start with a conversation.")}
{disclaimer()}
    </main>"""
    write("about/index.html", page(f"About Pritesh Kakani | {SITE}", "Pritesh Kakani — IIT Kharagpur engineer and AMFI-Registered Mutual Fund Distributor (ARN-373766).", main))


# ---------------------------------------------------------------- Home
TILES = [("Mutual Funds", "/services/mutual-funds/", "SIP from ₹100", "M4 26 L12 16 L18 21 L30 8"),
         ("SIF", "/services/sif/", "From ₹10 lakh", "M6 28 V14 M14 28 V8 M22 28 V18 M30 28 V12"),
         ("PMS", "/services/pms/", "From ₹50 lakh", "M6 30 H32 M10 26 V16 H16 V26 M20 26 V10 H26 V26"),
         ("AIF", "/services/aif/", "From ₹1 crore", "M19 6 L32 30 H6 Z"),
         ("Fixed Deposits", "/fixed-deposits/", "Bank, corporate, senior", "M19 6 A13 13 0 1 1 18.9 6 M19 11 V19 L25 23"),
         ("Bonds", "/bonds/", "Corporate, G-sec, tax-free", "M6 10 H32 V28 H6 Z M6 16 H32"),
         ("Loans", "/loans/", "Personal, home, business", "M6 14 L19 6 L32 14 M9 14 V28 M16 14 V28 M22 14 V28 M29 14 V28 M6 30 H32"),
         ("Credit Cards", "/credit-cards/", "Cashback, rewards, travel", "M5 10 H33 V28 H5 Z M5 16 H33 M9 23 H17"),
         ("Insurance", "/insurance/", "Health, term, motor", "M19 5 L31 10 V18 C31 25 25 30 19 32 C13 30 7 25 7 18 V10 Z"),
         ("Credit Score", "/credit-score/", "Check &amp; improve", "M6 28 A13 13 0 0 1 32 28 M19 28 L26 17"),
         ("Calculators", "/calculators/sip-calculator/", "SIP, EMI, FD, goals", "M8 5 H30 V33 H8 Z M12 9 H26 V15 H12 Z M12 20 H15 M18 20 H21 M24 20 H26 M12 26 H15 M18 26 H21 M24 26 H26"),
         ("Goal-Based Investing", "/portfolio-planning/", "Calculators &amp; SIPs", "M19 5 A14 14 0 1 0 33 19 H19 Z M23 3 A14 14 0 0 1 35 15 H23 Z")]
def market_hero():
    import features as F
    return f"""      <section class="hero kwh-hero">
        <div class="wrap kwh-grid">
          <div class="kwh-copy">
            <div class="kwh-brand"><span class="tb-name">KAKANI WEALTH</span><span class="tb-role">Your Financial Distribution Partner</span></div>
            <p class="tb-products">Mutual Funds · Bonds · Fixed Deposits · Loans · Insurance</p>
            <h1>Invest in SIPs, bonds and FDs,<br /><span>with a real person to help.</span></h1>
            <p class="hero-sub">Tell us your goal. Pritesh Kakani, an AMFI-registered mutual fund distributor, calls you back within one working day to explain your options and handle the paperwork. There is no charge for the call and no obligation to invest.</p>
            <div class="hero-actions"><a class="btn btn-accent" href="#get-started" data-cta="hero-callback">Get a free call back</a><a class="btn btn-wa" href="https://wa.me/918618302179?text=Hi%20Pritesh%2C%20I%20found%20Kakani%20Wealth%20online%20and%20would%20like%20to%20know%20more." target="_blank" rel="noopener noreferrer">Chat on WhatsApp</a></div>
            <p class="kwh-links"><a href="/product-availability/">See exactly what we offer →</a> · <a href="/expert-call/">Book a time for a call →</a></p>
            <div class="kw-tool-btns"><a class="btn btn-light" href="/financial-plan/" data-cta="hero-fplan">Personalise your financial plan</a><a class="btn btn-light" href="/portfolio-health/" data-cta="hero-health">Check my portfolio health</a></div>
            <nav class="kwh-intents" aria-label="What would you like to do?"><span>I want to:</span><a class="ki-1" href="/start-a-sip/" data-cta="intent-sip">Start a SIP</a><a class="ki-1" href="/invest-lump-sum/" data-cta="intent-lump">Invest a lump sum</a><a class="ki-1" href="/explore-fixed-deposits/" data-cta="intent-fd">Explore FDs</a><a class="ki-2" href="/invest-in-bonds/" data-cta="intent-bonds">Invest in bonds</a><a class="ki-2" href="/understand-pms/" data-cta="intent-pms">Understand PMS</a></nav>
            <p class="kwh-promise"><b>Our promise:</b> transparent financial products, clear disclosures and personal assistance.</p>
            <p class="amfi-tagline">AMFI-Registered Mutual Fund Distributor · ARN-373766 · EUIN E717134 · APMI-Registered PMS Distributor · APRN10835</p>
          </div>
          <aside class="founder-hero-card">
            <div class="fh-top"><img src="/assets/pritesh-kakani-192.webp" alt="Pritesh Kakani" width="96" height="128" decoding="async" />
              <div><p class="fh-label">Founded by</p><p class="fh-name">Pritesh Kakani</p><p class="fh-cred">IIT Kharagpur · B.Tech + M.Tech</p><p class="fh-cred">AMFI-Registered Mutual Fund Distributor</p></div></div>
            <dl class="fh-status">
              <div><dt><span class="dot-st st-on"></span>We distribute</dt><dd>Mutual funds (ARN) · PMS (APRN)</dd></div>
              <div><dt><span class="dot-st st-soon"></span>Coming soon</dt><dd>SIF · AIF · NPS</dd></div>
              <div><dt><span class="dot-st st-info"></span>Enquiry or information only</dt><dd>Bonds · Corporate FDs · Loans · Insurance · Bank &amp; Post Office FDs · Credit cards</dd></div>
            </dl>
            <a class="fh-link" href="/product-availability/">See exactly what we offer →</a>
          </aside>
        </div>
      </section>
      <section class="section quote-sec" id="get-started"><div class="wrap"><div class="section-head center"><p class="eyebrow">Get Started</p><h2>What would you like to do today?</h2><p class="lede">Choose a product, leave your name and mobile, and we call you back within one working day. No charge, no obligation.</p></div>{F.quote_box()}</div></section>
{F.TRUST}{F.how_it_works()}{F.explore_section()}"""


def home():
    main = open(os.path.join(ROOT, "src/home-main.html")).read()
    # founder card with photo + short bio
    main = re.sub(r'<div class="founder-card">.*?</ul>\s*</div>', BIO_CARD, main, count=1, flags=re.S)
    main = re.sub(r'(<p class="eyebrow">About Us</p>\s*<h2>)How we work with every investor(</h2>)\s*<p class="lede">.*?</p>',
                  r'\1Meet Pritesh Kakani\2\n            ' + BIO_TEXT.split("\n")[0] + "\n            " + BIO_TEXT.split("\n")[1].strip(),
                  main, count=1, flags=re.S)
    main = main.replace('<a class="btn btn-primary" href="#contact">Book An Appointment</a>\n          </div>\n        </div>\n      </section>\n\n      <!-- Services -->',
                        '<a class="btn btn-primary" href="/about/">Read Full Profile</a>\n          </div>\n        </div>\n      </section>\n\n      <!-- Services -->', 1)
    main = main.replace("      <!-- Services -->", INTELLECT_INTEGRITY + "\n      <!-- Services -->", 1)
    # service cards -> links
    for s, n in SERVICES:
        main = main.replace(f"<h3>{esc(n)}</h3>", f'<h3><a href="/services/{s}/">{esc(n)}</a></h3>', 1)
    main = re.sub(r'(<article class="service">.*?<h3><a href="(/services/[^"]+)">.*?</p>)\s*</article>',
                  r'\1\n              <a class="text-link" href="\2">Read more →</a>\n            </article>', main, flags=re.S)
    # calculators: link to full pages
    main = main.replace('<p class="disclaimer">Calculators are for illustration only.',
                        '<div class="calc-links">' + "".join(f'<a href="/calculators/{CALC_SLUG[c]}/">{n}</a>' for c, n in CALCS) +
                        '</div>\n          <p class="disclaimer">Calculators are for illustration only.', 1)
    main = main.replace('<section class="hero">', '<section class="hero hero-plan" id="portfolio-planning">', 1)
    main = main.replace('<p class="eyebrow eyebrow-light">AMFI-Registered MFD · ARN-373766 · APMI-Registered PMS Distributor · APRN10835</p>\n            <h1>Kakani <span>Wealth</span></h1>',
                        '<p class="eyebrow eyebrow-light">Goal-Based Investing</p>\n            <h2 class="hero-h2">Invest for your goals, <span>with clear information</span></h2>', 1)
    main = main.replace('<a class="btn btn-ghost" href="#contact" data-interest="Talk to Pritesh">Speak With Us</a>',
                        '<a class="btn btn-ghost" href="/portfolio-planning/">Explore goal-based investing</a>', 1)
    import features as F
    main = main.replace("<main>", "<main>\n" + market_hero(), 1)
    main = main.replace('<section class="section faq" id="faq">', F.home_extras() + '\n      <section class="section faq" id="faq">', 1)
    import fronts
    main = main.replace('      <section class="section compliance" id="disclosures">', fronts.quick_links() + '      <section class="section compliance" id="disclosures">', 1)
    write("index.html", page(f"Kakani Wealth: Mutual Funds, SIP, PMS and Bonds Across India",
                             "Your Money. Your Goals. Better Financial Decisions. Mutual funds, PMS, bonds and corporate FDs through an AMFI-Registered Mutual Fund Distributor (ARN-373766), with transparent information and personal assistance.",
                             main))


# ---------------------------------------------------------------- Investment process page
def process_page():
    stages = [
        ("01", "Initial Meeting", "We discuss your goals, income, existing investments, time horizon and risk tolerance, complete a formal risk profile, and outline an initial strategy for each goal."),
        ("02", "Implementation", "We share information on schemes that match your stated requirements and eligibility, with risks, costs and the commission we receive, and place transactions only on your instruction."),
        ("03", "Ongoing Servicing", "Statements, nominations, address and bank updates, SIP changes and redemptions. We check in periodically and whenever you tell us your requirements have changed."),
    ]
    onboarding = [
        ("Document Submission", "Share basic documents: PAN, Aadhaar, a photograph and bank proof. NRIs also share a passport and overseas address proof."),
        ("KYC Validation", "Your documents are verified and KYC is completed with a KYC Registration Agency (KRA), plus the FATCA declaration where applicable."),
        ("Platform Onboarding", "You're registered on an exchange mutual fund transaction platform (NSE / BSE) so investments can be placed online."),
        ("Scheme Information", "We explain the schemes you are considering: category, riskometer, costs and exit loads. You decide what to invest in."),
        ("SIP Setup", "Systematic Investment Plans are registered with an auto-debit mandate (e-NACH), so investing becomes automatic."),
        ("Lump Sum Setup", "One-time investments are executed directly, or through an STP if staggered entry suits you better."),
        ("Portfolio Access & Login", "You receive online access to your holdings, plus your Consolidated Account Statement (CAS) from CAMS / KFintech."),
        ("Track Anytime", "View your holdings online whenever you like through your CAS and platform login. We help with service requests whenever you need."),
    ]
    principles = [
        ("Discipline over timing", "Consistent SIPs and staying invested matter more than predicting markets."),
        ("Goals first", "Every rupee is mapped to a goal, a horizon and a suitable risk level."),
        ("Transparency", "Clear reasoning, costs, commissions and direct-plan alternatives are always disclosed."),
        ("Your approval", "Every transaction is placed on your instruction and authorised by you."),
        ("Diversification", "Spread across asset classes, fund houses and, where suitable, global markets."),
        ("Responsive servicing", "Help with statements, changes and redemptions whenever you need it."),
    ]
    st = "".join(f'<li class="stage"><span class="stage-no">{n}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for n, t, d in stages)
    ob = "".join(f'<li><span class="ob-no">{i+1}</span><h4>{t}</h4><p>{d}</p></li>' for i, (t, d) in enumerate(onboarding))
    pr = "".join(f'<article class="mini-card"><h3>{t}</h3><p>{d}</p></article>' for t, d in principles)
    main = f"""    <main>
{page_hero("Our Investment Process", "Disciplined investing,<br />step by step", "A structured, repeatable process, from the first meeting to onboarding, implementation and ongoing support, so you always know what we're doing and why.", ["Our Investment Process"])}
      <section class="section">
        <div class="wrap">
          <div class="section-head center">
            <p class="eyebrow">Process Overview</p>
            <h2>Three stages, one goal: your long-term wealth</h2>
          </div>
          <ol class="stages stages-3">{st}</ol>
        </div>
      </section>

      <section class="section alt">
        <div class="wrap">
          <div class="section-head center">
            <p class="eyebrow">Onboarding</p>
            <h2>Getting started is 100% paperless</h2>
            <p class="lede">Most investors are onboarded within a few working days, whether in India or abroad.</p>
          </div>
          <ol class="onboard-grid">{ob}</ol>
        </div>
      </section>

      <section class="section">
        <div class="wrap">
          <div class="section-head center">
            <p class="eyebrow">Our Principles</p>
            <h2>What guides every recommendation</h2>
          </div>
          <div class="mini-grid">{pr}</div>
          <blockquote class="pull-quote">Investing takes time. Consistency and discipline are what keep investors focused on their long-term goals.</blockquote>
        </div>
      </section>
{cta_band("Ready to start your first SIP?")}
{disclaimer()}
    </main>"""
    write("investment-process/index.html", page(f"Our Investment Process | {SITE}", "How Kakani Wealth works: an initial meeting, implementation and ongoing support, plus 8-step paperless onboarding.", main))


def not_found():
    main = """    <main>
      <section class="page-hero page-hero-sm"><div class="wrap"><h1>Page not found</h1>
      <p class="hero-lede">The page you're looking for doesn't exist.</p>
      <div class="hero-actions"><a class="btn btn-accent" href="/">Go To Home</a></div></div></section>
    </main>"""
    write("404.html", page(f"Page not found | {SITE}", "Page not found", main))


def sitemap():
    import datetime
    urls = []
    for dp, dn, fn in os.walk(ROOT):
        if ".git" in dp or "/src" in dp or any(x in dp for x in ("/login", "/account", "/admin", "/offline", "/partner-portal")) or __import__("re").search(r"/loans/\d", dp):
            continue
        for f in fn:
            if f == "index.html":
                if 'name="robots" content="noindex' in open(os.path.join(dp, f)).read():
                    continue
                rel = os.path.relpath(os.path.join(dp, f), ROOT).replace("index.html", "")
                urls.append("https://kakaniwealth.com/" + ("" if rel == "./" else rel))
    today = datetime.date.today().isoformat()
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in sorted(urls)) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(xml)
    open(os.path.join(ROOT, "robots.txt"), "w").write("User-agent: *\nAllow: /\nSitemap: https://kakaniwealth.com/sitemap.xml\n")
    print("wrote sitemap.xml with", len(urls), "urls")


def old_url_redirects():
    """Old or guessed URLs Google reported as 404: send visitors to the right hub (noindex, canonical to target)."""
    for rel, to in [("services/index.html", "/investments/"), ("credit-cards/cards/index.html", "/credit-cards/"), ("credit-cards/issuer/index.html", "/credit-cards/"), ("blog/category/insurance/index.html", "/blog/category/ins-health/")]:
        path = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w").write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved | {SITE}</title><link rel="canonical" href="https://kakaniwealth.com{to}"><meta name="robots" content="noindex, follow"><meta http-equiv="refresh" content="0; url={to}"><script>location.replace("{to}"+location.search)</script></head><body><p>This page moved to <a href="{to}">kakaniwealth.com{to}</a>.</p></body></html>')


if __name__ == "__main__":
    home()
    about_page()
    process_page()
    for s, _ in SERVICES:
        service_page(s)
    for c, _ in CALCS:
        calc_page(c)
    for k, n, s_, g, d in CALCS2:
        CALC_INFO[k] = d
        calc_page(k)
    not_found()
    import market
    market.build_all()
    import auth_pages
    auth_pages.build_all()
    import features
    features.build_all()
    features.app_pages()
    features.bot_page()
    import legal
    legal.build_all()
    import nav
    nav.calculators_hub()
    import review
    review.build_all()
    import nps
    nps.build_all()
    import local
    local.build_all()
    import cards
    cards.build_all()
    import pillar
    pillar.ensure()
    pillar.build_all()
    import tools
    tools.build_all()
    import compare
    compare.build_all()
    import mfx
    mfx.build_all()
    import bondpage
    bondpage.build_all()
    import fdpages
    fdpages.build_all()
    import eligibility
    eligibility.build_all()
    import support
    support.build_all()
    import partner
    partner.build_all()
    import property as PR
    PR.build_all()
    import property2 as PR2
    PR2.build_all()
    import intents
    intents.build_all()
    import campaigns
    campaigns.build_all()
    import blog
    blog.build_all()
    import plans
    plans.build_all()
    import tools2
    tools2.build_all()
    import onboard
    onboard.build_all()
    import fdamount
    fdamount.build_all()
    import tax
    tax.build_all()
    import taxlp
    taxlp.build_all()
    import taxprice
    taxprice.build_all()
    old_url_redirects()
    import seo_footer
    seo_footer.sitemap_page()
    sitemap()
    print('footer band on', seo_footer.inject_all(), 'pages')
    import linkpage; print('wrote', linkpage.write(ROOT, "wealth"))
