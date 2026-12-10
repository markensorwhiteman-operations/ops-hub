# Document library content for The Ops Hub. Unbranded, generic, UK-focused.
# Block types: ("h", text) ("p", text) ("ul", [..]) ("ol", [..]) ("table", head, rows)
# ("note", text) ("fields", [labels]) ("matrix",) ("ra", rows) ("sign",)

RA_FIELDS = ["Assessment name", "Reference and version", "Site / area", "Assessed by (name, job title)",
             "Assessment date", "Review date", "Approved by"]

def ra(id, title, summary, scope, legal, rows, extra=None):
    b = [("fields", RA_FIELDS),
         ("p", "Scope / activity: " + scope),
         ("h", "Scoring"),
         ("p", "Score = Likelihood (1 rare to 5 almost certain) x Severity (1 minor to 5 fatal or major). "
               "1-4 Low: manage by routine procedures. 5-9 Medium: reduce where reasonably practicable, review controls. "
               "10-15 High: act before work continues or within an agreed short timescale. 16-25 Very high: stop the activity."),
         ("matrix",),
         ("h", "Assessment"),
         ("ra", rows)]
    if extra:
        b += extra
    b += [("p", "Relevant legislation: " + legal),
          ("note", "Young workers and new or expectant mothers need an individual assessment (Management of Health and Safety at Work Regulations 1999). "
                   "Review this assessment at least yearly, after any incident, and when the task, equipment, layout or people change."),
          ("h", "Review history"),
          ("table", ["Date", "Reviewed by", "Changes made", "Next review"], [["", "", "", ""]] * 3),
          ("h", "Persons briefed"),
          ("table", ["Name", "Job title", "Signature", "Date"], [["", "", "", ""]] * 5)]
    return dict(id=id, cat="Health & safety", type="Risk assessment", title=title, summary=summary, blocks=b, landscape=True)

ALL = "Operators, warehouse staff, agency staff, visitors, contractors"
DOCS = []

# ---------------- HEALTH & SAFETY ----------------
DOCS.append(dict(id="ra-template", cat="Health & safety", type="Template", title="Risk assessment template (5x5 matrix)",
  summary="Blank landscape template with a 5x5 likelihood x severity matrix, before-and-after scoring, actions, review history and sign-off.",
  landscape=True, blocks=[
  ("fields", RA_FIELDS + ["Scope / activity description"]),
  ("h", "Risk matrix"), ("matrix",),
  ("table", ["Rating", "Score", "Action required"], [
    ["Low", "1-4", "Acceptable. Manage by routine procedures and monitoring."],
    ["Medium", "5-9", "Reduce where reasonably practicable. Review controls and set a date."],
    ["High", "10-15", "Do not start or continue without further controls. Act within an agreed short timescale."],
    ["Very high", "16-25", "Stop the activity immediately until the risk is reduced."]]),
  ("h", "Assessment"),
  ("table", ["No.", "Task / activity", "Hazard(s)", "Persons affected", "L", "S", "Score", "Control measures", "L", "S", "Score", "Further action / owner / date"],
    [[str(i), "", "", "", "", "", "", "", "", "", "", ""] for i in range(1, 9)]),
  ("note", "Initial risk is scored with no controls in place; adjusted risk is scored with the listed controls working. Use the hierarchy of control: eliminate, substitute, engineer, administrate, then PPE."),
  ("h", "Review history"), ("table", ["Date", "Reviewed by", "Changes made", "Next review"], [["", "", "", ""]] * 3),
  ("h", "Persons briefed"), ("table", ["Name", "Job title", "Signature", "Date"], [["", "", "", ""]] * 6)]))

DOCS.append(ra("ra-pallet-truck", "Risk assessment: use of hand pallet trucks",
  "Manual pallet trucks in the warehouse, yard, on ramps and with a van tail lift.",
  "Use of manual hand pallet trucks to move pallets around the warehouse, production area and yard, including ramps, and loading or unloading a van by tail lift.",
  "Management of Health and Safety at Work Regulations 1999; PUWER 1998; Manual Handling Operations Regulations 1992; Workplace (Health, Safety and Welfare) Regulations 1992; LOLER 1998 (tail lift).",
  [("Pre-use", "Defective truck (wheels, forks, hydraulics, handle)", "Operator", 3, 3, "Pre-use check of wheels, rollers, forks, handle return, lift and lower, leaks and capacity plate. Faulty trucks tagged Do Not Use and reported.", 1, 3, "Add capacity to SOP. Supervisor"),
   ("Moving loads", "Musculoskeletal injury from pushing, pulling and starting heavy loads", "Operator", 4, 3, "Manual handling and pallet truck training recorded. Push rather than pull, steady pace, two people for heavy loads, check weight against capacity.", 2, 3, "Consider powered pallet truck for heavy flows"),
   ("Moving loads", "Feet crushed by wheels or forks", "Operator, others nearby", 3, 3, "Safety boots worn. Keep feet clear of wheels and forks. Lower forks fully when parked.", 1, 3, ""),
   ("Moving loads", "Collision with people, racking or doors", ALL, 3, 3, "Use walkways and marked routes, take care at corners and doorways, keep loads low and stable.", 2, 3, ""),
   ("Slopes and ramps", "Loss of control, runaway load, crushing", "Operator, others nearby", 3, 5, "Avoid slopes where possible. Stay uphill of the load. Two people for heavy loads on ramps.", 1, 5, "Mark ramps and add signage"),
   ("Load condition", "Falling goods from broken pallets or unsecured loads", ALL, 3, 3, "Check pallet condition and wrapping before lifting. Make safe or re-pallet before moving.", 1, 3, ""),
   ("Tail lift", "Overloading tail lift, truck rolling off platform", "Operator, driver", 2, 5, "Load, truck and operator within tail lift SWL. One pallet at a time. Roll-stops in use. Truck strapped upright in transit.", 1, 5, "Record tail lift SWL in SOP"),
   ("Parking", "Trips and obstructed fire exits", ALL, 3, 2, "Return to designated parking, forks lowered, handle upright. Never leave in walkways or fire exits.", 1, 2, "")]))

DOCS.append(ra("ra-mhe", "Risk assessment: forklifts and other mechanical handling equipment",
  "Counterbalance forklifts, pallet stackers, reach and straddle trucks: training, checks, pedestrians, batteries.",
  "Operation of rider-operated lift trucks, pedestrian pallet stackers and similar MHE for loading, unloading, put-away and retrieval.",
  "PUWER 1998; LOLER 1998 (thorough examination of lifting equipment); Rider-operated lift trucks ACOP L117; Workplace Regulations 1992; Management Regulations 1999.",
  [("Operation", "Untrained or unauthorised use", ALL, 3, 5, "Only trained, assessed and authorised operators (L117 three stages). Keys controlled. Authorisation and refresher dates on training matrix.", 1, 5, "Quarterly key and authorisation audit"),
   ("Operation", "Pedestrian struck by truck", ALL, 4, 5, "Segregated pedestrian routes, marked crossings, speed limits, blue spot or warning lights, horn at junctions, hi-vis.", 2, 5, "Review layout for crossing points"),
   ("Lifting", "Overturn from overload, raised load or uneven ground", "Operator", 2, 5, "Load within rated capacity at load centre. Travel with forks lowered and tilted back. Seat belt worn.", 1, 5, ""),
   ("Racking", "Rack strike causing collapse or falling loads", ALL, 3, 5, "Trained put-away, rack protection, damage reported immediately, weekly visual and annual expert inspection.", 1, 5, ""),
   ("Pre-use", "Defects not found", ALL, 3, 4, "Daily pre-use check recorded in log book. Weekly checks on tyres, brakes, forks, hydraulics. Defective trucks taken out of use.", 1, 4, ""),
   ("Maintenance", "Failure of lifting components", ALL, 2, 5, "Planned maintenance by competent contractor. LOLER thorough examination at least every 12 months (6 months if lifting people).", 1, 5, "Diary next examination"),
   ("Charging", "Acid burns, hydrogen explosion, battery handling strain", "Operator, maintenance", 2, 4, "Ventilated charging area, no smoking or naked flames, eyewash available, only trained staff handle batteries, gloves and eye protection.", 1, 4, ""),
   ("Loading bay", "Truck falls from bay edge, vehicle drive-away", "Operator, driver", 2, 5, "Vehicle restraints or key control, dock levellers checked, trailer brakes applied before entry.", 1, 5, "")]))

