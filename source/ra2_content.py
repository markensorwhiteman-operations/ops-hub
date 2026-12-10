# Additional sector risk assessments for The Ops Hub (warehouse, cold chain, transport, people).
from docs_content import ra, ALL

R = []
MHSW = "Management of Health and Safety at Work Regulations 1999"

R.append(ra("ra-reach-vna", "Risk assessment: reach trucks, order pickers and narrow aisles",
  "Reach trucks, VNA trucks and order pickers working at height in racking aisles.",
  "Operating reach trucks, very narrow aisle trucks and order pickers to put away and pick at height, including people lifted on order pickers.",
  f"{MHSW}; PUWER 1998; LOLER 1998; Work at Height Regulations 2005; HSE L117.",
  [("Put-away at height", "Load or pallet falling from height", ALL, 3, 5, "Trained and authorised operators only. Pallets checked before lifting. Loads within rated capacity at height. Pedestrians kept out of aisles in use.", 1, 5, "Aisle entry signs and barriers"),
   ("Travel in aisles", "Collision with racking causing damage or collapse", ALL, 3, 5, "Speed limits, guide rails or wire guidance in VNA, end-of-aisle protection, damage reported straight away and location offloaded.", 2, 5, "Weekly racking checks"),
   ("Order picking", "Fall of the operator from the platform", "Operator", 2, 5, "Harness and lanyard or gated platform as designed, never climb out onto racking, LOLER 6-monthly examination.", 1, 5, ""),
   ("Pedestrians", "Person struck in the aisle", "Pedestrians, other operators", 3, 5, "No pedestrians in aisles while trucks operate; aisle-presence detection where fitted; high-visibility clothing.", 1, 5, ""),
   ("Rescue", "Operator stranded at height", "Operator", 2, 4, "Written rescue plan, emergency lowering tested and trained, second person available.", 1, 4, "Test emergency lowering quarterly"),
   ("Battery and charging", "See battery charging risk assessment", "Operator", 2, 3, "Follow battery charging SOP.", 1, 3, "")]))

R.append(ra("ra-battery", "Risk assessment: battery charging and changing",
  "Lead-acid and lithium-ion traction batteries for MHE.",
  "Charging, topping up and changing traction batteries for forklifts, reach trucks and powered pallet trucks in the charging area.",
  f"{MHSW}; COSHH 2002; DSEAR 2002; Electricity at Work Regulations 1989; PUWER 1998.",
  [("Charging", "Hydrogen build-up causing fire or explosion (lead-acid)", ALL, 2, 5, "Dedicated, well-ventilated charging area; no smoking or naked flames; chargers switched off before disconnecting; signs displayed.", 1, 5, ""),
   ("Topping up", "Acid splashes to eyes and skin", "Operator", 3, 3, "Trained staff only; face shield, gloves and apron; automatic watering where possible; eye wash station nearby.", 1, 3, "Check eye wash monthly"),
   ("Battery change", "Crushing during battery removal or roller-bed use", "Operator", 2, 4, "Correct changing equipment used; battery locked in place; feet clear; trained staff.", 1, 4, ""),
   ("Lithium-ion", "Thermal runaway fire from damaged battery or charger", ALL, 2, 5, "Manufacturer's charger only; damaged batteries isolated and reported; fire risk assessment covers charging area; suitable extinguishers.", 1, 5, "Check insurer requirements for lithium"),
   ("Cables", "Trips and damaged cables", "Operator, pedestrians", 3, 2, "Cables stowed, chargers wall-mounted, damaged leads removed from use.", 1, 2, ""),
   ("Spills", "Electrolyte spill", "Operator", 2, 3, "Spill kit with neutraliser at the charging area; spills cleaned and recorded.", 1, 3, "")]))

