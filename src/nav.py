"""Simplified primary navigation (8 items) and the calculators hub. Every other page stays reachable from
its section hub's directory, so no URL is removed."""
import build as B
import market as M

L = lambda *a: list(a)

# Two-level menus (Paisabazaar style): tab -> left list of groups -> columns of links.
NAV = [
 ("Investment", [
  ("Goal-based plans", "/investment-plans/", [
    ("Portfolio plans", L(("/investment-plans/long-term-wealth/", "Long-term wealth"), ("/investment-plans/short-term-goals/", "Short-term goals"), ("/investment-plans/cash-management/", "Cash management"), ("/investment-plans/tax-saver/", "Tax saver (ELSS)"), ("/investment-plans/emergency-fund/", "Emergency fund"))),
    ("Life goal plans", L(("/investment-plans/child-education/", "Child education"), ("/investment-plans/retirement/", "Retirement"), ("/investment-plans/first-crore/", "My first crore"), ("/investment-plans/dream-planner/", "Dream planner"), ("/investment-plans/", "All plans"))),
    ("Get started", L(("/open-account/", "Open your investment account"), ("/financial-plan/", "Personalise your financial plan"), ("/portfolio-health/", "Check my portfolio health"), ("/portfolio-review/", "Free portfolio review"), ("/calculators/goal-planner/", "Goal planner"), ("/blog/category/mf/", "Mutual fund guides"))),
  ]),
  ("Mutual funds", "/mutual-funds/", [
    ("Explore", L(("/mutual-funds/explore/", "Fund explorer (live NAV)"), ("/mutual-funds/", "Mutual funds guide"), ("/services/mutual-funds/", "Start investing"), ("/services/sip-investment/", "SIP investment"), ("/mutual-funds/daily-sip/", "Daily SIP"), ("/mutual-funds/how-to-choose-sip-funds/", "Choosing SIP funds"))),
    ("By type", L(("/mutual-funds/equity-mutual-funds/", "Equity funds"), ("/mutual-funds/debt-mutual-funds/", "Debt funds"), ("/mutual-funds/hybrid-mutual-funds/", "Hybrid funds"), ("/services/elss-tax-saving/", "ELSS tax saver"), ("/mutual-funds/index-funds-etfs/", "Index funds and ETFs"))),
    ("By size", L(("/mutual-funds/large-cap-funds/", "Large cap funds"), ("/mutual-funds/mid-cap-funds/", "Mid cap funds"), ("/mutual-funds/small-cap-funds/", "Small cap funds"), ("/mutual-funds/explore/#cat=Flexi%20cap", "Flexi cap funds"))),
  ]),
  ("Fixed deposits", "/fixed-deposits/", [
    ("Deposits", L(("/fixed-deposits/rates/", "FD rates by bank (calculator)"), ("/fixed-deposits/", "All fixed deposits"), ("/fixed-deposits/compare-fd-rates/", "Compare FD rates"), ("/fixed-deposits/fd-interest-rates/", "FD interest rates"), ("/fixed-deposits/corporate-fd/", "Corporate FDs"), ("/fixed-deposits/small-finance-bank-fd/", "Small finance bank FDs"), ("/fixed-deposits/senior-citizen-fd/", "Senior citizen FDs"), ("/fixed-deposits/tax-saver-fd/", "Tax saver FD"), ("/fixed-deposits/nri-fd/", "NRI FD"))),
    ("Guides", L(("/fixed-deposits/recurring-deposit/", "Recurring deposit"), ("/fixed-deposits/fd-laddering/", "FD laddering"), ("/fixed-deposits/dicgc-fd-insurance/", "DICGC deposit insurance"), ("/fixed-deposits/fd-vs-mutual-funds/", "FD vs mutual funds"), ("/fixed-deposits/fd-vs-rd/", "FD vs RD"), ("/fixed-deposits/loan-against-fd/", "Loan against FD"))),
  ]),
  ("Bonds", "/bonds/", [
    ("Bonds", L(("/bonds/#bond-explorer", "Bond explorer"), ("/bonds/#bond-calc", "Bond yield calculator"), ("/bonds/", "All bonds"), ("/bonds/corporate-bonds/", "Corporate bonds and NCDs"), ("/bonds/government-bonds/", "Government bonds"), ("/bonds/tax-free-bonds/", "Tax-free bonds"))),
    ("More", L(("/bonds/capital-gain-bonds/", "54EC capital gain bonds"), ("/bonds/sovereign-gold-bonds/", "Sovereign gold bonds"), ("/bonds/floating-rate-bonds/", "Floating rate bonds"), ("/bonds/zero-coupon-bonds/", "Zero coupon bonds"), ("/bonds/how-to-invest-in-bonds/", "How to invest in bonds"))),
  ]),
  ("Small savings & NPS", "/investments/", [
    ("Government schemes", L(("/investments/ppf/", "PPF"), ("/investments/sukanya-samriddhi-yojana/", "Sukanya Samriddhi Yojana"), ("/investments/senior-citizen-savings-scheme/", "Senior Citizen Savings Scheme"), ("/fixed-deposits/post-office-fd/", "Post Office deposits"), ("/nps/", "NPS"))),
  ]),
  ("Wealth & HNI", "/investments/", [
    ("For larger portfolios", L(("/services/pms/", "Portfolio Management Services"), ("/services/sif/", "SIF · Coming soon"), ("/services/aif/", "AIF · Coming soon"), ("/#nri", "NRI investing"), ("/portfolio-planning/", "Portfolio planning"), ("/investments/", "All investments"))),
  ]),
 ]),
 ("Loans", [
  ("Personal loan", "/loans/personal-loan/", [
    ("Overview", L(("/loans/personal-loan/", "Personal loan"), ("/loans/personal-loan/#pl-compare", "Compare lenders"), ("/loans/pre-approved-personal-loan/", "Pre-approved personal loan"), ("/loans/personal-loan-interest-rates/", "Interest rates"), ("/loans/instant-personal-loan/", "Instant personal loan"), ("/loans/personal-loan-app/", "Personal loan apps"), ("/loans/personal-loan-low-cibil-score/", "Low CIBIL score"), ("/loans/loan-balance-transfer/", "Balance transfer"), ("/loans/loan-on-credit-card/", "Loan on credit card"))),
    ("By amount", L(("/loans/5-lakh-personal-loan/", "₹5 lakh personal loan"), ("/loans/10-lakh-personal-loan/", "₹10 lakh personal loan"), ("/loans/20-lakh-personal-loan/", "₹20 lakh personal loan"), ("/loans/30-lakh-personal-loan/", "₹30 lakh personal loan"), ("/loans/40-lakh-personal-loan/", "₹40 lakh personal loan"), ("/loans/50-lakh-personal-loan/", "₹50 lakh personal loan"))),
    ("By profile", L(("/loans/personal-loan-for-salaried/", "For salaried employees"), ("/loans/personal-loan-for-self-employed/", "For self-employed"), ("/loans/loan-for-senior-citizens/", "For senior citizens"), ("/loans/loan-for-students/", "For students"), ("/loans/loan-for-doctors/", "For doctors"), ("/loans/personal-loan-for-women/", "For women"))),
    ("By need", L(("/loans/medical-loan/", "Medical loan"), ("/loans/travel-loan/", "Travel loan"), ("/loans/debt-consolidation-loan/", "Debt consolidation"), ("/loans/wedding-loan/", "Wedding loan"), ("/loans/overdraft-loan/", "Overdraft loan"), ("/loans/flexi-loan/", "Flexi loan"), ("/loans/short-term-loan/", "Short-term loan"), ("/loans/consumer-durable-loan/", "Consumer durable loan"))),
  ]),
  ("Business loan", "/loans/business-loan/", [
    ("Overview", L(("/loans/business-loan/", "Business loan"), ("/loans/business-loan/#bl-compare", "Compare lenders"), ("/loans/business-loan-interest-rates/", "Interest rates"), ("/loans/business-loan-offers/", "Business loan types compared"), ("/loans/business-loan-low-cibil/", "Low CIBIL score"), ("/loans/msme-loan/", "MSME loan"), ("/loans/small-business-loan/", "Small business loan"), ("/loans/startup-loan/", "Startup loan"))),
    ("By purpose", L(("/loans/working-capital-loan/", "Working capital"), ("/loans/term-loan/", "Term loan"), ("/loans/machinery-loan/", "Machinery loan"), ("/loans/commercial-vehicle-loan/", "Commercial vehicle loan"), ("/loans/letter-of-credit/", "Letter of credit"), ("/loans/loan-against-property/", "Loan against property"))),
    ("Government schemes", L(("/loans/mudra-loan/", "Mudra loan"), ("/loans/pmegp-loan/", "PMEGP loan"), ("/loans/cgtmse-loan/", "CGTMSE collateral-free loan"), ("/loans/micro-loan/", "Microfinance loan"))),
    ("By profession", L(("/loans/professional-loan/", "Professional loan"), ("/loans/loan-for-doctors/", "Loan for doctors"), ("/loans/loan-for-ca/", "Loan for CAs"), ("/loans/dairy-farming-loan/", "Dairy farming"), ("/loans/poultry-farm-loan/", "Poultry farm"), ("/loans/goat-farming-loan/", "Goat farming"))),
  ]),
  ("Home loan", "/loans/home-loan/", [
    ("Overview", L(("/loans/home-loan/", "Home loan"), ("/loans/home-loan/#hl-compare", "Compare lenders"), ("/loans/home-loan-interest-rates/", "Interest rates"), ("/loans/home-loan-balance-transfer/", "Balance transfer"), ("/loans/home-loan-low-cibil/", "Low CIBIL score"))),
    ("By amount", L(("/loans/20-lakh-home-loan/", "₹20 lakh home loan"), ("/loans/40-lakh-home-loan/", "₹40 lakh home loan"), ("/loans/60-lakh-home-loan/", "₹60 lakh home loan"), ("/loans/1-crore-home-loan/", "₹1 crore home loan"), ("/loans/2-crore-home-loan/", "₹2 crore home loan"), ("/loans/5-crore-home-loan/", "₹5 crore home loan"))),
    ("By scheme", L(("/loans/home-renovation-loan/", "Home renovation loan"), ("/loans/plot-loan/", "Plot loan"), ("/loans/top-up-home-loan/", "Top-up home loan"), ("/loans/home-construction-loan/", "Home construction loan"), ("/loans/nri-home-loan/", "NRI home loan"), ("/loans/home-extension-loan/", "Home extension loan"))),
    ("By profession", L(("/loans/home-loan/", "For salaried employees"), ("/loans/home-loan-for-self-employed/", "For self-employed"), ("/loans/home-loan-for-women/", "For women"))),
  ]),
  ("Other loans", "/loans/", [
    ("Secured loans", L(("/loans/gold-loan/", "Gold loan"), ("/loans/loan-against-property/", "Loan against property"), ("/loans/loan-against-mutual-funds/", "Loan against mutual funds"), ("/loans/loan-against-shares/", "Loan against shares"), ("/fixed-deposits/loan-against-fd/", "Loan against FD"), ("/loans/loan-against-car/", "Loan against car"))),
    ("Vehicle and education", L(("/loans/car-loan/", "Car loan"), ("/loans/used-car-loan/", "Used car loan"), ("/loans/two-wheeler-loan/", "Two-wheeler loan"), ("/loans/education-loan/", "Education loan"))),
    ("Loan tools", L(("/loans/#loan-finder", "Loan finder"), ("/calculators/emi-calculator/", "EMI calculator"), ("/calculators/loan-eligibility-calculator/", "Eligibility calculator"), ("/loans/#prepay-calc", "Prepayment savings"), ("/loans/#bt-calc", "Balance transfer savings"), ("/loans/", "All loans"))),
  ]),
 ]),
 ("Insurance", [
  ("Health insurance", "/insurance/health-insurance/", [
    ("Overview", L(("/insurance/health-insurance/", "Health insurance"), ("/insurance/health-insurance/#hp-plans", "Compare health plans"), ("/insurance/health-insurance-companies/", "Health insurance companies"), ("/insurance/cashless-network-hospitals/", "Cashless hospitals"), ("/insurance/health-insurance-portability/", "Port your policy"), ("/insurance/mediclaim-policy/", "Mediclaim policy"))),
    ("By member", L(("/insurance/family-floater-health-insurance/", "Family floater"), ("/insurance/health-insurance-for-parents/", "Health insurance for parents"), ("/insurance/senior-citizen-health-insurance/", "Senior citizen health"), ("/insurance/maternity-health-insurance/", "Maternity cover"), ("/insurance/nri-health-insurance/", "NRI health insurance"), ("/insurance/group-health-insurance/", "Group health for employers"))),
    ("By need", L(("/insurance/1-crore-health-insurance/", "₹1 crore health cover"), ("/insurance/super-top-up-health-insurance/", "Super top-up"), ("/insurance/critical-illness-insurance/", "Critical illness"), ("/insurance/cancer-insurance/", "Cancer insurance"), ("/insurance/pre-existing-disease-health-insurance/", "Pre-existing diseases"), ("/insurance/opd-health-insurance/", "OPD cover"), ("/insurance/personal-accident-insurance/", "Personal accident"))),
  ]),
  ("Term & life", "/insurance/term-insurance/", [
    ("Term insurance", L(("/insurance/term-insurance/", "Term insurance"), ("/insurance/best-term-insurance-plan/", "Choosing a term plan"), ("/insurance/1-crore-term-insurance/", "₹1 crore term cover"), ("/insurance/return-of-premium-term-insurance/", "Return of premium"), ("/insurance/zero-cost-term-insurance/", "Zero cost term"), ("/insurance/term-insurance-riders/", "Riders"), ("/insurance/term-insurance-claim/", "Term claims"))),
    ("By profile", L(("/insurance/term-insurance-for-women/", "For women"), ("/insurance/term-insurance-self-employed/", "For self-employed"), ("/insurance/term-insurance-for-hni/", "For HNIs"), ("/insurance/term-insurance-for-diabetics/", "For diabetics"), ("/insurance/nri-term-insurance/", "For NRIs"))),
    ("Life insurance", L(("/insurance/life-insurance/", "Life insurance"), ("/insurance/whole-life-insurance/", "Whole life"), ("/insurance/lic-policies/", "LIC policies"), ("/insurance/compare-insurers/#life", "Compare life insurers"))),
  ]),
  ("Investment plans", "/insurance/best-investment-plans/", [
    ("Plans", L(("/insurance/best-investment-plans/", "Investment plans"), ("/insurance/ulip-plans/", "ULIPs"), ("/insurance/guaranteed-return-plans/", "Guaranteed return plans"), ("/insurance/endowment-plans/", "Endowment plans"), ("/insurance/money-back-plans/", "Money back plans"), ("/insurance/capital-guarantee-plans/", "Capital guarantee plans"))),
    ("Goals", L(("/insurance/child-savings-plans/", "Child plans"), ("/insurance/pension-plans/", "Pension plans"), ("/insurance/annuity-plans/", "Annuity plans"), ("/insurance/tax-saving-insurance-plans/", "Tax-saving plans"), ("/insurance/nri-investment-plans/", "NRI plans"))),
  ]),
  ("Motor insurance", "/insurance/motor-insurance/", [
    ("Car", L(("/insurance/car-insurance/", "Car insurance"), ("/insurance/comprehensive-car-insurance/", "Comprehensive"), ("/insurance/third-party-car-insurance/", "Third party"), ("/insurance/zero-depreciation-car-insurance/", "Zero depreciation"), ("/insurance/car-insurance-add-ons/", "Add-ons"), ("/insurance/car-insurance-companies/", "Car insurance companies"), ("/insurance/pay-as-you-drive-insurance/", "Pay as you drive"))),
    ("Bike and more", L(("/insurance/two-wheeler-insurance/", "Two-wheeler insurance"), ("/insurance/third-party-bike-insurance/", "Third party bike"), ("/insurance/electric-vehicle-insurance/", "EV insurance"), ("/insurance/commercial-vehicle-insurance/", "Commercial vehicles"), ("/insurance/no-claim-bonus/", "No claim bonus"), ("/insurance/check-vehicle-insurance-status/", "Check policy status"))),
  ]),
  ("Travel, home & business", "/insurance/", [
    ("Travel and home", L(("/insurance/travel-insurance/", "Travel insurance"), ("/insurance/international-travel-insurance/", "International travel"), ("/insurance/schengen-travel-insurance/", "Schengen visa travel"), ("/insurance/home-insurance/", "Home insurance"), ("/insurance/home-loan-protection-insurance/", "Home loan protection"), ("/insurance/pet-insurance/", "Pet insurance"), ("/insurance/cyber-insurance/", "Personal cyber"))),
    ("Business", L(("/insurance/shop-insurance/", "Shop insurance"), ("/insurance/fire-insurance/", "Fire insurance"), ("/insurance/marine-insurance/", "Marine"), ("/insurance/workmens-compensation-insurance/", "Workmen compensation"), ("/insurance/professional-indemnity-insurance/", "Professional indemnity"), ("/insurance/directors-officers-liability-insurance/", "Directors & officers"), ("/insurance/surety-bond-insurance/", "Surety bonds"), ("/insurance/solar-panel-insurance/", "Solar panel"))),
  ]),
  ("Claim & renew", "/claims/", [
    ("Claim help", L(("/claims/", "Claim help centre"), ("/claims/new/", "Request claim help"), ("/account/#claims", "Track my claim"), ("/claims/#pl-documents", "Documents checklist"), ("/claims/#pl-rejected-or-delayed", "Rejected or delayed claim"), ("/insurance/insurance-claim-guide/", "Claim guide"), ("/insurance/insurance-ombudsman-grievance/", "Ombudsman and grievance"))),
    ("Renew and compare", L(("/insurance/renew-insurance-policy/", "Renew your policy"), ("/insurance/compare-insurers/", "Compare insurers"), ("/account/", "Renewal reminders"), ("/insurance/", "All insurance products"))),
  ]),
 ]),
 ("Tax", [
  ("Services", "/tax/", [
    ("For individuals", L(("/tax/expert-assisted-filing/", "Expert-assisted ITR filing"), ("/tax/itr-filing-for-salaried/", "Salaried"), ("/tax/itr-filing-for-traders/", "F&O traders"), ("/tax/itr-filing-for-freelancers/", "Freelancers"), ("/tax/capital-gains-fno-tax/", "Capital gains and F&O"), ("/tax/tax-planning/", "Free tax-saving review"), ("/tax/revised-belated-updated-return/", "Revised, belated, ITR-U"), ("/tax/income-tax-notice/", "Notice help"), ("/tax/nri-tax-filing/", "NRI tax filing"), ("/tax/huf-registration/", "HUF guidance"), ("/tax/pan-card-services/", "PAN card services"))),
    ("For businesses", L(("/tax/gst-services/", "GST registration and returns"), ("/tax/tds-returns-filing/", "TDS returns"), ("/tax/digital-signature-certificate/", "Digital signature (DSC)"), ("/tax/company-registration/", "Company and LLP registration"), ("/tax/pricing/", "Pricing"), ("/tax/faq/", "Tax FAQs"), ("/tax/glossary/", "Tax glossary"))),
  ]),
  ("Tax tools", "/tax/tools/", [
    ("Income and regime", L(("/calculators/income-tax-calculator/", "Income tax (old vs new)"), ("/tax/tools/itr-form-selector/", "Which ITR form?"), ("/calculators/hra-calculator/", "HRA"), ("/tax/tools/house-property-calculator/", "House property"), ("/tax/tools/leave-encashment-calculator/", "Leave encashment"), ("/calculators/gratuity-calculator/", "Gratuity"), ("/tax/tools/transport-allowance-calculator/", "Transport allowance"))),
    ("Deductions", L(("/tax/tools/80c-calculator/", "80C planner"), ("/tax/tools/80d-calculator/", "80D"), ("/tax/tools/80tta-calculator/", "80TTA / 80TTB"), ("/tax/tools/80dd-calculator/", "80DD"), ("/tax/tools/80u-calculator/", "80U"), ("/tax/tools/form-12bb-generator/", "Form 12BB"), ("/tax/tools/rent-receipt-generator/", "Rent receipts"))),
    ("Gains, dues and utilities", L(("/tax/tools/capital-gains-tax-calculator/", "Capital gains"), ("/tax/tools/fno-turnover-calculator/", "F&O turnover"), ("/tax/tools/crypto-tax-calculator/", "Crypto tax"), ("/tax/tools/advance-tax-calculator/", "Advance tax"), ("/tax/tools/late-filing-fee-calculator/", "234F late fee"), ("/tax/tools/tax-refund-status/", "Refund status"), ("/tax/tools/ifsc-code-search/", "IFSC search"), ("/tax/tools/", "All tax tools"))),
  ]),
  ("Guides", "/blog/category/tax/", [
    ("Income tax", L(("/blog/how-to-file-itr-online/", "How to file ITR"), ("/blog/income-tax-slab-rates-fy-2026-27/", "Slab rates FY 2026-27"), ("/blog/income-tax-deductions-list/", "Deductions list"), ("/blog/form-16-explained/", "Form 16"), ("/blog/tds-explained/", "TDS"), ("/blog/link-aadhaar-with-pan/", "Link Aadhaar with PAN"), ("/blog/fno-income-tax-itr-3/", "F&O income tax"), ("/blog/category/tax/", "All income tax guides"))),
    ("GST", L(("/blog/gst-explained/", "What is GST"), ("/blog/gst-registration-guide/", "GST registration"), ("/blog/gst-input-tax-credit/", "Input tax credit"), ("/blog/gst-returns-guide/", "GST returns"), ("/blog/gst-eway-bill/", "e-Way bill"), ("/blog/gst-rates-2026/", "GST rates 2026"), ("/blog/category/gst/", "All GST guides"))),
    ("Tax-saving investments", L(("/blog/elss-explained/", "ELSS"), ("/blog/section-80c-80d-deductions/", "80C and 80D"), ("/blog/mutual-fund-taxation/", "Mutual fund tax"), ("/blog/nps-vs-ppf/", "NPS vs PPF"))),
  ]),
 ]),
 ("Credit", [
  ("Credit score", "/credit-score/", [
    ("Know your score", L(("/credit-score/#score-check", "Free credit health check"), ("/credit-score/", "Credit score guide"), ("/credit-score/cibil-score/", "CIBIL score"), ("/credit-score/experian-credit-score/", "Experian score"), ("/credit-score/equifax-credit-score/", "Equifax score"), ("/credit-score/crif-high-mark-score/", "CRIF High Mark score"), ("/credit-score/free-credit-report/", "Free credit report"))),
    ("Improve and fix", L(("/credit-score/improve-credit-score/", "How to increase your score"), ("/credit-score/cibil-score-check-by-pan/", "Checking your score with PAN"), ("/credit-score/cibil-score-for-personal-loan/", "Score needed for a personal loan"), ("/credit-score/cibil-dispute/", "Raise and resolve a CIBIL dispute"), ("/loans/personal-loan-low-cibil-score/", "Loans with a low score"))),
  ]),
  ("Credit cards", "/credit-cards/", [
    ("By type", L(("/credit-cards/lifetime-free-credit-cards/", "Lifetime free"), ("/credit-cards/cashback-credit-cards/", "Cashback"), ("/credit-cards/rewards-credit-cards/", "Rewards"), ("/credit-cards/travel-credit-cards/", "Travel"), ("/credit-cards/fuel-credit-cards/", "Fuel"), ("/credit-cards/shopping-credit-cards/", "Shopping"), ("/credit-cards/premium-credit-cards/", "Premium"), ("/credit-cards/rupay-upi-credit-cards/", "RuPay UPI"), ("/credit-cards/secured-credit-cards/", "Secured (against FD)"), ("/credit-cards/business-credit-cards/", "Business"))),
    ("By bank", L(("/credit-cards/issuer/hdfc-bank/", "HDFC Bank"), ("/credit-cards/issuer/sbi-card/", "SBI Card"), ("/credit-cards/issuer/icici-bank/", "ICICI Bank"), ("/credit-cards/issuer/axis-bank/", "Axis Bank"), ("/credit-cards/issuer/idfc-first-bank/", "IDFC FIRST Bank"), ("/credit-cards/issuer/american-express/", "American Express"))),
    ("Tools", L(("/credit-cards/", "All credit cards"), ("/credit-cards/compare/", "Compare cards side by side"), ("/loans/loan-on-credit-card/", "Loan on credit card"), ("/credit-score/", "Check your credit health"))),
  ]),
 ]),
 ("Calculators", [
  ("Calculators", "/calculators/", [
    ("Investment", L(("/calculators/sip-calculator/", "SIP calculator"), ("/calculators/step-up-sip-calculator/", "Step-up SIP"), ("/calculators/lumpsum-calculator/", "Lump sum"), ("/calculators/swp-calculator/", "SWP"), ("/calculators/fd-calculator/", "FD calculator"), ("/calculators/rd-calculator/", "RD calculator"))),
    ("Loans", L(("/calculators/emi-calculator/", "EMI calculator"), ("/calculators/home-loan-emi-calculator/", "Home loan EMI"), ("/calculators/personal-loan-emi-calculator/", "Personal loan EMI"), ("/calculators/gold-loan-calculator/", "Gold loan"), ("/calculators/flat-vs-reducing-rate-calculator/", "Flat vs reducing rate"), ("/calculators/apr-calculator/", "APR"), ("/calculators/loan-eligibility-calculator/", "Loan eligibility"), ("/loans/#prepay-calc", "Prepayment savings"), ("/loans/#bt-calc", "Balance transfer savings"), ("/bonds/#bond-calc", "Bond yield"))),
    ("Insurance", L(("/calculators/term-insurance-calculator/", "Term insurance cover"), ("/calculators/health-insurance-calculator/", "Health cover"), ("/calculators/car-insurance-calculator/", "Car insurance"), ("/calculators/bike-insurance-calculator/", "Bike insurance"), ("/calculators/idv-calculator/", "IDV calculator"))),
    ("Planning and tax", L(("/calculators/goal-planner/", "Goal planner"), ("/calculators/retirement-calculator/", "Retirement"), ("/calculators/children-education-planner/", "Child education"), ("/calculators/income-tax-calculator/", "Income tax"), ("/calculators/ppf-calculator/", "PPF"), ("/calculators/hra-calculator/", "HRA"), ("/calculators/gst-calculator/", "GST"), ("/calculators/salary-calculator/", "Salary (CTC to in-hand)"), ("/calculators/nps-calculator/", "NPS"), ("/calculators/", "All 58 calculators"), ("/blog/", "Blog and guides"))),
  ]),
 ]),
 ("Property", [
  ("Buy", "/property/search/?purpose=sell", [
    ("Apartments by city", L(("/property/sale/apartments-for-sale-in-mumbai/", "Flats in Mumbai"), ("/property/sale/apartments-for-sale-in-thane/", "Flats in Thane"), ("/property/sale/apartments-for-sale-in-navi-mumbai/", "Flats in Navi Mumbai"), ("/property/sale/apartments-for-sale-in-pune/", "Flats in Pune"), ("/property/sale/apartments-for-sale-in-ahilyanagar/", "Flats in Ahilyanagar"), ("/property/sale/apartments-for-sale-in-nashik/", "Flats in Nashik"), ("/property/sale/apartments-for-sale-in-bengaluru/", "Flats in Bengaluru"), ("/property/sale/apartments-for-sale-in-hyderabad/", "Flats in Hyderabad"))),
    ("Houses and villas", L(("/property/sale/villas-for-sale-in-mumbai/", "Villas in Mumbai"), ("/property/sale/villas-for-sale-in-thane/", "Villas in Thane"), ("/property/sale/villas-for-sale-in-navi-mumbai/", "Villas in Navi Mumbai"), ("/property/sale/villas-for-sale-in-pune/", "Villas in Pune"), ("/property/sale/villas-for-sale-in-ahilyanagar/", "Villas in Ahilyanagar"), ("/property/sale/villas-for-sale-in-nashik/", "Villas in Nashik"), ("/property/sale/villas-for-sale-in-bengaluru/", "Villas in Bengaluru"), ("/property/sale/villas-for-sale-in-hyderabad/", "Villas in Hyderabad"))),
    ("By budget", L(("/property/search/?purpose=sell&max=5000000", "Under ₹50 lakh"), ("/property/search/?purpose=sell&min=5000000&max=10000000", "₹50 lakh – ₹1 crore"), ("/property/search/?purpose=sell&min=10000000&max=20000000", "₹1 – 2 crore"), ("/property/search/?purpose=sell&min=20000000", "Above ₹2 crore"), ("/property/search/?purpose=sell&type=Plot+%2F+land", "Plots"), ("/property/requirement/", "Post your requirement"))),
  ]),
  ("Rent", "/property/search/?purpose=rent", [
    ("Flats for rent", L(("/property/rent/apartments-for-rent-in-mumbai/", "Rent in Mumbai"), ("/property/rent/apartments-for-rent-in-thane/", "Rent in Thane"), ("/property/rent/apartments-for-rent-in-navi-mumbai/", "Rent in Navi Mumbai"), ("/property/rent/apartments-for-rent-in-pune/", "Rent in Pune"), ("/property/rent/apartments-for-rent-in-ahilyanagar/", "Rent in Ahilyanagar"), ("/property/rent/apartments-for-rent-in-nashik/", "Rent in Nashik"), ("/property/rent/apartments-for-rent-in-bengaluru/", "Rent in Bengaluru"), ("/property/rent/apartments-for-rent-in-hyderabad/", "Rent in Hyderabad"))),
    ("By type", L(("/property/search/?purpose=rent&furnish=Furnished", "Furnished homes"), ("/property/search/?purpose=rent&bhk=1", "1 BHK for rent"), ("/property/search/?purpose=rent&bhk=2", "2 BHK for rent"), ("/property/search/?purpose=rent&type=Shop+%2F+showroom", "Shops"), ("/property/search/?purpose=rent&type=Office+space", "Offices"), ("/property/requirement/", "Post your requirement"))),
  ]),
  ("Sell", "/property/post/", [
    ("Owners", L(("/property/post/", "Post property free"), ("/property/manage/", "Find a tenant"), ("/property/rera-check/", "RERA check guide"))),
    ("Property for sale by city", L(("/property/sale/property-for-sale-in-mumbai/", "Property in Mumbai"), ("/property/sale/property-for-sale-in-thane/", "Property in Thane"), ("/property/sale/property-for-sale-in-navi-mumbai/", "Property in Navi Mumbai"), ("/property/sale/property-for-sale-in-pune/", "Property in Pune"), ("/property/sale/property-for-sale-in-ahilyanagar/", "Property in Ahilyanagar"), ("/property/sale/property-for-sale-in-nashik/", "Property in Nashik"), ("/property/sale/property-for-sale-in-bengaluru/", "Property in Bengaluru"), ("/property/sale/property-for-sale-in-hyderabad/", "Property in Hyderabad"))),
  ]),
  ("Manage", "/property/manage/", [
    ("Landlords", L(("/property/manage/", "Property management"), ("/property/manage/#mg-form", "Rent agreement help"), ("/property/manage/#mg-form", "Tenant verification"), ("/property/manage/#mg-form", "NRI property care"))),
    ("Protect", L(("/insurance/home-insurance/", "Home insurance"), ("/account/", "Track rent and documents"))),
  ]),
  ("Finance", "/property/finance/", [
    ("Home loans", L(("/loans/home-loan/", "Home loan"), ("/loans/check-eligibility/?type=home", "Home loan eligibility"), ("/loans/home-loan-balance-transfer/", "Balance transfer"), ("/loans/top-up-home-loan/", "Top-up loan"), ("/loans/nri-home-loan/", "NRI home loan"))),
    ("Other property loans", L(("/loans/loan-against-property/", "Loan against property"), ("/loans/plot-loan/", "Plot loan"), ("/loans/home-construction-loan/", "Construction loan"), ("/loans/home-renovation-loan/", "Renovation loan"))),
  ]),
  ("Interiors", "/property/interiors/", [
    ("Interiors", L(("/property/interiors/", "Interior cost estimator"), ("/property/interiors/#in-form", "Modular kitchen"), ("/property/interiors/#in-form", "Wardrobes"), ("/loans/home-renovation-loan/", "Renovation loan"))),
  ]),
  ("Tools", "/property/affordability-calculator/", [
    ("Calculators", L(("/property/affordability-calculator/", "Affordability"), ("/property/rent-vs-buy-calculator/", "Rent vs buy"), ("/calculators/emi-calculator/", "Home loan EMI"), ("/property/interiors/", "Interior cost"))),
    ("Guides", L(("/property/rera-check/", "RERA check guide"), ("/property/", "Property home"))),
  ]),
 ]),
]