DOCS.append(ra("ra-roll-cages", "Risk assessment: roll cages",
  "Moving, loading and storing roll cages, including ramps, tail lifts and damaged cages.",
  "Moving loaded and empty roll cages within the site, on to vehicles via tail lifts, and storing them.",
  "Manual Handling Operations Regulations 1992; PUWER 1998; Workplace Regulations 1992; LOLER 1998 (tail lift).",
  [("Moving", "Strain from pushing heavy or poorly loaded cages", "Operator", 4, 3, "Load heavy items low, maximum load weight set, push not pull, two people on slopes.", 2, 3, "Set and label a maximum load"),
   ("Moving", "Cage toppling", "Operator, others nearby", 3, 4, "Even loading, height limit at shoulder level, cages kept upright, nested when empty.", 1, 4, ""),
   ("Moving", "Hand and foot trapping", "Operator", 3, 3, "Hold by the frame uprights, never the edges; gloves and safety boots.", 1, 3, ""),
   ("Tail lift", "Cage rolling off lift", "Operator, driver", 2, 5, "One cage at a time, roll-stops raised, operator never in front of a cage on a moving lift.", 1, 5, ""),
   ("Condition", "Damaged wheels, shelves or gates", "Operator", 3, 3, "Damaged cages tagged and quarantined. Monthly condition check.", 1, 3, "Start a cage repair log"),
   ("Storage", "Blocked routes and fire exits", ALL, 3, 2, "Marked cage park. Never left in walkways or fire exits.", 1, 2, "")]))

DOCS.append(ra("ra-shutter-doors", "Risk assessment: powered roller shutter doors",
  "Powered doors at goods-in, despatch and chambers: trapping, collisions, weekly safety checks.",
  "Use of powered roller shutter and high-speed doors at loading bays and between areas.",
  "Workplace (Health, Safety and Welfare) Regulations 1992 regulation 18 (powered doors must have safety features to prevent trapping and be openable if power fails); PUWER 1998.",
  [("Operation", "Person or vehicle trapped or struck by closing door", ALL, 3, 5, "Safety edge and photocells working, hold-to-run or timed close as designed, clear sightlines, door never driven under while moving.", 1, 5, "Weekly safety edge and photocell test"),
   ("Operation", "Door struck by MHE or vehicle", ALL, 3, 3, "Fully open before passing, bollards and floor markings, speed limits.", 1, 3, ""),
   ("Power failure", "Unable to exit, trapped in chamber", "Staff in area", 2, 5, "Manual override or hand chain available and known. Emergency release from inside.", 1, 5, "Brief staff on override"),
   ("Maintenance", "Mechanical failure, falling door", ALL, 2, 5, "Planned maintenance by competent contractor at least every 6 months. Faults reported and door locked off.", 1, 5, "")]))

DOCS.append(ra("ra-compressor", "Risk assessment: air compressor and receiver",
  "Workshop or production compressors: stored pressure, noise, hot surfaces, the written scheme of examination.",
  "Operation, draining and routine care of an electric air compressor with air receiver supplying tools and equipment.",
  "Pressure Systems Safety Regulations 2000 (written scheme of examination before use, examinations by a competent person); PUWER 1998; Control of Noise at Work Regulations 2005; Electricity at Work Regulations 1989.",
  [("Operation", "Receiver or pipework failure releasing stored energy", ALL, 2, 5, "Written scheme of examination in place and examinations in date. Safety valve not adjusted or blocked. Pressure kept within safe operating limits.", 1, 5, "Confirm WSE and next exam date"),
   ("Operation", "Noise exposure", "Operator, others nearby", 3, 3, "Sited away from workstations or enclosed. Hearing protection zone if needed. Noise assessed.", 2, 3, ""),
   ("Operation", "Contact with belts and pulleys", "Operator, maintenance", 2, 4, "Belt guard fitted at all times. Isolate before any work.", 1, 4, ""),
   ("Draining", "Hot surfaces and oily condensate", "Operator", 3, 2, "Drain daily when cool, gloves, condensate disposed of as oily waste.", 1, 2, ""),
   ("Use of air", "Injury from compressed air on skin or eyes", "Operator", 2, 4, "Never point air at people or clean clothing with it. Eye protection when blowing down.", 1, 4, ""),
   ("Electrical", "Electric shock", "Operator, maintenance", 2, 5, "Fixed wiring inspected, isolator accessible, faults reported, PAT or fixed-installation testing.", 1, 5, "")]))

DOCS.append(ra("ra-van-loading", "Risk assessment: van loading, unloading and tail lift",
  "Loading and unloading vans, yorks and pallets with a tail lift, including at customer sites.",
  "Loading and unloading of a light commercial vehicle with a tail lift at base and at delivery points.",
  "LOLER 1998 (tail lift is lifting equipment; thorough examination every 6 months where people ride on it, otherwise 12 months); PUWER 1998; Manual Handling Regulations 1992; Road traffic law on load security.",
  [("Positioning", "Vehicle moving during loading", "Driver, loaders", 2, 5, "Handbrake on, engine off, keys removed, level ground where possible.", 1, 5, ""),
   ("Tail lift", "Overload or load rolling off", "Driver, loaders", 3, 5, "Never exceed SWL. Roll-stops up. One cage or pallet at a time. Stand to the side, never beneath.", 1, 5, "Record SWL and york weight in SOP"),
   ("Tail lift", "Fall from platform edge", "Driver", 2, 4, "Stand within markings, keep clear of edges, no riding the lift unless designed for it.", 1, 4, ""),
   ("Manual handling", "Strain from lifting cases and yorks", "Driver, loaders", 4, 3, "Use aids, heavy items low, team lifts, no stacking above shoulder height.", 2, 3, ""),
   ("Load security", "Load shift in transit", "Driver, public", 3, 4, "Strap every cage or pallet to rails, load plan, check before setting off.", 1, 4, ""),
   ("Customer site", "Unknown site hazards and traffic", "Driver", 3, 4, "Site rules followed, hi-vis, contact customer for unload point, dynamic risk check on arrival.", 2, 4, "")]))

DOCS.append(dict(id="incident-form", cat="Health & safety", type="Form", title="Accident, incident and near-miss report and investigation",
  summary="Report form plus a root-cause investigation section using 5 whys, actions and RIDDOR check.",
  blocks=[
  ("h", "Part A: report (complete within the shift)"),
  ("fields", ["Date and time", "Location", "Reported by", "Type: injury / near miss / dangerous occurrence / damage", "People involved", "Witnesses", "What happened (facts only)", "Injury and first aid given", "Immediate action taken to make safe"]),
  ("h", "Part B: investigation (within 7 days)"),
  ("fields", ["Investigated by", "Date", "Task being done", "Equipment and conditions", "Was a risk assessment and SOP in place and followed?"]),
  ("h", "Root cause: 5 whys"),
  ("table", ["Why?", "Answer"], [["1", ""], ["2", ""], ["3", ""], ["4", ""], ["5", ""]]),
  ("p", "Look for system causes (layout, training, supervision, planning, equipment) rather than stopping at human error."),
  ("h", "Actions"),
  ("table", ["Action", "Owner", "Due", "Done"], [["", "", "", ""]] * 4),
  ("h", "RIDDOR check"),
  ("ul", ["Death, specified injury, or over-7-day incapacity: report to HSE. Over-7-day injuries within 15 days of the incident.",
          "Dangerous occurrences (for example collapse of racking or failure of lifting equipment) are reportable even with no injury.",
          "Check the current list on the HSE RIDDOR pages before deciding."]),
  ("fields", ["Reportable? Y/N", "Date reported and reference", "Risk assessment updated? Y/N", "Signed off by manager"])]))