R.append(ra("ra-lpg", "Risk assessment: LPG cylinder changing and storage",
  "Changing and storing LPG cylinders for counterbalance forklifts.",
  "Storage of full and empty LPG cylinders and changing cylinders on counterbalance trucks.",
  f"{MHSW}; DSEAR 2002; PUWER 1998; Manual Handling Operations Regulations 1992.",
  [("Storage", "Fire or explosion from leaking cylinders", ALL, 2, 5, "Outdoor secure cage, upright, away from drains and ignition sources, signed; no more than needed on site.", 1, 5, ""),
   ("Changing", "Gas release and cold burns", "Operator", 3, 4, "Engine off, valve closed, trained operators, gloves and eye protection, leak check after connection.", 1, 4, ""),
   ("Lifting cylinders", "Back injury or dropped cylinder", "Operator", 3, 3, "Lifting aid or cylinder trolley; correct technique; trained.", 2, 3, "Consider cylinder lift aid"),
   ("Indoor use", "Carbon monoxide build-up in poorly ventilated areas", ALL, 2, 4, "Trucks serviced, emissions checked, not left idling indoors, ventilation adequate, cold stores use electric trucks.", 1, 4, ""),
   ("Delivery", "Supplier vehicle in the yard", ALL, 2, 4, "Deliveries booked, yard rules followed, cage area kept clear.", 1, 4, "")]))

R.append(ra("ra-racking", "Risk assessment: pallet racking use and damage",
  "Static pallet racking: loading, damage and inspection.",
  "Storage of palletised goods in adjustable pallet racking, including loading, damage reporting and inspection.",
  f"{MHSW}; PUWER 1998; Workplace Regulations 1992; HSE HSG76; SEMA guidance.",
  [("Loading", "Overloading beams leading to collapse", ALL, 2, 5, "Load notices on every run; pallet weights known; layout changes only after supplier advice.", 1, 5, ""),
   ("MHE impacts", "Upright damage reducing strength", ALL, 4, 5, "Upright protectors, end-of-aisle barriers, trained drivers, damage reported straight away and graded (green, amber, red).", 2, 5, "Weekly visual checks"),
   ("Damage found", "Continued use of damaged racking", ALL, 3, 5, "Red risk: offload and isolate immediately. Amber: offload within the agreed time and repair. Competent annual inspection.", 1, 5, "Annual SEMA-approved inspection"),
   ("Pallets", "Falling loads from broken or overhanging pallets", ALL, 3, 4, "Pallets inspected before put-away; loads wrapped; mesh decks or anti-collapse mesh where needed.", 1, 4, ""),
   ("Climbing", "Falls from people climbing racking", "Staff", 2, 5, "No climbing; order picker or approved access only; disciplinary rule.", 1, 5, "")]))

R.append(ra("ra-loading-bay", "Risk assessment: loading bays and dock levellers",
  "Vehicles at loading docks, dock levellers and dock doors.",
  "Loading and unloading vehicles at raised docks using dock levellers, dock doors and MHE.",
  f"{MHSW}; Workplace Regulations 1992; PUWER 1998; HSE HSG136.",
  [("Vehicle drive-away", "MHE or person falling between dock and vehicle when the vehicle moves", "MHE operators, drivers", 3, 5, "Vehicle restraint or key-control system used for every vehicle; traffic lights; drivers wait in a safe area.", 1, 5, ""),
   ("Trailer creep", "Gap opening between dock and trailer", "MHE operators", 3, 4, "Restraints or wheel chocks; brakes applied; landing legs down on uncoupled trailers; trailer stands where needed.", 1, 4, ""),
   ("Dock leveller", "Leveller failure or lip not engaged", "MHE operators", 2, 4, "Planned maintenance; pre-use check; LOLER where applicable; lip fully on the trailer bed before entry.", 1, 4, ""),
   ("Open dock edge", "Fall from dock edge", ALL, 3, 4, "Doors closed when no vehicle; edge marking and barriers; good lighting.", 1, 4, ""),
   ("Trailer condition", "MHE breaking through a damaged trailer floor", "MHE operators", 2, 4, "Trailer floor checked before entry; refuse unsafe trailers.", 1, 4, "")]))

R.append(ra("ra-yard", "Risk assessment: yard and workplace transport",
  "Vehicle movements, reversing and pedestrians in the yard.",
  "Movement of HGVs, vans, cars and MHE in the yard, including reversing, parking and pedestrian access.",
  f"{MHSW}; Workplace Regulations 1992; HSE HSG136.",
  [("Reversing", "Pedestrian struck by a reversing vehicle", ALL, 3, 5, "One-way system where possible; reversing only in marked areas; banksman or cameras and sensors; no pedestrians in reversing areas.", 1, 5, "Review yard layout yearly"),
   ("Pedestrian routes", "Person struck while walking through the yard", ALL, 3, 5, "Segregated, marked walkways and crossings; high-visibility clothing; visitor drivers escorted to a safe waiting area.", 1, 5, ""),
   ("Speed", "Collisions from speeding", ALL, 3, 4, "Speed limit signs, humps where suitable, monitoring and enforcement.", 2, 4, ""),
   ("Visibility", "Collisions in poor light or weather", ALL, 3, 4, "Yard lighting maintained; mirrors at blind corners; snow and ice clearance plan.", 1, 4, ""),
   ("Visiting drivers", "Unfamiliar drivers not following site rules", ALL, 3, 4, "Site rules issued at the gate; booking-in; keys or restraint control at docks.", 2, 4, "")]))

