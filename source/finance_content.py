# Finance templates for The Ops Hub: P&L, budgets, month-end, invoicing, credit control,
# purchase-to-pay, HMRC and Companies House. Unbranded UK templates. Fill in the [brackets].
# Rates and dates checked December 2026; each document tells the reader to check GOV.UK.

F = []
def doc(id, typ, title, summary, blocks, landscape=False):
    d = dict(id=id, cat="Finance", type=typ, title=title, summary=summary, blocks=blocks)
    if landscape: d["landscape"] = True
    F.append(d)

def rows(n, cols): return [[""] * cols for _ in range(n)]
MONTHS = ["Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar"]
CHECK = "Rates, thresholds and deadlines change. Check the current figures on GOV.UK or with your accountant before you rely on them."

# ---------------- P&L, BUDGETS AND MANAGEMENT ACCOUNTS ----------------
doc("fin-site-pl", "Template", "Site P&L: monthly profit and loss",
  "A one-page monthly profit and loss for a site or depot, with budget, actual, variance and last year side by side, and space for the reasons.", [
  ("note", "Use the same layout every month so trends jump out. Put the reason next to every variance over the threshold you agree with finance (for example £1,000 or 5%)."),
  ("fields", ["Business / site", "Month and year", "Prepared by", "Reviewed by", "Variance threshold for comment"]),
  ("h", "Profit and loss"),
  ("table", ["Line", "Actual month (£)", "Budget month (£)", "Variance (£)", "Last year month (£)", "Year to date actual (£)", "Year to date budget (£)", "Reason for variance"], [
    ["Revenue: storage", "", "", "", "", "", "", ""], ["Revenue: handling and picking", "", "", "", "", "", "", ""], ["Revenue: transport", "", "", "", "", "", "", ""],
    ["Revenue: product sales (wholesale)", "", "", "", "", "", "", ""], ["Other revenue (recharges, value-added services)", "", "", "", "", "", "", ""], ["TOTAL REVENUE", "", "", "", "", "", "", ""],
    ["Cost of goods sold (product)", "", "", "", "", "", "", ""], ["GROSS PROFIT", "", "", "", "", "", "", ""],
    ["Direct labour (pay, NI, pension)", "", "", "", "", "", "", ""], ["Agency labour", "", "", "", "", "", "", ""], ["Overtime premium", "", "", "", "", "", "", ""],
    ["Transport: fuel", "", "", "", "", "", "", ""], ["Transport: subcontract hauliers and pallet network", "", "", "", "", "", "", ""], ["Transport: vehicle running and hire", "", "", "", "", "", "", ""],
    ["Packaging and consumables", "", "", "", "", "", "", ""], ["MHE hire and maintenance", "", "", "", "", "", "", ""], ["Waste, claims and stock write-offs", "", "", "", "", "", "", ""],
    ["CONTRIBUTION (gross profit less direct costs)", "", "", "", "", "", "", ""],
    ["Rent and service charge", "", "", "", "", "", "", ""], ["Business rates", "", "", "", "", "", "", ""], ["Energy and utilities", "", "", "", "", "", "", ""],
    ["Site management and admin salaries", "", "", "", "", "", "", ""], ["IT, WMS and telephony", "", "", "", "", "", "", ""], ["Insurance", "", "", "", "", "", "", ""],
    ["Repairs and building maintenance", "", "", "", "", "", "", ""], ["Training, recruitment and PPE", "", "", "", "", "", "", ""], ["Other overheads", "", "", "", "", "", "", ""],
    ["EBITDA", "", "", "", "", "", "", ""], ["Depreciation", "", "", "", "", "", "", ""], ["Central cost allocation", "", "", "", "", "", "", ""], ["OPERATING PROFIT", "", "", "", "", "", "", ""]]),
  ("h", "Key ratios"),
  ("table", ["Ratio", "Actual", "Budget", "Last year"], [
    ["Gross margin (%)", "", "", ""], ["Labour as % of revenue", "", "", ""], ["Agency as % of total labour hours", "", "", ""], ["Cost per unit handled (£)", "", "", ""],
    ["EBITDA margin (%)", "", "", ""], ["Revenue per FTE (£)", "", "", ""]]),
  ("h", "Commentary"),
  ("fields", ["Three things that drove the month", "Risks and opportunities for next month", "Actions agreed, owners and dates"])], landscape=True)