DOCS.append(dict(id="fire-checklist", cat="Health & safety", type="Checklist", title="Fire risk assessment checklist for warehouses and cold stores",
  summary="Five-step structure under the Fire Safety Order, with prompts specific to storage, cold stores and MHE charging.",
  blocks=[
  ("note", "A fire risk assessment must be carried out by a competent person who has inspected the premises. Use this checklist to prepare for, or review, that assessment."),
  ("h", "Step 1: identify fire hazards"),
  ("ul", ["Ignition: electrical equipment, battery charging, hot works, heaters, smoking, arson, vehicles",
          "Fuel: stored goods and packaging, pallets, waste, flammable liquids and aerosols, insulated panels (confirm core type)",
          "Oxygen: ventilation systems, oxidising materials"]),
  ("h", "Step 2: identify people at risk"),
  ("ul", ["Lone and night workers, people in chambers or freezers, contractors, visitors, drivers, anyone with reduced mobility"]),
  ("h", "Step 3: evaluate, remove, reduce and protect"),
  ("table", ["Check", "Yes / No / N/A", "Notes"], [[c, "", ""] for c in [
    "Escape routes clear, signed, lit, and travel distances acceptable",
    "Fire doors self-closing and not wedged open",
    "Cold store doors openable from inside; entrapment alarm working",
    "Detection suitable for cold areas (standard heads can ice up)",
    "Alarm tested weekly and serviced",
    "Emergency lighting tested monthly and serviced yearly",
    "Extinguishers correct type, positioned and serviced",
    "Battery charging area separated and ventilated",
    "Storage keeps clearance below sprinkler heads and lights",
    "Waste removed daily; external storage away from walls",
    "Hot works permit system in use",
    "Refrigerant leak detection in plant rooms where needed"]]),
  ("h", "Step 4: record, plan, inform, instruct and train"),
  ("ul", ["Emergency plan and assembly point", "Fire wardens appointed and trained", "Drills at least yearly with records", "Inductions cover the fire plan"]),
  ("h", "Step 5: review"),
  ("p", "Review yearly and after any fire, alteration, change of use or change in storage."),
  ("h", "Action plan"), ("table", ["Finding", "Risk (H/M/L)", "Action", "Owner", "Due"], [["", "", "", "", ""]] * 5)]))

# ---------------- WAREHOUSE ----------------
DOCS.append(dict(id="sop-pallet-truck", cat="Warehouse", type="SOP", title="SOP: use of hand pallet trucks",
  summary="Step-by-step procedure: PPE, pre-use check, load check, moving, ramps, tail lift and parking.",
  blocks=[
  ("fields", ["SOP reference", "Version and date", "Owner", "Linked risk assessment"]),
  ("h", "Before use"),
  ("ul", ["Wear safety boots; gloves when handling pallets; hi-vis outside or when loading vehicles.",
          "Only people with manual handling and pallet truck training, recorded on the training matrix, may use pallet trucks."]),
  ("h", "Steps"),
  ("ol", ["Collect and check the truck: wheels and rollers turn freely and are free of film or strapping, forks not bent or cracked, handle returns upright, control lever works, forks lift and lower smoothly, no oil leaks, capacity plate readable. If faulty, tag it Do Not Use and report it.",
          "Check the route is clear of obstructions, spills and people.",
          "Check the pallet: load weight within the truck's capacity, pallet not broken, load wrapped and stable.",
          "Line up square and slide the forks fully and centrally under the pallet. Keep feet clear.",
          "Raise the pallet only enough to clear the floor, then set the lever to neutral.",
          "Move the load: push rather than pull, both hands, steady pace, start and stop gradually, take care at corners, doorways and racking, ask for help with heavy loads.",
          "Slopes and ramps: avoid where possible. Stay uphill of the load and never stand downhill of a loaded truck. Heavy loads on ramps need two people.",
          "Lower fully, withdraw slowly and straight. Never leave pallets in walkways, aisles or in front of fire exits.",
          "Return the truck to its parking area, forks lowered, handle upright."]),
  ("h", "With a tail lift"),
  ("ul", ["Load, truck and operator together must not exceed the tail lift safe working load.", "One pallet on the lift at a time.", "Transport the truck upright, forks lowered, strapped to the side rail."]),
  ("h", "Reporting"),
  ("p", "Report faults on the maintenance log. Report accidents and near misses to the supervisor straight away.")]))

DOCS.append(dict(id="sop-mhe-checks", cat="Warehouse", type="Checklist", title="MHE daily pre-use and weekly check sheet",
  summary="Daily operator checks and weekly recorded checks for forklifts, stackers and pallet trucks.",
  landscape=True, blocks=[
  ("fields", ["Truck / asset number", "Week commencing", "Operator(s)"]),
  ("h", "Daily pre-use check (first user each shift)"),
  ("table", ["Item", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], [[i] + [""] * 7 for i in [
    "Tyres and wheels: no cuts, chunks or wrapped film", "Forks: no cracks or bends, locking pins in place", "Chains and mast: lubricated, no damage",
    "Hydraulics: no leaks, lift, lower and tilt smooth", "Brakes and parking brake", "Steering", "Horn, lights and beacon", "Seat belt and seat",
    "Battery charged, connector undamaged, or fuel level", "Data plate legible", "Operator initials"]]),
  ("h", "Weekly check (supervisor)"),
  ("table", ["Item", "OK / defect", "Action taken"], [[i, "", ""] for i in ["Tyre wear", "Brake performance", "Fork condition and heel wear", "Hydraulic operation under load", "Overhead guard and load backrest", "Battery water levels and cables"]]),
  ("note", "Any defect affecting safety: remove the key, tag the truck Do Not Use and report it. Servicing and LOLER thorough examinations are by a competent contractor. Never handle forklift batteries without training and PPE.")]))

DOCS.append(dict(id="sop-goods-in", cat="Warehouse", type="SOP", title="SOP: goods-in receiving and put-away",
  summary="Booking, unloading, checks against ASN or PO, temperature and date checks, discrepancies, put-away targets.",
  blocks=[
  ("fields", ["SOP reference", "Version and date", "Owner"]),
  ("ol", ["Deliveries are booked into a slot. Unbooked arrivals are handled under the site's agreed rules (accept if capacity, otherwise re-book).",
          "Driver reports to goods-in, hands over keys or uses the vehicle restraint, and waits in the driver area.",
          "Check seals and, for temperature-controlled loads, the trailer display and a product probe before unloading.",
          "Unload to the marked intake lane. Do not block fire exits or walkways.",
          "Check quantity, product, condition, best-before or use-by date and remaining shelf life against the ASN or PO.",
          "Record discrepancies (short, over, damaged, wrong date, out of temperature) with photos, and move rejected or held stock to the quarantine location with a reason code.",
          "Sign the delivery note with any discrepancies written on it. Return keys only when the bay is clear.",
          "Receipt in the WMS or stock system, label pallets, and put away to the system-directed location.",
          "Target: dock-to-stock within 4 hours, chilled and frozen goods into temperature control within 20 minutes."]),
  ("h", "Measures"),
  ("ul", ["Dock-to-stock time", "Receiving accuracy", "Supplier compliance: on time, correct ASN, correct labelling, temperature"])]))

DOCS.append(dict(id="sop-pick-despatch", cat="Warehouse", type="SOP", title="SOP: picking, checking and despatch",
  summary="Order release, picking, short handling, checking, wrapping and labelling, load assembly and sign-off.",
  blocks=[
  ("fields", ["SOP reference", "Version and date", "Owner"]),
  ("ol", ["Orders are released in waves by route or cut-off time.", "Pickers follow the system pick path. Allocate dated stock first-expiry-first-out.",
          "Scan or confirm each location and product. Report shorts immediately so they can be replenished or substituted with approval.",
          "Build pallets heavy at the bottom, stable, within the height limit for the vehicle.",
          "Second-person or system check of each order: lines, quantities, dates.", "Wrap and label: one label on a short side and one on a long side.",
          "Stage in the lane for the route, in reverse drop order.", "Load to the load plan, secure the load, record seal numbers and temperatures.",
          "Driver signs for load count and condition."]),
  ("h", "Measures"), ("ul", ["Pick rate (lines or cases per hour)", "Pick accuracy", "Orders despatched on time", "Shorts and substitutions"])]))

DOCS.append(dict(id="racking-check", cat="Warehouse", type="Checklist", title="Racking weekly visual inspection checklist",
  summary="Red, amber and green damage categories with a bay-by-bay log, for the person responsible for racking safety.",
  landscape=True, blocks=[
  ("p", "Weekly visual inspection by the person responsible for racking safety (PRRS). An expert inspection, for example by a SEMA Approved Rack Inspector, should be carried out at least every 12 months."),
  ("table", ["Category", "Meaning", "Action"], [
    ["Red", "Serious damage", "Offload immediately and isolate the bay until repaired."],
    ["Amber", "Damage needing repair", "Do not reload once emptied. Repair within 4 weeks or downgrade to red."],
    ["Green", "Within limits", "Record and monitor at the next inspection."]]),
  ("h", "Check each bay for"),
  ("ul", ["Bent, buckled or split uprights and bracing", "Beam deflection or damage, missing beam locks", "Damaged or missing upright protectors and end barriers",
          "Base plates and floor fixings secure", "Load notices displayed and loads within limits", "Pallets in poor condition or overhanging", "Mesh or deck panels in place"]),
  ("h", "Inspection log"),
  ("table", ["Date", "Aisle / bay / level", "Damage found", "Category", "Action and date", "Initials"], [["", "", "", "", "", ""]] * 10)]))