R.append(ra("ra-shunting", "Risk assessment: yard shunting and coupling trailers",
  "Shunter movements, coupling and uncoupling semi-trailers.",
  "Moving trailers around the yard with a shunt vehicle and coupling and uncoupling semi-trailers.",
  f"{MHSW}; PUWER 1998; HSE HSG136; HSE guidance on coupling and uncoupling.",
  [("Coupling", "Runaway trailer or tractor unit (driver crushed between vehicles)", "Shunter, drivers", 3, 5, "Trailer park brake applied before uncoupling; tug test after coupling; never stand between vehicles; trained shunters only.", 1, 5, ""),
   ("Landing legs", "Trailer collapse when legs not lowered or on soft ground", "Shunter, others", 2, 5, "Legs lowered on firm ground; check before drawing out the unit.", 1, 5, ""),
   ("Air and electrical lines", "Falls from catwalk and trapped fingers", "Shunter", 3, 3, "Three points of contact; lines connected from ground where possible; anti-slip surfaces; gloves.", 2, 3, ""),
   ("Shunting", "Collision with pedestrians or vehicles", ALL, 3, 5, "Shunting routes and speed limit; beacon and alarm; good visibility; pedestrians segregated.", 1, 5, ""),
   ("Fatigue", "Repetitive climbing and twisting", "Shunter", 3, 2, "Job rotation; ergonomic cab; breaks.", 2, 2, "")]))

R.append(ra("ra-cold-store", "Risk assessment: working in cold stores and freezers",
  "Chilled and frozen chambers down to -25°C.",
  "Picking, put-away, MHE operation and cleaning in chilled rooms and freezers.",
  f"{MHSW}; Workplace Regulations 1992; PPE at Work Regulations 1992; Confined Spaces Regulations 1997 (where relevant).",
  [("Cold exposure", "Cold stress, frostbite, reduced dexterity", "Staff in cold areas", 4, 3, "Insulated PPE issued and worn; time limits and warm breaks; warm rest area and hot drinks; health questionnaire.", 2, 3, "Agree time limits by temperature band"),
   ("Entrapment", "Person locked in a freezer", "Staff", 2, 5, "Internal door release kept clear and tested; person-trapped alarm tested weekly; buddy system; lights on alarm circuit.", 1, 5, "Weekly alarm test log"),
   ("Floors", "Slips on ice and frost", "Staff, MHE operators", 3, 3, "Door seals and strip curtains maintained; ice removed; anti-slip footwear; good housekeeping.", 2, 3, ""),
   ("MHE in cold", "Reduced braking and visibility; condensation", "MHE operators", 3, 4, "Cold-store rated trucks; cab heaters where fitted; speed limits; mirrors kept clear.", 2, 4, ""),
   ("Refrigerant leak", "Asphyxiation or toxic exposure (e.g. ammonia, CO2)", ALL, 2, 5, "Gas detection and alarms where required; maintenance by F-gas or ammonia competent engineers; emergency plan.", 1, 5, "")]))

R.append(ra("ra-manual-handling", "Risk assessment: manual handling of cases and sacks",
  "Lifting, carrying and stacking cases, sacks and totes.",
  "Manual handling of cases, sacks and totes during goods-in, picking, despatch and replenishment.",
  f"{MHSW}; Manual Handling Operations Regulations 1992; HSE L23 and MAC tool.",
  [("Lifting from low or high levels", "Back injury from stooping and reaching", "Operators", 4, 3, "Heavy and fast lines slotted between knee and shoulder; steps for upper levels; training at induction.", 2, 3, "Review slotting quarterly"),
   ("Heavy items", "Strain from items over 20 to 25 kg", "Operators", 3, 4, "Weights marked; team lifts or lifting aids; supplier case weights reviewed.", 2, 4, "Ask suppliers for lighter cases"),
   ("Repetition", "Upper limb disorders from high pick rates", "Operators", 3, 3, "Task rotation; realistic rates; breaks; ART assessment.", 2, 3, ""),
   ("Carrying", "Strain from carrying over distance", "Operators", 3, 3, "Trolleys and pallet trucks provided; short routes.", 1, 3, ""),
   ("Individuals", "Higher risk for new, young, pregnant or returning workers", "Vulnerable workers", 3, 3, "Individual assessments; adjusted duties; supervision for new starters.", 2, 3, "")]))

