# Transport, food safety and HR packs for The Ops Hub. Unbranded, editable UK templates.
from policies_content import pol

K = []
def doc(id, cat, typ, title, summary, blocks, landscape=False):
    d = dict(id=id, cat=cat, type=typ, title=title, summary=summary, blocks=blocks)
    if landscape: d["landscape"] = True
    K.append(d)

# ---------------- TRANSPORT ----------------
doc("tr-olicence", "Transport", "Checklist", "Operator licence undertakings: compliance checklist",
  "Monthly self-check against the promises made when the goods vehicle operator licence was granted.", [
  ("note", "A summary for self-checking. Your licence and the DVSA Guide to maintaining roadworthiness are the definitive sources. Check them for your own undertakings and conditions."),
  ("fields", ["Operator name", "Licence number and type", "Transport manager", "Operating centre(s)", "Vehicles and trailers authorised", "Checked by and date"]),
  ("h", "Vehicles and maintenance"),
  ("table", ["Check", "Yes / No", "Evidence or action"], [
    ["Safety inspections (PMIs) carried out at the intervals stated on the licence, with a forward planner", "", ""],
    ["Drivers carry out and record daily walkaround checks", "", ""],
    ["Defects reported in writing and repaired before use, with sign-off", "", ""],
    ["Brake performance tested at every inspection, with printouts kept", "", ""],
    ["Maintenance records kept for at least 15 months and available for inspection", "", ""],
    ["Contracted maintainers have a written agreement", "", ""],
    ["Annual tests booked and passed; first-time pass rate reviewed", "", ""],
    ["Vehicles not overloaded; loads secured", "", ""]]),
  ("h", "Drivers"),
  ("table", ["Check", "Yes / No", "Evidence or action"], [
    ["Drivers' hours and working time rules followed; schedules allow legal compliance", "", ""],
    ["Tachograph data downloaded and analysed; infringements debriefed and recorded", "", ""],
    ["Driving licences, CPC and digital tachograph cards checked and in date", "", ""],
    ["Drivers trained in walkaround checks and defect reporting", "", ""]]),
  ("h", "Licence management"),
  ("table", ["Check", "Yes / No", "Evidence or action"], [
    ["Number of vehicles and trailers in use is within the authorisation", "", ""],
    ["Vehicles kept only at authorised operating centres", "", ""],
    ["Vehicle list on the licence is up to date", "", ""],
    ["Financial standing can be shown for the number of vehicles authorised", "", ""],
    ["Transport manager exercises continuous and effective management", "", ""],
    ["Changes notified to the Traffic Commissioner within the required time (for example convictions, insolvency, changes of entity, address or transport manager)", "", ""],
    ["Any extra conditions or undertakings on the licence are being met", "", ""]]),
  ("h", "Actions"),
  ("table", ["Action", "Owner", "Due", "Done"], [["", "", "", ""]] * 5)])

doc("tr-licence-log", "Transport", "Template", "Driver licence and qualification check log",
  "Track licence checks, endorsements, CPC, tachograph card and medical expiry for every driver.", [
  ("note", "Check licences online through the DVLA service using a check code from the driver, or through a checking provider with the driver's consent. Set the frequency by risk, for example every six months, and more often for drivers with penalty points."),
  ("table", ["Driver", "Licence categories", "Points / endorsements", "Last checked", "Next check", "CPC card expiry", "Tacho card expiry", "Medical due (Group 2)", "Checked by"], [[""] * 9 for _ in range(14)]),
  ("h", "Notes"),
  ("ul", ["Group 2 (lorry and bus) licences need medical renewal at intervals that shorten with age. Check the current DVLA rules for each driver.",
          "Drivers must tell you about any new endorsement, disqualification or medical condition that affects driving.",
          "Keep a record of each check in line with your privacy notice and retention schedule."])], landscape=True)

doc("tr-infringements", "Transport", "Template", "Tachograph infringement log and driver debrief record",
  "Record each infringement, the explanation, the action taken and the driver's signature.", [
  ("note", "Rules summarised for GB domestic and international journeys under the assimilated EU rules. Check GOV.UK for exemptions and the rules that apply to your work."),
  ("h", "Main limits (assimilated rules)"),
  ("table", ["Rule", "Limit"], [
    ["Daily driving", "9 hours, extendable to 10 hours twice a week"],
    ["Weekly driving", "56 hours, and no more than 90 hours in any two consecutive weeks"],
    ["Breaks", "45 minutes after 4.5 hours of driving (can be split 15 then 30)"],
    ["Daily rest", "11 hours, reducible to 9 hours no more than three times between weekly rests"],
    ["Weekly rest", "45 hours, or a reduced 24 hours under the compensation rules"]]),
  ("h", "Infringement log"),
  ("table", ["Date", "Driver", "Vehicle", "Infringement", "Severity", "Driver's explanation", "Action agreed", "Driver signature", "Manager signature"], [[""] * 9 for _ in range(12)]),
  ("h", "How to run a debrief"),
  ("ol", ["Hold it within a week of the download, in private.",
          "Show the driver the data and ask for their explanation.",
          "Agree what will be done differently, including any planning change on the company side.",
          "Record the outcome and both signatures. Repeated or serious infringements go through the disciplinary procedure.",
          "Look for patterns across drivers: they usually point to planning, not people."])], landscape=True)

