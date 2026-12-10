# Commercial, procurement and commercial operations templates for The Ops Hub.
# Unbranded UK templates. Fill in the [brackets].

C = []
def doc(id, cat, typ, title, summary, blocks, landscape=False):
    d = dict(id=id, cat=cat, type=typ, title=title, summary=summary, blocks=blocks)
    if landscape: d["landscape"] = True
    C.append(d)

def rows(n, cols): return [[""] * cols for _ in range(n)]

COM, PRO, COP = "Commercial", "Procurement", "Commercial operations"

# =============== COMMERCIAL (SELLING) ===============
doc("com-account-plan", COM, "Template", "Customer account plan",
  "One-page plan for a key customer: where you are, where you want to be, and the actions, owners and dates to get there.", [
  ("note", "Write one plan for each key account and review it every quarter, ideally with operations in the room. Keep it to what you will actually do."),
  ("fields", ["Customer", "Account owner", "Operations lead", "Plan period", "Date reviewed"]),
  ("h", "Where we are now"),
  ("table", ["Measure", "Last 12 months", "Target next 12 months"], [
    ["Revenue (£)", "", ""], ["Gross margin (%)", "", ""], ["Cost to serve (% of revenue)", "", ""],
    ["Net contribution (£)", "", ""], ["OTIF / service level (%)", "", ""], ["Debtor days", "", ""],
    ["Share of the customer's spend in our categories (%)", "", ""]]),
  ("h", "The customer"),
  ("fields", ["What the customer is trying to achieve this year", "How they buy (tenders, annual review, ad hoc)", "Their biggest operational pain points", "Contract end or renewal date", "Competitors also supplying them"]),
  ("h", "Relationship map"),
  ("table", ["Name and role", "Influence (H/M/L)", "View of us (+ / = / −)", "Our contact", "Next touchpoint"], rows(6, 5)),
  ("h", "Opportunities and risks"),
  ("table", ["Opportunity or risk", "Value (£ per year)", "Likelihood (%)", "Action", "Owner", "Date"], rows(6, 6)),
  ("h", "Service promises we must keep"),
  ("ul", ["[e.g. delivery window, order cut-off, minimum shelf life on delivery, reporting]"]),
  ("h", "Review"),
  ("fields", ["What went well last quarter", "What we will change", "Agreed with (customer contact) on"])], landscape=True)

doc("com-qbr", COM, "Template", "Quarterly business review (QBR) pack",
  "Agenda and pack structure for a business review with a customer: performance, issues, improvements and the next quarter's plan.", [
  ("note", "Send the pack two working days before the meeting. Lead with the customer's results, not your own news. Agree actions in the meeting and send them in writing the same day."),
  ("fields", ["Customer", "Quarter", "Date and location", "Our attendees", "Customer attendees"]),
  ("h", "Agenda (60 to 90 minutes)"),
  ("ol", ["Actions from the last review: done, late or dropped (5 minutes)",
          "Service performance against the SLA, with failures by root cause (15 minutes)",
          "Volumes and forecast: last quarter against plan, next quarter's outlook (10 minutes)",
          "Issues and how we fixed them; what is still open (10 minutes)",
          "Improvements delivered and savings shared (10 minutes)",
          "Proposals for next quarter: ideas, trials, range or service changes (15 minutes)",
          "Commercial items: pricing, cost changes, contract dates (10 minutes)",
          "Agreed actions, owners and dates (5 minutes)"]),
  ("h", "Service scorecard"),
  ("table", ["KPI", "Target", "Q-1", "This quarter", "Trend", "Comment"], [
    ["OTIF (%)", "", "", "", "", ""], ["Order accuracy (%)", "", "", "", "", ""], ["On-time delivery to window (%)", "", "", "", "", ""],
    ["Shelf life on delivery (days)", "", "", "", "", ""], ["Claims and credits (£ / % of sales)", "", "", "", "", ""],
    ["Complaints (number)", "", "", "", "", ""], ["Invoice accuracy (%)", "", "", "", "", ""]]),
  ("h", "Failures by root cause"),
  ("table", ["Root cause", "Number", "% of failures", "Fix and owner"], rows(5, 4)),
  ("h", "Agreed actions"),
  ("table", ["Action", "Owner (us / customer)", "Due", "Status"], rows(8, 4))], landscape=True)