R.append(ra("ra-picking", "Risk assessment: order picking",
  "Case and each picking from racking, shelving and flow racks.",
  "Picking orders onto pallets, roll cages or totes using pallet trucks, low-level order pickers or trolleys.",
  f"{MHSW}; Manual Handling Operations Regulations 1992; PUWER 1998; Workplace Regulations 1992.",
  [("Building pallets", "Unstable loads falling", "Pickers, others", 3, 3, "Heavy items at the bottom; stable stacking pattern; wrap before moving; height limits.", 1, 3, ""),
   ("Low-level order pickers", "Collisions and feet trapped", "Pickers, pedestrians", 3, 4, "Training and authorisation; speed limits; feet inside the platform; walkways.", 2, 4, ""),
   ("Scanning devices", "Distraction while moving", "Pickers", 3, 3, "Rule: stop to scan; devices mounted on equipment.", 2, 3, ""),
   ("Manual handling", "See manual handling risk assessment", "Pickers", 3, 3, "Slotting by weight and pick frequency; lifting aids.", 2, 3, ""),
   ("Pace and targets", "Rushing leads to injuries and errors", "Pickers", 3, 3, "Rates set from measured standards with allowances; quality measured alongside speed.", 2, 3, "")]))

R.append(ra("ra-knives", "Risk assessment: knives and box cutters",
  "Opening cases, cutting stretch film and strapping.",
  "Use of safety knives and cutters to open cases, remove film and cut strapping.",
  f"{MHSW}; PUWER 1998; PPE at Work Regulations 1992.",
  [("Cutting", "Lacerations to hands and arms", "Operators", 4, 3, "Safety knives with retractable or concealed blades only; cut away from the body; cut-resistant gloves.", 2, 3, "Remove all snap-off blades"),
   ("Strapping", "Cut or whiplash from tensioned strapping", "Operators", 3, 3, "Strap cutters; stand to the side; eye protection.", 1, 3, ""),
   ("Storage", "Blades left in product or on the floor", ALL, 3, 3, "Knives issued and returned; holsters; blade disposal box.", 1, 3, ""),
   ("Food areas", "Blade fragments in product", "Customers", 2, 4, "Knife register and checks; metal-detectable knives; breakage procedure.", 1, 4, "")]))

R.append(ra("ra-wrapping", "Risk assessment: stretch wrapping",
  "Manual and machine stretch wrapping of pallets.",
  "Wrapping pallets with stretch film by hand or using a turntable or robotic wrapper.",
  f"{MHSW}; PUWER 1998; Manual Handling Operations Regulations 1992.",
  [("Hand wrapping", "Back and shoulder strain from walking backwards and bending", "Operators", 4, 2, "Wrapping poles or dispensers; pre-stretched film; avoid walking backwards near hazards.", 2, 2, "Consider a turntable wrapper"),
   ("Hand wrapping", "Trips and dizziness from circling", "Operators", 3, 2, "Clear area around the pallet; rotate tasks.", 2, 2, ""),
   ("Machine wrapping", "Entanglement or crushing by turntable or carriage", "Operators", 2, 4, "Guards and interlocks; emergency stop tested; trained users only; nobody inside the zone while running.", 1, 4, ""),
   ("Film change", "Lifting heavy film rolls", "Operators", 3, 2, "Correct technique; lighter rolls where possible.", 2, 2, "")]))