# ---------------- FOOD SAFETY ----------------
doc("fs-brcgs", "Food safety", "Checklist", "Storage and distribution audit readiness checklist (BRCGS-style)",
  "Self-assessment by theme before a third-party food storage and distribution audit.", [
  ("note", "Organised by the themes most storage and distribution standards cover. It does not reproduce any standard. Buy the current issue of your standard and read its position statements: the requirements and grading are in the standard itself."),
  ("table", ["Theme", "What an auditor will look for", "Ready? (Y / P / N)", "Evidence / gaps"], [
    ["Senior management commitment", "Product safety and quality policy, objectives, management review, resources, culture plan", "", ""],
    ["Product safety culture", "Plan to measure and improve culture, with actions followed through", "", ""],
    ["Hazard analysis (HACCP)", "Team, scope, flow diagram, hazards (including allergens, temperature, pests, contamination), controls, verification", "", ""],
    ["Document control and records", "Controlled procedures, legible records, retention periods", "", ""],
    ["Internal audit", "Planned programme across the year, findings closed", "", ""],
    ["Supplier and subcontractor approval", "Approval of hauliers, cleaners, pest control, labour providers and maintenance", "", ""],
    ["Traceability", "Test completed and timed; lot and batch tracking in and out", "", ""],
    ["Complaints, incidents and recall", "Complaint log and trends; incident plan; recall test in the last 12 months", "", ""],
    ["Product security and fraud", "Site security assessment; food defence and fraud vulnerability where relevant", "", ""],
    ["Site and building", "Fabric, lighting, drainage, glass and brittle plastics register", "", ""],
    ["Pest control", "Contract, site plan, reports, trend review, actions closed", "", ""],
    ["Cleaning and hygiene", "Schedules, verification, chemicals controlled", "", ""],
    ["Maintenance", "Planned maintenance; hygiene clearance after work", "", ""],
    ["Temperature control", "Mapping, monitoring, alarms, calibration, excursion records", "", ""],
    ["Stock control", "Rotation, segregation, quarantine of damaged or held stock", "", ""],
    ["Allergens", "Risk assessment, segregation, spillage and damaged pack procedure", "", ""],
    ["Transport", "Vehicle inspection, cleanliness, temperature, load security, seals", "", ""],
    ["People", "Training records, hygiene rules, return-to-work screening, visitor and contractor rules", "", ""],
    ["Waste", "Segregation, licensed carriers, controls on disposal of branded or rejected product", "", ""]]),
  ("h", "Audit-day checklist"),
  ("ul", ["Certificate scope and site details are correct", "Records for the last 12 months to hand", "Key people available on the day",
          "Site walk route planned, areas tidy and labelled", "Last audit's non-conformities closed with evidence"])], landscape=True)

doc("fs-recall", "Food safety", "Form", "Mock recall and traceability test record",
  "Run a timed trace one step forward and one step back, and record mass balance and lessons learned.", [
  ("note", "Test at least once a year, and after a system change. Many standards and customers expect a full trace within four hours: check yours."),
  ("fields", ["Date and start time", "Led by", "Product and lot / batch chosen", "Reason (scheduled test, customer request, system change)", "Scenario (for example foreign body, undeclared allergen, temperature abuse)"]),
  ("h", "Trace back (supplier)"),
  ("table", ["Supplier", "Delivery date", "Delivery reference", "Quantity received", "Intake checks found?"], [[""] * 5 for _ in range(3)]),
  ("h", "Trace forward (customers)"),
  ("table", ["Customer", "Despatch date", "Order / delivery note", "Quantity", "Contact name and number"], [[""] * 5 for _ in range(6)]),
  ("h", "Mass balance"),
  ("table", ["Received", "Despatched", "In stock", "Waste / rejected", "Difference", "% accounted for"], [[""] * 6]),
  ("h", "Result"),
  ("fields", ["Finish time and total time taken", "Pass or fail against your target", "What slowed the trace down", "Corrective actions, owners and dates"]),
  ("h", "In a real recall"),
  ("ul", ["Food business operators must withdraw unsafe food and tell the competent authority (the Food Standards Agency, or Food Standards Scotland in Scotland, and the local authority)",
          "Keep an up-to-date contact list for customers, suppliers, insurers and the authorities",
          "Quarantine and record all recovered stock"])])