doc("fin-budget", "Template", "Annual budget builder: drivers and assumptions",
  "Build next year's site budget from volume drivers and unit rates rather than last year plus a percentage, with assumptions written down.", [
  ("note", "A budget built from drivers can be flexed when volume changes. Agree the volume forecast with sales and customers first, then work out labour, transport and consumables from measured rates."),
  ("fields", ["Business / site", "Budget year", "Prepared by", "Version and date", "Approved by"]),
  ("h", "1. Volume drivers"),
  ("table", ["Driver", "Unit", "This year actual", "Next year forecast", "Source and confidence"], [
    ["Pallets received", "pallets", "", "", ""], ["Pallets stored (average)", "pallet weeks", "", "", ""], ["Order lines picked", "lines", "", "", ""],
    ["Cases or units despatched", "cases", "", "", ""], ["Deliveries / drops", "drops", "", "", ""], ["Product sales", "£", "", "", ""]]),
  ("h", "2. Rates and assumptions"),
  ("table", ["Assumption", "Value", "Basis"], [
    ["Pick rate (lines per hour)", "", "Measured, last 13 weeks"], ["Receiving rate (pallets per hour)", "", ""], ["Average hourly pay rate (£)", "", "Include pay award and minimum wage changes"],
    ["Employer on-costs (NI and pension, % of pay)", "", "Use the employment cost calculator"], ["Absence and holiday allowance (%)", "", ""], ["Agency charge rate (£ per hour)", "", ""],
    ["Fuel price (£ per litre) and mpg", "", ""], ["Energy unit rate and standing charges", "", "Check contract end dates"], ["Rent, rates and insurance", "", "From leases and invoices"],
    ["Pay award date and %", "", ""], ["Customer price increase date and %", "", ""]]),
  ("h", "3. Budget by month"),
  ("table", ["Line"] + MONTHS + ["Total"], [[x] + [""] * 13 for x in ["Revenue", "Gross profit", "Direct labour", "Agency", "Transport", "Packaging and consumables", "Overheads", "EBITDA"]]),
  ("h", "4. Risks and opportunities not in the numbers"),
  ("table", ["Item", "Value (£)", "Likelihood", "Owner"], rows(5, 4)),
  ("h", "5. Sign-off"),
  ("fields", ["Site manager", "Finance", "Date approved"])], landscape=True)

doc("fin-mgmt-pack", "Template", "Monthly management accounts pack and commentary",
  "What goes into the monthly pack for the board or owners, the order to present it in, and a commentary page that explains the numbers in plain English.", [
  ("note", "Keep the pack the same every month and get it out within ten working days of month end. Lead with what changed and why, not with every line."),
  ("fields", ["Company / business", "Period", "Prepared by", "Date issued"]),
  ("h", "Pack contents and order"),
  ("ol", ["Headline page: revenue, gross margin, EBITDA, cash and three key messages",
          "Profit and loss: month and year to date against budget and last year",
          "Balance sheet: with debtors, stock, creditors and cash highlighted",
          "Cash flow: actual cash movement and the 13-week forecast",
          "Debtors: aged analysis, top overdue accounts and actions",
          "KPIs: service, productivity, safety and people measures",
          "Site or division results: one page each",
          "Forecast for the full year and key risks"]),
  ("h", "Headline numbers"),
  ("table", ["Measure", "Month actual", "Month budget", "YTD actual", "YTD budget", "Full-year forecast"], [
    ["Revenue (£)", "", "", "", "", ""], ["Gross margin (%)", "", "", "", "", ""], ["EBITDA (£)", "", "", "", "", ""], ["Cash at bank (£)", "", "", "", "", ""],
    ["Debtor days", "", "", "", "", ""], ["Stock days", "", "", "", "", ""], ["Headcount (FTE)", "", "", "", "", ""]]),
  ("h", "Commentary"),
  ("fields", ["What went well", "What did not go to plan and why", "Cash position and outlook", "Decisions needed from the board", "Risks for the next three months"])])

doc("fin-variance", "Template", "Budget variance explanation",
  "Break a cost or revenue variance into volume, rate and efficiency so the conversation is about causes, not blame.", [
  ("note", "Most variances have more than one cause. Separate the part caused by volume (more or less work) from the part caused by price or rate, and from the part caused by how efficiently the work was done."),
  ("fields", ["Site / cost centre", "Period", "Line being explained", "Total variance (£)", "Prepared by"]),
  ("h", "The split"),
  ("table", ["Part of the variance", "How to work it out", "£", "Explanation"], [
    ["Volume", "(Actual volume − budget volume) × budget cost per unit", "", ""],
    ["Rate or price", "(Actual rate − budget rate) × actual hours or quantity", "", ""],
    ["Efficiency", "(Actual hours − standard hours for actual volume) × budget rate", "", ""],
    ["Mix", "Change in the mix of work (for example more single-line orders)", "", ""],
    ["One-off items", "Items that will not repeat", "", ""],
    ["Total (should equal the variance)", "", "", ""]]),
  ("h", "Actions"),
  ("table", ["Action", "Expected saving or recovery (£ per month)", "Owner", "Date"], rows(4, 4)),
  ("note", "A cost that rises because volume rose is not a problem if revenue rose with it. Look at cost per unit as well as the total.")])