def _cols(cols):
    return "".join(f'<div class="mega-col"><p class="mega-h">{h}</p>' + "".join(f'<a href="{u}">{t}</a>' for u, t in items) + "</div>" for h, items in cols)


def header_nav():
    out = []
    for label, panes in NAV:
        if label == "Property":  # property now lives on kakanihomes.com (linked in the footer)
            continue
        if len(panes) == 1:
            cols = panes[0][2]
            menu = f'<div class="dd-menu mega cols-{len(cols)}">{_cols(cols)}</div>'
        else:
            side = "".join(f'<a class="m2-tab{" is-on" if i == 0 else ""}" href="{u}" data-p="{i}">{n}<span aria-hidden="true">›</span></a>' for i, (n, u, _) in enumerate(panes))
            body = "".join(f'<div class="m2-pane{" is-on" if i == 0 else ""}" data-p="{i}"><p class="m2-mh">{n}</p><div class="m2-cols">{_cols(c)}</div></div>' for i, (n, _, c) in enumerate(panes))
            menu = f'<div class="dd-menu mega2"><div class="m2-side">{side}</div><div class="m2-body">{body}</div></div>'
        out.append(f'<div class="nav-dd mega-dd"><button class="nav-link dd-toggle" type="button" aria-expanded="false">{label} <span class="caret">▾</span></button>{menu}</div>')
    out.append('<a class="nav-link nav-plain nav-hot" href="/portfolio-review/">Portfolio Review</a>')
    import support
    out.append(f'<div class="nav-dd sp-dd"><button class="nav-link dd-toggle" type="button" aria-expanded="false">Support <span class="caret">▾</span></button>{support.menu()}</div>')
    return "\n          ".join(out)


