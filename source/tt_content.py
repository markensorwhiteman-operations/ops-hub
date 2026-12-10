# 52 five-minute toolbox talks for warehouse, cold chain and transport teams.
T = []

def tt(n, title, why, points, ask):
    T.append(dict(id=f"tt-{n:02d}", cat="Toolbox talks", type="Toolbox talk", title=f"Toolbox talk {n}: {title}",
        summary=why.split(". ")[0].rstrip(".") + ".",
        blocks=[("note", "A five-minute talk. Read it through first, use a local example if you have one, then ask the questions and record who attended."),
                ("h", "Why it matters"), ("p", why),
                ("h", "Key points"), ("ul", points),
                ("h", "Ask the team"), ("ul", ask),
                ("h", "Attendance"), ("fields", ["Site and area", "Delivered by", "Date"]),
                ("table", ["Name", "Signature", "Name", "Signature"], [["", "", "", ""]] * 8)]))

tt(1, "Pedestrians and vehicles", "Being struck by a vehicle, including forklifts, is one of the main causes of deaths in warehouses and yards. Most happen where people and vehicles share space.",
   ["Use the marked walkways and crossings every time, even for a short trip", "Make eye contact with drivers before crossing their path", "Never walk behind a reversing vehicle or into a working aisle", "Hi-vis on whenever you are on the warehouse floor or yard", "Drivers: sound the horn at junctions and doorways and slow down"],
   ["Where on our site do people take shortcuts?", "Which junction or door feels most dangerous, and why?"])
tt(2, "Forklift pre-use checks", "A defect found before the shift is a repair; one found during the shift can be an accident. The daily check is the operator's first safety control.",
   ["Check every shift before use, using the check sheet or app", "Forks, chains, hydraulics, tyres, brakes, steering, horn, lights and seatbelt", "Any safety defect: take the truck out of use, remove the key, tag it and report it", "Never use a truck someone else has tagged out", "Record the check honestly; a tick without a look is worse than no check"],
   ["What defects have we found recently?", "What happens to a report once you hand it in?"])
tt(3, "Hand pallet trucks", "Pallet trucks look simple, but crushed feet, strains and runaway loads on slopes are common injuries.",
   ["Check wheels, forks and the handle before use", "Push rather than pull where you can, and start slowly", "Keep your feet clear of the wheels and wear safety boots", "Avoid slopes; if you must, keep the load downhill of you and get help", "Lower the forks fully and park out of walkways"],
   ["Where do we struggle with heavy pallets?", "Do we need a powered truck for any flow?"])
tt(4, "Roll cages", "Roll cages cause hand, foot and back injuries and can topple when overloaded or pushed too fast.",
   ["Push, never pull, and use both hands on the handles", "Load heavy items at the bottom and keep within the height limit", "Check wheels and brakes; take damaged cages out of use", "Do not ride on or let cages run free on slopes or tail lifts", "Move one cage at a time unless trained to move more"],
   ["Which cages are damaged right now?", "Where do cages get stuck or pile up?"])
tt(5, "Building and wrapping pallets", "A badly built pallet can collapse in racking, on a trailer or on a customer's dock.",
   ["Heaviest and strongest cases at the bottom", "Interlock layers and keep within the footprint, no overhang", "Respect the height and weight limit for the customer and the racking", "Wrap from the base upwards, overlapping each turn", "Check the pallet itself: no broken boards or missing blocks"],
   ["Have any of our pallets failed at a customer recently?", "What would help us build better pallets?"])
tt(6, "Racking damage: spot it, report it", "Racking collapses start with small, unreported knocks. Reporting damage is never a disciplinary matter; hiding it is.",
   ["Report every knock straight away, even if it looks minor", "Look for bent, split or twisted uprights and beams, and missing beam locks", "Red damage: offload the bay and stop using it", "Never move beams or change layouts without approval", "Keep load notices visible and loads within them"],
   ["Where do trucks hit the racking most?", "Would people feel comfortable reporting a knock?"])
tt(7, "Loading bays", "Vehicles driving away while a forklift is still in the trailer cause serious injuries. Vehicle control at the dock prevents them.",
   ["No loading until the vehicle is restrained or the keys are held", "Check the trailer floor before driving on", "Make sure the leveller lip is fully on the trailer bed", "Close dock doors when no vehicle is on the bay", "Drivers wait in the safe waiting area, not on the dock"],
   ["Has a vehicle ever moved during loading here?", "Is our light or key system always used?"])