doc("fin-month-end", "Checklist", "Month-end close checklist for operations",
  "What operations must send to finance at month end, by when, so the accounts are right first time: accruals, stock, credits, labour and fixed assets.", [
  ("note", "Agree a timetable with finance (for example working day 1 to 3) and stick to it. Late or missing accruals are the most common reason a site P&L is wrong."),
  ("fields", ["Business / site", "Month", "Completed by", "Date sent to finance"]),
  ("h", "Checklist"),
  ("table", ["Task", "Due (working day)", "Owner", "Done"], [
    ["Goods received but not invoiced (GRNI) listed with values", "WD1", "", ""],
    ["Accruals for services used but not invoiced (agency, hauliers, maintenance, utilities)", "WD1", "", ""],
    ["Prepayments flagged (insurance, licences, rent paid in advance)", "WD2", "", ""],
    ["Agency hours for the month reconciled to timesheets and supplier statement", "WD1", "", ""],
    ["Overtime and shift premiums submitted to payroll", "WD1", "", ""],
    ["Stock count or cycle count variances investigated and approved", "WD2", "", ""],
    ["Damaged, expired and written-off stock approved and listed", "WD2", "", ""],
    ["Customer credits and claims raised and agreed", "WD2", "", ""],
    ["Recharges to customers invoiced (extra handling, storage, demurrage)", "WD2", "", ""],
    ["Fuel cards and vehicle costs checked against mileage", "WD3", "", ""],
    ["New equipment over the capitalisation limit notified as fixed assets", "WD3", "", ""],
    ["Disposals of equipment notified", "WD3", "", ""],
    ["Draft site P&L reviewed and variances explained", "WD5", "", ""]]),
  ("h", "Accruals schedule"),
  ("table", ["Supplier", "What for", "Period", "Amount (£, excluding VAT)", "Basis (quote, last invoice, PO)", "Reverses next month?"], rows(8, 6))], landscape=True)

doc("fin-cashflow", "Template", "13-week cash flow forecast",
  "A rolling weekly cash forecast: cash in from customers, cash out to suppliers, payroll and HMRC, so you can see a squeeze coming weeks ahead.", [
  ("note", "Update it every week. Compare last week's forecast with what actually happened; the gaps tell you which customers or costs you misjudge."),
  ("fields", ["Business", "Week commencing (week 1)", "Opening bank balance (£)", "Agreed overdraft or facility (£)", "Prepared by"]),
  ("h", "Forecast"),
  ("table", ["Line"] + ["Wk " + str(i) for i in range(1, 14)], [[x] + [""] * 13 for x in [
    "Receipts from customers", "Other receipts (grants, asset sales)", "TOTAL CASH IN",
    "Suppliers and hauliers", "Agency labour", "Net wages", "PAYE and NI to HMRC", "VAT to HMRC", "Pension contributions", "Rent", "Loan and lease payments", "Corporation Tax", "Capital spend", "Other payments", "TOTAL CASH OUT",
    "NET CASH FLOW", "CLOSING BALANCE", "Headroom to facility limit"]]),
  ("h", "Notes and assumptions"),
  ("ul", ["Customer receipts: based on due dates and each customer's actual payment record, not the terms on paper",
          "PAYE and NI: paid electronically to reach HMRC by the 22nd of the month (or the quarter for small employers)",
          "VAT: due one month and seven days after the end of the VAT period for most businesses",
          "Mark any week where the closing balance falls below [amount] and agree actions in advance"]),
  ("note", CHECK)], landscape=True)

doc("fin-capex", "Form", "Capital expenditure request and business case",
  "A short request for spending on equipment, racking, vehicles or systems: what it is, why, what it costs and how quickly it pays back.", [
  ("note", "Keep it to two pages. Show the option of doing nothing, and use costs you can evidence with quotes."),
  ("fields", ["Business / site", "Requested by", "Date", "Item or project", "Total cost (£, excluding VAT)", "Budgeted? (yes / no)"]),
  ("h", "1. What and why"),
  ("fields", ["What problem does this solve?", "What happens if we do nothing?", "Options considered (including leasing or hiring)"]),
  ("h", "2. Costs and benefits"),
  ("table", ["Item", "Year 0 (£)", "Year 1 (£)", "Year 2 (£)", "Year 3 (£)", "Evidence"], [
    ["Purchase and installation", "", "", "", "", "Quote reference"], ["Running and maintenance costs", "", "", "", "", ""],
    ["Labour saving", "", "", "", "", "Time study or measured rate"], ["Other savings (energy, damage, hire avoided)", "", "", "", "", ""],
    ["Extra revenue enabled", "", "", "", "", ""], ["Net cash flow", "", "", "", "", ""], ["Cumulative", "", "", "", "", ""]]),
  ("fields", ["Payback period (months)", "Return on investment (%)", "Safety, compliance or customer reasons not in the numbers"]),
  ("h", "3. Risks"),
  ("table", ["Risk", "How we will manage it"], rows(3, 2)),
  ("h", "4. Approval (follow the authority limits)"),
  ("table", ["Role", "Name", "Signature", "Date"], [["Site manager", "", "", ""], ["Finance", "", "", ""], ["Director", "", "", ""]])])

