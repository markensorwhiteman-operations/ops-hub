# Training templates for The Ops Hub: needs analysis, plans, records, competence sign-off,
# lift truck and Driver CPC training, apprenticeships and supervisor development.
# Unbranded UK templates. Fill in the [brackets]. Rules checked December 2026.

TR = []
def doc(id, typ, title, summary, blocks, landscape=False):
    d = dict(id=id, cat="Training", type=typ, title=title, summary=summary, blocks=blocks)
    if landscape: d["landscape"] = True
    TR.append(d)

def rows(n, cols): return [[""] * cols for _ in range(n)]

doc("trn-tna", "Template", "Training needs analysis (site or team)",
  "Work out what training each role needs, what people already have, and where the gaps are, so the training budget goes where it matters.", [
  ("note", "Start from the work, not from a course catalogue. List the tasks each role does, the legal and customer requirements, and the problems you keep seeing (errors, damage, accidents). Then compare with what people hold today."),
  ("fields", ["Business / site", "Team or department", "Completed by", "Date", "Sources used (risk assessments, incidents, audits, appraisals, customer requirements)"]),
  ("h", "1. Requirements by role"),
  ("table", ["Role", "Task or skill", "Why needed (law, customer, risk, performance)", "Standard required", "Refresher interval"], rows(10, 5)),
  ("h", "2. Gaps"),
  ("table", ["Person or group", "Training needed", "Priority (legal / high / medium / low)", "Method (course, on the job, e-learning, coaching)", "Estimated cost (£)", "Target date"], rows(10, 6)),
  ("h", "3. Signals to check"),
  ("ul", ["Accidents, near misses and damage reports by task", "Picking and despatch errors by person or shift", "Audit findings from customers, BRCGS or insurers",
          "Expired or expiring certificates in the training matrix", "New equipment, systems, customers or products in the next 12 months", "Succession gaps: tasks only one person can do"]),
  ("h", "4. Summary for the training plan"),
  ("fields", ["Legal and mandatory training (must do)", "Highest-value improvement training", "Total estimated cost (£)", "Agreed by"])], landscape=True)

doc("trn-plan", "Plan", "Annual training plan and budget",
  "A 12-month plan that turns the training needs analysis into dated courses, owners and costs, with a monthly check that it is happening.", [
  ("note", "Book legal and refresher training first, then improvement training. Spread courses through the year to protect peak periods, and track spend against budget monthly."),
  ("fields", ["Business / site", "Plan year", "Training budget (£)", "Plan owner", "Approved by"]),
  ("table", ["Course or programme", "Who (names or roles)", "Number of people", "Provider or trainer", "Month", "Cost per person (£)", "Total (£)", "Funding (levy, grant, none)", "Status"], rows(14, 9)),
  ("h", "Monthly check"),
  ("table", ["Month", "Planned courses", "Delivered", "Spend to date (£)", "Notes"], [[m, "", "", "", ""] for m in ["Month 1", "Month 2", "Month 3", "Month 4", "Month 5", "Month 6", "Month 7", "Month 8", "Month 9", "Month 10", "Month 11", "Month 12"]])], landscape=True)

doc("trn-policy", "Policy", "Training and development policy",
  "How the business identifies training needs, who pays for what, how competence is checked and recorded, and what happens if someone leaves soon after costly training.", [
  ("fields", ["Organisation", "Policy owner (name, job title)", "Date of issue", "Review date"]),
  ("h", "1. Purpose"),
  ("p", "[Company] trains people so they can work safely, meet the standards our customers expect, and grow their careers. Training that the law requires for a role is always provided at our cost and in paid time."),
  ("h", "2. How needs are identified"),
  ("ul", ["Induction for every new starter, including agency workers", "A training needs analysis for each team every year", "Risk assessments, incidents and audit findings",
          "One-to-ones and appraisals", "Changes to equipment, systems or customers"]),
  ("h", "3. Types of training"),
  ("table", ["Type", "Examples", "Paid time?", "Who pays"], [
    ["Mandatory for the role", "Lift truck, Driver CPC, first aid, food hygiene, manual handling", "Yes", "[Company]"],
    ["Job improvement", "Systems, problem solving, team leader skills", "Yes", "[Company]"],
    ["Qualifications and apprenticeships", "Apprenticeships, professional qualifications", "Agreed case by case", "[Company] / levy / shared"],
    ["Personal development", "Courses not linked to the role", "Not usually", "Employee, unless agreed"]]),
  ("h", "4. Competence"),
  ("p", "Attending a course is not the same as being competent. Each person is assessed doing the task before they work unsupervised, and the result is recorded. Refresher dates are tracked in the training matrix."),
  ("h", "5. Training costs agreements"),
  ("p", "Where [Company] funds an expensive qualification that is not required by law for the role, we may ask the employee to sign a repayment agreement before it starts, setting out a reducing amount to repay if they leave within [24] months. Deductions are only made with written agreement and never take pay below the minimum wage."),
  ("h", "6. Records"),
  ("p", "Training records are kept for the length of employment plus [6] years and stored securely. Employees can ask to see their record at any time."),
  ("h", "7. Responsibilities"),
  ("table", ["Who", "Responsibility"], [["Managers", "Identify needs, release people for training, check competence"], ["HR / training lead", "Plan, book, record, report"], ["Employees", "Attend, apply what they learn, keep certificates in date"]])])