DOCS.append(dict(id="stock-count", cat="Warehouse", type="Playbook", title="Stock count plan and procedure",
  summary="Planning, zoning, blind counting, recounts and sign-off for a full or partial stock count.",
  blocks=[
  ("h", "Two weeks before"),
  ("ul", ["Agree date, cut-off time, scope and accuracy tolerance with finance.", "Clear quarantine, returns and damaged stock; process all paperwork.",
          "Map count zones and assign two-person teams (one counts, one records).", "Tell customers and suppliers about any trading pause."]),
  ("h", "Day before"),
  ("ul", ["Freeze stock movements at cut-off, or agree how in-day movement will be recorded.", "Print blind count sheets with no system quantities.",
          "Brief teams on units of measure, partial cases and what to do with unlabelled stock."]),
  ("h", "On the day"),
  ("ol", ["Count zone by zone and mark each location as counted.", "Return sheets to the count controller per zone.",
          "Compare to system. Recount every variance above tolerance with a different team.",
          "Investigate remaining variances (unprocessed receipts, picks, unit-of-measure errors) before adjusting.",
          "Finance and operations sign off adjustments."]),
  ("h", "Watch-outs"),
  ("ul", ["Mid-week counts during trading increase movement between zones.", "Late sign-off delays next-day picking; agree a contingency.",
          "Deliveries expected on count day need a plan."]),
  ("h", "Count log"), ("table", ["Zone", "Team", "Start", "Finish", "Variances", "Recounted", "Signed"], [["", "", "", "", "", "", ""]] * 6)]))

DOCS.append(dict(id="slotting-review", cat="Warehouse", type="Template", title="Slotting and ABC review worksheet",
  summary="Classify SKUs by pick frequency and plan re-slotting into the golden zone nearest despatch.",
  landscape=True, blocks=[
  ("ol", ["Export 13 weeks of order lines by SKU.", "Rank SKUs by number of picks (lines), not units.",
          "A = SKUs making up the first ~80% of picks, B = next ~15%, C = last ~5%.",
          "Compare each SKU's class with its current location distance from despatch and height.",
          "Move A lines into the golden zone (knee to shoulder height) closest to the pick start; heavy items low.",
          "Re-measure lines per hour and travel after four weeks."]),
  ("table", ["SKU", "Description", "Picks (13 wks)", "% of picks", "Cumulative %", "Class", "Current location", "Proposed location"], [[""] * 8 for _ in range(12)])]))

# ---------------- TRANSPORT ----------------
DOCS.append(dict(id="walkaround", cat="Transport", type="Checklist", title="Vehicle daily walkaround and defect report",
  summary="Driver daily check for vans and HGVs with defect reporting and sign-off by a competent person.",
  landscape=True, blocks=[
  ("fields", ["Vehicle registration", "Trailer number", "Driver", "Date and time", "Odometer"]),
  ("table", ["Check", "OK", "Defect", "Details"], [[c, "", "", ""] for c in [
    "Mirrors, cameras and glass", "Windscreen wipers and washers", "Lights, indicators and reflectors", "Horn and dashboard warning lights",
    "Brakes and air leaks", "Steering", "Tyres: tread, cuts, pressure, wheel nut indicators", "Fuel, oil, AdBlue and coolant leaks",
    "Exhaust and emissions", "Body, doors, curtains and security", "Load security and weight", "Tail lift and roll-stops", "Refrigeration unit and temperature display",
    "Coupling (if articulated)", "Number plates and markings", "Tachograph and driver card"]]),
  ("note", "Follow the DVSA walkaround guidance for your vehicle type. Do not drive with a defect that makes the vehicle unroadworthy."),
  ("fields", ["Driver signature", "Defect reported to", "Rectified by and date", "Safe to drive: signed by competent person"])]))

DOCS.append(dict(id="loading-bay-rules", cat="Transport", type="Template", title="Loading bay and visiting driver site rules",
  summary="One-page rules to issue at the gatehouse or goods-in window for visiting drivers.",
  blocks=[
  ("ol", ["Report to goods-in on arrival and follow the marked route at walking pace (site speed limit as signed).",
          "Hi-vis and safety footwear must be worn outside the cab.", "Reverse only on the banksman's signal or where the bay is marked for unassisted reversing.",
          "On the bay: handbrake on, engine off, and hand over keys or use the vehicle restraint as instructed.",
          "Wait in the driver area while loading or unloading. Do not enter the warehouse or the trailer while forklifts are working.",
          "Do not move the vehicle until goods-in returns the keys or the bay light shows green.", "Report any load that has shifted in transit before the doors are opened.",
          "Smoking and vaping only in the designated area.", "In an emergency go to the assembly point shown on the site map."]),
  ("fields", ["Site emergency contact", "Assembly point", "Driver signature and date"])]))

DOCS.append(dict(id="load-plan", cat="Transport", type="Checklist", title="Load plan and load security checklist",
  summary="Plan by weight and drop order, then check securing before departure.",
  blocks=[
  ("fields", ["Vehicle and trailer", "Route / run", "Gross weight limit", "Planned gross weight", "Loader", "Driver"]),
  ("h", "Plan"),
  ("ul", ["Last drop loaded first, first drop nearest the doors.", "Heavy pallets low and over or forward of the axles; spread weight to avoid axle overload after early drops.",
          "Temperature zones separated where multi-temperature."]),
  ("h", "Check before departure"),
  ("table", ["Check", "Y/N"], [[c, ""] for c in ["Load against the headboard or blocked with no gaps", "Straps, bars or nets rated and in good condition",
    "Pallets wrapped and stable", "Curtains and doors secure; seals recorded", "Weight within gross and axle limits", "Driver has inspected and accepted the load"]]),
  ("note", "Follow the DVSA guidance on securing loads on HGVs and goods vehicles.")]))

DOCS.append(dict(id="otif-log", cat="Transport", type="Template", title="OTIF failure and root-cause log",
  summary="Log each failed delivery with a coded root cause so the weekly review targets the real drivers.",
  landscape=True, blocks=[
  ("p", "An order counts as OTIF only if it arrived within the agreed window and complete. Agree the definition with each customer."),
  ("table", ["Code", "Root cause"], [["W1", "Warehouse: short pick or stock not found"], ["W2", "Warehouse: late despatch"], ["T1", "Transport: vehicle or driver late"],
    ["T2", "Transport: breakdown or traffic"], ["C1", "Customer: closed or refused"], ["S1", "Supplier: late or short inbound"], ["P1", "Planning: order received after cut-off"]]),
  ("table", ["Date", "Customer", "Order", "On time? Y/N", "In full? Y/N", "Code", "Detail", "Action and owner"], [[""] * 8 for _ in range(10)])]))

DOCS.append(dict(id="drivers-hours-check", cat="Transport", type="Checklist", title="Drivers' hours and tachograph compliance checklist",
  summary="Weekly transport office checks on planning, downloads, infringements and working time.",
  blocks=[
  ("note", "Summary only. Rules change and exemptions apply: check the current GOV.UK guidance on drivers' hours and tachographs for goods vehicles."),
  ("table", ["Check", "Frequency", "Done"], [
    ["Routes planned within daily driving limits, with 45-minute break after 4.5 hours driving", "Daily", ""],
    ["Driver cards downloaded (at least every 28 days)", "Weekly", ""], ["Vehicle units downloaded (at least every 90 days)", "Monthly", ""],
    ["Infringement report reviewed and discussed with each driver; conversation recorded", "Weekly", ""],
    ["Missing mileage and unknown periods investigated", "Weekly", ""], ["Road transport working time averages checked", "Monthly", ""],
    ["Driver CPC periodic training hours tracked", "Quarterly", ""], ["Licence checks", "Every 3-6 months", ""]])]))

# ---------------- COLD CHAIN ----------------
DOCS.append(dict(id="sop-temp", cat="Cold chain", type="SOP", title="SOP: temperature monitoring for chilled and frozen storage",
  summary="Monitoring frequency, limits, probing, recording and what to do when a reading is out of limit.",
  blocks=[
  ("table", ["Area", "Target", "Alarm / action limit", "Legal or standard limit"], [
    ["Chilled storage", "0 to 5°C", "Above 5°C", "Chilled food must be held at 8°C or below in England, Wales and NI"],
    ["Frozen storage", "-18°C or colder", "Warmer than -15°C", "Product specifications and customer requirements"],
    ["Intake (chilled)", "5°C or below", "Above 8°C: hold and assess", ""], ["Despatch vehicle", "Pre-cooled to set point", "Not at set point", ""]]),
  ("h", "Procedure"),
  ("ol", ["Record chamber temperatures at least twice daily (opening and close), or check the automatic logger and alarm history.",
          "Probe product, not air, when an air reading is out of limit. Clean and disinfect the probe between products.",
          "If out of limit: move product to a working chamber, check door seals and defrost, call refrigeration engineer, and record on the excursion form.",
          "Quality or technical manager decides on release, reject or reduced shelf life.", "Calibrate probes monthly (ice point) and loggers yearly."]),
  ("h", "Daily log"), ("table", ["Date", "Chamber", "AM °C", "PM °C", "Initials", "Action if out of limit"], [[""] * 6 for _ in range(10)])]))