R.append(ra("ra-baler", "Risk assessment: cardboard baler and compactor",
  "Vertical balers and waste compactors.",
  "Loading cardboard and plastic film into a vertical baler, tying and ejecting bales, and using a waste compactor.",
  f"{MHSW}; PUWER 1998; Management of young people (baler use restrictions); HSE guidance on balers.",
  [("Loading", "Crushing by the platen", "Users", 2, 5, "Interlocked gate tested daily; trained and authorised users aged 18 or over; never reach in while running.", 1, 5, "Weekly interlock check log"),
   ("Ejecting bales", "Bale falling onto the user", "Users", 3, 4, "Follow eject procedure; stand clear; bale weight known.", 1, 4, ""),
   ("Tying", "Cuts from wire or strap", "Users", 3, 2, "Gloves; correct ties.", 1, 2, ""),
   ("Bale handling", "Strain from moving bales", "Users", 3, 3, "Move with pallet truck or forklift only.", 1, 3, ""),
   ("Maintenance", "Unexpected start-up", "Engineers", 2, 5, "Isolate and lock off; competent engineers; thorough examination where required.", 1, 5, "")]))

R.append(ra("ra-conveyor", "Risk assessment: conveyors",
  "Powered roller and belt conveyors.",
  "Operation, clearing jams, cleaning and maintenance of powered conveyors.",
  f"{MHSW}; PUWER 1998.",
  [("Running", "Entanglement at nip points, drives and rollers", "Operators", 3, 4, "Guards fitted; pull-cords and emergency stops tested; no loose clothing or jewellery.", 1, 4, "Monthly e-stop test"),
   ("Jams", "Trapped hands while clearing blockages", "Operators", 3, 4, "Stop and isolate before clearing; jam-clearing tools; trained staff.", 1, 4, ""),
   ("Crossing", "People climbing over or under conveyors", ALL, 3, 3, "Crossover bridges or gates; rule against climbing.", 1, 3, ""),
   ("Falling items", "Items falling from overhead conveyors", ALL, 2, 3, "Side guards and netting; restricted areas under overhead sections.", 1, 3, ""),
   ("Noise", "Hearing damage", "Operators", 2, 3, "Noise assessment; maintenance; hearing protection if needed.", 1, 3, "")]))

R.append(ra("ra-ladders", "Risk assessment: ladders, steps and low-level work at height",
  "Stepladders, kick stools, podium steps and mobile steps.",
  "Short-duration access to high shelving, signage, lights and stock using steps and ladders.",
  f"{MHSW}; Work at Height Regulations 2005; HSE INDG455.",
  [("Using steps", "Fall from steps or ladder", "Staff", 3, 4, "Right equipment for the task (podium or mobile steps preferred); pre-use check; three points of contact; short tasks only.", 2, 4, ""),
   ("Equipment condition", "Defective steps collapsing", "Staff", 2, 4, "Formal inspection every three months; damaged steps removed and tagged.", 1, 4, "Ladder register"),
   ("Overreaching", "Loss of balance", "Staff", 3, 3, "Move the steps; keep belt buckle inside the stiles.", 2, 3, ""),
   ("Location", "Struck by MHE while on steps", "Staff", 2, 4, "Cordon the area; not used in MHE aisles.", 1, 4, ""),
   ("Climbing racking", "Falls", "Staff", 2, 5, "Prohibited.", 1, 5, "")]))

R.append(ra("ra-cleaning", "Risk assessment: cleaning chemicals",
  "Using detergents, sanitisers and floor cleaners.",
  "Cleaning and sanitising warehouse, chiller, welfare and food-contact areas with chemicals.",
  f"{MHSW}; COSHH 2002; PPE at Work Regulations 1992.",
  [("Dilution and use", "Skin and eye contact; dermatitis", "Cleaners, operators", 3, 3, "COSHH assessment and SDS for each product; dosing systems; gloves and eye protection; skin checks.", 1, 3, ""),
   ("Mixing", "Toxic gas from mixing chemicals (e.g. chlorine with acids)", "Cleaners", 2, 4, "Never mix; products labelled; training; storage separated.", 1, 4, ""),
   ("Spraying", "Inhalation of mist", "Cleaners", 3, 2, "Low-pressure application; ventilation; RPE where the assessment requires it.", 1, 2, ""),
   ("Storage", "Spills and unauthorised use", ALL, 2, 3, "Locked, bunded store; spill kit.", 1, 3, ""),
   ("Food contact", "Chemical residue on food surfaces", "Customers", 2, 4, "Food-safe products; rinse steps; verification checks.", 1, 4, "")]))