doc("trn-record", "Form", "Individual training record",
  "One record per person: every course, assessment and certificate, with dates and signatures, so you can prove training was given.", [
  ("fields", ["Name", "Job title", "Site / department", "Start date", "Line manager"]),
  ("table", ["Training or task", "Type (induction, course, on the job, e-learning)", "Trainer or provider", "Date completed", "Assessed competent? (Y/N, by whom)", "Certificate number", "Refresher due", "Employee signature"], rows(14, 8)),
  ("note", "Keep copies of certificates with this record. Where training is done on the job, record what was covered and how competence was checked.")], landscape=True)

doc("trn-competency", "Form", "Competency assessment and sign-off",
  "An observed assessment that checks someone can do a task safely and to standard before they work unsupervised, with the evidence written down.", [
  ("note", "The assessor watches the person do the real task, asks questions, and only signs off when every point is met. If something is not met, record the extra training and reassess."),
  ("fields", ["Name", "Task or equipment assessed", "Site / area", "Assessor (name, job title)", "Date", "Standard or procedure used"]),
  ("h", "Observation"),
  ("table", ["Element of the task", "Standard", "Met / not met", "Evidence or comment"], [
    ["Pre-use checks", "", "", ""], ["Safe set-up and PPE", "", "", ""], ["Doing the task: step 1", "", "", ""], ["Doing the task: step 2", "", "", ""],
    ["Doing the task: step 3", "", "", ""], ["Quality and accuracy", "", "", ""], ["Housekeeping and finishing", "", "", ""], ["Reporting faults and issues", "", "", ""]]),
  ("h", "Questions"),
  ("table", ["Question", "Answer satisfactory?"], [["What would you do if [scenario]?", ""], ["Who do you report a fault or accident to?", ""], ["What are the main hazards of this task?", ""]]),
  ("h", "Outcome"),
  ("fields", ["Result (competent / further training needed)", "Further training agreed and date", "Reassessment date (or refresher date)", "Assessor signature", "Employee signature"])])

doc("trn-ojt", "Template", "On-the-job training plan and task breakdown",
  "Break a job into steps with the key points and reasons, then train it using explain, show, try and review, so every trainer teaches it the same way.", [
  ("note", "People learn a task fastest when it is broken into small steps and they understand why each key point matters. Write the breakdown once, with a trainer who does the job well, and use it for every new starter."),
  ("fields", ["Task", "Area", "Written by", "Date", "Time to competence (typical)"]),
  ("h", "Task breakdown"),
  ("table", ["Step (what to do)", "Key points (how to do it well and safely)", "Reasons (why the key point matters)"], rows(10, 3)),
  ("h", "Training method"),
  ("ol", ["Explain: put the learner at ease, say what the task is and why it matters", "Show: do the task step by step, stating the key points and reasons",
          "Try: the learner does it, saying each step and key point; correct gently", "Review: let them work with a named person to ask, check often, then taper off"]),
  ("h", "Training log"),
  ("table", ["Learner", "Date started", "Sessions", "Trainer", "Signed off as competent (date)"], rows(6, 5))])