doc("com-tender", COM, "Template", "Tender and RFQ response planner",
  "Bid or no-bid scoring, a response plan and a compliance checklist for customer tenders and requests for quotation.", [
  ("note", "Decide early whether to bid. A tender you cannot win, or can only win at a loss, costs time you could spend on customers you already have."),
  ("fields", ["Customer / buyer", "Tender reference", "Scope (sites, volumes, services)", "Contract length", "Deadline for questions", "Submission deadline and method"]),
  ("h", "Bid or no-bid"),
  ("table", ["Question", "Score 0 to 5", "Notes"], [
    ["Do we know the customer and the decision makers?", "", ""],
    ["Does the work fit our capability, sites and capacity?", "", ""],
    ["Can we make our target margin at a price likely to win?", "", ""],
    ["Are the contract terms acceptable (liability, payment, volume risk)?", "", ""],
    ["Do we have a clear edge over likely competitors?", "", ""],
    ["Do we have the people and time to write a strong response?", "", ""],
    ["Strategic value (new sector, anchor customer, fills spare capacity)", "", ""]]),
  ("p", "Guide: 25 or more, bid; 18 to 24, bid only with a clear plan to close the gaps; below 18, decline politely and ask to stay on the list."),
  ("h", "Response plan"),
  ("table", ["Section", "Writer", "Reviewer", "Evidence needed", "Draft due", "Done"], rows(8, 6)),
  ("h", "Pricing sign-off"),
  ("fields", ["Cost model completed and checked by", "Assumptions listed (volumes, rates, productivity, inflation)", "Price and margin (%)", "Volume and inflation protection in the offer", "Approved by and date"]),
  ("h", "Before you submit"),
  ("ul", ["Every question answered in the format and word limit asked for", "Mandatory documents attached (insurance, accreditations, accounts, policies)",
          "Clarification questions logged with the answers received", "Pricing in the buyer's format, with assumptions stated",
          "Names, dates and customer name correct throughout", "Submitted before the deadline and receipt confirmed"]),
  ("h", "After the result"),
  ("p", "Ask for feedback whether you win or lose, and record it: price position, scores by section and what the winner did better.")])

doc("com-sla", COM, "Template", "Service level agreement (SLA) and KPI schedule",
  "Schedule of service levels, KPI definitions, measurement and review for a customer contract.", [
  ("note", "Define each KPI so both sides calculate it the same way. Agree what counts as a failure, and what is excluded, before go-live. Take legal advice on any service credits or penalties."),
  ("fields", ["Customer", "Supplier", "Contract reference", "Start date", "Review frequency"]),
  ("h", "Services covered"),
  ("ul", ["[e.g. receipt, storage, picking, despatch, delivery, returns, reporting]"]),
  ("h", "KPI schedule"),
  ("table", ["KPI", "Definition and formula", "Target", "Measured by", "Frequency", "Exclusions"], [
    ["OTIF", "Orders delivered complete and within the agreed window ÷ orders due", "[98%]", "", "Weekly", "Customer-caused delays, force majeure"],
    ["Order accuracy", "Order lines picked correctly ÷ lines picked", "[99.8%]", "", "Weekly", ""],
    ["Dock to stock", "Time from arrival to stock available to pick", "[4 hours]", "", "Weekly", "Unbooked or non-compliant deliveries"],
    ["Stock accuracy", "Locations with correct quantity ÷ locations counted", "[99.5%]", "", "Monthly", ""],
    ["Temperature compliance", "Readings within range ÷ readings taken", "[100%]", "", "Daily", ""],
    ["Order cut-off", "Orders received by [time] despatched the same day", "[100%]", "", "Daily", ""],
    ["Reporting", "Agreed reports sent on time", "[100%]", "", "Monthly", ""]], ),
  ("h", "Customer responsibilities"),
  ("ul", ["Forecasts to the agreed level and timing", "Orders received by the cut-off in the agreed format", "Inbound deliveries booked and compliant (labels, pallets, ASNs)", "Payment within the agreed terms"]),
  ("h", "Failure and escalation"),
  ("table", ["Level", "Trigger", "Who", "Response time"], [
    ["1", "Single failure", "Account manager and site manager", "Same day"],
    ["2", "KPI below target for two consecutive periods", "Operations manager and customer lead", "Recovery plan within 5 working days"],
    ["3", "KPI below target for a quarter", "Directors on both sides", "Meeting within 10 working days"]]),
  ("h", "Service credits (if used)"),
  ("p", "[Describe any service credits, the cap, and how they are calculated. Keep credits proportionate and focused on fixing the cause.]"),
  ("h", "Signed"),
  ("table", ["For the customer", "For the supplier"], [["Name, role, date", "Name, role, date"]])], landscape=True)

