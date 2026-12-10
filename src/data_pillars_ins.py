"""Insurance pillar guides. Facts checked 10 Dec 2026 (IRDAI health rules: PED waiting max 3 years, moratorium 5 years,
no upper entry age; motor four-layer structure from 15 Dec 2026 per IRDAI/CIR/MOT/10/2026; Section 80D -> Section 126 of the
Income-tax Act, 2025 from tax year 2026-27, old regime only). Kakani Financial Services is not an IRDAI-registered intermediary."""
from pillar import P

NOTE_INS = "Kakani Wealth is not an insurance agent, broker or web aggregator. We explain how insurance works and help you ask the right questions; you buy directly from an IRDAI-registered insurer or intermediary."
TAX_HEALTH = """
Under the **old tax regime**, health insurance premiums are deductible under Section 80D of the Income-tax Act, 1961. From tax year 2026-27 the same deduction sits in **Section 126 of the Income-tax Act, 2025**. The deduction is **not available under the new tax regime**, which is the default.
| Who the premium covers | Limit (old regime) |
| Self, spouse, dependent children (all below 60) | ₹25,000 |
| Self, spouse, children where the eldest insured is 60+ | ₹50,000 |
| Parents below 60 | ₹25,000 more |
| Parents 60+ | ₹50,000 more |
| Preventive health check-up | Up to ₹5,000, within the limits above |
- Pay by bank transfer, UPI or card. Only preventive check-ups can be paid in cash.
- For parents aged 60+ with no health policy, medical bills can be claimed within the ₹50,000 limit.
- GST on individual health insurance premiums has been nil since 22 September 2025.
> Choose a regime on the numbers, not on one deduction. A ₹25,000 deduction saves at most about ₹7,800 a year in tax.
"""