tt(8, "Reversing in the yard", "Around a quarter of workplace transport deaths involve reversing vehicles.",
   ["Reverse only in marked areas and only when needed", "Use cameras, sensors and mirrors, and stop if you lose sight", "Banksmen stand where the driver can see them, never behind the vehicle", "Pedestrians stay out of reversing areas", "If in doubt, get out and look"],
   ["Where do we reverse that we could avoid?", "Do visiting drivers know our yard rules?"])
tt(9, "Coupling and uncoupling trailers", "Runaway trucks and trailers during coupling have crushed drivers between vehicles.",
   ["Apply the trailer parking brake before uncoupling", "Do a tug test after coupling", "Never stand between the unit and trailer while either can move", "Lower landing legs on firm ground", "Use three points of contact on the catwalk"],
   ["Do we always apply the trailer brake?", "Is the ground firm where trailers are dropped?"])
tt(10, "Manual handling: plan the lift", "Back and shoulder injuries are the most common reason for lost time in warehouses.",
   ["Think first: can a trolley, truck or lift aid do it?", "Check the weight; if it is marked heavy, get help", "Feet apart, bend the knees, keep the load close, no twisting", "Clear the route before you lift", "Report pain early rather than working through it"],
   ["Which lifts hurt most at the end of a shift?", "Which items should be stored lower?"])
tt(11, "Team lifting", "Two-person lifts go wrong when nobody is in charge of the lift.",
   ["Agree one person to give the commands", "Match heights and strength where possible", "Plan the route and where the load is going", "Lift and lower together on the count", "Stop if anyone says stop"],
   ["Which items should always be team lifts?", "Do we have enough lift aids?"])
tt(12, "Knife safety", "Knife cuts are one of the most frequent warehouse injuries and are almost always preventable.",
   ["Use the safety knife provided, never a snap-off blade", "Cut away from your body and keep the other hand clear", "Wear cut-resistant gloves", "Retract the blade and put the knife in its holster after each cut", "Dispose of blades in the blade box"],
   ["Has anyone been cut recently? How?", "Are there tasks where we could use a different tool?"])
tt(13, "Slips and trips", "Slips and trips are one of the most common causes of serious injuries at work, and most are easy to prevent.",
   ["Clean up spills straight away, or guard them and report them", "Pick up film, straps and packaging as you go", "Report damaged floors, mats and lighting", "Keep walkways clear of stock and equipment", "Wear the footwear provided"],
   ["Where are our wet spots?", "What gets left in walkways most?"])
tt(14, "Clean as you go", "Good housekeeping prevents slips, fires and lost stock, and makes problems visible.",
   ["Everything has a home: put it back after use", "Waste to the right bin: card, film, general, food", "Empty pallets stacked safely in the pallet area", "Five minutes tidy at the end of each shift", "If you see it, sort it or report it"],
   ["What is the untidiest area on site?", "What would make it easier to keep tidy?"])
tt(15, "Working in cold stores", "Cold reduces strength, grip and concentration, and frostbite can develop without you noticing.",
   ["Wear the full cold store PPE every time you go in", "Keep to the time limits and take warm breaks", "Watch for shivering, numbness, confusion or slurred speech in others", "Keep PPE dry; wet clothing loses its warmth", "Tell your manager about health conditions affected by cold"],
   ["Is our cold store PPE in good condition?", "Do the time limits work in practice?"])
tt(16, "Freezer entrapment", "People have died after being trapped in walk-in freezers. The door release and alarm are life-saving equipment.",
   ["Know where the internal door release and alarm button are", "Never block the release with stock or pallets", "Report any fault with the door, release or alarm immediately", "Use the buddy system or tell someone before you go in", "Alarm tests are recorded every week"],
   ["When did we last test the person-trapped alarm?", "Who responds if it goes off?"])
tt(17, "Battery charging", "Lead-acid batteries give off hydrogen when charging, and acid can cause serious burns.",
   ["Charge only in the charging area, with no smoking or flames", "Switch the charger off before connecting or disconnecting", "Face shield, gloves and apron when topping up", "Know where the eye wash station is", "Report damaged cables, connectors or swollen batteries"],
   ["Is the eye wash in date?", "Do we have lithium batteries that need different rules?"])
tt(18, "Changing LPG cylinders", "LPG leaks can cause fires and cold burns.",
   ["Only trained operators change cylinders", "Engine off and valve closed before changing", "Gloves and eye protection on", "Check for leaks after connecting; never use a flame", "Store cylinders upright in the outdoor cage"],
   ["Is the cylinder cage tidy and locked?", "Who do we call if a cylinder is leaking?"])