R.append(ra("ra-lone", "Risk assessment: lone and out-of-hours working",
  "Night shifts, early openings and lone working on site.",
  "People working alone on site, including night shifts, early openings, security checks and weekend cover.",
  f"{MHSW}; HSE INDG73 (lone working).",
  [("Injury or illness", "No one to raise the alarm", "Lone workers", 3, 4, "Check-in calls or lone worker device; agreed escalation if a check-in is missed; first aid training.", 1, 4, ""),
   ("High-risk tasks", "Tasks unsafe for one person", "Lone workers", 3, 4, "No MHE at height, cold store entry or work on machinery when alone unless assessed and controlled.", 1, 4, "List banned lone tasks"),
   ("Violence", "Confrontation with intruders or visitors", "Lone workers", 2, 4, "Secure entry, CCTV, panic alarm, do not challenge intruders, call 999.", 1, 4, ""),
   ("Opening and closing", "Unlit areas and alarms", "Lone workers", 3, 3, "Lighting on timers; routes planned; keyholder procedure.", 1, 3, ""),
   ("Fatigue", "Night work tiredness", "Night workers", 3, 3, "Shift patterns reviewed; breaks; night worker health assessment offered.", 2, 3, "")]))

R.append(ra("ra-multidrop", "Risk assessment: multi-drop delivery driving",
  "Van and rigid deliveries to shops, restaurants and homes.",
  "Driving vans and rigid vehicles on multi-drop routes, including parking, unloading, customer premises and manual handling at drops.",
  f"{MHSW}; Road Traffic Act 1988; drivers' hours rules; HSE INDG382.",
  [("Driving", "Road traffic collision", "Drivers, public", 3, 5, "Licence checks; induction and assessment; realistic routes; no phone use; vehicle checks.", 2, 5, "Telematics review monthly"),
   ("Parking and reversing", "Striking pedestrians at drops", "Public, drivers", 3, 4, "Avoid reversing; cameras and sensors; use a banksman where possible.", 2, 4, ""),
   ("Unloading", "Manual handling with sack trucks and roll cages", "Drivers", 4, 3, "Sack trucks and tail lifts; weights on labels; customer delivery points agreed.", 2, 3, ""),
   ("Customer premises", "Slips, stairs, cellars and dogs", "Drivers", 3, 3, "Site notes for difficult drops; refuse unsafe access; report hazards.", 2, 3, ""),
   ("Cold chain", "Temperature breaks", "Customers", 3, 3, "Doors closed between drops; vehicle temperature monitored.", 1, 3, ""),
   ("Violence", "Aggressive customers or theft", "Drivers", 2, 3, "Do not resist theft; vehicle locked; report incidents.", 1, 3, "")]))

R.append(ra("ra-hgv", "Risk assessment: HGV driving and road risk",
  "Trunking and delivery by heavy goods vehicles.",
  "Driving heavy goods vehicles on public roads, including fatigue, vulnerable road users, loads and roadside breakdowns.",
  f"{MHSW}; Road Traffic Act 1988; drivers' hours and tachograph rules; operator licence undertakings.",
  [("Fatigue", "Collision from tiredness", "Drivers, public", 3, 5, "Plan within drivers' hours and working time; monitor tachograph data; sleep and rest guidance; right to stop.", 2, 5, ""),
   ("Vulnerable road users", "Collisions with cyclists and pedestrians at junctions", "Public", 3, 5, "Mirrors, cameras and sensors; Direct Vision Standard where required (London); training.", 2, 5, ""),
   ("Load security", "Load shift or loss", "Drivers, public", 3, 4, "Load planned and secured; straps and bars checked; weight distribution.", 1, 4, ""),
   ("Bridge strikes", "Vehicle hitting low bridges", "Drivers, public", 2, 5, "Height marker in cab correct; route planning with a truck sat-nav.", 1, 5, ""),
   ("Breakdowns", "Struck while at the roadside", "Drivers", 2, 5, "Breakdown procedure; high-visibility clothing; leave vehicle on motorways and stand behind barriers.", 1, 5, ""),
   ("Defects", "Unroadworthy vehicle", "Drivers, public", 2, 5, "Daily walkaround; defect reporting; PMI schedule.", 1, 5, "")]))