# =========================================================================================== HEALTH INSURANCE
P("insurance/health-insurance/index.html",
  title="Health Insurance in India 2026: Cover, Waiting Periods, Claims, Tax | Kakani Wealth",
  desc="Complete health insurance guide: how much cover you need, waiting periods under current IRDAI rules, cashless vs reimbursement claims, room rent limits and Section 80D.",
  h2="Health insurance explained: what it is and why it matters",
  facts=[("Pre-existing disease wait", "Maximum 3 years"), ("Moratorium", "5 years"), ("Entry age", "No upper limit (IRDAI)"), ("GST on premium", "Nil (individual policies)"), ("Tax benefit", "Old regime only (80D / Sec 126)")],
  related=[("Health insurance for parents", "/insurance/health-insurance-for-parents/"), ("Family floater", "/insurance/family-floater-health-insurance/"), ("Super top-up", "/insurance/super-top-up-health-insurance/"),
           ("Senior citizen cover", "/insurance/senior-citizen-health-insurance/"), ("Claim guide", "/insurance/insurance-claim-guide/"), ("Portability", "/insurance/health-insurance-portability/")],
  tabs=[
   ("Overview", """
Health insurance pays for hospital treatment so that one illness does not drain years of savings. A single heart procedure, cancer treatment or ICU stay of a week can cost several lakh rupees in a private hospital, and medical costs in India have been rising faster than general inflation.
A policy covers you up to a **sum insured** for a year. You pay a premium; when you are admitted to hospital, the insurer pays the hospital directly (cashless) or repays your bills (reimbursement), subject to the policy terms.
## Who needs it
- **Everyone**, including people with employer cover. Group cover ends when you leave the job or retire, often exactly when you need it most.
- **Parents above 55–60**: premiums rise with age, but so do health risks. A senior-citizen plan or a family floater that includes parents is worth comparing.
- **Self-employed people and business owners**, who have no group cover at all.
> Buy while you are healthy. Pre-existing conditions add waiting periods, loadings or exclusions, and a claim-free history builds bonuses.
"""),
   ("Types", """
| Type | What it is | Suits |
| Individual | One person, own sum insured | Single people, parents bought separately |
| Family floater | One sum insured shared by the family | Young families |
| Senior citizen plan | Designed for 60+, often with co-pay | Parents |
| Super top-up | Pays above a deductible, across the year | Raising cover cheaply |
| Critical illness | Lump sum on diagnosis of listed illnesses | Income loss during serious illness |
| Group health | Employer or association cover | Employees (add your own too) |
| Disease-specific | Cancer, diabetes, cardiac plans | Specific needs |
## Base plan + super top-up: the cost-efficient combination
A common structure is a ₹5–10 lakh base policy plus a ₹25–50 lakh super top-up with a deductible equal to the base cover. The top-up premium is usually far lower than a single large base policy, because it pays only after the deductible is crossed in a year. See [super top-up insurance](/insurance/super-top-up-health-insurance/).
"""),
   ("Coverage", """
## Usually covered
- In-patient hospitalisation (24 hours or more), including room, ICU, doctor fees, medicines, tests and surgery
- Day-care procedures that need less than 24 hours (cataract, chemotherapy, dialysis and many more)
- Pre-hospitalisation (often 30–60 days) and post-hospitalisation (often 60–180 days) expenses
- Ambulance charges, up to a limit
- AYUSH treatment (Ayurveda, Yoga, Unani, Siddha, Homeopathy) in recognised hospitals
- Organ donor expenses, domiciliary treatment, modern treatments (sub-limits may apply)
## Commonly excluded or limited
- Cosmetic treatment, obesity treatment (unless conditions are met), infertility in many plans
- Injuries from self-harm, substance abuse, adventure sports or war
- Non-medical items (gloves, toiletries) unless a consumables cover is added
- Treatment outside India, unless the plan has a global cover option
## Fine print that changes claim amounts
| Clause | What to look for |
| Room rent limit | 'Single private room' or no cap is best. A cap such as 1% of sum insured can cut the whole bill proportionately. |
| Co-payment | You pay a fixed share (say 10–20%) of every claim. Common in senior plans. |
| Disease sub-limits | Caps on cataract, knee replacement and similar. |
| Restoration | Refills the sum insured after it is used up in a year. |
| No-claim bonus | Cover rises after claim-free years, sometimes up to 100% or more. |
"""),
   ("Waiting periods", """
Waiting periods are the main reason claims get rejected in the first years. Under current IRDAI rules:
| Waiting period | Typical length |
| Initial (illness, not accidents) | 30 days |
| Specific diseases and procedures (hernia, cataract, joint replacement and so on) | Up to 3 years |
| Pre-existing diseases (diabetes, hypertension, thyroid and so on) | Maximum 3 years; many plans offer 1–2 years or buy-down riders |
| Maternity (if covered) | Often 2–4 years, depends on plan |
## The 5-year moratorium
After 5 continuous years of cover, the insurer **cannot reject a claim for non-disclosure or misrepresentation** of a pre-existing condition, except in proven fraud. Continuous cover includes years carried over when you [port](/insurance/health-insurance-portability/) to another insurer.
> Always disclose existing conditions and medicines honestly in the proposal form. Non-disclosure is the most avoidable reason for rejection.
"""),
   ("How much cover", """
There is no single right number, but these benchmarks help:
| Situation | Starting point |
| Single person, tier-2 city (e.g. Ahilyanagar, Nashik) | ₹10 lakh |
| Family of four, tier-2 city | ₹15–25 lakh floater |
| Family in a metro, or treatment likely in Pune / Mumbai | ₹25–50 lakh |
| Parents 60+ | ₹10–15 lakh each, or base + super top-up |
Think about where you would be treated for something serious. Many families in smaller cities travel to Pune or Mumbai for complex surgery, where costs are higher. Check that the insurer's cashless network includes hospitals in both your city and the nearest metro.
## Ways to get high cover without a high premium
1. Take a moderate base plan with a single-room-no-cap clause.
2. Add a super top-up with the deductible equal to the base cover.
3. Keep the employer cover as an extra layer, not the main one.
"""),
   ("Premium", """
Premium depends on:
- **Age** of the eldest member (the biggest factor in floaters)
- **Sum insured** and add-ons such as room upgrade, consumables, restoration
- **City zone**: many insurers price metro cities higher
- **Health and lifestyle**: pre-existing conditions, smoking, BMI
- **Deductible or co-pay** chosen, which lowers the premium
- **Policy term**: 2- or 3-year policies sometimes carry a discount
> Insurers can revise premiums for a product only with IRDAI approval, and renewal cannot be refused because you made claims. Lifelong renewability is standard.
"""),
   ("Claims", """
## Cashless claim (network hospital)
1. Show your health card at the hospital's insurance (TPA) desk.
2. Planned admission: send pre-authorisation 2–3 days before. Emergency: within 24 hours of admission.
3. The insurer approves an amount; the hospital updates it during the stay.
4. At discharge, you pay only for items not covered (non-medical items, co-pay, deductions).
## Reimbursement claim (any hospital)
1. Inform the insurer as soon as possible.
2. Pay the hospital and keep original bills, prescriptions, reports and the discharge summary.
3. Submit the claim form within the time limit (often 15–30 days from discharge).
4. Track the claim; answer document queries quickly.
## If a claim is rejected
Ask for the reason in writing. Escalate to the insurer's grievance officer, then to the **Bima Bharosa** portal or the **Insurance Ombudsman**. See our [claim guide](/insurance/insurance-claim-guide/) and [ombudsman guide](/insurance/insurance-ombudsman-grievance/).
"""),
   ("Tax benefits", TAX_HEALTH),
   ("How to choose", """
Use this checklist when comparing plans:
1. **Claim settlement record**: check the insurer's incurred claim ratio and complaints data in IRDAI's annual report or on the insurer's public disclosures.
2. **Network hospitals** near you and in the metro you would travel to.
3. **Room rent**: prefer no cap or 'single private room'.
4. **No co-pay** if you are under 60.
5. **Pre-existing disease waiting** of 1–2 years if you have conditions.
6. **Restoration** and **no-claim bonus** terms.
7. **Sub-limits** on common surgeries.
8. Read the **Customer Information Sheet**: IRDAI requires insurers to give a one-page summary of cover, exclusions and waiting periods.
> """ + NOTE_INS + """
"""),
  ],
  faqs=[("Is employer health cover enough?", "Usually not on its own. It ends when you change jobs or retire, the sum insured is often ₹3–5 lakh, and you lose waiting-period credit. Keep a personal policy alongside it."),
        ("What is the maximum waiting period for pre-existing diseases?", "Under current IRDAI rules, insurers can apply a waiting period of at most 3 years for pre-existing diseases. Many plans offer shorter periods or a buy-down option."),
        ("Can a 70-year-old buy health insurance?", "Yes. IRDAI has removed the upper entry-age reference, and insurers must offer products for all age groups. Expect co-pay, medical tests and higher premiums."),
        ("What is the moratorium period?", "After 5 years of continuous cover, an insurer cannot reject a claim on grounds of non-disclosure or misrepresentation, except for fraud."),
        ("Is there GST on health insurance?", "Individual health insurance premiums have been exempt from GST since 22 September 2025."),
        ("Can I claim 80D under the new tax regime?", "No. The health insurance deduction (Section 80D, now Section 126 of the Income-tax Act, 2025) is available only under the old regime."),
        ("Cashless or reimbursement: which is better?", "Cashless is more convenient because the insurer pays the hospital directly. Reimbursement works at any hospital but you pay first and claim later."),
        ("Does Kakani Wealth sell health insurance?", "No. We are not an IRDAI-registered intermediary. We explain how policies work and help you compare; you buy directly from an insurer or a licensed intermediary.")])