tt(19, "Fire: raise the alarm, get out", "In a fire, seconds matter. Knowing exactly what to do saves lives.",
   ["Raise the alarm at the nearest call point and shout 'Fire'", "Leave by the nearest safe exit; do not collect belongings", "Make MHE safe: forks down, brake on, power off", "Go to the assembly point and stay there", "Only use an extinguisher if trained and your exit is behind you"],
   ["Where is our assembly point?", "Who sweeps the cold stores in an evacuation?"])
tt(20, "Fire doors and escape routes", "Wedged fire doors and blocked exits let fire and smoke spread and trap people.",
   ["Never wedge fire doors open", "Keep exits and routes clear on both sides", "Report doors that do not close fully", "Do not store anything in stairways or corridors", "Fire exit signs must be visible and lit"],
   ["Which doors get wedged and why?", "Are any exits used for storage?"])
tt(21, "First aid", "Quick first aid reduces the harm from an injury, but only if people know who to call.",
   ["Know who the first aiders are on your shift", "Know where the first aid kits, eye wash and defibrillator are", "Report every injury, however small", "Blue detectable plasters in food areas", "Call 999 for serious injuries; do not move the casualty unless in danger"],
   ["Who is our first aider today?", "Is the nearest kit stocked?"])
tt(22, "Report near misses", "For every serious accident there are many near misses. Each report is a free lesson.",
   ["A near miss is anything that could have hurt someone or damaged something", "Report it the same shift, using the form or app", "Reporting is about fixing the cause, not blaming the person", "Ask what happened to your report", "Share near misses at the huddle"],
   ["What near misses have you seen this week?", "What stops people reporting?"])
tt(23, "PPE: wear it right", "PPE only protects you if it fits, is in good condition and is worn properly.",
   ["Wear the PPE the area or task requires", "Check it before use and replace it when damaged", "Ask for a different size if it does not fit", "Store it properly after use", "PPE is the last line of defence, not a reason to take risks"],
   ["What PPE is uncomfortable to wear, and why?", "Is replacement PPE easy to get?"])
tt(24, "Hi-vis and being seen", "Drivers cannot avoid what they cannot see. Hi-vis and good lighting make people visible.",
   ["Hi-vis on, fastened and clean when on the floor or yard", "Replace faded or dirty hi-vis", "Do not stand in blind spots", "Report broken lights", "Take hi-vis off before smoking or in food areas where required"],
   ["Where on site is it hard to be seen?", "Do visitors get hi-vis?"])
tt(25, "Hearing protection", "Noise-induced hearing loss is permanent and builds up without pain.",
   ["Wear hearing protection in signed zones", "Fit foam plugs properly: roll, pull the ear, insert, hold", "Keep ear defenders clean and seals intact", "Report new noisy equipment", "Attend hearing checks when offered"],
   ["Where do you have to raise your voice to be heard?", "Is the right protection available?"])
tt(26, "Ladders and steps", "Falls from low heights cause serious injuries.",
   ["Use podium or mobile steps rather than ladders where possible", "Check steps before use; report damage", "Three points of contact; do not overreach", "Never stand on the top platform unless designed for it", "Not in MHE aisles without the area being cordoned"],
   ["Are our steps tagged and in date?", "Where do people stand on things they should not?"])
tt(27, "Never climb racking", "Climbing racking can lead to falls and to racking damage or collapse.",
   ["Never climb racking or stand on beams", "Never ride on forks or pallets", "Use an order picker or approved access only", "Report items stuck at height instead of reaching for them", "This is a zero-tolerance rule"],
   ["Why might someone be tempted to climb?", "How do we get stuck items down safely?"])
tt(28, "Working at height on order pickers", "Order pickers lift people, so they need extra care and inspection.",
   ["Gates closed or harness clipped on as the truck requires", "Never lean out or step onto racking", "Check the emergency lowering works and know the rescue plan", "Keep pedestrians out of the aisle", "LOLER examination every six months"],
   ["When did we last practise the rescue plan?", "Is the harness checked every shift?"])
tt(29, "Conveyors and isolation", "Conveyors trap fingers and hands in nip points and rollers, often while clearing jams.",
   ["Stop and isolate before clearing a jam", "Use jam-clearing tools, not hands", "Never remove guards", "Test emergency stops and pull-cords as scheduled", "No loose clothing, gloves near rollers or jewellery"],
   ["Where do jams happen most?", "Does everyone know how to isolate?"])