def calculators_hub():
    card = lambda c, n, d: f'<a class="mini-card calc-card" href="/calculators/{B.CALC_SLUG[c]}/"><h3>{n}</h3><p>{d}</p></a>'
    groups = [("Investing and goals", [(c, n, B.CALC_INFO.get(c, "")) for c, n in B.CALCS if c in ("sip", "stepup", "lumpsum", "lumptarget", "goal", "education", "retire", "swp", "fd", "rd")] + [(k, n, d) for k, n, s_, gg, d in B.CALCS2 if gg == "Investing and goals"])]
    for g in ("Loans", "Loan costs", "Interest", "Tax and savings"):
        rows = [(k, n, d) for k, n, s_, gg, d in B.CALCS2 if gg == g]
        if g == "Loans": rows = [(c, n, B.CALC_INFO[c]) for c, n in B.CALCS if c in ("emi", "elig")] + rows
        if g == "Tax and savings": rows = [(c, n, B.CALC_INFO[c]) for c, n in B.CALCS if c == "tax"] + rows
        groups.append((g, rows))
    groups.append(("Insurance", [(c, n, B.CALC_INFO.get(c, "")) for c, n in B.CALCS if c in ("term", "health", "homeloanins", "idv", "car", "bike")]))
    cards = "".join(f'<h2 class="calc-group" id="{g.lower().replace(" ", "-")}">{g}</h2><div class="mini-grid">' + "".join(card(*r) for r in rows) + '</div>' for g, rows in groups)
    main = f'''    <main>
{M.hero("Calculators", "Financial calculators", "SIP, lump sum, goal, FD, EMI, loan eligibility, insurance and income tax calculators. Results are estimates based on your inputs and assumed rates, not promises of returns.", [("Calculators", None)], "#all", "See all calculators")}
      <section class="section" id="all"><div class="wrap">{cards}
        <p class="info-note" style="margin-top:1.5rem">Calculator outputs are illustrations. Assumed returns are not guaranteed, and tax results depend on your full situation.</p></div></section>
{B.disclaimer()}
    </main>'''
    B.write("calculators/index.html", B.page(f"58 Financial Calculators: EMI, Loans, SIP, FD, Tax | {B.SITE}", "Free EMI, home loan, personal loan, gold loan, APR, SIP, FD, PPF, EPF, HRA, GST and income tax calculators with clear assumptions.", main))