# =========================================================================================== TERM INSURANCE
P("insurance/term-insurance/index.html",
  title="Term Insurance Guide 2026: How Much Cover, Riders, Claims, Tax | Kakani Wealth",
  desc="Term insurance explained: how much life cover you need, how premiums are set, riders worth adding, claim settlement, MWP Act and tax rules. Information only.",
  h2="Term insurance explained: pure life cover at the lowest cost",
  facts=[("What it pays", "Sum assured on death during the term"), ("Typical cover", "10–15× annual income + loans"), ("Payout to nominee", "Tax-free"), ("GST on premium", "Nil (individual policies)"), ("Free-look period", "At least 15 days (30 for distance sales)")],
  related=[("₹1 crore term plan", "/insurance/1-crore-term-insurance/"), ("Term for women", "/insurance/term-insurance-for-women/"), ("Self-employed", "/insurance/term-insurance-self-employed/"),
           ("Riders", "/insurance/term-insurance-riders/"), ("Return of premium", "/insurance/return-of-premium-term-insurance/"), ("Term claims", "/insurance/term-insurance-claim/")],
  tabs=[
   ("Overview", """
Term insurance is the simplest form of life insurance. You pay a premium for a fixed term, say until age 60 or 65. If you die during the term, your nominee receives the **sum assured**. If you survive, nothing is paid (unless you chose a return-of-premium variant).
Because there is no savings element, term insurance gives the **largest cover for the smallest premium**. A healthy 30-year-old non-smoker can usually get ₹1 crore of cover for a small fraction of what an endowment or money-back plan with the same cover would cost.
## Who needs it
- Anyone whose income supports others: spouse, children, parents
- Anyone with loans (home loan, business loan, personal guarantees)
- Homemakers too, where insurers allow it, because replacing their work costs money
## Who may not
- Single people with no dependants and no debts
- Retirees whose family is financially independent
"""),
   ("How much cover", """
## Quick rule
**Cover = 10 to 15 times annual income + all outstanding loans + big goals not yet funded − investments already set aside.**
## Needs-based method (better)
1. Annual household expenses your income pays for × years until the youngest child is independent.
2. Add outstanding loans.
3. Add goals: children's higher education, a daughter's or son's wedding fund, parents' care.
4. Subtract existing investments and other life cover.
| Annual income | Loans | Suggested cover (illustrative) |
| ₹6 lakh | None | ₹75 lakh – ₹1 crore |
| ₹10 lakh | ₹30 lakh home loan | ₹1.5 – 2 crore |
| ₹20 lakh | ₹60 lakh home loan | ₹3 – 4 crore |
> Review cover every few years and after marriage, a child or a new loan. Some plans let you increase cover at life stages without fresh medicals.
"""),
   ("Premium factors", """
- **Age**: premiums are fixed for the whole term at the rate when you buy, so buying at 28 instead of 38 can cut the premium sharply.
- **Smoking and tobacco**: smokers can pay much more. Declare it honestly; non-disclosure risks the claim.
- **Health**: BMI, blood pressure, diabetes, family history.
- **Policy term** and **sum assured**.
- **Income and occupation**: cover is linked to income; risky jobs cost more.
- **Payment mode**: regular pay, limited pay (e.g. pay for 10 years, covered for 40) or single pay.
## Payout options
| Option | How the nominee receives money |
| Lump sum | Full amount at once |
| Monthly income | Spread over years |
| Lump sum + income | Part now, part monthly |
| Increasing income | Monthly payouts rising each year |
"""),
   ("Riders", """
Riders are optional add-ons. Add only those that fill a real gap.
| Rider | What it does | Worth considering if |
| Accidental death benefit | Extra sum on accidental death | Long road commutes, field jobs |
| Critical illness | Lump sum on diagnosis of listed illnesses | No separate CI policy |
| Waiver of premium | Future premiums waived on disability or CI | Almost always useful and cheap |
| Accidental disability | Payout on permanent disability | Self-employed, manual work |
| Terminal illness | Advance payout on terminal diagnosis | Often built in |
See [term insurance riders](/insurance/term-insurance-riders/) for details.
"""),
   ("Claims", """
## How a death claim works
1. The nominee informs the insurer (online, branch, or through the agent or intermediary).
2. Submit the claim form, death certificate, policy document, nominee's ID and bank details, and medical or police records where relevant.
3. Insurers must settle straightforward claims promptly; claims needing investigation take longer.
## Protect the payout
- Keep nominee details current and tell your family where the policy is kept.
- Consider the **Married Women's Property (MWP) Act** option, which places the payout in trust for your spouse and children so creditors cannot claim it.
- Disclose everything honestly: health, smoking, other policies, income. Claims in the first years are investigated more closely.
- Check the insurer's **claim settlement ratio** and the amount-wise settlement figure in IRDAI's annual report and the insurer's public disclosures.
"""),
   ("Tax", """
- **Premium**: deductible under Section 80C of the Income-tax Act, 1961 within the ₹1.5 lakh limit, under the **old regime only**. The Income-tax Act, 2025 carries a corresponding deduction from tax year 2026-27.
- **Death benefit**: fully exempt for the nominee.
- **Return-of-premium or exit payouts**: generally exempt if the policy meets the life insurance exemption conditions (premium within the prescribed share of sum assured and the aggregate-premium limits for policies issued after 1 April 2023).
- GST on individual life insurance premiums has been nil since 22 September 2025.
"""),
   ("How to choose", """
1. Decide cover with the needs method, not by what feels affordable.
2. Choose a term until your planned retirement age, or until your children are independent.
3. Compare insurers on claim settlement ratio, amount settled and complaints.
4. Prefer online or direct plans for the lowest premium; buying through a licensed intermediary is fine if you value help at claim time.
5. Add waiver of premium; add accidental and critical illness riders if they fill gaps.
6. Complete medicals honestly, even if optional.
7. Use the **free-look period** to read the policy and cancel if it is not what you understood.
> """ + NOTE_INS + """
"""),
  ],
  faqs=[("Is term insurance a waste if I survive?", "No more than home insurance is a waste if your house doesn't burn. It buys a large guarantee for your family at a low cost. If you want money back, compare a zero-cost or return-of-premium plan against plain term plus investing the difference."),
        ("Can I have more than one term plan?", "Yes. Many people hold two plans from different insurers. Disclose existing cover in each proposal; total cover must be justified by income."),
        ("Is GST charged on term insurance?", "Individual life insurance premiums, including term plans, have been exempt from GST since 22 September 2025."),
        ("What happens if I stop paying premiums?", "After the grace period (usually 30 days for yearly payments), the policy lapses and cover stops. Most insurers allow revival within a set period with fresh health checks."),
        ("Can NRIs buy term insurance in India?", "Yes, many Indian insurers cover NRIs, often with video medicals. See our NRI term insurance page."),
        ("Does Kakani Wealth sell term insurance?", "No. We are not an IRDAI-registered intermediary. We explain how term plans work and what to compare; you buy directly from an insurer or licensed intermediary.")])