doc("com-rate-card", COM, "Template", "3PL rate card and tariff schedule",
  "Price schedule for storage, handling, value-added services and transport, with the assumptions behind it.", [
  ("note", "Price from your cost model, not from a competitor's list. State the assumptions: if volumes, profiles or productivity change, the rates can be reviewed."),
  ("fields", ["Customer", "Site(s)", "Valid from", "Valid until", "Review mechanism (e.g. annual, linked to an index)"]),
  ("h", "Storage"),
  ("table", ["Service", "Unit", "Rate (£)", "Notes"], [
    ["Ambient pallet storage", "per pallet per week", "", "Charged on [peak / average] pallets"],
    ["Chilled pallet storage", "per pallet per week", "", ""],
    ["Frozen pallet storage", "per pallet per week", "", ""],
    ["Shelf or bin storage", "per location per week", "", ""],
    ["Minimum storage charge", "per week", "", ""]]),
  ("h", "Handling"),
  ("table", ["Service", "Unit", "Rate (£)", "Notes"], [
    ["Receipt and put-away", "per pallet", "", "Palletised, labelled and booked"],
    ["Loose-loaded container devanning", "per container", "", "Up to [x] cartons"],
    ["Case pick", "per case", "", ""],
    ["Each pick", "per unit", "", ""],
    ["Order processing", "per order", "", ""],
    ["Despatch", "per pallet", "", ""],
    ["Returns processing", "per unit / per case", "", ""]]),
  ("h", "Value-added services"),
  ("table", ["Service", "Unit", "Rate (£)", "Notes"], [
    ["Labelling and re-labelling", "per unit", "", ""], ["Kitting and bundling", "per kit", "", ""],
    ["Stretch wrapping", "per pallet", "", ""], ["Ad hoc labour", "per hour", "", "Weekday / weekend / bank holiday"],
    ["Stock count (outside the agreed programme)", "per hour", "", ""]]),
  ("h", "Transport"),
  ("table", ["Zone or route", "Per pallet", "Per drop", "Minimum charge", "Fuel surcharge basis"], rows(6, 5)),
  ("h", "Assumptions"),
  ("ul", ["Volumes: [pallets in, cases out, orders per week]", "Profile: [average lines per order, cases per line]",
          "Productivity used: [cases per hour, pallets per hour]", "Payment terms: [x] days", "Rates exclude VAT"])], landscape=True)

doc("com-contract-review", COM, "Checklist", "Customer contract review checklist (before you sign)",
  "Commercial and operational points to check in a customer contract or set of terms before signing.", [
  ("note", "A checklist to brief your lawyer and directors, not legal advice. Have a qualified adviser review any contract with significant value or liability."),
  ("fields", ["Customer", "Contract / terms reference", "Reviewed by", "Date"]),
  ("table", ["Area", "What to check", "OK / Issue", "Notes"], [
    ["Scope", "Services, sites and volumes are clearly described; anything outside scope is chargeable", "", ""],
    ["Volumes", "Minimum volumes or a take-or-pay element if you are investing in people, space or kit", "", ""],
    ["Price", "Rates, what they include, and how and when they are reviewed", "", ""],
    ["Cost changes", "A mechanism for passing on cost increases (index, open book or notice period)", "", ""],
    ["Payment", "Terms in days, invoice dispute process, interest on late payment", "", ""],
    ["Service levels", "KPIs defined and achievable; exclusions listed", "", ""],
    ["Service credits", "Proportionate and capped; not a substitute for damages", "", ""],
    ["Liability", "Cap on liability; exclusion of indirect loss; limits for stock losses (per tonne or per pallet)", "", ""],
    ["Insurance", "Cover required matches what you hold", "", ""],
    ["Stock", "Who owns and insures stock; count tolerances; how losses are settled", "", ""],
    ["Term and exit", "Length, notice period, exit support and who pays for exit costs", "", ""],
    ["Assets and people", "Who owns equipment; TUPE implications at start and exit", "", ""],
    ["Data", "Data protection roles and requirements", "", ""],
    ["Changes", "How changes are agreed and priced", "", ""],
    ["Governing law", "Law and dispute resolution", "", ""]])], landscape=True)