doc("trn-trainer", "Guide", "Workplace trainer's guide: running a training session",
  "Practical guidance for supervisors and experienced staff who train others: planning a session, keeping people engaged, checking learning and recording it.", [
  ("h", "Before the session"),
  ("ul", ["Know what people must be able to do at the end, in one or two sentences", "Check the procedure or task breakdown is current", "Book a space away from noise, or a safe area for practical work",
          "Have equipment, PPE and handouts ready", "Check language needs and literacy; plan pictures and demonstrations"]),
  ("h", "During the session"),
  ("ul", ["Start with why it matters, using a real example from the site", "Keep talking to under ten minutes at a time; get people doing something",
          "Ask open questions ('what would you do if…') rather than 'does that make sense?'", "Let people practise and make safe mistakes", "Summarise the three things that matter most"]),
  ("h", "Checking learning"),
  ("ul", ["Watch each person do the task, or ask each person questions", "Use the competency assessment form for tasks with significant risk", "Do not sign someone off to save time"]),
  ("h", "After the session"),
  ("ul", ["Record attendance and outcomes on the same day", "Update the training matrix with any refresher dates", "Ask for feedback and change the session if it did not land",
          "Check back after a week that people are doing it the trained way"]),
  ("h", "Session plan"),
  ("table", ["Time", "Activity", "Method (talk, show, practise, quiz)", "Materials"], rows(6, 4))])

doc("trn-mhe", "Form", "Lift truck operator training and authorisation record",
  "A record for each lift truck operator covering basic training, specific job training, familiarisation, the employer's written authorisation and refresher checks.", [
  ("note", "HSE's Approved Code of Practice L117 expects three stages of training for rider-operated lift truck operators: basic training, specific job training and familiarisation training on the job. There is no such thing as a lift truck licence; certificates show training was given, and the employer authorises the person in writing to use named trucks. Conversion training is needed before using a different type of truck or attachment."),
  ("fields", ["Operator name", "Site", "Line manager", "Date of health and eyesight check (if your policy requires one)"]),
  ("h", "Training"),
  ("table", ["Stage", "Truck type and attachments", "Provider or instructor", "Accrediting body (if any)", "Date completed", "Certificate number", "Result"], [
    ["Basic training", "", "", "", "", "", ""], ["Specific job training (site, loads, racking, routes)", "", "", "", "", "", ""],
    ["Familiarisation (supervised on site)", "", "", "", "", "", ""], ["Conversion training (other truck type)", "", "", "", "", "", ""],
    ["Refresher or reassessment", "", "", "", "", "", ""]]),
  ("h", "Authorisation"),
  ("p", "[Name] is authorised to operate the following lift trucks and attachments at [site], subject to daily pre-use checks and site rules."),
  ("table", ["Truck type", "Attachment", "Authorised from", "Review date", "Authorised by (name, job title)", "Signature"], rows(4, 6)),
  ("h", "Monitoring"),
  ("table", ["Date", "Observation (good practice or concern)", "Action", "Observer"], rows(4, 4))], landscape=True)

doc("trn-mhe-policy", "Policy", "Lift truck training and authorisation policy",
  "Site rules for who may operate lift trucks, the training and checks they need first, refresher assessments, and what happens after an incident.", [
  ("fields", ["Organisation", "Policy owner (name, job title)", "Date of issue", "Review date"]),
  ("h", "1. Scope"),
  ("p", "All rider-operated and pedestrian-operated lift trucks used at [site], including counterbalance, reach, powered pallet trucks, order pickers and very narrow aisle trucks, and all employees and agency workers who use them."),
  ("h", "2. Rules"),
  ("ul", ["Only people with written authorisation from [Company] may operate a lift truck, and only the types and attachments listed",
          "Authorisation is given after basic training, specific job training and supervised familiarisation, in line with HSE's L117 Approved Code of Practice",
          "Agency operators must show certificates and are assessed on site before authorisation",
          "Operators complete and record a pre-use check at the start of every shift", "Keys are controlled and never left in unattended trucks",
          "Seat belts or other restraints are worn where fitted"]),
  ("h", "3. Refresher training and reassessment"),
  ("p", "Operators are reassessed at least every [3] years, and sooner after an incident, a near miss, unsafe operation, a long break from driving, or a change of truck, site layout or task."),
  ("h", "4. Fitness to operate"),
  ("p", "Operators must tell their manager about any medical condition or medication that could affect safe operation. [Company] arranges health and eyesight checks at recruitment and at regular intervals, following the guidance in L117."),
  ("h", "5. Supervisors and managers"),
  ("p", "Supervisors of lift truck work are trained to recognise safe and unsafe operation and check operators regularly."),
  ("h", "6. Records"),
  ("p", "Training, authorisations and reassessments are recorded on the lift truck operator record and in the training matrix.")])