# =========================================================================================== CAR INSURANCE
MOTOR_4 = """
From **15 December 2026**, every private car and two-wheeler policy issued in India must follow IRDAI's **four-layer structure** with standard wordings (IRDAI circular IRDAI/CIR/MOT/10/2026 of 2 November 2026):
| Section | Cover | Status |
| I | Liability to third parties (injury, death, property damage) | Compulsory under the Motor Vehicles Act |
| II | Legal liability to occupants (car) or pillion rider (two-wheeler) | Optional |
| III | Personal accident cover: owner-driver, plus optional cover for occupants, pillion or other drivers | Owner-driver PA compulsory unless you already hold eligible PA cover; others optional |
| IV | Own damage to your vehicle (accident, fire, theft, natural calamities) | Optional |
Insurers must show the premium for each section separately and give you an option form and a Customer Information Sheet. Existing policies do not need to be cancelled; you can add the optional covers at renewal.
"""

P("insurance/car-insurance/index.html",
  title="Car Insurance Guide 2026: New 4-Layer Policy, IDV, Add-ons, Claims | Kakani Wealth",
  desc="Car insurance explained with IRDAI's four-layer policy from 15 Dec 2026: third-party vs own damage, IDV, NCB, add-ons such as zero depreciation, and how claims work.",
  h2="Car insurance explained: what's compulsory and what protects your car",
  facts=[("Compulsory", "Third-party + owner-driver PA"), ("New structure", "4 sections from 15 Dec 2026"), ("No-claim bonus", "20% up to 50%"), ("Driving uninsured", "Fine and possible jail under MV Act")],
  related=[("Third-party car insurance", "/insurance/third-party-car-insurance/"), ("Comprehensive cover", "/insurance/comprehensive-car-insurance/"), ("Zero depreciation", "/insurance/zero-depreciation-car-insurance/"),
           ("Add-ons", "/insurance/car-insurance-add-ons/"), ("No-claim bonus", "/insurance/no-claim-bonus/"), ("EV insurance", "/insurance/electric-vehicle-insurance/")],
  tabs=[
   ("Overview", """
Car insurance does two jobs. **Third-party cover** pays for injury, death or property damage you cause to others; it is compulsory and has no upper limit for death or injury claims, which are decided by the Motor Accident Claims Tribunal. **Own-damage cover** pays to repair or replace your own car after an accident, fire, theft, flood or other insured event.
A **comprehensive** policy combines both. A **third-party only** policy is cheaper but pays nothing for your own car.
## Who should buy comprehensive cover
- Cars less than 7–8 years old, or with an outstanding car loan (lenders usually insist)
- Cars parked on the street or in flood-prone areas
- Anyone who could not comfortably pay a large repair bill
"""),
   ("New 4-layer policy", MOTOR_4),
   ("IDV and premium", """
## Insured Declared Value (IDV)
IDV is the maximum the insurer pays if the car is stolen or written off. It is the showroom price minus depreciation by age:
| Car age | Typical depreciation for IDV |
| Up to 6 months | 5% |
| 6 months – 1 year | 15% |
| 1 – 2 years | 20% |
| 2 – 3 years | 30% |
| 3 – 4 years | 40% |
| 4 – 5 years | 50% |
| Over 5 years | Agreed between you and the insurer |
A low IDV lowers the premium but also lowers what you get on total loss. Keep IDV close to the car's real market value.
## What sets the premium
- Third-party premium: notified rates by engine capacity (lower for EVs)
- Own-damage premium: IDV, city, car model, age, add-ons, voluntary deductible
- **No-claim bonus (NCB)**: discount on own-damage premium after claim-free years: 20%, 25%, 35%, 45%, then 50% after five years. NCB belongs to you, not the car, and can be transferred to a new car.
"""),
   ("Add-ons", """
| Add-on | What it does | Worth it when |
| Zero depreciation | Pays parts without deducting depreciation | Cars under 5 years, expensive parts |
| Engine protection | Covers engine damage from water ingress or oil leak | Flood-prone areas |
| Return to invoice | Pays invoice value on theft or total loss | New cars |
| NCB protection | Keeps your NCB after a claim | High NCB built up |
| Roadside assistance | Towing, flat tyre, battery, fuel | Highway travel |
| Consumables | Oil, nuts, bolts, coolant | Frequent claims |
| Key replacement | Lost or stolen keys | Smart keys |
| Tyre protection | Tyre damage not from an accident | Poor roads |
See [car insurance add-ons](/insurance/car-insurance-add-ons/) and [zero depreciation](/insurance/zero-depreciation-car-insurance/).
"""),
   ("Claims", """
## Own-damage claim
1. Inform the insurer immediately (app, helpline or email); note the claim number.
2. For theft, injury or third-party damage, file an FIR.
3. Take photos; do not move the car if it is unsafe or if the insurer asks for a spot survey.
4. Take the car to a network garage for **cashless** repair, or any garage for **reimbursement**.
5. The surveyor inspects and approves; you pay the deductible, depreciation (if no zero-dep cover) and non-covered items.
## Third-party claim
The injured party files a claim before the Motor Accident Claims Tribunal; your insurer defends and pays the award. Inform your insurer and police promptly and share the FIR and court papers.
## Common reasons for rejection
- Driving without a valid licence, or under the influence
- Car used commercially when insured as private
- Late intimation, or unreported modifications (CNG kits, alloys)
"""),
   ("How to choose", """
1. Buy comprehensive cover for newer cars; consider third-party only for very old, low-value cars.
2. Set IDV close to market value.
3. Pick add-ons for real risks: zero-dep for new cars, engine protection in flood areas.
4. Check the cashless garage network in your city.
5. Renew **before expiry**: a lapse of more than 90 days resets your NCB to zero, and a lapsed policy needs inspection.
6. Read the section-wise premium and the Customer Information Sheet under the new four-layer format.
> """ + NOTE_INS + """
"""),
  ],
  faqs=[("What changes in car insurance from 15 December 2026?", "Policies follow a four-section format: third-party liability, liability to occupants, personal accident and own damage, each with its own premium. Third-party and owner-driver PA stay compulsory; the others are optional."),
        ("Is third-party car insurance enough?", "It is the legal minimum, but it pays nothing for your own car. For newer or financed cars, comprehensive cover is usually sensible."),
        ("What is IDV?", "Insured Declared Value is the maximum payout if the car is stolen or totally damaged, roughly the current market value."),
        ("Can I transfer my NCB to a new car?", "Yes. NCB belongs to the owner. Get an NCB certificate or retention letter when you sell the old car."),
        ("What happens if my policy lapses?", "Driving without third-party cover is an offence. If the lapse exceeds 90 days, the NCB is lost and the car may need inspection before a new policy.")])