doc("com-price-increase", COM, "Template", "Price increase notice and cost evidence pack",
  "Customer letter and a one-page evidence table to support a price review or cost pass-through.", [
  ("note", "Check your contract for the notice period and the review mechanism before you write. Speak to key customers before the letter arrives."),
  ("h", "Letter"),
  ("p", "[Date]"),
  ("p", "Dear [name],"),
  ("p", "Price review for [services or products] from [date]"),
  ("p", "Over the last [period], the costs of providing your [service] have risen, mainly because of [for example: the National Living Wage increase, energy, fuel and packaging]. We have absorbed part of this through [efficiency measures]. To keep service at the level you expect, we need to adjust our prices by [x]% from [date], in line with [clause or agreement]."),
  ("p", "The attached summary shows the main cost movements. I would welcome the chance to talk this through, and to look at ways we can reduce costs together, such as [order frequency, delivery windows, pallet configuration]."),
  ("p", "Yours sincerely,"),
  ("p", "[Name, role]"),
  ("h", "Cost evidence summary"),
  ("table", ["Cost line", "Share of our cost (%)", "Change since last review (%)", "Source or index", "Impact on price (%)"], [
    ["Labour", "", "", "e.g. National Living Wage, pay award", ""],
    ["Fuel", "", "", "e.g. published fuel price index", ""],
    ["Energy", "", "", "Supplier contract", ""],
    ["Property", "", "", "Rent review", ""],
    ["Packaging and consumables", "", "", "Supplier increases", ""],
    ["Efficiency savings", "", "", "", "(−)"],
    ["Total", "100", "", "", ""]]),
  ("p", "Impact on price = share of cost × change. The total is the increase needed to stand still on margin.")], landscape=True)

doc("com-margin-review", COM, "Template", "Customer profitability and margin review",
  "Rank customers by net contribution after cost to serve, and agree an action for each.", [
  ("note", "Use the Customer P&L and Cost to serve calculators to fill this in. Review twice a year."),
  ("table", ["Customer", "Revenue (£)", "Gross margin (%)", "Cost to serve (£)", "Net contribution (£)", "Net contribution (%)", "Quadrant", "Action"], rows(14, 8)),
  ("h", "Quadrants"),
  ("table", ["Quadrant", "Description", "Typical action"], [
    ["Protect", "High revenue, high contribution", "Keep service excellent; deepen the relationship; plan the renewal early"],
    ["Fix", "High revenue, low contribution", "Review cost to serve: drops, order size, windows; price review"],
    ["Grow", "Low revenue, high contribution", "Look for range and volume growth"],
    ["Reshape or exit", "Low revenue, low contribution", "Minimum order values, delivery charges, fewer drops; exit if no change"]]),
  ("h", "Decisions"),
  ("table", ["Decision", "Owner", "Date", "Outcome"], rows(6, 4))], landscape=True)

doc("com-pricing-policy", COM, "Policy", "Pricing and discount authority policy",
  "Who can set prices and approve discounts, the margin floors, and how exceptions are recorded.", [
  ("note", "Adapt the margin floors and authority levels to your business. Review every year."),
  ("h", "Purpose"),
  ("p", "To protect margin, keep pricing consistent across customers, and make sure every discount or special price is approved at the right level and recorded."),
  ("h", "Principles"),
  ("ul", ["Prices are set from cost and target margin, not from the last price or a competitor's claim.",
          "Every special price has an end date and a reason.",
          "Discounts are linked to something the customer gives in return: volume, order size, payment terms or delivery flexibility.",
          "Prices are never discussed or agreed with competitors."]),
  ("h", "Authority levels"),
  ("table", ["Gross margin on the deal", "Who can approve"], [
    ["At or above [target]%", "Account manager"],
    ["[floor]% to [target]%", "Commercial manager"],
    ["Below [floor]%", "Commercial director and finance"],
    ["Below cost, or contract over £[value] per year", "Managing director"]]),
  ("h", "Records"),
  ("p", "All price changes and exceptions are recorded in [system] with the approver, reason, start and end date. Finance reviews the exceptions list every month."),
  ("h", "Review"),
  ("fields", ["Policy owner", "Approved by", "Date", "Next review"])])

doc("com-range-review", COM, "Template", "Range and product margin review (wholesale)",
  "Score each product line on margin, sales velocity and waste, and decide whether to keep, fix or delist it.", [
  ("note", "Run by category every quarter. A line can earn a good margin percentage and still lose money once waste, credits and handling are counted."),
  ("table", ["Product / SKU", "Sales (£)", "Units per week", "Gross margin (%)", "Waste and credits (% of sales)", "Net margin (%)", "Days of stock", "Decision", "Owner"], rows(16, 9)),
  ("h", "Decision rules (adapt)"),
  ("ul", ["Keep: net margin at or above [x]% and selling at least [y] units a week",
          "Fix: margin or waste outside target: renegotiate cost, change pack size, review price or ordering",
          "Delist: below target for two reviews with no fix; agree a run-out plan with customers",
          "Check substitutes and customer commitments before delisting"])], landscape=True)