# ---------------- INVOICING AND CREDIT CONTROL ----------------
doc("fin-invoice", "Template", "Sales invoice template (VAT invoice)",
  "An invoice layout with every detail a full VAT invoice needs, plus the payment details and late payment wording that help you get paid on time.", [
  ("note", "A VAT-registered business must give a VAT invoice to VAT-registered customers. Use a full VAT invoice for supplies over £250; a simplified invoice is allowed at £250 or less. Number invoices in an unbroken sequence. " + CHECK),
  ("fields", ["Company full legal name (as on the certificate of incorporation)", "Registered office address", "Company number and place of registration", "VAT registration number", "Contact for invoice queries (email and phone)"]),
  ("h", "Invoice details"),
  ("fields", ["Invoice number (unique, sequential)", "Invoice date", "Time of supply (tax point) if different", "Customer name and address", "Customer purchase order or reference", "Delivery or service period"]),
  ("h", "Lines"),
  ("table", ["Description of goods or services", "Quantity", "Unit price (£, excl. VAT)", "VAT rate (%)", "Net amount (£)", "VAT (£)"], rows(8, 6)),
  ("table", ["Totals", "£"], [["Total excluding VAT", ""], ["Total VAT (in sterling)", ""], ["Discount offered (if any)", ""], ["Total payable", ""]]),
  ("h", "Payment"),
  ("fields", ["Payment terms (e.g. 30 days from invoice date)", "Due date", "Bank name, sort code and account number", "Payment reference to quote"]),
  ("p", "We will never change our bank details by email alone. If you receive a message saying our details have changed, call us on our usual number before paying."),
  ("p", "Late payment: we reserve the right to claim interest and compensation under the Late Payment of Commercial Debts (Interest) Act 1998."),
  ("h", "Special cases to show on the invoice"),
  ("ul", ["Reverse charge: state that the customer must account for the VAT", "Zero-rated or exempt lines: show them separately with a 0% or exempt marker",
          "Foreign currency invoices: still show the UK VAT amount in sterling", "Credit notes: use a separate numbered credit note that refers to the original invoice"])])

doc("fin-credit-note", "Template", "Credit note template",
  "A credit note that cancels or reduces an invoice correctly, with the link back to the original invoice and the reason, so VAT and the ledger stay right.", [
  ("note", "Never edit or delete an issued invoice. Raise a credit note, then a new invoice if needed. Agree the reason code with the customer so credits can be analysed."),
  ("fields", ["Company name, address and VAT number", "Credit note number (own sequence)", "Date", "Customer name and address", "Original invoice number and date", "Reason code"]),
  ("table", ["Description", "Quantity", "Unit price (£, excl. VAT)", "VAT rate (%)", "Net (£)", "VAT (£)"], rows(5, 6)),
  ("table", ["Totals", "£"], [["Total credit excluding VAT", ""], ["VAT credited", ""], ["Total credit", ""]]),
  ("h", "Reason codes"),
  ("table", ["Code", "Reason", "Owner of the root cause"], [
    ["PR", "Pricing error", "Commercial"], ["SH", "Short or missing delivery", "Warehouse"], ["DM", "Damaged in transit or handling", "Transport / warehouse"],
    ["QU", "Quality or shelf life", "Supplier / goods-in"], ["LT", "Late delivery penalty", "Transport"], ["AD", "Administration or duplicate invoice", "Finance"], ["GW", "Goodwill (approved)", "Commercial"]]),
  ("fields", ["Approved by (within authority limit)", "Root cause action raised? (reference)"])])

doc("fin-invoicing", "Process", "Invoicing procedure: accurate and on time",
  "How to get invoices out quickly and right first time, handle disputes, and prepare for mandatory e-invoicing of VAT invoices from April 2029.", [
  ("note", "Every day an invoice is late or wrong adds a day to when you are paid. Measure invoice accuracy and days from delivery to invoice."),
  ("fields", ["Organisation", "Process owner", "Date of issue", "Review date"]),
  ("h", "Steps"),
  ("table", ["Step", "What happens", "Who", "Standard"], [
    ["1. Capture", "Proof of delivery, storage counts and chargeable extras recorded in the system the same day", "Operations", "Same day"],
    ["2. Check", "Prices checked against the agreed rate card or price file; purchase order number present where the customer needs one", "Billing", "Before invoicing"],
    ["3. Raise", "Invoice raised with all VAT details and sent in the customer's required format or portal", "Billing", "Within 1 working day of delivery or period end"],
    ["4. Confirm", "Large or new-customer invoices confirmed as received and approved", "Credit control", "Within 5 days"],
    ["5. Dispute", "Queries logged with a reason code, owner and target date; undisputed part of the invoice still collected", "Credit control", "Resolved within 10 days"],
    ["6. Credit", "Credit notes raised only with approval and root-cause code", "Billing", "Within authority limits"],
    ["7. Review", "Monthly review of accuracy, disputes by cause, and days to invoice", "Finance and operations", "Monthly"]]),
  ("h", "Measures"),
  ("table", ["Measure", "Target", "Actual"], [["Invoices raised within 1 day (%)", "", ""], ["Invoice accuracy (no credit needed) (%)", "", ""], ["Disputes per 100 invoices", "", ""], ["Average days to resolve a dispute", "", ""]]),
  ("h", "Getting ready for e-invoicing (April 2029)"),
  ("ul", ["From 1 April 2029, VAT-registered businesses will have to issue and receive VAT invoices as structured e-invoices for business-to-business and business-to-government sales",
          "The UK model will use the Peppol network; detailed requirements are due between October 2027 and April 2028",
          "Ask your accounting or ERP software supplier about their e-invoicing plans now",
          "Clean up customer and supplier master data: legal names, VAT numbers and addresses",
          "PDF invoices sent by email will not count as e-invoices once the mandate starts"]),
  ("note", CHECK)])