# =========================================================================================== TWO-WHEELER
P("insurance/two-wheeler-insurance/index.html",
  title="Bike Insurance Guide 2026: Third-Party, Comprehensive, 4-Layer Rules | Kakani Wealth",
  desc="Two-wheeler insurance explained: compulsory third-party cover, own damage, pillion cover under the new four-layer policy from 15 Dec 2026, IDV, NCB and claims.",
  h2="Two-wheeler insurance explained",
  facts=[("Compulsory", "Third-party + owner-driver PA"), ("New option", "Pillion rider liability (Section II)"), ("New bikes", "Long-term third-party cover"), ("NCB", "20% up to 50%")],
  related=[("Third-party bike insurance", "/insurance/third-party-bike-insurance/"), ("Car insurance", "/insurance/car-insurance/"), ("EV insurance", "/insurance/electric-vehicle-insurance/"),
           ("No-claim bonus", "/insurance/no-claim-bonus/"), ("Personal accident", "/insurance/personal-accident-insurance/")],
  tabs=[
   ("Overview", """
India has more two-wheelers than any other vehicle type, and they are involved in a large share of road accidents. Insurance protects you against the cost of injuring others (third-party, compulsory) and of repairing or losing your own bike (own damage, optional).
Riding without valid third-party insurance is an offence under the Motor Vehicles Act and can lead to a fine, and to personal liability for any compensation a tribunal awards.
"""),
   ("New 4-layer policy", MOTOR_4 + """
For two-wheelers, Section II covers **legal liability to the pillion rider**, a gap many riders did not know existed in older policies.
"""),
   ("Cover types", """
| Policy | Third-party | Own damage | Suits |
| Third-party only | Yes | No | Old, low-value bikes |
| Comprehensive | Yes | Yes | Most bikes under 5–6 years |
| Standalone own damage | No (buy TP separately) | Yes | Bikes with a running long-term TP policy |
New two-wheelers are sold with multi-year third-party cover; own damage can be annual. Check both expiry dates in your documents.
## Useful add-ons
- **Zero depreciation**: full value of replaced parts for newer bikes
- **Roadside assistance**: towing, puncture, battery
- **Engine protection**: for flood-prone areas
- **Pillion personal accident**: if you regularly carry a passenger
"""),
   ("Claims", """
1. Inform the insurer immediately and note the claim number.
2. File an FIR for theft, injury or third-party damage.
3. Photograph the bike and the spot.
4. Repair at a network garage (cashless) or any garage (reimbursement) after the survey.
5. For theft, insurers usually wait for a police non-traceable report before paying IDV.
> Keep your licence, RC and PUC valid. An expired licence or drunk riding can lead to rejection of the own-damage claim.
"""),
   ("How to choose", """
1. Check whether your long-term third-party cover is still running before buying a full policy.
2. Keep IDV close to real value.
3. Add zero-dep for bikes under 3–5 years; skip expensive add-ons on old bikes.
4. Renew before expiry to keep NCB.
5. Under the new format, decide on pillion liability and pillion PA if you often ride with a passenger.
> """ + NOTE_INS + """
"""),
  ],
  faqs=[("Is pillion cover compulsory?", "No. Under the four-layer policy from 15 December 2026, liability to the pillion rider (Section II) and pillion personal accident cover are optional. Third-party liability and owner-driver PA are compulsory."),
        ("Do I need to renew third-party cover every year?", "New two-wheelers come with long-term third-party cover. After it ends, renewal can be annual or multi-year."),
        ("What is the cheapest way to insure an old bike?", "Third-party only cover is the legal minimum. If the bike's value is low, own-damage cover may not be worth it."),
        ("Can I transfer bike insurance when I sell?", "The policy is transferred to the buyer within 14 days of sale; NCB stays with you and can be used on your next vehicle.")])