# =============== PROCUREMENT (BUYING) ===============
doc("pr-scorecard", PRO, "Template", "Supplier scorecard and quarterly review",
  "Score suppliers on delivery, quality, cost, service and compliance, and run a short quarterly review.", [
  ("note", "Share the scorecard with the supplier. Suppliers improve what they can see measured."),
  ("fields", ["Supplier", "Category", "Review period", "Reviewed by"]),
  ("table", ["Measure", "Weight (%)", "Target", "Actual", "Score (0 to 5)", "Weighted score"], [
    ["On time in full (OTIF)", "30", "", "", "", ""], ["Quality: rejects and complaints", "25", "", "", "", ""],
    ["Cost: price against agreed or market", "20", "", "", "", ""], ["Service: communication and issue response", "15", "", "", "", ""],
    ["Compliance: certificates, audits, documents in date", "10", "", "", "", ""], ["Total", "100", "", "", "", ""]]),
  ("h", "Rating"),
  ("p", "4.0 and above: preferred. 3.0 to 3.9: approved, with actions. Below 3.0: improvement plan, review in 60 days, consider alternatives."),
  ("h", "Actions"),
  ("table", ["Action", "Owner (us / supplier)", "Due", "Status"], rows(6, 4))])

doc("pr-haulier-tender", PRO, "Template", "Haulier and carrier tender pack and rate comparison",
  "What to send carriers, how to compare their rates fairly, and what to check before you award.", [
  ("note", "Give every carrier the same data. Compare the total cost of your real lanes and volumes, not the headline rates."),
  ("h", "Send to carriers"),
  ("ul", ["Lanes or postcode zones, with pallets, drops and weights per week for the last 12 months",
          "Service needed: timed deliveries, tail lift, temperature, tracking, proof of delivery",
          "Collection times and site constraints", "Required insurance and compliance (operator licence, FORS or similar where needed)",
          "Rate format to complete, including fuel surcharge basis and surcharges", "Deadline and contact for questions"]),
  ("h", "Rate comparison (on your real volumes)"),
  ("table", ["Carrier", "Annual cost of lanes (£)", "Fuel surcharge basis", "Surcharges (tail lift, timed, waiting)", "Service score (0 to 5)", "Total cost (£)", "Rank"], rows(6, 7)),
  ("h", "Before you award"),
  ("ul", ["Check the operator licence on the public register and recent compliance history", "Take references from current customers",
          "Agree KPIs, claims process and liability limits in writing", "Plan a trial period on part of the volume"])], landscape=True)

doc("pr-negotiation", PRO, "Template", "Negotiation planner",
  "Plan a supplier or customer negotiation: objectives, walk-away point, what you can trade, and the other side's position.", [
  ("note", "Most negotiations are won in the preparation. Fill this in before the meeting, not after."),
  ("fields", ["Counterparty", "Subject", "Date", "Our team and roles (lead, numbers, notes)"]),
  ("h", "Our position"),
  ("table", ["Item", "Ideal", "Target", "Walk-away"], [["Price", "", "", ""], ["Volume", "", "", ""], ["Payment terms", "", "", ""], ["Contract length", "", "", ""], ["Service levels", "", "", ""]]),
  ("fields", ["Our best alternative if no deal (BATNA)", "Deadline pressure on us"]),
  ("h", "Their position (best guess)"),
  ("fields", ["What they need from this deal", "Their likely alternative if no deal", "Pressure on them (targets, capacity, year end)"]),
  ("h", "What we can trade"),
  ("table", ["We could give", "Cost to us (L/M/H)", "Value to them (L/M/H)", "In return for"], rows(6, 4)),
  ("h", "Plan"),
  ("ul", ["Opening position and who states it", "Questions to ask first", "Points we will not move on", "How we will summarise and confirm agreement in writing"]),
  ("h", "Outcome"),
  ("fields", ["Agreed", "Open points and next steps", "Confirmed in writing on"])])