doc("fin-credit-app", "Form", "Customer credit account application",
  "A credit application form for new business customers, with the checks to run before you agree a credit limit and the terms they sign up to.", [
  ("note", "Do the checks before the first delivery on credit. Set a limit you can live with if the customer fails, and review it at least once a year."),
  ("h", "Part A: to be completed by the customer"),
  ("fields", ["Full legal name of business", "Trading name (if different)", "Company number", "VAT number", "Registered office address", "Delivery address(es)",
              "Accounts payable contact (name, email, phone)", "Purchase order required? (yes / no)", "Expected monthly spend (£)", "Bank name (for reference only)", "Signed by (name, position)", "Date"]),
  ("p", "By signing, the customer agrees to our terms and conditions of sale, including payment within [30] days of invoice date and our right to claim statutory interest and compensation on late payments."),
  ("h", "Part B: checks (internal)"),
  ("table", ["Check", "Result", "Done by", "Date"], [
    ["Company status and filing history checked on Companies House", "", "", ""], ["Credit report obtained and score recorded", "", "", ""],
    ["Directors' other companies reviewed for failures", "", "", ""], ["Trade references (if no credit history)", "", "", ""],
    ["VAT number validated", "", "", ""], ["Sanctions or fraud red flags", "", "", ""]]),
  ("h", "Part C: decision"),
  ("fields", ["Credit limit agreed (£)", "Payment terms", "Security required (guarantee, deposit, insurance)", "Approved by (within authority limit)", "Review date"])])

doc("fin-chasing", "Template", "Debt chasing letters: reminder to letter before action",
  "A set of business-to-business payment chasers, from a friendly reminder to a letter before action, with statutory interest and the fixed compensation sums.", [
  ("note", "Chase on a fixed timetable and keep a note of every contact. For business-to-business debts, you can claim statutory interest at 8% above the Bank of England base rate and a fixed sum: £40 for debts under £1,000, £70 for £1,000 to £9,999.99 and £100 for £10,000 or more. " + CHECK),
  ("h", "Timetable"),
  ("table", ["When", "Action", "Who"], [
    ["7 days before due", "Courtesy email: invoice copy and due date", "Credit control"], ["Due date + 3 days", "Reminder 1 (below) and phone call", "Credit control"],
    ["Due date + 14 days", "Reminder 2: firm, mention interest", "Credit control"], ["Due date + 21 days", "Stop further credit; account manager told", "Finance"],
    ["Due date + 30 days", "Letter before action", "Finance manager"], ["Due date + 44 days", "Decide: payment plan, debt recovery agency or court claim", "Director"]]),
  ("h", "Reminder 1"),
  ("p", "Subject: Invoice [number] for £[amount] now due. Hello [name], our records show invoice [number] dated [date] for £[amount] was due for payment on [due date]. If you have already paid, please send the remittance and ignore this email. If there is a problem with the invoice, tell us today so we can sort it out. Payment details are on the invoice. Thank you, [name], [Company]."),
  ("h", "Reminder 2"),
  ("p", "Subject: Overdue: invoice [number], £[amount]. Hello [name], invoice [number] is now [x] days overdue and we have not had a reply to our earlier reminder. Please pay by [date, 7 days ahead]. If it is not paid by then we will put the account on stop and may add statutory interest and compensation under the Late Payment of Commercial Debts (Interest) Act 1998. Regards, [name]."),
  ("h", "Letter before action"),
  ("p", "Dear [name], Overdue account: £[amount]. Despite our reminders of [dates], the following invoices remain unpaid: [list with numbers, dates and amounts]. We now claim: the outstanding balance of £[amount]; statutory interest at [8% + base rate]% a year from each due date to today, £[amount], continuing at £[daily rate] a day; and fixed compensation of £[40 / 70 / 100] per invoice. Please pay the total of £[amount] within 14 days of this letter. If we do not receive payment or a proposal we can accept, we will start court proceedings without further notice, which may add to your costs. Yours sincerely, [name, position], [Company]."),
  ("h", "Contact log"),
  ("table", ["Date", "Invoice(s)", "Contact made (email, call, letter)", "With", "Promise or outcome", "Next action and date"], rows(8, 6))], landscape=True)