DOCS.append(dict(id="excursion-form", cat="Cold chain", type="Form", title="Temperature excursion corrective action record",
  summary="Record each out-of-limit event, the product affected, the decision and the cause.",
  blocks=[
  ("fields", ["Date and time found", "Area or vehicle", "Reading and how measured (air / product)", "Duration out of limit (from logger)", "Products and quantities affected",
              "Immediate action", "Decision: release / reduced life / reject (and who decided)", "Root cause", "Preventive action, owner and date", "Customer notified? Y/N"])]))

DOCS.append(dict(id="probe-calibration", cat="Cold chain", type="Form", title="Probe thermometer calibration record",
  summary="Monthly ice-point check (and boiling point where used) for every probe, with tolerance and action.",
  blocks=[
  ("p", "Ice point: crushed ice with a little cold water, stir, probe in the centre for 1 minute. Should read between -1°C and +1°C. Boiling point (if used): 99 to 101°C. Out of tolerance: withdraw the probe and replace or send for calibration."),
  ("table", ["Date", "Probe ID", "Ice point °C", "Boiling point °C", "Pass / fail", "Action", "Initials"], [[""] * 7 for _ in range(12)])]))

DOCS.append(dict(id="cold-store-safety", cat="Cold chain", type="Checklist", title="Cold store working safety checklist",
  summary="Cold exposure, entrapment, slips, lighting, MHE and refrigerant hazards in chillers and freezers.",
  blocks=[
  ("table", ["Check", "Y / N / N/A", "Action"], [[c, "", ""] for c in [
    "Doors can be opened from inside; internal release tested monthly", "Entrapment alarm inside each freezer, tested and known",
    "Insulated PPE issued and in good condition (jackets, trousers, gloves, hats, boots)", "Maximum time in freezer and warm-up breaks set and followed",
    "Warm rest area available", "Ice build-up on floors, doors and evaporators controlled", "Lighting adequate and working",
    "MHE suitable for low temperatures; battery performance monitored", "Refrigerant leak detection and alarms tested (ammonia or other)",
    "Lone working controls (check-ins, buddy system)", "Health surveillance or medical questionnaire for freezer workers where appropriate"]])]))

DOCS.append(dict(id="haccp-sd", cat="Cold chain", type="Template", title="HACCP plan template for storage and distribution",
  summary="Process steps, hazards, critical limits, monitoring, corrective actions and verification for a cold-chain site.",
  landscape=True, blocks=[
  ("fields", ["Site", "HACCP team leader", "Team members", "Scope (products and activities)", "Date and version"]),
  ("table", ["Step", "Hazard", "Control", "CCP?", "Critical limit", "Monitoring", "Corrective action", "Records", "Verification"], [
    ["Intake", "Pathogen growth from temperature abuse", "Probe check on receipt", "Yes", "Chilled 8°C max (target 5°C)", "Every delivery", "Hold, assess, reject", "Intake log", "Weekly review"],
    ["Storage", "Pathogen growth", "Chamber control and alarms", "Yes", "Chilled 5°C, frozen -18°C", "Continuous logger, twice daily check", "Move stock, engineer, assess", "Temperature log", "Logger download"],
    ["Storage", "Allergen cross-contact (open product)", "Segregation, labelling", "No (PRP)", "", "Daily housekeeping", "Clean, assess", "Cleaning record", "Audit"],
    ["Picking", "Physical contamination", "Damaged packs removed", "No (PRP)", "", "Visual", "Quarantine", "", ""],
    ["Despatch", "Temperature abuse in transit", "Pre-cooled vehicle, timed loading", "Yes", "Vehicle at set point before loading", "Every load", "Do not load", "Despatch log", "Vehicle download"],
    ["", "", "", "", "", "", "", "", ""]]),
  ("note", "Prerequisite programmes (cleaning, pest control, maintenance, training, supplier approval) underpin the plan. Review the plan at least yearly and after any change.")]))

DOCS.append(dict(id="supplier-visit", cat="Cold chain", type="Template", title="Supplier and grower visit scorecard",
  summary="Score a supplier or grower visit on food safety, capacity, quality, sustainability and fit.",
  landscape=True, blocks=[
  ("fields", ["Supplier", "Visited by", "Date", "Products and seasons"]),
  ("table", ["Area", "What to look for", "Score 1-5", "Evidence / notes"], [
    ["Certification", "Current certificates (for example BRCGS, GLOBALG.A.P., organic certification and conversion status)", "", ""],
    ["Food safety", "HACCP, hygiene, traceability test, pest control", "", ""], ["Capacity and seasonality", "Volumes by week, peak and gaps", "", ""],
    ["Quality", "Specification, grading, shelf life, rejection history", "", ""], ["Cold chain", "Field-to-cool time, cold storage, transport", "", ""],
    ["Commercial", "Price structure, payment terms, minimum orders", "", ""], ["Sustainability", "Water, soil, packaging, labour standards", "", ""],
    ["Relationship", "Responsiveness, openness, contacts", "", ""]]),
  ("fields", ["Total score", "Decision: approve / approve with actions / not approved", "Actions and owners"])]))

# ---------------- LEAN & CI ----------------
DOCS.append(dict(id="huddle", cat="Lean & CI", type="Template", title="Daily huddle board and agenda (SQDCP)",
  summary="A 10-15 minute stand-up covering safety, quality, delivery, cost and people, with an action log.",
  landscape=True, blocks=[
  ("table", ["Time", "Item", "Prompt"], [["2 min", "Safety", "Any incidents or near misses since last huddle? Any hazards today?"],
    ["3 min", "Quality", "Errors, complaints, temperature or stock issues yesterday"], ["3 min", "Delivery", "Yesterday against plan; today's volume, cut-offs and risks"],
    ["2 min", "Cost", "Overtime, agency, waste and damages"], ["2 min", "People", "Absence, training, cover, recognition"], ["3 min", "Actions", "Review open actions; agree new ones with owners and dates"]]),
  ("h", "Board"), ("table", ["", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], [[r] + [""] * 7 for r in ["Safety (green / red)", "Quality", "Delivery %", "Cost", "People"]]),
  ("h", "Action log"), ("table", ["Date raised", "Issue", "Action", "Owner", "Due", "Closed"], [[""] * 6 for _ in range(8)])]))

DOCS.append(dict(id="5s-audit", cat="Lean & CI", type="Checklist", title="5S audit checklist with scoring",
  summary="Score each S from 0 to 4 per area, monthly, and post results on the board.",
  landscape=True, blocks=[
  ("p", "Score: 0 not started, 1 started, 2 partly in place, 3 mostly in place, 4 fully in place and sustained."),
  ("table", ["S", "Question", "Score 0-4", "Notes"], [
    ["Sort", "Only items needed for the work are in the area; red-tag area used", "", ""], ["Sort", "No obsolete stock, broken equipment or old paperwork", "", ""],
    ["Set in order", "Every item has a marked home and is in it", "", ""], ["Set in order", "Floor markings for walkways, locations and staging are clear", "", ""],
    ["Shine", "Floors, racking and equipment clean; cleaning schedule followed", "", ""], ["Shine", "Leaks, damage and hazards reported and fixed", "", ""],
    ["Standardise", "Standard work and visual controls displayed and current", "", ""], ["Standardise", "Shadow boards and labels consistent across areas", "", ""],
    ["Sustain", "Audit done on time with actions closed", "", ""], ["Sustain", "Team can explain the standards", "", ""]]),
  ("fields", ["Area", "Auditor", "Date", "Total (out of 40)", "Previous score"])]))

DOCS.append(dict(id="a3", cat="Lean & CI", type="Template", title="A3 problem-solving template",
  summary="One page from background to follow-up: current condition, root cause, countermeasures and results.",
  landscape=True, blocks=[
  ("fields", ["Title", "Owner", "Team", "Date"]),
  ("table", ["Left side: understand", "Right side: act"], [
    ["1. Background: why this matters (safety, customer, cost)", "5. Countermeasures: what will we change, linked to each root cause"],
    ["2. Current condition: facts and data, process map, where the problem occurs", "6. Plan: who, what, when"],
    ["3. Target: measurable goal and date", "7. Results: before and after data"],
    ["4. Root cause analysis: 5 whys, fishbone, go and see", "8. Follow-up: standardise, share, next problem"]])]))