doc("pr-supplier-contract", PRO, "Checklist", "Supplier contract and terms review checklist",
  "Points to check before you sign a supply agreement or accept a supplier's terms.", [
  ("note", "A checklist to support your review, not legal advice. Take advice for high-value or long contracts."),
  ("table", ["Area", "What to check", "OK / Issue", "Notes"], [
    ["Specification", "Product or service specification attached and measurable", "", ""],
    ["Price", "Fixed period, review dates and how increases are justified", "", ""],
    ["Volume", "Any minimum commitment, and what happens if you buy less", "", ""],
    ["Lead times", "Order lead times, cut-offs and minimum order quantities", "", ""],
    ["Delivery", "Incoterms or delivery terms, booking, pallet and labelling standards", "", ""],
    ["Quality", "Rejection rights, credit process and timescales", "", ""],
    ["Food safety", "Certification, specifications, traceability and recall support (food suppliers)", "", ""],
    ["Payment", "Terms in days; early payment discount", "", ""],
    ["Liability and insurance", "Product liability and public liability cover; caps", "", ""],
    ["Continuity", "Business continuity plan; alternative sites", "", ""],
    ["Ethics", "Modern slavery, ethical trade and environmental commitments", "", ""],
    ["Exit", "Notice period, stock run-down and tooling or packaging ownership", "", ""]])], landscape=True)

doc("pr-supplier-approval", PRO, "Checklist", "New supplier approval and set-up checklist",
  "Checks to complete before a new supplier is approved and set up for ordering and payment.", [
  ("fields", ["Supplier", "Category", "Requested by", "Annual spend estimate (£)", "Risk level (high / medium / low)"]),
  ("table", ["Check", "Evidence", "Done"], [
    ["Company details checked on Companies House", "", ""], ["Financial check (credit report or accounts)", "", ""],
    ["Insurance certificates in date", "", ""], ["Quality or food safety certification (if relevant)", "", ""],
    ["Specification agreed and signed", "", ""], ["Ethical trade and modern slavery questionnaire", "", ""],
    ["Bank details verified by phone to a known number (fraud check)", "", ""], ["Payment terms agreed", "", ""],
    ["Contract or terms signed", "", ""], ["Set up on the purchasing and finance systems", "", ""],
    ["Added to the supplier review schedule", "", ""]]),
  ("p", "Never change a supplier's bank details from an email alone. Confirm by phone using a number you already hold."),
  ("fields", ["Approved by", "Date"])])

doc("pr-rfq", PRO, "Template", "Request for quotation (RFQ) template",
  "Ask suppliers for comparable quotes for goods or services, with a scoring sheet.", [
  ("fields", ["Our company", "Contact", "RFQ reference", "Issue date", "Return by"]),
  ("h", "What we need"),
  ("p", "[Describe the goods or service, quantities, delivery locations and dates, and the standard required.]"),
  ("h", "Please include"),
  ("ul", ["Price per unit and total, excluding VAT", "Lead time and minimum order quantity", "Delivery charges", "Payment terms",
          "Validity period of the quote", "Relevant certificates and two references"]),
  ("h", "How we will compare quotes"),
  ("table", ["Criterion", "Weight (%)"], [["Total cost", "[50]"], ["Quality and specification", "[25]"], ["Delivery and service", "[15]"], ["Sustainability and ethics", "[10]"]]),
  ("h", "Scoring sheet (internal)"),
  ("table", ["Supplier", "Total cost (£)", "Cost score", "Quality score", "Delivery score", "Sustainability score", "Weighted total"], rows(5, 7))], landscape=True)

doc("pr-savings", PRO, "Template", "Spend analysis and savings tracker",
  "See where the money goes by category and supplier, and track savings from idea to delivered.", [
  ("note", "Count a saving only when it shows in the accounts, against a baseline agreed with finance."),
  ("h", "Spend by category (last 12 months)"),
  ("table", ["Category", "Spend (£)", "% of total", "Number of suppliers", "Top supplier share (%)", "Contract in place (Y/N)"], rows(10, 6)),
  ("h", "Savings tracker"),
  ("table", ["Opportunity", "Category", "Baseline (£ per year)", "Target saving (£)", "Stage (idea, agreed, delivered)", "Owner", "Saving delivered (£)"], rows(10, 7))], landscape=True)

