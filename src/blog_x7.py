"""Depth for insurance articles (reviewed 25 Dec 2026). Information only; Kakani is not an insurance intermediary."""
X = {
"term-insurance-explained": dict(secs=[
  ("Worked example: choosing cover", ["tbl:Item|Amount;;Annual income|₹15 lakh;;12 × income|₹1.8 crore;;Home loan outstanding|₹45 lakh;;Existing investments for family|₹15 lakh;;Indicative cover|About ₹2.1 crore"]),
  ("Policy term", ["Choose a term that runs until your dependants are independent and loans are repaid, often age 60–65. Covering to 85 or 99 costs much more and is rarely needed for income replacement."]),
  ("Mistakes to avoid", ["ul:Buying cover equal to a round number without calculation|Hiding smoking or health conditions|Relying only on employer group cover|Not telling the nominee about the policy"])],
  faqs=[("Monthly or annual premium?", "Annual is usually slightly cheaper; monthly can suit cash flow.")]),
"health-insurance-waiting-periods": dict(secs=[
  ("Example timeline", ["tbl:Event|When covered (illustrative policy);;Accident in month 1|Covered;;Fever hospitalisation in week 2|Not covered (initial 30 days);;Fever hospitalisation in month 3|Covered;;Diabetes complications (declared PED)|After the PED waiting period, up to 3 years;;Cataract surgery|After its specific waiting period"]),
  ("Buying tips", ["ul:Buy while young and healthy.|Compare PED and specific-illness waiting periods across policies.|Avoid policy breaks; renew on time."])],
  faqs=[("Can I claim for a condition diagnosed during the waiting period?", "Not for that condition until the relevant waiting period ends, subject to policy terms.")]),
"room-rent-limit-health-insurance": dict(secs=[
  ("Questions to ask before buying", ["ul:Is there any room rent or ICU cap?|Is proportionate deduction applied?|Which room category is allowed (shared, single private)?|Are there disease-wise sub-limits?"]),
  ("At admission", ["Tell the hospital your room eligibility and ask for a room within it, or understand the extra you will pay before choosing a higher category."])],
  faqs=[("Can I upgrade my policy to remove room rent limits?", "Some insurers allow upgrading at renewal, possibly with fresh waiting periods on extra benefits.")]),
"top-up-vs-super-top-up": dict(secs=[
  ("Worked example: one year, three claims", ["tbl:Claim|Amount|Paid by base (₹5 lakh)|Paid by super top-up (deductible ₹5 lakh);;Claim 1|₹3 lakh|₹3 lakh|—;;Claim 2|₹4 lakh|₹2 lakh|₹2 lakh;;Claim 3|₹6 lakh|—|₹6 lakh"]),
  ("Choosing the deductible", ["Set the deductible equal to your base cover so the super top-up starts where the base ends."])],
  faqs=[("Does the super top-up have its own waiting periods?", "Yes, check them separately.")]),
"family-floater-vs-individual": dict(secs=[
  ("Example structures", ["tbl:Family|Suggested structure (illustrative);;Couple in 30s with a child|₹10 lakh floater + ₹25 lakh super top-up;;Couple in 40s with teenagers|₹15 lakh floater + super top-up;;Parents 60+|Separate senior policies"]),
  ("Reviewing over time", ["Review every few years: as children grow and costs rise, increase cover or add a super top-up."])],
  faqs=[("Can adult children stay on a floater?", "Many insurers allow dependent children up to a certain age.")]),
"senior-citizen-health-insurance": dict(secs=[
  ("Example: co-payment impact", ["tbl:Hospital bill|Co-pay 20%|You pay|Insurer pays;;₹2 lakh|₹40,000|₹40,000 + non-payables|₹1.6 lakh"]),
  ("Alternatives and additions", ["ul:Super top-up for large bills|Government schemes such as Ayushman Bharat for eligible seniors|A dedicated medical emergency fund"])],
  faqs=[("Can parents be added to my employer policy?", "Many employers allow it, often at extra cost; plan for when you change jobs.")]),
"claim-settlement-ratio": dict(secs=[
  ("Example: reading two insurers", ["tbl:|Insurer A|Insurer B;;CSR (3-year average)|98.5%|97.8%;;Amount settled ratio|92%|96%;;Complaints per 10,000 policies|Higher|Lower",
    "Insurer B pays a higher share of claim value and has fewer complaints, despite a slightly lower CSR."]),
  ("Improving your own odds", ["ul:Disclose everything accurately|Keep medical records|Inform the insurer promptly|Submit complete documents"])],
  faqs=[("Where is the latest data?", "IRDAI's annual report and insurers' public disclosures.")]),
"cashless-vs-reimbursement-claim": dict(secs=[
  ("Avoiding deductions", ["ul:Choose a room within your policy limit.|Ask for an estimate of non-payable items.|Keep all original bills and prescriptions.|Submit claims within deadlines."]),
  ("If a claim is rejected", ["Ask for the reason in writing, appeal to the insurer's grievance cell, and if unresolved, approach the Insurance Ombudsman through IRDAI's Bima Bharosa portal."])],
  faqs=[("Can I switch from cashless to reimbursement?", "If cashless is denied, you can pay and file for reimbursement.")]),
"no-claim-bonus-health-insurance": dict(secs=[
  ("Example: claim or not?", ["If a ₹6,000 bill would reduce your bonus worth ₹50,000 of cover, paying it yourself may be sensible. For large bills, always claim."]),
  ("NCB protection add-on", ["Some policies offer add-ons that protect the bonus after a claim; check the cost."])],
  faqs=[("Does a cashless claim reduce NCB?", "Any claim paid usually affects the bonus as per terms.")]),
"health-insurance-portability": dict(secs=[
  ("Reasons people port", ["tbl:Reason|What to compare;;Poor claim service|Complaint data, reviews;;High renewal premium|Premium for same cover;;Missing features|Room rent, restore, OPD;;Need more cover|Waiting periods on extra cover"]),
  ("Documents typically needed", ["ul:Previous policy documents|Claim history|Medical records for existing conditions|KYC"])],
  faqs=[("Can I port mid-term?", "Porting is done at renewal.")]),
"critical-illness-insurance": dict(secs=[
  ("Example: why a lump sum helps", ["tbl:Cost after a heart attack|Paid by health insurance?;;Hospital bills|Yes (within cover);;Six months of lost income|No;;Rehabilitation and travel|Partly or no;;Home loan EMIs during recovery|No",
    "A critical illness payout can cover what health insurance does not."]),
  ("How much cover", ["Many people consider about 2–3 years of income, depending on savings and other cover."])],
  faqs=[("Can I claim both health and critical illness?", "Yes, they pay independently for the same event.")]),
"gst-on-insurance-2025": dict(secs=[
  ("Savings example", ["tbl:Policy|Annual premium before GST|Old total with 18% GST|New total;;Term insurance|₹15,000|₹17,700|₹15,000;;Family floater|₹30,000|₹35,400|₹30,000"]),
  ("Use the saving well", ["Consider using the saving to raise health cover or add a super top-up."])],
  faqs=[("Will insurers raise base premiums?", "Insurers review pricing periodically; compare renewal quotes.")]),
"ulip-vs-mutual-fund": dict(secs=[
  ("Questions before buying a ULIP", ["ul:What is the life cover as a multiple of premium?|What are all charges in the first five years?|What happens if I stop paying premiums?|How do fund options compare with similar mutual funds?"]),
  ("If you already hold a ULIP", ["Check fund performance and charges after the lock-in; continuing may make sense if charges are now low and cover is adequate elsewhere."])],
  faqs=[("Is ULIP switching tax-free?", "Switches within a ULIP are generally not taxed.")]),
"endowment-vs-term-plan": dict(secs=[
  ("Checking an endowment's real return", ["Use the premiums paid and the expected maturity amount to calculate the internal rate of return (XIRR). Many traditional plans work out to modest single-digit returns."]),
  ("Paid-up option", ["Stopping premiums and keeping the policy as paid-up can retain a reduced sum assured without losing everything; compare with surrender value."])],
  faqs=[("Are money-back plans better?", "They pay parts during the term, but usually with lower overall returns.")]),
"third-party-vs-comprehensive-car-insurance": dict(secs=[
  ("Useful add-ons", ["tbl:Add-on|What it does;;Zero depreciation|No depreciation deduction on parts;;Return to invoice|Pays invoice value on total loss or theft;;Engine protection|Covers engine damage from water ingress;;Roadside assistance|Towing and help on breakdown;;Consumables|Covers oil, nuts and bolts"]),
  ("Claim tips", ["ul:Inform the insurer immediately|File an FIR for theft or third-party injury|Do not move the car before survey unless necessary|Use network garages for cashless repairs"])],
  faqs=[("Is personal accident cover compulsory?", "Owner-driver personal accident cover is mandatory unless you hold equivalent cover.")]),
"health-insurance-documents-and-exclusions": dict(secs=[
  ("Example: partly paid claim", ["tbl:Item|Bill|Paid;;Room and treatment|₹1,80,000|₹1,80,000;;Consumables (gloves, kits)|₹12,000|₹0 without add-on;;Admission and registration fee|₹2,000|₹0;;Total|₹1,94,000|₹1,80,000"]),
  ("Reading the wording", ["Look for sections titled 'Exclusions', 'Waiting periods', 'Sub-limits' and 'List of non-payable items' in the policy wording PDF."])],
  faqs=[("Can exclusions change at renewal?", "Material changes require approval and notice; read renewal documents.")]),
}