doc("trn-cpc", "Template", "Driver CPC and licence tracker",
  "Track each professional driver's licence, Driver CPC hours and card expiry, tachograph card and checks, so nobody drives with an expired qualification.", [
  ("note", "Lorry drivers need 35 hours of Driver CPC periodic training every 5 years. International Driver CPC courses count towards either card; National Driver CPC courses only count towards a National card, which is valid for driving in the UK only. Up to 12 hours can be e-learning. Drivers can check their hours online with DVSA. Check current DVSA guidance."),
  ("fields", ["Operator / depot", "O-licence number", "Transport manager", "Last updated"]),
  ("table", ["Driver", "Licence categories", "Licence check date (DVLA)", "Next licence check due", "CPC type (National / International)", "CPC hours this cycle", "DQC expiry", "Tacho card expiry", "Medical (D4) due", "Actions"], rows(14, 10)),
  ("h", "Rules of thumb"),
  ("ul", ["Check licences at least every 6 months, more often for drivers with points", "Plan CPC courses across the 5 years rather than in the last few months",
          "Remind drivers 6 months before the DQC expiry date", "Do not let a driver work professionally with an expired DQC; fines can be up to £1,000"])], landscape=True)

doc("trn-eval", "Form", "Training evaluation form",
  "Collect feedback straight after training and check 60 to 90 days later whether it changed how people work and the results.", [
  ("note", "A happy-sheet alone does not tell you whether training worked. Ask the learner and their manager again after two to three months, and look at the measure the training was meant to move."),
  ("fields", ["Course or session", "Date", "Trainer or provider", "Learner name (optional)"]),
  ("h", "Straight after the training (learner)"),
  ("table", ["Statement", "1 (disagree) to 5 (agree)"], [
    ["The training was relevant to my job", ""], ["I can now do things I could not do before", ""], ["The trainer explained things clearly", ""], ["I had enough chance to practise", ""],
    ["I know who to ask if I get stuck", ""]]),
  ("fields", ["The most useful thing was", "What I will do differently at work", "What would make the training better"]),
  ("h", "60 to 90 days later (learner and manager)"),
  ("table", ["Question", "Answer"], [["Is the learner using what they learned?", ""], ["What has changed (errors, speed, safety, confidence)?", ""],
    ["Measure targeted and result before / after", ""], ["Further support needed", ""]])])

doc("trn-refresher", "Template", "Refresher training schedule",
  "Typical refresher periods for common operations training, with the legal basis where there is one, to set up your training matrix.", [
  ("note", "Some periods are set by law or by the certificate, others are good practice or come from your insurer or customer. Follow the stricter requirement, and refresh sooner after an incident or a change in the job."),
  ("table", ["Training", "Typical refresher", "Basis"], [
    ["Driver CPC periodic training", "35 hours every 5 years", "Law (DVSA)"], ["ADR dangerous goods driver certificate", "Every 5 years", "Law"],
    ["First Aid at Work and Emergency First Aid at Work", "Certificate valid 3 years; annual refresher recommended", "HSE guidance"],
    ["Lift truck operator reassessment", "Typically every 3 to 5 years, or after an incident or change", "L117 says refresh or reassess as needed; set your own period"],
    ["Fire warden or marshal", "Every 1 to 3 years and after layout changes", "Good practice / fire risk assessment"],
    ["Manual handling", "Every 1 to 3 years, or when tasks change", "Good practice"], ["Food hygiene (food handlers)", "Every 3 years, or when the role changes", "Good practice; law requires training suited to the work"],
    ["MEWP operator", "Every 5 years", "Industry card scheme"], ["Racking inspection (in-house)", "Every 3 years", "Good practice"],
    ["Mental health first aider", "Every 3 years", "Good practice"], ["Toolbox talks", "Monthly programme", "Good practice"]]),
  ("h", "Your site's schedule"),
  ("table", ["Training", "Refresher period", "Who needs it", "Owner"], rows(8, 4))])