# =============== COMMERCIAL OPERATIONS ===============
doc("co-sop", COP, "Process", "Sales and operations planning (S&OP) monthly process",
  "A five-step monthly cycle that balances demand, supply and money, with a meeting agenda and inputs.", [
  ("note", "S&OP joins sales, operations, purchasing and finance into one plan. Start simple: one meeting a month, one set of numbers, decisions recorded."),
  ("h", "The monthly cycle"),
  ("table", ["Step", "When", "Who", "Output"], [
    ["1. Data", "Working day 1 to 2", "Planning / finance", "Last month's actuals, forecast accuracy, stock and service"],
    ["2. Demand review", "Day 3 to 5", "Sales, marketing, planning", "Agreed unconstrained demand for the next 3 to 18 months"],
    ["3. Supply review", "Day 6 to 8", "Operations, purchasing", "Capacity, labour, space, transport and supplier constraints; options"],
    ["4. Pre-S&OP", "Day 9 to 10", "Function heads", "Gaps, scenarios and recommendations with costs"],
    ["5. Executive S&OP", "Day 11 to 12", "Leadership", "Decisions: volumes, inventory, capacity, prices; one agreed plan"]]),
  ("h", "Executive meeting agenda (60 to 90 minutes)"),
  ("ol", ["Last month: sales, service, stock and cost against plan", "Forecast accuracy and bias", "Demand outlook and key risks or opportunities",
          "Supply constraints and options", "Financial view of the plan", "Decisions needed and agreed", "Actions and owners"]),
  ("h", "Decision log"),
  ("table", ["Decision", "Owner", "Date", "Impact"], rows(6, 4))])

doc("co-forecast", COP, "Process", "Demand forecasting process and accuracy tracker",
  "How to build, review and measure the forecast, with forecast accuracy and bias calculations.", [
  ("h", "Process"),
  ("ol", ["Start from history: last year's weekly sales by product and customer, cleaned of one-offs.",
          "Add known events: promotions, new customers, lost lines, seasonality, bank holidays.",
          "Sales and key customers review the numbers; record every change and the reason.",
          "Publish one agreed forecast to operations and purchasing by [day and time].",
          "Measure accuracy and bias every week and discuss the largest errors."]),
  ("h", "How to measure"),
  ("table", ["Measure", "Formula", "Good looks like"], [
    ["Forecast accuracy", "1 − (sum of absolute errors ÷ sum of actual sales)", "[85%+] at product level, weekly"],
    ["Bias", "(sum of forecast − sum of actual) ÷ sum of actual", "Between −5% and +5%; consistently positive means over-forecasting"],
    ["Error by line", "Forecast − actual", "Investigate the top ten errors each week"]]),
  ("h", "Weekly tracker"),
  ("table", ["Product / customer", "Forecast", "Actual", "Error", "Absolute error", "Reason", "Action"], rows(12, 7))], landscape=True)

doc("co-o2c", COP, "Process", "Order to cash process and credit control",
  "From customer order to cash in the bank: steps, owners, controls and the late payment rights available to you.", [
  ("h", "Process"),
  ("table", ["Step", "Owner", "Control"], [
    ["1. New customer credit check and limit set", "Credit control", "Credit report; limit approved by finance"],
    ["2. Order received and checked", "Customer service", "Price, stock and credit limit checked"],
    ["3. Picked, despatched and delivered", "Operations", "Proof of delivery captured"],
    ["4. Invoice raised", "Finance", "Invoice matches order, delivery and agreed price; sent within 1 working day"],
    ["5. Query handling", "Customer service", "Logged with reason code; resolved within [5] working days"],
    ["6. Collection", "Credit control", "Reminder before due date; chase on day 1 overdue"],
    ["7. Escalation", "Finance manager", "Account on stop at [x] days overdue; statutory interest considered"],
    ["8. Cash allocated", "Finance", "Payments matched to invoices daily"]]),
  ("h", "Collection timetable"),
  ("table", ["Day", "Action"], [["−5", "Courtesy reminder for large invoices"], ["+1", "Phone call and email"], ["+7", "Second reminder; account manager informed"],
                                ["+14", "Letter; orders held subject to approval"], ["+30", "Final notice; statutory interest and fixed compensation claimed; consider debt recovery"]]),
  ("h", "Your rights on late payment (UK, business to business)"),
  ("p", "Under the Late Payment of Commercial Debts (Interest) Act 1998 you can claim statutory interest at 8% above the Bank of England base rate, plus a fixed sum of £40, £70 or £100 per invoice depending on its size, and reasonable recovery costs. Check GOV.UK for current guidance. A Commercial Payments Bill introduced in 2026 proposes a 60-day cap on payment terms and stronger enforcement; check its progress before changing terms."),
  ("h", "Measures"),
  ("ul", ["Debtor days (DSO)", "% of invoices disputed and average days to resolve", "Overdue balance by age band", "Bad debt written off (£)"])], landscape=True)