R.append(ra("ra-office", "Risk assessment: office and display screen work",
  "Office, planning and transport office work.",
  "Office-based work including planning, customer service and administration, using display screen equipment.",
  f"{MHSW}; Health and Safety (Display Screen Equipment) Regulations 1992; Workplace Regulations 1992.",
  [("Screen work", "Neck, back and wrist pain; eye strain", "Office staff", 3, 2, "DSE assessments; adjustable chairs and screens; breaks; eye tests on request.", 1, 2, ""),
   ("Housekeeping", "Trips over cables and boxes", "Office staff", 3, 2, "Cable management; storage provided.", 1, 2, ""),
   ("Electrical", "Faulty equipment", "Office staff", 2, 4, "Visual checks; portable appliance inspection.", 1, 4, ""),
   ("Workload", "Stress from peaks and shift patterns", "Office staff", 3, 3, "Workload reviews; cover arrangements; support available.", 2, 3, ""),
   ("Access to the warehouse", "Office staff struck by MHE", "Office staff", 2, 5, "Office staff wear hi-vis and use walkways when entering the warehouse.", 1, 5, "")]))

R.append(ra("ra-expectant", "Risk assessment: new and expectant mothers",
  "Individual assessment template for warehouse and transport roles.",
  "Assessment for an employee who is pregnant, has given birth in the last six months or is breastfeeding. Complete with the employee and review as the pregnancy progresses.",
  f"{MHSW}, regulation 16; Workplace Regulations 1992 (rest facilities); Equality Act 2010; HSE guidance on new and expectant mothers.",
  [("Manual handling", "Strain and injury, increasing as pregnancy progresses", "Employee", 3, 4, "Reduce lifting and carrying; remove heavy and repetitive handling; review monthly.", 1, 4, "Agree adjusted duties"),
   ("Standing and walking", "Fatigue, dizziness", "Employee", 3, 3, "Seating and extra breaks; shorter periods on the floor.", 1, 3, ""),
   ("MHE and vehicles", "Vibration, jolting and collision", "Employee", 2, 4, "Consider alternative duties for MHE and driving roles.", 1, 4, ""),
   ("Cold stores and temperature", "Cold or heat stress", "Employee", 3, 3, "Limit or remove cold store work; warm rest area.", 1, 3, ""),
   ("Chemicals", "Exposure to harmful substances", "Employee", 2, 4, "Review COSHH assessments; remove from exposure where needed.", 1, 4, ""),
   ("Night work and hours", "Fatigue", "Employee", 3, 3, "Offer day work if a doctor advises; review hours.", 1, 3, ""),
   ("Rest", "No suitable rest area", "Employee", 2, 3, "Somewhere to rest and lie down; private room for expressing milk on return.", 1, 3, "")]))

R.append(ra("ra-young", "Risk assessment: young workers (under 18)",
  "Individual assessment for apprentices, work experience and young employees.",
  "Assessment for a worker under 18, considering their inexperience, physical development and awareness of risk.",
  f"{MHSW}, regulation 19; Working Time Regulations 1998 (young workers); HSE guidance on young people at work.",
  [("MHE", "Injury from operating MHE untrained or unsupervised", "Young worker, others", 3, 5, "Only as part of a structured training course with close supervision; otherwise prohibited.", 1, 5, ""),
   ("Machinery", "Balers, conveyors and wrappers", "Young worker", 3, 5, "Not permitted to operate balers, in line with HSE and industry guidance; other machinery only after training and with supervision.", 1, 5, ""),
   ("Manual handling", "Strain from loads beyond capability", "Young worker", 3, 3, "Lighter loads; supervision; training.", 1, 3, ""),
   ("Hours", "Fatigue", "Young worker", 3, 3, "No more than 8 hours a day or 40 a week; 30-minute break after 4.5 hours; no night work except where the law allows.", 1, 3, ""),
   ("Inexperience", "Not recognising hazards", "Young worker", 3, 4, "Named supervisor; induction; regular check-ins; parents or guardians informed of risks for under-school-leaving-age workers.", 1, 4, "")]))