doc("fs-allergen", "Food safety", "SOP", "SOP: allergen control in storage and distribution",
  "Receipt, segregation, damaged packs, spills and labelling for allergen-containing products.", [
  ("note", "For sites handling packed and, where applicable, open food. Adapt to your own allergen risk assessment."),
  ("h", "The 14 allergens that must be declared"),
  ("p", "Celery, cereals containing gluten, crustaceans, eggs, fish, lupin, milk, molluscs, mustard, tree nuts, peanuts, sesame, soya, and sulphur dioxide and sulphites (above 10 mg/kg or 10 mg/litre)."),
  ("h", "Procedure"),
  ("ol", ["Keep an allergen register of the products stored and the allergens they contain.",
          "At intake, check packaging is intact. Quarantine damaged allergen products straight away.",
          "Store allergen products in their own locations, below or away from non-allergen products, and never above open product.",
          "Clean up spills of allergen products straight away with dedicated, labelled equipment, then clean the area and record it.",
          "Dispose of damaged packs as waste; do not repack them unless you have a validated process.",
          "Where open product is handled, keep allergen handling separate by area or time and validate cleaning.",
          "Check labels and specifications match the product received. Report any mislabelling to the supplier and the technical manager.",
          "Train everyone at induction and every year."]),
  ("h", "Spill and damaged pack record"),
  ("table", ["Date", "Product and allergen", "Location", "What happened", "Action taken", "Cleaned and checked by"], [[""] * 6 for _ in range(8)])])

# ---------------- HR ----------------
K.append(pol("pol-absence", "Absence management policy",
  "Reporting sickness, fit notes, return-to-work interviews, review points, long-term absence and sick pay.", [
  ("h", "Purpose"),
  ("p", "To support people who are unwell, manage absence fairly and consistently, and keep the operation running. This policy is not a disciplinary procedure, although persistent unauthorised absence may be dealt with under it."),
  ("h", "Reporting absence"),
  ("ul", ["Call your manager (not a text or message, unless agreed) by [time] or at least [one hour] before your shift starts.",
          "Say why you are absent and when you expect to return. Keep in touch as agreed.",
          "For absences of up to seven calendar days, complete a self-certification form on return.",
          "For longer absences, provide a fit note from a doctor or other authorised healthcare professional."]),
  ("h", "Return-to-work interviews"),
  ("p", "Your manager will hold a short return-to-work conversation after every absence. It checks you are fit to work, whether any support or adjustments are needed, and updates records."),
  ("h", "Review points"),
  ("p", "A review meeting is held if absence reaches [for example three occasions or ten working days in a rolling 12 months]. Managers must consider whether absence is related to a disability, pregnancy or another protected characteristic, and make reasonable adjustments. Disability-related and pregnancy-related absence should be recorded separately."),
  ("h", "Long-term absence"),
  ("ul", ["Absence of four weeks or more is treated as long-term.",
          "We will keep in regular, reasonable contact and may ask for an occupational health referral, with your consent.",
          "We will consider adjustments, phased returns, alternative duties and redeployment.",
          "If a return is not possible in a reasonable time, we may consider ending employment on capability grounds, after full consultation."]),
  ("h", "Sick pay"),
  ("p", "Statutory Sick Pay is payable to eligible employees. Since 6 April 2026 it has been paid from the first day of absence, and the lower earnings limit has been removed. Check GOV.UK for the current rate and rules. Company sick pay: [describe any enhanced scheme, or state that none applies]."),
  ("h", "Unauthorised absence"),
  ("p", "Absence that is not reported as set out above may be unpaid and dealt with under the disciplinary procedure.")]))