# ---------------- PURCHASING AND CONTROLS ----------------
doc("fin-p2p", "Process", "Purchase to pay: orders, goods received and three-way match",
  "A simple purchase-to-pay control: raise a purchase order, record what arrived, and pay only when the invoice matches both.", [
  ("note", "The three-way match (order, goods received note, invoice) stops paying for things you did not order or did not receive. Apply it to everything except agreed exceptions such as utilities."),
  ("fields", ["Organisation", "Process owner", "Date of issue", "Review date"]),
  ("h", "Steps"),
  ("table", ["Step", "Control", "Who"], [
    ["1. Need", "Check budget and whether an existing contract or supplier covers it", "Requester"],
    ["2. Order", "Purchase order raised before the goods or service are ordered, with price, quantity and delivery date", "Requester"],
    ["3. Approve", "Approved within authority limits; nobody approves their own order", "Budget holder"],
    ["4. Receive", "Goods received note or service confirmation recorded in the system on the day", "Goods-in / requester"],
    ["5. Match", "Invoice matched to order and receipt; price and quantity differences over tolerance held", "Accounts payable"],
    ["6. Query", "Mismatches sent back to the requester within 2 working days", "Accounts payable"],
    ["7. Pay", "Paid on the agreed terms in a scheduled payment run, approved by two people", "Finance"]]),
  ("h", "Tolerances and exceptions"),
  ("table", ["Rule", "Setting"], [["Price tolerance before hold", "[e.g. 2% or £50]"], ["Quantity tolerance", "[e.g. 0]"], ["No-PO exceptions", "Utilities, rates, rent, payroll, HMRC"], ["Retrospective orders", "Reported monthly to finance"]]),
  ("h", "Payment run checklist"),
  ("ul", ["Run report of invoices due and matched", "Check for duplicate invoices (same supplier, amount and date)", "Check any new or changed supplier bank details were verified by call-back",
          "Two approvers sign off the payment file", "Keep remittance advices and send them to suppliers"])])

doc("fin-bank-change", "Process", "Supplier bank detail changes and payment fraud checks",
  "Controls that stop payment diversion fraud: verify every new or changed bank detail by phone on a number you already hold, and look out for the warning signs.", [
  ("note", "Criminals copy real supplier emails and invoices, then ask for payment to a new account. Once the money has gone it is hard to recover. The control is simple: never change bank details on the strength of an email."),
  ("fields", ["Organisation", "Owner", "Date of issue"]),
  ("h", "The rule"),
  ("ol", ["Any request to set up or change supplier bank details is checked by phone, using a number from the original contract, your records or the supplier's website, never a number in the request",
          "The person who makes the call is not the person who changes the record",
          "A second person approves the change in the system",
          "The first payment to new details is a small test or is confirmed with the supplier after it is sent",
          "Every change is logged below"]),
  ("h", "Warning signs"),
  ("ul", ["Urgency or pressure: 'pay today or we stop supply'", "An email address that is almost, but not quite, the supplier's usual one", "A request to keep the change confidential",
          "A senior person asking by email for an unusual payment ('CEO fraud')", "A new account in a different name from the supplier", "Invoices with a changed layout, logo or tone"]),
  ("h", "If you think you have been targeted"),
  ("ul", ["Do not pay; if you have paid, call your bank immediately", "Report it to Action Fraud (or Police Scotland in Scotland)", "Tell the real supplier using a known contact", "Record what happened and review the control"]),
  ("h", "Change log"),
  ("table", ["Date", "Supplier", "Request received by (email, letter)", "Verified by call to (number and source)", "Called by", "Changed by", "Approved by"], rows(8, 7))], landscape=True)

doc("fin-authority", "Template", "Financial authority limits",
  "Who can commit the business to spend, sign contracts, write off stock and approve credits, and up to what value.", [
  ("note", "Authority limits stop surprises and speed things up, because people know what they can approve. Set them once, publish them, and review them each year."),
  ("fields", ["Organisation", "Approved by the board on", "Review date"]),
  ("table", ["Decision", "Team leader", "Site manager", "Operations director", "Finance director", "Managing director / board"], [
    ["Purchase order within budget (£)", "", "", "", "", ""], ["Purchase order outside budget (£)", "", "", "", "", ""], ["Capital expenditure (£)", "", "", "", "", ""],
    ["New supplier set-up", "", "", "", "", ""], ["Customer credit limit (£)", "", "", "", "", ""], ["Credit note or customer claim (£)", "", "", "", "", ""],
    ["Stock write-off (£)", "", "", "", "", ""], ["Price discount below floor margin", "", "", "", "", ""], ["Customer contract or tender submission (annual value £)", "", "", "", "", ""],
    ["Supplier contract (annual value £)", "", "", "", "", ""], ["Agency labour above plan (hours a week)", "", "", "", "", ""], ["Overtime above plan (hours a week)", "", "", "", "", ""],
    ["Recruitment of a new permanent role", "", "", "", "", ""], ["Bank payments (two signatories)", "", "", "", "", ""]]),
  ("ul", ["Nobody approves their own spending or expenses", "Splitting an order to stay under a limit is not allowed", "Limits apply to the total contract value, not the monthly amount"])], landscape=True)

doc("fin-expenses", "Policy", "Expenses and mileage policy",
  "What staff can claim, what needs a receipt, approval rules, and business mileage at HMRC's approved rates.", [
  ("note", "From 6 April 2026 the approved mileage rate for cars and vans is 55p a mile for the first 10,000 business miles in the tax year and 25p after that. Paying more than the approved rate is taxable. " + CHECK),
  ("fields", ["Organisation", "Policy owner (name, job title)", "Date of issue", "Review date"]),
  ("h", "Principles"),
  ("ul", ["Claim only costs incurred wholly for business", "Use the cheapest practical option", "Submit claims within [30] days with itemised receipts (VAT receipts where VAT is shown)",
          "Claims are approved by your line manager; nobody approves their own claim", "False claims are a disciplinary matter"]),
  ("h", "What you can claim"),
  ("table", ["Item", "Limit or rule"], [
    ["Business mileage in your own car or van", "Approved rate per mile; home to normal workplace is not business mileage"], ["Rail travel", "Standard class; book ahead"],
    ["Hotels", "Up to £[ ] a night outside London, £[ ] in London"], ["Meals when away overnight", "Up to £[ ] a day"], ["Day subsistence", "Up to £[ ] when away over [5] hours"],
    ["Parking and tolls", "Receipts needed"], ["Client entertaining", "Approved in advance; not tax deductible"], ["Training and memberships", "Approved in advance"]]),
  ("h", "Mileage log"),
  ("table", ["Date", "From", "To", "Purpose", "Business miles", "Rate (p)", "Amount (£)"], rows(8, 7))])