tt(30, "Baler safety", "Balers can crush and cause fatal injuries if interlocks are defeated.",
   ["Trained and authorised users only, aged 18 or over", "Gate closed before the cycle starts; never reach in", "Check the interlock daily", "Stand clear when ejecting bales", "Move bales with MHE, not by hand"],
   ["Is the interlock check recorded?", "Who is authorised to use the baler?"])
tt(31, "Stretch wrapping", "Hand wrapping strains backs and shoulders, and wrapping machines can trap people.",
   ["Use the wrapping machine or a film dispenser where available", "Keep the area around the pallet clear", "Avoid walking backwards near edges or traffic", "Never enter the machine area while it is running", "Report a wrapper that does not stop when it should"],
   ["Which pallets are hardest to wrap?", "Is the dispenser being used?"])
tt(32, "Chemicals and hazard symbols", "Cleaning chemicals and battery acid can burn skin and eyes and damage lungs.",
   ["Read the label and safety data sheet before use", "Know the hazard pictograms: corrosive, toxic, flammable, harmful", "Never mix chemicals", "Wear the PPE on the COSHH assessment", "Keep chemicals in labelled containers, never in drinks bottles"],
   ["Which chemicals do we use most?", "Where are the safety data sheets kept?"])
tt(33, "Spill response", "A quick, safe response stops a spill becoming an injury or a pollution incident.",
   ["Stop the source if it is safe to do so", "Keep people away and prevent it reaching drains", "Use the spill kit for that substance", "Report it and record it", "Dispose of used absorbent correctly"],
   ["Where are our spill kits?", "Which drains lead straight to a watercourse?"])
tt(34, "Electrical safety", "Damaged cables and plugs cause shocks and fires.",
   ["Look at the plug and cable before you use equipment", "Report scorch marks, cracked plugs or exposed wires", "Do not daisy-chain extension leads", "Keep cables away from MHE routes and wet areas", "Only electricians work on fixed wiring"],
   ["What electrical equipment is used in wet areas?", "Any damaged leads on site now?"])
tt(35, "Phones and distraction", "Looking at a phone for two seconds while driving MHE or walking in the yard is long enough to cause a collision.",
   ["No phone use while driving MHE or vehicles", "Stop somewhere safe to use a phone or scanner", "No headphones on the warehouse floor or yard", "Keep personal phones in lockers or on silent", "Drivers: hands-free only if permitted and safe"],
   ["When are people most tempted to check phones?", "Are scanners mounted where they should be?"])
tt(36, "Fatigue and shift work", "Tired people make more mistakes and have more accidents, especially at night and at the end of long shifts.",
   ["Use your breaks and rest between shifts", "Tell your manager if you are too tired to work safely", "Watch for signs in others: yawning, slow reactions, errors", "Avoid long overtime runs", "Drivers: stop and rest if drowsy; it is never a disciplinary matter"],
   ["When do we feel most tired on this shift?", "Do our shift patterns allow enough rest?"])
tt(37, "Heat in summer", "Warehouses, trailers and cabs can get very hot, leading to heat exhaustion and errors.",
   ["Drink water regularly, before you feel thirsty", "Take extra breaks in cooler areas", "Know the signs: headache, dizziness, nausea, confusion", "Plan heavy work for cooler parts of the day", "Look out for each other, especially new starters"],
   ["Where is it hottest on site?", "Is cool water easy to get?"])
tt(38, "Cold weather and ice", "Ice in the yard and cold at the docks increase slips, strains and vehicle incidents.",
   ["Use gritted routes only", "Wear warm layers and gloves that allow grip", "Take care getting in and out of cabs", "Report icy areas straight away", "Drivers: allow more time and distance"],
   ["Who grits and when?", "Where does ice form first?"])
tt(39, "Hand hygiene in food areas", "Hands are the main route for spreading bacteria to food.",
   ["Wash hands on entry, after breaks, the toilet and handling waste", "Wet, soap, rub for 20 seconds, rinse, dry", "Cover cuts with blue detectable plasters", "Report sickness and diarrhoea before coming to work", "No eating or drinking in food areas"],
   ["Are handwash stations stocked?", "When do people skip handwashing?"])
tt(40, "Allergens", "Allergic reactions can be fatal. Mixing up products or labels puts customers at risk.",
   ["Know the 14 major allergens", "Keep allergen products segregated and clearly labelled", "Clean up spills of allergen products straight away", "Check labels match the product", "Report damaged or leaking allergen packs"],
   ["Which allergen products do we store?", "Where could cross-contact happen?"])