K.append(pol("pol-disciplinary", "Disciplinary procedure",
  "A fair procedure for misconduct, in line with the Acas Code of Practice: investigation, hearing, right to be accompanied, outcomes and appeal.", [
  ("note", "Based on the Acas Code of Practice on disciplinary and grievance procedures. Acas consulted on a revised Code in 2026: check whether a new Code is in force before you issue this procedure. Tribunals can adjust awards when the Code is not followed."),
  ("h", "Principles"),
  ("ul", ["Minor concerns are dealt with informally first, through a conversation and support.",
          "No formal action is taken until the matter has been investigated.",
          "The employee is told in writing what the concern is and given the evidence before the hearing.",
          "The employee has the right to be accompanied at a disciplinary or appeal hearing by a colleague or trade union representative.",
          "Different people investigate, hear and decide appeals wherever the size of the business allows.",
          "Decisions are made without unreasonable delay, and confirmed in writing with the right of appeal."]),
  ("h", "Stages"),
  ("table", ["Stage", "When used", "Usually stays on file for"], [
    ["Informal discussion", "Minor issues", "Not a formal warning; note kept"],
    ["First written warning", "Misconduct, or no improvement after informal action", "[6 to 12] months"],
    ["Final written warning", "Further misconduct, or serious misconduct", "[12] months"],
    ["Dismissal (with notice) or other sanction", "Further misconduct within a final warning", ""],
    ["Summary dismissal (without notice)", "Gross misconduct, after a fair process", ""]]),
  ("h", "Examples of gross misconduct"),
  ("ul", ["Theft, fraud or deliberate falsification of records (including tachograph, temperature or check records)",
          "Serious breach of safety rules, such as defeating guards or interlocks, or riding on forks",
          "Being under the influence of alcohol or drugs at work",
          "Violence, bullying, harassment or discrimination",
          "Serious damage to property, or serious negligence causing loss or injury"]),
  ("h", "Suspension"),
  ("p", "Suspension on full pay may be used while an investigation takes place, only where necessary. It is not a disciplinary sanction and should be as short as possible and kept under review."),
  ("h", "Appeal"),
  ("p", "Appeals must be made in writing within [5] working days, stating the grounds. The appeal is heard, where possible, by a more senior manager not previously involved. The decision is final."),
  ("h", "Unfair dismissal qualifying period"),
  ("p", "For dismissals from 1 January 2027, employees can claim ordinary unfair dismissal after six months' service (previously two years). Follow this procedure for everyone, whatever their length of service.")]))

K.append(pol("pol-grievance", "Grievance procedure",
  "How employees raise concerns about work, how they are investigated and decided, and the right of appeal.", [
  ("note", "Based on the Acas Code of Practice on disciplinary and grievance procedures. Check whether a revised Code is in force before you issue it."),
  ("h", "Informal resolution"),
  ("p", "Most concerns are best raised informally with your manager, or with another manager if the concern is about your own manager. We encourage this first, but you can go straight to the formal stage if you prefer."),
  ("h", "Formal stage"),
  ("ol", ["Put the grievance in writing to [your manager / HR], setting out what it is about and what outcome you are looking for.",
          "A meeting will be arranged without unreasonable delay, usually within [5] working days.",
          "You may be accompanied by a colleague or trade union representative.",
          "The manager may adjourn to investigate, and will keep you informed.",
          "The decision and any action will be confirmed in writing, usually within [5] working days of the meeting, with the right of appeal."]),
  ("h", "Appeal"),
  ("p", "Appeal in writing within [5] working days. A more senior manager not previously involved will hear the appeal where possible. The decision is final."),
  ("h", "Other points"),
  ("ul", ["Grievances raised during a disciplinary process may be dealt with together or by pausing the disciplinary process, depending on the case.",
          "Collective grievances raised by a recognised trade union may be dealt with under the collective agreement.",
          "Concerns about wrongdoing in the public interest can also be raised under the whistleblowing policy.",
          "Records are kept confidentially, in line with the privacy notice.",
          "Employment tribunal time limits for most claims were extended from three to six months from 1 October 2026."])]))

doc("tpl-rota", "People & planning", "Template", "Shift rota template and working time checks",
  "Weekly rota grid with the working time checks to make before you publish it.", [
  ("note", "Use alongside the labour planner tool. Publish rotas as early as you can: notice and payment rules for short-notice changes are part of planned zero-hours reforms that are not yet in force."),
  ("fields", ["Site / department", "Rota period", "Prepared by", "Published on"]),
  ("h", "Rota"),
  ("table", ["Name", "Role / skills", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun", "Hours"], [[""] * 10 for _ in range(14)]),
  ("p", "Codes: E = early, L = late, N = night, D = days, H = holiday, T = training, X = rest day."),
  ("h", "Before you publish"),
  ("table", ["Check", "OK?"], [
    ["11 consecutive hours' rest between shifts for every worker", ""],
    ["At least 24 hours' uninterrupted rest each week (or 48 hours each fortnight)", ""],
    ["Rest break of at least 20 minutes for shifts over 6 hours", ""],
    ["Average weekly hours within 48 unless a signed opt-out is held", ""],
    ["Night workers: average no more than 8 hours in 24, and health assessment offered", ""],
    ["Young workers (under 18): no more than 8 hours a day or 40 a week, and longer rest", ""],
    ["Drivers: drivers' hours and road transport working time rules apply instead of some of the above", ""],
    ["Enough trained people on every shift (first aiders, fire marshals, MHE, key holders)", ""],
    ["Holiday requests and training booked in", ""]])], landscape=True)