doc("fin-stock-count", "Process", "Year-end stock count procedure",
  "How to plan and run a full stock count for the year-end accounts: cut-off, count teams, recounts, valuation and sign-off.", [
  ("note", "Stock is often the biggest number on a distribution business's balance sheet. A clean count needs a clear cut-off: nothing in or out during the count, and paperwork for everything either side of it."),
  ("fields", ["Business / site", "Count date and time", "Count controller", "Auditor attending? (yes / no)"]),
  ("h", "Before the count"),
  ("ul", ["Agree the date with finance and auditors; tell customers and suppliers about any shutdown", "Put away all received stock and clear the despatch area",
          "Print or set up count sheets by location, without quantities (blind count)", "Separate stock you hold for customers (not yours) and stock on consignment",
          "Mark damaged and expired stock clearly and keep it in one area", "Brief count teams: two people per team, one counts, one records"]),
  ("h", "Cut-off"),
  ("table", ["Item", "Last document number before count"], [["Last goods received note", ""], ["Last despatch note", ""], ["Last returns note", ""], ["Last transfer between sites", ""]]),
  ("h", "During and after"),
  ("ul", ["Count each location once, tag it as counted", "Recount any location where the difference to the system is above [tolerance]", "Investigate big differences the same day",
          "Value stock at the lower of cost and net realisable value; provide for slow-moving, damaged and short-dated stock", "Controller signs off final count and variances"]),
  ("h", "Variance summary"),
  ("table", ["Category", "System value (£)", "Counted value (£)", "Difference (£)", "Main cause"], rows(5, 5))])

# ---------------- TAX, PAYROLL AND COMPANY ADMIN ----------------
doc("fin-vat", "Checklist", "VAT return checklist (Making Tax Digital)",
  "Steps to prepare and file each VAT return under Making Tax Digital, with the checks that catch the usual errors.", [
  ("note", "All VAT-registered businesses must keep VAT records digitally and file returns through compatible software, with digital links between any spreadsheets and the software. The VAT registration threshold is £90,000 of taxable turnover in a rolling 12 months. " + CHECK),
  ("fields", ["Organisation", "VAT number", "VAT period", "Filing and payment due date", "Prepared by", "Reviewed by"]),
  ("h", "Checklist"),
  ("table", ["Check", "Done"], [
    ["All sales invoices and credit notes for the period are in the software", ""], ["All purchase invoices are in, with valid VAT invoices for VAT reclaimed", ""],
    ["Bank reconciled to the end of the period", ""], ["No VAT reclaimed on entertaining or on cars with private use", ""],
    ["Imports: postponed VAT accounting statement downloaded and included", ""], ["Reverse charge items (for example some services from abroad) accounted for correctly", ""],
    ["Zero-rated and exempt sales coded correctly", ""], ["Bad debt relief claimed only for debts over six months overdue and written off", ""],
    ["Errors from previous periods corrected within the allowed limits, or disclosed", ""], ["Return reviewed by a second person and the variance to last period explained", ""],
    ["Return filed and payment made by the due date", ""]]),
  ("h", "Return summary"),
  ("table", ["Box", "Description", "This period (£)", "Last period (£)"], [
    ["1", "VAT due on sales", "", ""], ["4", "VAT reclaimed on purchases", "", ""], ["5", "Net VAT to pay or reclaim", "", ""], ["6", "Total sales excluding VAT", "", ""], ["7", "Total purchases excluding VAT", "", ""]])])

doc("fin-payroll", "Checklist", "Payroll run checklist (PAYE and Real Time Information)",
  "A monthly payroll checklist: hours, changes, minimum wage checks, the Full Payment Submission to HMRC, pensions and paying HMRC on time.", [
  ("note", "Report pay to HMRC on or before each payday in a Full Payment Submission, and pay HMRC electronically so it arrives by the 22nd of the next tax month (quarterly for small employers). Employer National Insurance is 15% on earnings above £5,000 a year in 2026 to 2027. The National Living Wage is £12.71 an hour and rises to £13.21 from 1 April 2027. " + CHECK),
  ("fields", ["Organisation", "Pay period", "Payday", "Prepared by", "Approved by"]),
  ("h", "Before the run"),
  ("table", ["Check", "Done"], [
    ["Starters and leavers processed (P45s, starter checklists, right-to-work checks)", ""], ["Hours, overtime, shift premiums and bonuses approved by managers", ""],
    ["Sickness (statutory sick pay from the first day of absence), maternity and other statutory pay entered", ""],
    ["Holiday pay includes regular overtime and allowances where required", ""], ["Pay rate changes and pay award applied", ""],
    ["Minimum wage check: every worker's pay for the period divided by hours worked is at or above their rate", ""],
    ["Salary sacrifice and deductions (pension, attachment of earnings, student loans) correct", ""]]),
  ("h", "Run and report"),
  ("table", ["Check", "Done"], [
    ["Payroll reconciled to last month; changes explained", ""], ["Full Payment Submission sent to HMRC on or before payday", ""],
    ["Employer Payment Summary sent if claiming Employment Allowance or if no employees were paid", ""], ["Pension contributions sent to the scheme by the due date", ""],
    ["Payslips issued showing hours where pay varies with time worked", ""], ["Net pay BACS file approved by two people", ""],
    ["PAYE, National Insurance and any Apprenticeship Levy paid to HMRC by the 22nd", ""]])])