DOCS.append(dict(id="sop-template", cat="Lean & CI", type="Template", title="Standard operating procedure (SOP) template",
  summary="A consistent SOP layout: purpose, scope, safety, equipment, steps with key points, records and sign-off.",
  blocks=[
  ("fields", ["SOP title", "Reference", "Version", "Date", "Owner", "Approved by", "Linked risk assessment(s)"]),
  ("h", "1. Purpose"), ("p", "Why this task is done and what good looks like."),
  ("h", "2. Scope"), ("p", "Where and to whom it applies."),
  ("h", "3. Safety and PPE"), ("p", "Key hazards from the risk assessment and required PPE."),
  ("h", "4. Equipment and materials"),
  ("h", "5. Steps"), ("table", ["Step", "What to do", "Key point (safety, quality, efficiency)", "Photo"], [[str(i), "", "", ""] for i in range(1, 9)]),
  ("h", "6. Records"), ("h", "7. What to do if something goes wrong"),
  ("h", "Training sign-off"), ("table", ["Name", "Trained by", "Date", "Competent (Y/N)", "Signature"], [[""] * 5 for _ in range(6)])]))

DOCS.append(dict(id="capa", cat="Lean & CI", type="Template", title="Non-conformance, root cause and corrective action log (audit)",
  summary="For audit findings (for example BRCGS): correction, root cause, preventive action and evidence of closure.",
  landscape=True, blocks=[
  ("table", ["NC no.", "Clause", "Finding", "Correction (immediate fix)", "Root cause", "Preventive action", "Owner", "Due", "Evidence of closure", "Reviewed by"], [[""] * 10 for _ in range(8)]),
  ("note", "Correction fixes the specific example. Preventive action fixes the system so it cannot recur. Look across all findings for a shared cause, for example weak document control, and fix it once.")]))

# ---------------- PEOPLE & PLANNING ----------------
DOCS.append(dict(id="labour-plan", cat="People & planning", type="Template", title="Labour planning worksheet (volume to headcount)",
  summary="Turn forecast volume into hours and headcount by activity using measured rates, utilisation and absence.",
  landscape=True, blocks=[
  ("p", "Hours = volume / rate. FTE = hours / (paid hours per shift x utilisation). Headcount to roster = FTE / (1 - absence and holiday allowance)."),
  ("table", ["Activity", "Daily volume", "Unit", "Rate per hour", "Hours", "Utilisation %", "Paid hrs / shift", "FTE", "Absence %", "Headcount"], [
    ["Receiving", "", "pallets", "", "", "85", "8", "", "12", ""], ["Put-away", "", "pallets", "", "", "85", "8", "", "12", ""],
    ["Picking", "", "cases", "", "", "82", "8", "", "12", ""], ["Packing / checking", "", "orders", "", "", "85", "8", "", "12", ""],
    ["Loading", "", "pallets", "", "", "85", "8", "", "12", ""], ["Indirect (cleaning, admin)", "", "hours", "", "", "100", "8", "", "12", ""], ["Total", "", "", "", "", "", "", "", "", ""]]),
  ("ul", ["Use measured or engineered rates, not targets.", "Plan by day and by hour for peaks; decide the flex (overtime, agency, cross-training).", "Compare planned and actual hours weekly and correct the rates."])]))

DOCS.append(dict(id="skills-matrix", cat="People & planning", type="Template", title="Skills and training matrix",
  summary="Who can do what, at what level, and where you are one absence away from a gap.",
  landscape=True, blocks=[
  ("p", "Key: 0 not trained, 1 in training, 2 competent, 3 can train others. Aim for at least three people at level 2 or above for every critical task."),
  ("table", ["Name", "Induction", "Manual handling", "Pallet truck", "Counterbalance FLT", "Reach truck", "Goods-in", "Picking", "Despatch", "Temperature checks", "Fire warden", "First aid"], [[""] * 12 for _ in range(10)] + [["Number competent"] + [""] * 11])]))

DOCS.append(dict(id="induction", cat="People & planning", type="Checklist", title="New starter induction checklist (warehouse and transport)",
  summary="Day one to week four: safety, site rules, systems, buddy, competence sign-off.",
  blocks=[
  ("fields", ["Name", "Start date", "Role", "Line manager", "Buddy"]),
  ("table", ["Item", "Done by", "Date"], [[c, "", ""] for c in [
    "Right to work checked before start", "Site tour: fire exits, assembly point, first aid, welfare", "Site rules: walkways, speed limits, PPE, smoking",
    "PPE issued and signed for", "Relevant risk assessments and SOPs read and signed", "Manual handling training", "Food hygiene / allergen awareness (if food)",
    "Systems log-ins and scanner training", "Introduced to team and buddy", "Equipment training (each item recorded on skills matrix)",
    "Week 1 review with manager", "Week 4 review: competence signed off", "Added to skills matrix"]])]))

DOCS.append(dict(id="absence-rtw", cat="People & planning", type="Form", title="Return-to-work interview form",
  summary="Short, consistent conversation after any absence, with support and trigger-point check.",
  blocks=[
  ("fields", ["Name", "Manager", "Dates absent", "Working days lost", "Reason given", "Fit note received (over 7 calendar days)? Y/N",
              "Is the person fit to return to all duties?", "Adjustments or support needed (phased return, duties, referral)", "Absence in last 12 months and trigger point reached? Y/N",
              "Next steps agreed", "Employee signature and date", "Manager signature and date"]),
  ("note", "Keep it supportive and consistent with your absence policy. See Acas guidance on managing sickness absence.")]))

# ---------------- LEADERSHIP & COMMERCIAL ----------------
DOCS.append(dict(id="first-90", cat="Leadership & commercial", type="Playbook", title="First 90 days plan for a new operations leader",
  summary="Listen, diagnose, then act: what to do in days 1-30, 31-60 and 61-90, and what good looks like at day 90.",
  blocks=[
  ("p", "Core message: listen first, diagnose properly, then act. No reorganisation before day 60 unless safety demands it."),
  ("table", ["Phase", "Focus", "Actions"], [
    ["Days 1-30", "Listen and learn", "Individual conversations with every manager using the same questions: what works, what frustrates you, what would you change, what do you need from me. Time on the floor every shift. Learn the cash, stock and P&L basics."],
    ["Days 31-60", "Share and stabilise", "Play back what you heard. Fix a few small things people have complained about so they see quick value. Agree one simple scorecard per function. Start the weekly operating rhythm."],
    ["Days 61-90", "Embed and decide", "Make people and structure decisions on evidence. Publish a 12-month operations plan agreed with the CEO. First SOPs live and first monthly performance review."]]),
  ("h", "By day 90"),
  ("ul", ["Every manager and function understood", "Expectations and scorecards agreed", "Weekly and monthly rhythms running", "Top SOPs documented", "People and structure decisions made on evidence"]),
  ("h", "People or structure? Diagnostic questions"),
  ("ul", ["Is the role clear, with the authority to deliver it?", "Does the person have the skills, tools and information?", "Is the issue the same across several people (structure) or one (person)?",
          "Has performance been set out clearly and supported?", "Act early and fairly when performance slips: clear expectations, support, a dated review, then a decision."])]))

DOCS.append(dict(id="op-rhythm", cat="Leadership & commercial", type="Playbook", title="Operating rhythm and KPI scorecard",
  summary="Daily, weekly and monthly meetings with inputs, attendees and the KPIs each one owns.",
  landscape=True, blocks=[
  ("table", ["Meeting", "When", "Who", "Length", "Inputs", "Output"], [
    ["Shift huddle", "Daily, start of shift", "Team leader and team", "15 min", "Yesterday v plan, today's volume, safety", "Actions with owners"],
    ["Operations review", "Daily", "Department heads", "20 min", "OTIF, backlog, issues", "Escalations and decisions"],
    ["Weekly performance", "Weekly", "Operations, sales, finance", "60 min", "KPI scorecard, labour plan v actual, cash items", "Corrective actions, forecast"],
    ["Monthly business review", "Monthly", "Leadership team", "2 hrs", "P&L, KPIs, projects, risks", "Priorities and resource decisions"]]),
  ("h", "Scorecard (one page)"),
  ("table", ["KPI", "Owner", "Target", "This week", "Last week", "Trend", "RAG"], [[k, "", "", "", "", "", ""] for k in
    ["Lost time injuries and near misses", "OTIF %", "Pick accuracy %", "Units per labour hour", "Cost per case", "Overtime and agency hours", "Stock accuracy %", "Waste and write-offs", "Absence %", "Debtor days (with finance)"]]),
  ("note", "Manage by exception: discuss only what is amber or red, and every red has an owner and a date.")]))