tt(41, "Glass and brittle plastics", "A broken light or visor can contaminate food or packaging.",
   ["Report any breakage immediately; stop work nearby", "Do not clean it up without the breakage procedure", "Exposed product is quarantined", "No glass in food areas unless on the register", "Check light covers and visors are intact"],
   ["What brittle items are in our area?", "Who signs off after a breakage?"])
tt(42, "Temperature control", "Chilled and frozen products must stay in temperature to be safe and legal.",
   ["Probe and record temperatures at intake, storage and despatch", "Act on readings out of limits: quarantine and report", "Keep doors closed and strip curtains intact", "Do not leave product on the dock", "Use a calibrated probe and clean it between products"],
   ["How long does product sit on our dock?", "Who calibrates the probes?"])
tt(43, "Pest sightings", "Pests contaminate food and can fail an audit.",
   ["Report any sighting or droppings straight away", "Do not move bait stations", "Keep doors closed and seals intact", "Clean up spilled product", "Keep food and drink in the canteen"],
   ["Where have we seen signs of pests?", "Are any doors left open?"])
tt(44, "Vehicle daily walkaround", "The daily check finds defects before they become a roadside prohibition or a collision.",
   ["Do the full walkaround before the first journey", "Lights, tyres, wheel nuts, mirrors, brakes, load and coupling", "Report every defect; do not drive with a safety defect", "Record nil defects too", "Recheck after a trailer swap"],
   ["What defects have we found this month?", "Is reporting quick and easy?"])
tt(45, "Load security", "Unsecured loads shift, fall and can overturn vehicles.",
   ["Load heaviest items low and forward, within axle limits", "Use straps, bars or nets suitable for the load", "Check restraints before and during the journey", "Close and secure curtains and doors", "If it moved, stop and re-secure"],
   ["Which loads are hardest to secure?", "Do we have enough straps and bars?"])
tt(46, "Drivers' hours and breaks", "Drivers' hours rules exist because fatigue kills.",
   ["Plan breaks: 45 minutes after 4.5 hours driving", "Know your daily and weekly limits", "Use the tachograph correctly, including manual entries", "Report if a schedule cannot be done legally", "Never drive tired, whatever the schedule says"],
   ["Are our routes realistic?", "What infringements have we had recently?"])
tt(47, "Low bridges", "Bridge strikes damage vehicles, delay trains and can kill.",
   ["Know your vehicle's height and check the cab marker is correct", "Use a truck sat-nav set to your vehicle", "Read the signs: feet and inches and metres", "If in doubt, stop and find another route", "Report any strike immediately"],
   ["Is the height marker right in every cab?", "Which routes have low bridges?"])
tt(48, "Vulnerable road users", "Cyclists and pedestrians are hard to see from a lorry cab, especially at junctions.",
   ["Check mirrors and cameras before moving off and turning", "Look out for cyclists on the inside at left turns", "Give cyclists and horses plenty of room", "Take extra care near schools and shops", "Report near misses with cyclists and pedestrians"],
   ["Where on our routes do we meet most cyclists?", "Do our cameras and sensors work?"])
tt(49, "Delivery sites", "Every customer site is different, and hazards change from day to day.",
   ["Follow the customer's site rules", "Look before reversing; ask for a banksman if needed", "Refuse unsafe access, cellars or steps and report it", "Use the sack truck or tail lift, not your back", "Note hazards for the next driver"],
   ["Which customer sites worry you?", "How do we share site notes?"])
tt(50, "Lone working", "When working alone, there may be nobody to help if something goes wrong.",
   ["Know the check-in arrangements and use them", "Do not do tasks that are banned for lone workers", "Carry a charged phone or lone worker device", "Do not challenge intruders; call 999", "Tell someone if you are delayed"],
   ["Who works alone on our site and when?", "What happens if a check-in is missed?"])
tt(51, "Mental health and asking for help", "One in four people will have a mental health problem each year. Talking early helps.",
   ["It is OK not to be OK", "Look out for changes in colleagues: withdrawn, irritable, tired", "Ask twice: 'How are you, really?'", "Know the support available: managers, mental health first aiders, helplines", "In a crisis, call 999 or Samaritans on 116 123"],
   ["Do people know who the mental health first aiders are?", "What makes it hard to talk about?"])
tt(52, "Speak up and stop the job", "Everyone has the right and the duty to stop work that is unsafe.",
   ["If something looks unsafe, stop and say so", "Nobody will be blamed for stopping a job in good faith", "Report it so the cause can be fixed", "Managers thank people who speak up", "Restart only when it is safe"],
   ["Have you ever felt you could not stop a job?", "What would make speaking up easier?"])