# =========================================================================================== TRAVEL
P("insurance/travel-insurance/index.html",
  title="Travel Insurance Guide 2026: International, Schengen, Students, Claims | Kakani Wealth",
  desc="Travel insurance explained: medical cover abroad, trip cancellation, baggage, Schengen visa requirements, pre-existing conditions and how to claim. Information only.",
  h2="Travel insurance explained",
  facts=[("Main risk covered", "Medical emergencies abroad"), ("Schengen visa", "Minimum €30,000 medical cover"), ("Also covers", "Cancellation, baggage, passport loss"), ("Buy", "Before leaving India")],
  related=[("International travel", "/insurance/international-travel-insurance/"), ("Schengen", "/insurance/schengen-travel-insurance/"), ("Health insurance", "/insurance/health-insurance/"), ("Travel loan", "/loans/travel-loan/")],
  tabs=[
   ("Overview", """
A short hospital stay in the US, Europe or Singapore can cost lakhs of rupees, and Indian health policies usually don't cover treatment abroad. Travel insurance pays for medical emergencies outside India and for trip problems such as cancellation, delayed or lost baggage, lost passport and personal liability.
Some countries require it: Schengen visas need travel medical insurance of at least €30,000 valid across the Schengen area for the whole stay.
"""),
   ("Types", """
| Type | Suits |
| Single trip | One holiday or business trip |
| Multi-trip annual | Frequent travellers (each trip capped at 30–90 days) |
| Student | Long courses abroad; check university requirements |
| Senior citizen | Travellers 60+; check pre-existing conditions cover |
| Family | Parents and children on one policy |
| Domestic | Trips within India (limited benefits) |
"""),
   ("Coverage", """
| Usually covered | Watch out for |
| Emergency hospitalisation and evacuation | Pre-existing conditions (often only life-threatening emergencies) |
| Trip cancellation or interruption for covered reasons | Adventure sports unless added |
| Baggage loss or delay | Alcohol-related incidents |
| Passport loss | Deductibles per claim |
| Personal liability | Countries under sanctions or travel advisories |
> Choose medical cover in US dollars or euros high enough for your destination: USD 100,000+ for the US and Canada is common; €30,000 is the Schengen minimum.
"""),
   ("Claims", """
1. In a medical emergency, call the insurer's 24×7 assistance number first; they arrange cashless treatment in network hospitals.
2. For baggage loss, get a Property Irregularity Report from the airline at the airport.
3. For theft or passport loss, file a police report locally.
4. Keep all bills, boarding passes and reports; file within the time limit after returning.
"""),
   ("How to choose", """
1. Check the visa or university requirement first.
2. Pick medical cover suited to the destination's costs.
3. Read the pre-existing condition clause carefully, especially for parents.
4. Buy before departure; most policies cannot be bought after leaving India.
5. Keep the policy and helpline number offline on your phone.
> """ + NOTE_INS + """
"""),
  ],
  faqs=[("Does my Indian health insurance cover treatment abroad?", "Usually not, unless the policy has a global or international treatment option. Travel insurance fills this gap."),
        ("Is travel insurance compulsory for Schengen visas?", "Yes. Schengen visa applicants need travel medical insurance with at least €30,000 cover, valid in all Schengen countries for the whole stay."),
        ("Are pre-existing diseases covered?", "Many policies cover only life-threatening emergencies arising from pre-existing conditions. Read the clause or choose a plan that covers them explicitly.")])