DOCS.append(dict(id="cash-visibility", cat="Leadership & commercial", type="Playbook", title="Cash and working capital: operations checklist",
  summary="What operations controls that affects cash: stock, waste, invoicing speed, credit notes and supplier terms.",
  blocks=[
  ("table", ["Lever", "Operations action", "Measure"], [
    ["Stock", "Reorder points and safety stock reviewed; slow movers cleared", "Days cover, stock turns"],
    ["Waste", "Short-dated stock reviewed daily, clearance route agreed", "Waste % of sales"],
    ["Invoicing", "Proof of delivery returned same day so invoices go out", "Days from delivery to invoice"],
    ["Credit notes", "Root-cause every credit (short, damaged, late)", "Credit notes % of sales"],
    ["Supplier terms", "Pay to terms, no earlier; challenge minimum order quantities", "Creditor days"],
    ["Capacity", "Overtime and agency against the labour plan", "Labour cost per unit"]]),
  ("p", "Work with finance on a 13-week cash forecast and review the operations lines weekly.")]))

DOCS.append(dict(id="npd-gate", cat="Leadership & commercial", type="Template", title="New product (NPD) stage-gate tracker",
  summary="Track new lines from idea to launch with clear gates for supply, cost, quality and sales readiness.",
  landscape=True, blocks=[
  ("table", ["Gate", "Question", "Evidence needed"], [
    ["0 Idea", "Is there customer demand?", "Customer requests, market data"], ["1 Source", "Can we source it reliably?", "Supplier identified, visit or scorecard, certificates"],
    ["2 Cost", "Does it make margin?", "Landed cost, price, margin, minimum volumes"], ["3 Quality", "Does it meet spec and shelf life?", "Samples, spec, shelf-life test"],
    ["4 Launch ready", "Can we sell and ship it?", "System set-up, labels, sales briefing, first orders"], ["5 Review", "Did it work?", "Sales v forecast at 4 and 12 weeks"]]),
  ("table", ["Product", "Supplier", "Customer / rep", "Current gate", "Next action", "Owner", "Due", "Status"], [[""] * 8 for _ in range(8)])]))

# ---------------- RECRUITMENT ----------------
def jd(id, title, summary, purpose, duties, must, desirable, extra=None):
    b = [("fields", ["Job title", "Reports to", "Location and site", "Hours and shift pattern", "Contract type", "Pay and benefits", "Closing date"]),
         ("h", "Purpose of the role"), ("p", purpose),
         ("h", "Main responsibilities"), ("ul", duties),
         ("h", "Essential"), ("ul", must),
         ("h", "Desirable"), ("ul", desirable)]
    if extra: b += extra
    b += [("note", "Pay must be at least the National Minimum Wage or National Living Wage for the worker's age (National Living Wage £12.71 an hour for those aged 21 and over from 1 April 2026; check GOV.UK for current rates). Avoid wording that could indirectly discriminate, for example asking for 'young and energetic' or a set number of years' experience where skills would do.")]
    return dict(id=id, cat="Recruitment", type="Job description", title=title, summary=summary, blocks=b)

DOCS.append(jd("jd-warehouse-op", "Job description: warehouse operative", "Picking, packing, goods-in and despatch role, with optional MHE duties.",
  "Receive, store, pick, pack and despatch goods safely, accurately and on time, following site procedures and food safety or quality standards where they apply.",
  ["Unload and check deliveries against paperwork; report discrepancies", "Put away stock to the correct location using scanners or the WMS", "Pick and pack orders accurately to deadline", "Wrap, label and stage pallets for despatch", "Operate pallet trucks and, once trained and authorised, other MHE", "Follow safety rules, wear PPE and report hazards and near misses", "Keep work areas clean and tidy (5S)", "Take part in stock counts"],
  ["Right to work in the UK", "Able to follow written and verbal instructions", "Good attention to detail", "Able to do physical work, including lifting within safe limits, with any reasonable adjustments"],
  ["Previous warehouse experience", "Accredited counterbalance or reach truck training", "Scanner or WMS experience", "Food hygiene awareness (food sites)"]))

DOCS.append(jd("jd-team-leader", "Job description: warehouse team leader / shift supervisor", "Leads a shift team to plan, with safety, accuracy and productivity targets.",
  "Lead a shift team to deliver the daily plan safely, accurately and on time, developing people and improving how the work is done.",
  ["Run the start-of-shift huddle: safety, plan, priorities, people", "Allocate labour to activities and adjust through the shift", "Monitor productivity, accuracy and deadlines; act on issues", "Coach, train and sign off team members on the skills matrix", "Carry out return-to-work interviews and first-stage people conversations", "Complete safety walks, MHE check reviews and incident reports", "Hand over clearly to the next shift", "Suggest and lead small improvements"],
  ["Experience leading or supervising a team in a warehouse or similar", "Confident with numbers, rotas and basic IT", "Clear communicator", "Good understanding of warehouse safety"],
  ["IOSH Managing Safely or equivalent", "MHE licence or accredited training", "Level 3 Transport and Warehouse Operations Supervisor apprenticeship or similar"]))

DOCS.append(jd("jd-ops-manager", "Job description: warehouse / operations manager", "Site operational leadership: safety, service, cost, people and continuous improvement.",
  "Run the site's warehouse and transport operation to deliver customer service, safety, quality and cost targets, and build a capable, engaged team.",
  ["Own site safety performance, risk assessments and compliance", "Deliver KPIs: OTIF, accuracy, productivity, cost per unit, stock accuracy", "Plan labour and capacity from forecast volume", "Run the daily, weekly and monthly operating rhythm", "Lead, develop and manage the performance of team leaders and supervisors", "Manage budgets, overtime, agency and equipment spend", "Lead audits (for example BRCGS, customer, internal) and close actions", "Drive continuous improvement and projects"],
  ["Proven operational management in warehousing, distribution or similar", "Strong people leadership", "Good commercial and financial understanding", "Working knowledge of UK health and safety law"],
  ["NEBOSH or IOSH qualification", "CILT membership or qualification", "Lean or continuous improvement training", "Experience in chilled or frozen operations"]))

DOCS.append(jd("jd-hgv-driver", "Job description: HGV driver (Class 1 / Class 2)", "Safe, legal and customer-focused delivery role with daily checks and tachograph compliance.",
  "Deliver and collect goods safely, legally and on time, representing the business professionally to customers.",
  ["Carry out and record the daily walkaround check; report defects", "Drive within drivers' hours and working time rules; use the tachograph correctly", "Check load security and weight before departure", "Deliver to customers, obtain proof of delivery and report issues", "Monitor and record temperatures on chilled or frozen loads", "Couple and uncouple trailers safely (Class 1)", "Follow site rules at depots and customer sites", "Report accidents and incidents straight away"],
  ["Valid Category C or C+E licence as required", "Valid Driver CPC qualification card and digital tachograph card", "Right to work in the UK", "Acceptable licence record, checked regularly"],
  ["Multi-drop or temperature-controlled experience", "Tail-lift or moffett experience", "ADR (if dangerous goods)"],
  [("note", "Licence and Driver CPC checks are needed before employment starts and at regular intervals after.")]))

DOCS.append(jd("jd-transport-planner", "Job description: transport planner", "Plans routes and loads to service, legal and cost targets; manages subcontract hauliers.",
  "Plan and run daily transport so that deliveries are on time, legal and cost effective.",
  ["Plan routes and loads using the routing system and drivers' hours rules", "Allocate drivers and vehicles; manage changes through the day", "Book and manage subcontract hauliers and pallet network freight", "Monitor live progress and update customers on any delay", "Review tachograph infringements and record conversations", "Track OTIF, cost per drop, fill and mileage", "Keep vehicle maintenance and inspection records up to date with the fleet team"],
  ["Experience in transport planning or a transport office", "Good knowledge of drivers' hours and working time rules", "Strong IT skills including routing or telematics systems", "Calm under pressure"],
  ["Transport Manager CPC", "Experience in chilled or multi-drop distribution"]))