doc("trn-apprentice", "Plan", "Apprenticeship and Growth and Skills Levy planner",
  "Plan apprenticeships and shorter apprenticeship units: who, which standard, the provider, funding, off-the-job time and progress reviews.", [
  ("note", "Employers with a pay bill over £3 million pay the levy at 0.5% of the pay bill, less a £15,000 allowance. The levy is becoming the Growth and Skills Levy: short apprenticeship units have been available since April 2026, alongside new foundation apprenticeships, and levy funds now expire sooner. Employers who do not pay the levy have most training costs funded by the government. Funding rules apply to England and change often; check GOV.UK and the apprenticeship service before you commit."),
  ("fields", ["Organisation", "Levy payer? (yes / no)", "Apprenticeship service account holder", "Plan year"]),
  ("h", "Pipeline"),
  ("table", ["Person or vacancy", "Role", "Apprenticeship standard or unit and level", "Training provider", "Start date", "Duration", "Funding (levy, co-investment, transfer)", "Status"], rows(8, 8)),
  ("h", "Popular standards for operations teams"),
  ("ul", ["Supply chain warehouse operative (level 2)", "Large goods vehicle (LGV) driver C and E (level 2)", "Supply chain practitioner (level 3)",
          "Team leader or supervisor (level 3)", "Operations or departmental manager (level 5)", "Food and drink process operator (level 2)"]),
  ("h", "Progress reviews"),
  ("table", ["Apprentice", "Review date", "Off-the-job hours to date", "On track? (Y/N)", "Actions"], rows(6, 5))], landscape=True)

doc("trn-food", "Template", "Food hygiene training plan by role",
  "Match food hygiene training to what each role actually does, from awareness for warehouse staff to higher-level training for supervisors and the food safety team.", [
  ("note", "The law requires food handlers to be supervised and instructed or trained in food hygiene in a way that suits their work. A certificate is not a legal requirement, but it is the usual way to show training. BRCGS sites must also meet the standard's training clauses."),
  ("fields", ["Site", "Food safety lead", "Date"]),
  ("table", ["Role", "Contact with food", "Training level", "Topics", "Refresher"], [
    ["Warehouse operative (packed, ambient)", "Low", "Induction awareness", "Damage, pests, temperature, reporting", "Annual briefing"],
    ["Chilled or frozen operative", "Medium", "Level 2 food safety (or equivalent)", "Temperature control, hygiene, allergens", "3 years"],
    ["Open food handler (repacking, picking loose produce)", "High", "Level 2 food safety", "Personal hygiene, cross-contamination, allergens, cleaning", "3 years"],
    ["Driver (temperature-controlled)", "Medium", "Level 2 or targeted course", "Temperature records, vehicle hygiene, breakdowns", "3 years"],
    ["Supervisor or team leader", "Medium to high", "Level 3 food safety", "Monitoring, corrective action, training others", "3 to 5 years"],
    ["HACCP team member", "n/a", "HACCP level 3 or above", "Hazard analysis, critical controls, verification", "As required"],
    ["Allergen controller", "n/a", "Allergen management course", "Allergen risk, labelling, segregation", "3 years"]]),
  ("h", "Records"),
  ("table", ["Name", "Role", "Course", "Date", "Certificate", "Refresher due"], rows(8, 6))], landscape=True)

doc("trn-supervisor", "Plan", "Team leader development programme (12 weeks)",
  "A practical 12-week programme for new team leaders and supervisors: safety leadership, planning, people skills and problem solving, with a project to finish.", [
  ("note", "New team leaders are often promoted because they were the best operator. This programme gives them the basics of leading people in the first three months, with a mentor and a real improvement project."),
  ("fields", ["Participant", "Role and site", "Mentor", "Start date", "Manager"]),
  ("table", ["Week", "Topic", "What they do", "Done"], [
    ["1", "The role and expectations", "Agree what good looks like with their manager; shadow an experienced team leader", ""],
    ["2", "Safety leadership", "Run a safety walk, a toolbox talk and a near-miss review", ""],
    ["3", "Planning the shift", "Use the labour planner for a week; compare plan with actual", ""],
    ["4", "Daily huddle and visual board", "Run a 15-minute start-of-shift huddle every day", ""],
    ["5", "Giving instructions and feedback", "Practise clear briefings and specific praise and correction", ""],
    ["6", "Attendance and absence", "Hold return-to-work conversations with HR support", ""],
    ["7", "Performance conversations", "Run two one-to-ones; agree simple goals", ""],
    ["8", "Problem solving", "Use 5 whys on a recurring problem", ""],
    ["9", "KPIs and the numbers", "Explain the team's KPIs and cost per unit; spot trends", ""],
    ["10", "Training others", "Train someone using a task breakdown and sign off competence", ""],
    ["11", "Handling conflict", "Practise a difficult conversation with the mentor", ""],
    ["12", "Project and review", "Present the improvement project and results; agree next steps", ""]]),
  ("h", "Improvement project"),
  ("fields", ["Problem chosen", "Measure before", "What was changed", "Measure after", "Mentor and manager sign-off"])])