R.append(ra("ra-contractors", "Risk assessment: contractors working on site",
  "Maintenance, building, cleaning and equipment contractors.",
  "Contractors carrying out maintenance, installation, cleaning or building work while the site is operating.",
  f"{MHSW}, regulation 11; CDM 2015 (construction work); HSE HSG159.",
  [("Interface with operations", "Contractors struck by MHE or vehicles", "Contractors", 3, 5, "Work areas segregated; host from site; induction and site rules; work planned around operations.", 1, 5, ""),
   ("Hot work", "Fire", ALL, 2, 5, "Hot work permit; fire watch; extinguishers; area cleared of combustibles.", 1, 5, ""),
   ("Work at height", "Falls; falling objects", "Contractors, staff", 3, 5, "RAMS approved; MEWPs or scaffolds; area below cordoned.", 1, 5, ""),
   ("Isolation", "Unexpected start-up of equipment", "Contractors", 2, 5, "Isolation and lock-off agreed and recorded; permit to work.", 1, 5, ""),
   ("Food safety", "Contamination of product (glass, swarf, dust)", "Customers", 2, 4, "Hygiene rules; product covered or moved; area cleaned and released before use.", 1, 4, ""),
   ("Asbestos", "Disturbing asbestos-containing materials", "Contractors, staff", 1, 5, "Asbestos register shown before any intrusive work.", 1, 5, "")]))

R.append(ra("ra-slips", "Risk assessment: slips, trips and falls",
  "Floors, walkways, stairs and wet areas.",
  "Slips, trips and falls on the same level and on stairs across warehouse, chillers, yard and welfare areas.",
  f"{MHSW}; Workplace Regulations 1992.",
  [("Wet floors", "Slips from spills, condensation and cleaning", ALL, 4, 3, "Spills cleaned straight away; spill kits; cleaning out of hours or signed; anti-slip footwear.", 2, 3, ""),
   ("Debris", "Trips over film, straps and pallets", ALL, 4, 3, "Clean-as-you-go; waste points; housekeeping checks.", 2, 3, ""),
   ("Floor condition", "Trips on damaged floors and drains", ALL, 3, 3, "Defects reported and repaired; marked until fixed.", 1, 3, ""),
   ("Stairs", "Falls on stairs and mezzanines", ALL, 2, 4, "Handrails; anti-slip nosings; lighting; no carrying loads that block the view.", 1, 4, ""),
   ("Outside", "Ice and leaves in the yard", ALL, 3, 3, "Gritting plan; lighting; drainage.", 1, 3, "")]))

R.append(ra("ra-weather", "Risk assessment: severe weather (heat, cold, snow and ice)",
  "Hot spells, cold snaps, snow, ice and high winds.",
  "Working during extreme heat, cold, snow, ice and high winds, in the warehouse, yard and on the road.",
  f"{MHSW}; Workplace Regulations 1992.",
  [("Heat", "Heat stress in warehouses and vehicle cabs", "Staff, drivers", 3, 3, "Ventilation and fans; cool water; extra breaks; adjust heavy work to cooler times; recognise heat illness signs.", 2, 3, "Heat action plan"),
   ("Cold", "Cold stress at docks and in the yard", "Staff", 3, 2, "Warm clothing; heated break areas; dock doors closed.", 1, 2, ""),
   ("Snow and ice", "Slips and vehicle skids in the yard", ALL, 3, 4, "Gritting before shifts; priority routes; grit bins.", 1, 4, ""),
   ("High winds", "Doors, curtainsiders and loose items", ALL, 2, 4, "Secure doors; restrict work on curtainsiders and at height; check forecasts.", 1, 4, ""),
   ("Driving", "Collisions in severe weather", "Drivers, public", 3, 5, "Monitor warnings; delay journeys; driver discretion to stop.", 2, 5, "")]))

R.append(ra("ra-pallets", "Risk assessment: handling and storing wooden pallets",
  "Empty pallet stacks, inspection and repair.",
  "Handling, stacking, inspecting and sorting empty wooden pallets, including pallet stack storage outside.",
  f"{MHSW}; Manual Handling Operations Regulations 1992; Workplace Regulations 1992; fire risk assessment.",
  [("Manual handling", "Back injury and crushed fingers", "Operators", 4, 3, "Move stacks with MHE; two people for single pallets; gloves and boots.", 2, 3, ""),
   ("Stacks", "Toppling stacks", ALL, 3, 4, "Height limit; stacks level and on firm ground; away from walkways.", 1, 4, "Mark stack height limit"),
   ("Damaged pallets", "Collapse in racking or splinters and nails", ALL, 3, 3, "Inspect before use; quarantine damaged pallets; repair by trained staff only.", 1, 3, ""),
   ("Fire", "Pallet stacks fuelling a fire", ALL, 2, 5, "Stored outside away from buildings as the fire risk assessment requires; no smoking nearby.", 1, 5, "")]))