# =========================================================================================== LIFE INSURANCE
P("insurance/life-insurance/index.html",
  title="Life Insurance in India 2026: Term vs Endowment vs ULIP, Tax Rules | Kakani Wealth",
  desc="Life insurance types compared: term, endowment, money-back, whole life, ULIP and pension plans. Returns, costs, surrender rules and tax under Section 10(10D).",
  h2="Life insurance explained: protection first, investment second",
  facts=[("Cheapest protection", "Term insurance"), ("Savings plans", "Endowment, money-back, ULIP"), ("Death benefit", "Tax-free"), ("Maturity tax", "Exempt only within premium limits")],
  related=[("Term insurance", "/insurance/term-insurance/"), ("ULIP plans", "/insurance/ulip-plans/"), ("Endowment plans", "/insurance/endowment-plans/"), ("Guaranteed return plans", "/insurance/guaranteed-return-plans/"),
           ("Pension plans", "/insurance/pension-plans/"), ("LIC policies", "/insurance/lic-policies/")],
  tabs=[
   ("Overview", """
Life insurance pays money to your family when you die. Some plans also pay at maturity if you survive. The key question is **how much protection** you get for each rupee of premium.
## Types at a glance
| Type | Protection | Maturity benefit | Typical cost for ₹1 crore cover |
| Term | High | None (or premium back in ROP plans) | Lowest |
| Endowment / guaranteed savings | Low (often 10× premium) | Yes, guaranteed or bonus-linked | Very high |
| Money-back | Low | Periodic payouts | Very high |
| Whole life | Moderate | To age 99/100 | High |
| ULIP | Low to moderate | Market-linked fund value | High |
| Pension / annuity | Low | Income for life | Depends on purchase |
"""),
   ("Term vs savings plans", """
Traditional savings plans combine insurance and investment. They are easy to understand and disciplined, but the cover is usually small and the internal return is often modest, frequently in the range of a bank FD or below, after accounting for the cost of cover.
## Buy term + invest the rest (BTID)
Many households are better served by a large term plan plus separate investments (PPF, mutual funds, FDs), which keeps protection high and costs visible.
## When a savings plan can make sense
- You value a guaranteed, fixed payout on a known date and accept lower returns
- You have already used PPF, EPF and other safe options and want tax-free maturity within limits
- Estate planning needs, such as whole life cover for heirs
> Ask for the **benefit illustration** and calculate the IRR (internal rate of return). Compare it with the post-tax return on a PPF or FD.
"""),
   ("ULIPs", """
ULIPs (Unit Linked Insurance Plans) invest your premium in equity, debt or balanced funds after deducting charges for cover, administration and fund management.
- 5-year lock-in
- Free fund switches between options
- Charges are front-loaded in many plans; compare with a direct mutual fund plus term plan
- Maturity is tax-free only if the aggregate annual premium across ULIPs issued after 1 February 2021 is within ₹2.5 lakh and other conditions are met
See [ULIP plans](/insurance/ulip-plans/).
"""),
   ("Tax rules", """
- **Premium**: Section 80C deduction (old regime only) within ₹1.5 lakh; the Income-tax Act, 2025 carries a corresponding deduction from tax year 2026-27.
- **Death benefit**: always exempt.
- **Maturity**: exempt under Section 10(10D) of the 1961 Act (and the corresponding provision of the 2025 Act) only if:
- premium in any year is within the prescribed share of the sum assured (10% for most policies issued after 1 April 2012)
- for non-ULIP policies issued on or after 1 April 2023, total annual premium across such policies does not exceed ₹5 lakh
- for ULIPs issued on or after 1 February 2021, total annual premium does not exceed ₹2.5 lakh
- Otherwise the gain is taxable.
"""),
   ("Surrender and lapse", """
- Most savings plans acquire a surrender value only after premiums for 1–2 years; IRDAI has set minimum surrender value rules, but early surrender can still lose a large part of what you paid.
- If you stop paying, a savings policy may become **paid-up** with reduced cover and maturity.
- Before surrendering, compare: surrender value now vs paid-up value at maturity vs continuing.
- Never surrender an existing policy before a replacement is issued.
"""),
   ("How to choose", """
1. Start with term insurance sized to your needs.
2. Only then consider a savings plan, and compute its IRR from the benefit illustration.
3. Check costs, lock-ins and surrender terms in writing.
4. Avoid buying insurance mainly to save tax; the regime you choose may remove the benefit.
> """ + NOTE_INS + """
"""),
  ],
  faqs=[("Which is better: term or endowment?", "For protection, term is far cheaper per rupee of cover. Endowment plans suit people who specifically want a guaranteed lump sum and accept lower returns."),
        ("Is the maturity amount of life insurance tax-free?", "Only if the policy meets the conditions: premium within the prescribed share of the sum assured, and aggregate premium limits of ₹5 lakh (non-ULIP, issued from 1 April 2023) or ₹2.5 lakh (ULIP, from 1 February 2021)."),
        ("Can I surrender a policy early?", "Yes, but early surrender often returns much less than the premiums paid. Compare the surrender value with the paid-up value first.")])