doc("fin-deadlines", "Template", "HMRC and Companies House deadlines calendar",
  "Every recurring filing and payment deadline for a UK limited company that employs people and is VAT registered, in one table to put in the diary.", [
  ("note", "Deadlines depend on your year end and VAT periods. Fill in your dates and set reminders a week ahead. " + CHECK),
  ("fields", ["Organisation", "Company number", "Financial year end", "VAT periods (e.g. quarters ending Mar, Jun, Sep, Dec)", "Accountant / adviser"]),
  ("table", ["What", "Deadline", "Your date", "Owner", "Penalty risk"], [
    ["Payroll: Full Payment Submission", "On or before each payday", "", "", "HMRC penalties for late filing"],
    ["PAYE and National Insurance payment", "22nd of the following tax month if paid electronically", "", "", "Interest and penalties"],
    ["VAT return and payment", "1 month and 7 days after the end of the VAT period", "", "", "Points-based late submission penalties and late payment interest"],
    ["P11D and P11D(b) (benefits in kind)", "6 July after the tax year", "", "", ""], ["Class 1A National Insurance on benefits", "22 July (electronic payment)", "", "", ""],
    ["Corporation Tax payment (most companies)", "9 months and 1 day after the end of the accounting period", "", "", "Interest"],
    ["Company Tax Return (CT600)", "12 months after the end of the accounting period", "", "", "£200, rising to £400 after 3 months, for returns due from 1 April 2026"],
    ["Annual accounts to Companies House (private company)", "9 months after the financial year end", "", "", "£150 to £1,500, doubled if late two years running"],
    ["Confirmation statement", "Within 14 days of the review date each year", "", "", "Prosecution and strike-off risk"],
    ["Pension declaration of compliance (re-enrolment)", "Within 5 months of the re-enrolment date, every 3 years", "", "", ""],
    ["Final payroll submission of the tax year", "On or before the last payday before 6 April", "", "", ""]]),
  ("h", "Changes to plan for"),
  ("ul", ["From 6 April 2027, company cars, vans, fuel and medical benefits must be reported and taxed through payroll instead of on P11Ds; most other benefits follow from 6 April 2028",
          "From April 2028, all company accounts must be filed with Companies House using commercial software; web and paper filing of accounts ends",
          "Identity verification for people who file at Companies House is expected from November 2027 at the earliest",
          "HMRC's free online Company Tax Return service closed on 31 March 2026, so returns now need commercial software",
          "Mandatory e-invoicing for VAT invoices starts on 1 April 2029"])], landscape=True)

doc("fin-records", "Template", "Financial records retention schedule",
  "How long to keep accounting, tax, payroll and contract records, where they are kept and who is responsible for deleting them safely.", [
  ("note", "As a general rule, a limited company must keep its records for 6 years from the end of the last company financial year they relate to, and longer in some cases (for example assets expected to last more than 6 years, or an open HMRC enquiry). Personal data must not be kept longer than needed. " + CHECK),
  ("fields", ["Organisation", "Owner", "Date of issue", "Review date"]),
  ("table", ["Record", "Keep for", "Where kept", "Owner"], [
    ["Sales and purchase invoices, credit notes", "6 years from the end of the financial year", "", "Finance"],
    ["Bank statements and reconciliations", "6 years", "", "Finance"], ["VAT records and returns", "6 years", "", "Finance"],
    ["Payroll records, payslips, timesheets", "At least 3 years from the end of the tax year they relate to for PAYE; keep 6 years for most purposes", "", "Payroll"],
    ["Working time and holiday records", "At least 2 years (6 recommended)", "", "HR"], ["Minimum wage records", "At least 6 years", "", "Payroll"],
    ["Fixed asset register and purchase invoices for assets", "Life of the asset plus 6 years", "", "Finance"],
    ["Customer and supplier contracts", "6 years after the contract ends (12 if signed as a deed)", "", "Commercial"],
    ["Statutory registers and board minutes", "Permanently (minutes at least 10 years)", "", "Company secretary"],
    ["Stock count sheets and valuations", "6 years", "", "Operations / finance"]]),
  ("ul", ["Store records securely and back up digital records", "Destroy records securely when the period ends, unless there is a dispute, claim or investigation", "Log what was destroyed and when"])])