doc("co-claims", COP, "Process", "Claims, credits and deductions process and log",
  "Handle customer claims and deductions consistently, find the root causes and recover what is not valid.", [
  ("h", "Process"),
  ("ol", ["Log every claim the day it arrives, with order, invoice, product, quantity, value and reason code.",
          "Check the evidence: proof of delivery, temperature records, photos, pick records.",
          "Decide within [5] working days: accept, partly accept or reject with evidence.",
          "Raise the credit note or dispute the deduction in writing.",
          "Review claims by reason code every month and fix the top three causes."]),
  ("h", "Reason codes"),
  ("table", ["Code", "Reason"], [["SH", "Short delivered"], ["DM", "Damaged in transit"], ["QL", "Quality or shelf life"], ["TP", "Temperature"],
                                 ["WP", "Wrong product"], ["PR", "Price difference"], ["LT", "Late delivery"], ["UN", "Unexplained deduction"]]),
  ("h", "Claims log"),
  ("table", ["Date", "Customer", "Invoice / order", "Reason code", "Value (£)", "Evidence checked", "Decision", "Credit / dispute ref", "Root cause"], rows(12, 9))], landscape=True)

doc("co-onboarding", COP, "Checklist", "New customer onboarding and go-live checklist",
  "Everything to set up and test before the first order from a new customer ships.", [
  ("fields", ["Customer", "Account manager", "Operations lead", "Planned go-live date"]),
  ("table", ["Area", "Task", "Owner", "Due", "Done"], [
    ["Commercial", "Contract or terms signed; price list loaded and checked", "", "", ""],
    ["Finance", "Credit check, credit limit, invoicing method and contacts", "", "", ""],
    ["Systems", "Customer, delivery points and products set up; EDI or ordering portal tested", "", "", ""],
    ["Service", "SLA agreed; order cut-off and delivery windows confirmed", "", "", ""],
    ["Delivery", "Site access, booking rules, unloading and paperwork requirements", "", "", ""],
    ["Products", "Specifications, labels and shelf-life rules agreed", "", "", ""],
    ["Operations", "Forecast received; labour, stock and transport planned", "", "", ""],
    ["People", "Team briefed; customer contacts and escalation list shared", "", "", ""],
    ["Trial", "Test order picked, delivered and invoiced end to end", "", "", ""],
    ["Review", "Daily call for the first two weeks; first review at 30 days", "", "", ""]])], landscape=True)

doc("co-price-change", COP, "Process", "Price and cost change process",
  "How supplier cost increases are checked, decided and passed through to customer prices on time and accurately.", [
  ("h", "Process"),
  ("ol", ["Supplier notifies a cost change in writing with the effective date and the reason.",
          "Buyer checks the claim against market indices, contract terms and other suppliers.",
          "Negotiate: phasing, volume commitments, longer price hold, or alternatives.",
          "Commercial decides how much to pass on and to which customers, using the margin review.",
          "Customers notified within the contract notice period, with evidence where appropriate.",
          "Prices updated in the system on the effective date; a sample of invoices checked.",
          "Track the recovery: cost increases accepted against price increases achieved."]),
  ("h", "Cost change log"),
  ("table", ["Supplier / cost", "Increase (%)", "Effective date", "Annual impact (£)", "Agreed (%)", "Passed to customers (£)", "Recovery (%)"], rows(10, 7))], landscape=True)

doc("co-implementation", COP, "Plan", "New contract implementation plan",
  "Workstreams, milestones and go-live criteria for starting a large new customer contract or 3PL client.", [
  ("note", "Run implementation as a project with one named lead, a weekly steering meeting with the customer, and go-live criteria agreed in advance."),
  ("h", "Workstreams"),
  ("table", ["Workstream", "Key tasks", "Lead", "Start", "End", "RAG"], [
    ["Commercial", "Contract, rate card, KPIs, reporting", "", "", "", ""],
    ["Site and space", "Layout, racking, storage locations, equipment", "", "", "", ""],
    ["People", "Recruitment, TUPE if any, training, rotas", "", "", "", ""],
    ["Systems", "WMS set-up, interfaces, labels, testing", "", "", "", ""],
    ["Transport", "Routes, carriers, vehicles, delivery points", "", "", "", ""],
    ["Stock transfer", "Plan, counts, reconciliation, cut-over", "", "", "", ""],
    ["Quality and compliance", "Procedures, audits, accreditations", "", "", "", ""],
    ["Communication", "Customer, staff and supplier updates", "", "", "", ""]]),
  ("h", "Go-live criteria"),
  ("ul", ["System testing signed off, including a full order cycle", "Staff trained and rotas in place", "Stock received and counted to agreed accuracy",
          "Contingency plan agreed with the customer", "Hypercare plan: daily review for the first [4] weeks"]),
  ("h", "Risks"),
  ("table", ["Risk", "Likelihood", "Impact", "Mitigation", "Owner"], rows(6, 5))], landscape=True)