# =========================================================================================== SENIOR CITIZEN HEALTH
P("insurance/senior-citizen-health-insurance/index.html",
  title="Senior Citizen Health Insurance 2026: Parents 60+, Co-pay, PED, 80D | Kakani Wealth",
  desc="Health insurance for parents and seniors: no upper entry age under IRDAI rules, co-pay, pre-existing disease waiting, medical tests, premiums and the ₹50,000 tax deduction.",
  h2="Health insurance for senior citizens and parents",
  facts=[("Entry age", "No upper limit"), ("PED waiting", "Up to 3 years"), ("Co-pay", "Often 10–30%"), ("Tax (old regime)", "Up to ₹50,000 for parents 60+")],
  related=[("Health insurance for parents", "/insurance/health-insurance-for-parents/"), ("Pre-existing disease cover", "/insurance/pre-existing-disease-health-insurance/"), ("Super top-up", "/insurance/super-top-up-health-insurance/"),
           ("Health insurance", "/insurance/health-insurance/"), ("Senior citizen FDs", "/fixed-deposits/senior-citizen-fd/")],
  tabs=[
   ("Overview", """
Hospital visits rise sharply after 60, and so do bills. Yet many parents have no cover after retirement because the employer policy ended or because insurers once refused older applicants.
Under current IRDAI rules, there is **no upper entry-age reference** and insurers must offer products to all age groups. Senior citizens can buy new cover, though premiums, medical tests and co-pay are higher.
"""),
   ("What to check", """
| Feature | Why it matters | Better |
| Co-payment | You pay a share of every claim | 0–10%, or voluntary co-pay only to cut premium |
| Pre-existing disease waiting | Diabetes, BP, heart conditions | 1–2 years, or buy-down option |
| Room rent | Caps reduce the whole claim | Single private room |
| Disease sub-limits | Cataract, knee replacement | High or none |
| Pre-policy medical tests | Some plans need tests above 55–60 | Plans that pay for tests |
| Day-care and domiciliary | Many senior treatments are day-care | Wide list |
| Renewal | Lifelong renewability | Standard under IRDAI rules |
"""),
   ("Options", """
1. **Dedicated senior citizen plan**: built for 60+, often with co-pay.
2. **Individual comprehensive plan**: may cost more but with fewer limits.
3. **Add parents to a family floater**: the eldest member's age drives the premium for everyone; often a separate parents' policy is cheaper overall.
4. **Base + super top-up**: keeps premiums manageable as cover needs rise.
5. **Porting an existing policy** to a better insurer keeps waiting-period credit.
"""),
   ("Tax", TAX_HEALTH),
   ("Claims tips", """
- Keep all prescriptions and test reports since the policy start; claims for chronic conditions are checked against history.
- Use network hospitals for cashless treatment.
- Note the co-pay before admission so there is no surprise at discharge.
- For a rejection, escalate to the insurer's grievance cell, then Bima Bharosa or the Insurance Ombudsman.
> """ + NOTE_INS + """
"""),
  ],
  faqs=[("Can I buy health insurance for my 75-year-old father?", "Yes. Insurers must offer products for all ages. Expect medical tests, co-pay and higher premiums; compare senior-specific and individual plans."),
        ("Is co-payment compulsory for seniors?", "Many senior plans include co-pay, but some don't. A plan without co-pay costs more."),
        ("How much tax can I save by paying my parents' premium?", "Under the old regime, up to ₹50,000 a year if a parent is 60+, in addition to your own family's limit. Not available under the new regime.")])

# =========================================================================================== FAMILY FLOATER
P("insurance/family-floater-health-insurance/index.html",
  title="Family Floater Health Insurance 2026: How It Works, Cover, Premium | Kakani Wealth",
  desc="Family floater health insurance explained: one sum insured for the family, how much cover, when to keep parents separate, restoration, maternity and newborn cover.",
  h2="Family floater health insurance explained",
  facts=[("Sum insured", "Shared by all members"), ("Premium driven by", "Age of eldest member"), ("Typical cover", "₹15–25 lakh for a family of four"), ("Tax (old regime)", "₹25,000 self & family")],
  related=[("Health insurance", "/insurance/health-insurance/"), ("Maternity cover", "/insurance/maternity-health-insurance/"), ("Super top-up", "/insurance/super-top-up-health-insurance/"),
           ("Parents' cover", "/insurance/health-insurance-for-parents/")],
  tabs=[
   ("Overview", """
A family floater covers you, your spouse and children (sometimes parents) under **one sum insured** that anyone can use in the year. It is usually cheaper than separate individual policies with the same total cover, because it is unlikely that every member is hospitalised in the same year.
"""),
   ("Floater vs individual", """
| | Family floater | Individual policies |
| Cost | Lower for young families | Higher in total |
| Cover | Shared; one big claim can use it up | Each person has own cover |
| Premium driver | Eldest member's age | Each person's age |
| Best for | Couples with young children | Including parents, or older couples |
> Keep parents on a **separate** policy. Adding a 62-year-old to a floater raises the whole family's premium and lets one claim exhaust everyone's cover.
"""),
   ("Features to look for", """
- **Restoration / recharge**: refills the sum insured after it is used up, for another member or a different illness
- **No-claim bonus**: cover rises after claim-free years
- **Maternity and newborn**: waiting periods of 2–4 years in many plans, so plan early
- **Children's entry** from 91 days (or day one in some plans)
- **Room rent** without caps
- **Health check-ups** for all members
"""),
   ("How much cover", """
| Family | City | Starting point |
| Couple, 30s | Tier-2 | ₹10–15 lakh |
| Couple + 2 children | Tier-2 | ₹15–25 lakh |
| Couple + 2 children | Metro | ₹25–50 lakh |
Add a super top-up to raise cover cheaply.
"""),
   ("Tax", TAX_HEALTH),
  ],
  faqs=[("Can I include my parents in a family floater?", "Some insurers allow it, but it raises the premium for everyone and puts all members on one shared cover. Separate parents' cover is often better."),
        ("What happens to the floater when a child turns 25?", "Many plans allow dependent children up to 25; after that they move to their own policy, often with continuity benefits."),
        ("Does a family floater cover maternity?", "Only plans with maternity benefits do, usually after a 2–4 year waiting period.")])