DOCS.append(dict(id="interview-bank", cat="Recruitment", type="Template", title="Interview question bank (competency-based) for operations roles",
  summary="Behavioural questions by competency with what good answers include, for operatives, supervisors, managers and drivers.",
  landscape=True, blocks=[
  ("p", "Ask every candidate for the same role the same core questions. Ask for a specific example (situation, task, action, result) and probe what they personally did."),
  ("table", ["Competency", "Question", "A good answer includes"], [
    ["Safety", "Tell me about a time you noticed something unsafe at work. What did you do?", "Stopped or reported it, made it safe, followed up; sees safety as their job"],
    ["Accuracy", "Describe a time you found a mistake in your own or someone else's work.", "Checked, owned it, corrected it, prevented it happening again"],
    ["Teamwork", "Tell me about a busy shift when the team was behind. What did you do?", "Helped others, communicated, stayed calm, kept standards"],
    ["Reliability", "How do you make sure you are on time and ready for every shift?", "Practical routines; honest about any past issues"],
    ["Leading people", "Tell me about a time you had to tackle someone's poor performance or behaviour.", "Clear expectations, private conversation, support, follow-up, fairness"],
    ["Planning", "How do you plan labour for a shift when volume changes at short notice?", "Uses data and rates, flexes resource, communicates, reviews afterwards"],
    ["Improvement", "Tell me about something you changed that made the work better.", "Saw a problem, measured it, involved others, sustained the change"],
    ["Customer focus", "Tell me about a time a customer was unhappy with a delivery.", "Listened, resolved, root cause, kept the customer informed"],
    ["Compliance (drivers)", "Talk me through your daily walkaround check.", "Covers lights, tyres, brakes, load, records defects; will not drive unsafe vehicle"],
    ["Compliance (drivers)", "What would you do if you were going to run out of driving hours before your last drop?", "Calls the planner early, does not break the rules"]]),
  ("h", "Scoring"),
  ("table", ["Score", "Meaning"], [["1", "No relevant example or poor approach"], ["2", "Some evidence, gaps"], ["3", "Meets the standard for the role"], ["4", "Strong, clear evidence"], ["5", "Exceptional, would raise the team's standard"]]),
  ("note", "Do not ask about protected characteristics such as age, marital status, pregnancy, religion or health, except where the law allows (for example about reasonable adjustments). Keep notes factual for at least six months.")]))

DOCS.append(dict(id="interview-scorecard", cat="Recruitment", type="Form", title="Interview scorecard and decision record",
  summary="One sheet per candidate: scores by competency, practical test, decision and reasons.",
  landscape=True, blocks=[
  ("fields", ["Candidate", "Role", "Date", "Interviewers"]),
  ("table", ["Competency", "Score 1-5", "Evidence (what they said or did)"], [[c, "", ""] for c in ["Safety", "Accuracy", "Teamwork", "Reliability", "Leading people (if relevant)", "Planning (if relevant)", "Improvement", "Customer focus", "Practical test / MHE assessment"]]),
  ("fields", ["Total score", "Right to work checked (date and method)", "Licence / certificates checked", "References", "Reasonable adjustments discussed", "Decision: offer / reserve / decline", "Reasons for decision (job-related)", "Signed by interviewers"])]))

DOCS.append(dict(id="recruit-checklist", cat="Recruitment", type="Checklist", title="Recruitment process checklist: from vacancy to first day",
  summary="Plan, advertise, shortlist, interview, check, offer and onboard, with owners and dates.",
  blocks=[
  ("table", ["Stage", "Task", "Owner", "Date"], [
    ["Plan", "Confirm the need, budget and approval; review whether the role or hours should change", "", ""],
    ["Plan", "Update the job description and person specification", "", ""],
    ["Advertise", "Write an inclusive advert with pay, hours and location; choose channels (job boards, agencies, internal, Skills Bootcamps, apprenticeships)", "", ""],
    ["Shortlist", "Score applications against the essential criteria; two people where possible", "", ""],
    ["Interview", "Book interviews; offer reasonable adjustments; use the question bank and scorecard", "", ""],
    ["Assess", "Practical test or MHE assessment on site; site tour", "", ""],
    ["Check", "Right to work check before employment starts; keep copies", "", ""],
    ["Check", "References, licence and Driver CPC checks, DBS only if the role requires it", "", ""],
    ["Offer", "Verbal offer, then written terms; confirm start date, shift, PPE sizes", "", ""],
    ["Prepare", "Set up payroll, systems log-ins, locker, PPE, buddy and induction plan", "", ""],
    ["Day one", "Induction checklist; risk assessments and SOPs briefed; add to skills matrix", "", ""],
    ["Close", "Tell unsuccessful candidates; store records in line with data protection", "", ""]])]))

DOCS.append(dict(id="agency-checklist", cat="Recruitment", type="Checklist", title="Agency worker management checklist",
  summary="Day 1 rights, 12-week equal treatment, induction, training records and agency performance.",
  blocks=[
  ("table", ["Check", "Done"], [[c, ""] for c in [
    "Agency agreement in place, including rates, cancellation and conduct rules",
    "Agency confirms right to work and any licences or certificates for each worker",
    "Agency has current information on your pay and conditions for comparable staff (for 12-week equal treatment)",
    "Day 1: access to canteen, facilities and internal vacancies",
    "Site induction, PPE issued, risk assessments and SOPs briefed, recorded",
    "MHE operators assessed on site before authorisation, even with certificates",
    "Weeks worked tracked for each worker; 12-week date diarised",
    "From week 12: equal basic pay and conditions applied",
    "Monthly agency review: fill rate, attendance, retention, accidents, cost"]]),
  ("note", "See GOV.UK guidance on the Agency Workers Regulations 2010 for the full rules.")]))

DOCS.append(dict(id="probation", cat="Recruitment", type="Form", title="Probation review form (1, 3 and 6 months)",
  summary="Structured reviews against role standards with support, objectives and a clear outcome.",
  blocks=[
  ("fields", ["Name", "Role", "Start date", "Manager", "Review point: 1 / 3 / 6 months"]),
  ("table", ["Area", "Meeting standard? Y / N / Partly", "Evidence and comments"], [[a, "", ""] for a in ["Safety behaviours", "Accuracy and quality", "Productivity against rate", "Attendance and timekeeping", "Teamwork and communication", "Training completed and signed off"]]),
  ("fields", ["Support or training agreed", "Objectives to next review", "Outcome: confirmed / extended (to date) / not confirmed", "Employee comments", "Signatures and date"]),
  ("note", "Raise concerns early and give a fair chance to improve. Follow your probation policy and the Acas Code where a dismissal is possible.")]))

DOCS.append(dict(id="mhe-assessment", cat="Recruitment", type="Form", title="MHE operator assessment and authorisation record",
  summary="Check certificates, assess the operator on your site and equipment, then authorise in writing.",
  landscape=True, blocks=[
  ("fields", ["Operator", "Truck types", "Certificate number and accrediting body", "Certificate verified with the accrediting body? Y/N and date"]),
  ("table", ["Assessment item", "Pass / needs training", "Assessor notes"], [[c, "", ""] for c in [
    "Pre-use check completed correctly", "Seat belt and safe mounting", "Travel: speed, observation, horn at junctions, forks lowered", "Pedestrian awareness and give-way",
    "Picking up and placing loads at height", "Stacking and de-stacking from racking", "Loading and unloading a vehicle at the bay", "Parking and leaving the truck safely", "Knowledge of site rules and capacity plates"]]),
  ("fields", ["Specific job and familiarisation training given", "Authorised to operate (truck types)", "Authorised by", "Date", "Refresher or reassessment due"]),
  ("note", "A certificate alone is not enough: assess the operator in your workplace before authorising (see HSE L117).")]))

DOCS.append(dict(id="job-advert", cat="Recruitment", type="Template", title="Job advert template (inclusive)",
  summary="A clear, fair advert structure with pay, hours, location and how to apply.",
  blocks=[
  ("ol", ["Job title people search for (for example 'Warehouse Operative' rather than an internal grade)",
          "Pay, hours and shift pattern up front",
          "Location and how to get there (parking, public transport, shuttle)",
          "Two or three lines on what the job involves day to day",
          "Essential requirements only; put the rest under 'nice to have'",
          "What you offer: training, MHE licences, progression, benefits",
          "How to apply and the closing date; offer adjustments for the process",
          "Equal opportunities statement"]),
  ("h", "Watch-outs"),
  ("ul", ["Avoid words that imply age, gender or other protected characteristics ('young', 'energetic', 'strong man').", "Ask for skills, not years of experience, where possible.", "Make sure pay meets the minimum wage for every age band you will employ."])]))
