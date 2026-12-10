# Sales, marketing and brand templates, plus an AI tools directory, for The Ops Hub.
# Unbranded UK templates for B2B logistics, 3PL, wholesale and distribution businesses.

S = []
def doc(id, cat, typ, title, summary, blocks, landscape=False):
    d = dict(id=id, cat=cat, type=typ, title=title, summary=summary, blocks=blocks)
    if landscape: d["landscape"] = True
    S.append(d)
def rows(n, c): return [[""] * c for _ in range(n)]

SAL, MKT = "Sales", "Marketing & brand"

# ======================= SALES =======================
doc("sal-plan", SAL, "Template", "Sales plan on a page",
  "Targets, where new business will come from, and the weekly activity needed to hit the number.", [
  ("note", "Use the Sales activity planner calculator to work out the weekly activity. Review this plan every month."),
  ("fields", ["Business / site", "Plan year", "Owner", "Date"]),
  ("h", "Targets"),
  ("table", ["Measure", "Last year", "Target"], [["Total revenue (£)", "", ""], ["Revenue from existing customers (£)", "", ""], ["New business revenue (£)", "", ""],
                                              ["New customers won", "", ""], ["Average gross margin on new business (%)", "", ""], ["Customers lost", "", ""]]),
  ("h", "Where growth will come from"),
  ("table", ["Source", "Target (£)", "How", "Owner"], [["Existing customers: more volume or range", "", "", ""], ["Existing customers: new sites or services", "", "", ""],
                                                     ["New customers in our core sector", "", "", ""], ["New sector or region", "", "", ""], ["Tenders", "", "", ""]]),
  ("h", "Weekly activity"),
  ("table", ["Activity", "Per week", "Owner"], [["New prospects contacted", "", ""], ["First meetings held", "", ""], ["Site visits hosted", "", ""], ["Proposals sent", "", ""], ["Existing customer reviews", "", ""]]),
  ("h", "Support needed"),
  ("ul", ["Marketing: [case studies, events, LinkedIn, website]", "Operations: [capacity, site tours, pricing input]", "Finance: [credit checks, cost models]"])])

doc("sal-icp", SAL, "Template", "Ideal customer profile and target account list",
  "Describe the customers you serve best, then build a scored list of companies to approach.", [
  ("h", "Ideal customer profile"),
  ("table", ["Factor", "Our best customers look like"], [["Sector and products", ""], ["Size (turnover, volumes, pallets, drops)", ""], ["Location and delivery area", ""],
    ["Service needs (temperature, timed delivery, value-added services)", ""], ["How they buy (direct, tender, framework)", ""], ["Triggers (new site, contract end, growth, service failure)", ""], ["Red flags (poor payment, unrealistic service, tiny volumes)", ""]]),
  ("h", "Target accounts"),
  ("table", ["Company", "Sector", "Fit score (1 to 5)", "Trigger or reason now", "Decision maker", "Contact route", "Next step", "Owner"], rows(14, 8))], landscape=True)

doc("sal-pipeline", SAL, "Template", "Sales pipeline tracker and stage definitions",
  "Track every opportunity by stage, value, probability and next step, using stage definitions everyone applies the same way.", [
  ("h", "Stage definitions"),
  ("table", ["Stage", "Entry rule", "Typical probability"], [
    ["1. Qualified", "Need, volume, timing and decision maker confirmed", "10%"], ["2. Discovery done", "Requirements and data received; site visit booked or held", "25%"],
    ["3. Proposal sent", "Priced proposal submitted", "40%"], ["4. Negotiation", "Customer has shortlisted us; terms under discussion", "60%"],
    ["5. Verbal yes", "Customer has said yes; contract in progress", "90%"], ["Won / Lost", "Signed, or decision lost", "100% / 0%"]]),
  ("h", "Pipeline"),
  ("table", ["Opportunity", "Customer", "Annual value (£)", "Gross margin (%)", "Stage", "Probability (%)", "Weighted value (£)", "Expected start", "Next step and date", "Owner"], rows(14, 10)),
  ("p", "Weighted value = annual value × probability. Review the pipeline weekly: every opportunity needs a dated next step.")], landscape=True)

doc("sal-discovery", SAL, "Guide", "Discovery meeting guide and qualification checklist",
  "Questions to understand a prospect's operation and decide whether, and how, to bid.", [
  ("note", "Listen more than you talk. The aim of a first meeting is to understand the problem and agree a next step, not to present."),
  ("h", "Their business"),
  ("ul", ["What do you sell, to whom, and how is it changing?", "What does a good year look like for you?", "What is driving this review now?"]),
  ("h", "Their operation"),
  ("ul", ["Volumes: pallets in and out, cases, orders, lines, peaks and seasonality", "Storage: ambient, chilled or frozen; pallet positions; stock days",
          "Delivery: customers, drop profile, windows, regions", "Service: what works today, what fails, and the cost of failure", "Systems: how orders arrive; reporting needed"]),
  ("h", "Decision"),
  ("ul", ["Who decides, who influences, who signs?", "What is the timetable and process (tender, trial, board approval)?", "What would make you choose a new partner?", "What budget or cost target are you working to?"]),
  ("h", "Qualification scorecard"),
  ("table", ["Question", "Yes / Partly / No"], [["Clear need and reason to act now", ""], ["Volumes and service we can deliver profitably", ""], ["Access to the decision maker", ""],
                                               ["Realistic timetable", ""], ["Credit-worthy", ""], ["Agreed next step with a date", ""]]),
  ("fields", ["Agreed next step", "Date", "Data or samples to be sent by the prospect"])])

doc("sal-site-tour", SAL, "Checklist", "Prospect site visit and warehouse tour plan",
  "Plan a site visit that shows a prospect your operation at its best and safely.", [
  ("fields", ["Visitor company and names", "Date and time", "Host", "Purpose of the visit", "What the visitors most want to see"]),
  ("h", "Before the visit"),
  ("ul", ["Brief the site team: who is coming and why", "Tidy the route; 5S check of the areas on show", "Visitor PPE ready; safety briefing prepared",
          "KPI board up to date; one or two relevant case studies printed", "Check you are not showing another customer's confidential products or data", "Parking and reception arrangements confirmed"]),
  ("h", "Tour route (45 to 60 minutes)"),
  ("table", ["Stop", "What to show", "Message", "Who presents"], [["Reception and safety briefing", "", "We take safety seriously", ""], ["Goods in", "", "", ""], ["Storage", "", "", ""],
                                                                 ["Picking", "", "", ""], ["Despatch and loading", "", "", ""], ["Systems and reporting", "", "", ""], ["Meeting room", "Questions and next steps", "", ""]]),
  ("h", "After the visit"),
  ("ul", ["Thank-you email the same day with answers to open questions", "Agree the next step and date", "Update the pipeline"])])

doc("sal-proposal", SAL, "Template", "Sales proposal template",
  "Structure for a written proposal to a new customer: their needs, your solution, the price and why you.", [
  ("note", "Keep it short and about the customer. Use their words for their problems, and evidence for every claim."),
  ("h", "1. Summary"), ("p", "[Two or three sentences: what the customer needs, what you propose, and the main benefits.]"),
  ("h", "2. What you told us"), ("ul", ["[Need or problem 1]", "[Need or problem 2]", "[Volumes, service levels and dates you are working to]"]),
  ("h", "3. Our solution"), ("p", "[How you will do it: site, storage, picking, transport, systems, people, implementation.]"),
  ("h", "4. Service levels"), ("table", ["KPI", "Target", "How we measure it"], rows(5, 3)),
  ("h", "5. Implementation plan"), ("table", ["Milestone", "Date", "Owner"], rows(5, 3)),
  ("h", "6. Price"), ("p", "[Rate card or price summary, with assumptions and validity period.]"),
  ("h", "7. Why us"), ("ul", ["[Relevant experience and case study]", "[Accreditations and standards]", "[References available on request]"]),
  ("h", "8. Next steps"), ("p", "[What happens next and by when.]")])

doc("sal-objections", SAL, "Guide", "Objection handling guide",
  "Common objections in logistics and wholesale sales, with questions to ask and evidence to offer.", [
  ("note", "First ask a question to understand the objection. Then answer with evidence, not argument."),
  ("table", ["Objection", "Ask", "Possible response and evidence"], [
    ["Your price is higher", "Higher than what, and on what basis?", "Compare total cost, not rates: service failures, claims, admin. Offer a cost-to-serve review."],
    ["We are happy with our current supplier", "What would you improve if you could?", "Offer a trial on one lane, product range or site."],
    ["Now is not a good time", "When does your contract end or review?", "Agree a date to come back; stay in touch with useful content."],
    ["You are too small / too big", "What worries you about that?", "Show references from similar customers and your contingency plans."],
    ["We need to see it working first", "What would you need to see?", "Site visit, reference call or a paid pilot."],
    ["Your terms are not acceptable", "Which terms, and why?", "Explain the reason; trade terms for something of value."]])])

doc("sal-handover", SAL, "Form", "Sales to operations handover form",
  "Everything operations needs to know about a newly won customer, before go-live.", [
  ("note", "No customer goes live until this form is complete and operations has signed it off. It protects the customer, the team and the margin."),
  ("fields", ["Customer", "Sales owner", "Operations owner", "Contract signed (date)", "Planned go-live date"]),
  ("h", "What we sold"),
  ("table", ["Item", "Detail"], [["Services", ""], ["Volumes (by week, with peaks)", ""], ["Service levels promised", ""], ["Special requirements (labels, temperature, timed delivery, reporting)", ""],
                                 ["Pricing basis and assumptions", ""], ["Anything promised that is not standard", ""]]),
  ("h", "Contacts"), ("table", ["Role", "Name", "Phone", "Email"], rows(5, 4)),
  ("h", "Risks and open points"), ("table", ["Risk or question", "Owner", "Due"], rows(5, 3)),
  ("h", "Sign-off"), ("table", ["Sales", "Operations", "Finance"], [["Name, date", "Name, date", "Name, date"]])])

doc("sal-winloss", SAL, "Template", "Win/loss review",
  "Learn from every decision: why you won or lost, and what to change.", [
  ("fields", ["Opportunity", "Customer", "Result (won / lost / no decision)", "Value (£ per year)", "Winner if lost"]),
  ("table", ["Factor", "Our score vs winner (better / same / worse)", "Evidence or customer feedback"], [["Price", "", ""], ["Service offer", "", ""], ["Location and capacity", "", ""],
                                                                                                    ["Systems and reporting", "", ""], ["Relationship and trust", "", ""], ["Proposal quality", "", ""], ["Timing", "", ""]]),
  ("fields", ["Main reason for the result", "What we will do differently", "Stay-in-touch plan (if lost)"])])

doc("sal-outreach", SAL, "Template", "Prospecting email and LinkedIn message templates",
  "Short, personal first-contact and follow-up messages for B2B prospects, with the UK rules to follow.", [
  ("note", "Under PECR you can email marketing to corporate subscribers (companies, LLPs) if you say who you are and offer a simple way to opt out. Sole traders and ordinary partnerships are treated like individuals and need consent or a soft opt-in. Check the ICO's guidance."),
  ("h", "First contact"),
  ("p", "Subject: [Their company] – [specific topic, e.g. chilled deliveries into London]"),
  ("p", "Hi [name], I noticed [specific trigger: new site, range launch, hiring for a transport manager]. We help [similar businesses] with [outcome, e.g. reliable timed deliveries at a lower cost per drop]. For example, [one-line result for a similar customer]. Would a 20-minute call in the next couple of weeks be useful? [Name, role, company, phone]. If you would rather not hear from me again, just reply and I will not contact you."),
  ("h", "Follow-up (one week later)"),
  ("p", "Hi [name], following up on my note about [topic]. I have attached a short case study on [similar customer]. Happy to share how they [result]. Is it worth a quick call?"),
  ("h", "After a site visit"),
  ("p", "Thank you for visiting [site] today. As promised: [answers to open questions]. Next step: [agreed action and date]."),
  ("h", "LinkedIn connection note"),
  ("p", "Hi [name], I work with [type of business] on [topic]. I enjoyed your post about [subject] and would like to connect."),
  ("h", "Rules of thumb"),
  ("ul", ["One clear reason to talk, specific to them", "Under 120 words", "No attachments on first contact unless asked", "Record opt-outs and respect them across your team"])])

# ======================= MARKETING & BRAND =======================
doc("mkt-plan", MKT, "Template", "B2B marketing plan on a page",
  "Who you are targeting, what you will say, which channels you will use, the budget and how you will measure it.", [
  ("fields", ["Business", "Plan period", "Owner", "Budget (£)"]),
  ("table", ["Section", "Our plan"], [["Objective (e.g. 40 qualified leads, £500k new business)", ""], ["Target customers (from the ideal customer profile)", ""],
    ["Main message (from the messaging framework)", ""], ["Proof (case studies, accreditations, KPIs)", ""], ["Channels (LinkedIn, website, email, events, referrals, PR)", ""],
    ["Content plan (see the content calendar)", ""], ["Budget split by channel", ""], ["Measures (leads, enquiries, meetings, new business, cost per lead)", ""], ["Review dates", ""]]),
  ("h", "Quarterly actions"),
  ("table", ["Quarter", "Campaign or activity", "Owner", "Budget (£)", "Target", "Result"], rows(8, 6))], landscape=True)

doc("mkt-messaging", MKT, "Template", "Value proposition and messaging framework",
  "Agree what you stand for, who you are for and the proof behind it, so everyone describes the business the same way.", [
  ("table", ["Element", "Our version"], [
    ["One-line positioning: we help [who] to [outcome] by [how]", ""], ["Who we are for (and who we are not for)", ""],
    ["Three customer problems we solve", ""], ["Three reasons to choose us", ""], ["Proof for each reason (numbers, accreditations, case studies)", ""],
    ["Our tone of voice (e.g. plain, practical, confident)", ""], ["Words we use / words we avoid", ""]]),
  ("h", "Elevator pitch (30 seconds)"),
  ("p", "[Write it here, test it on a customer, then use it everywhere: website, LinkedIn, proposals, the van side.]")])

doc("mkt-brand", MKT, "Template", "Brand guidelines template",
  "A short brand guide covering logo use, colours, fonts, tone of voice, photography, vehicles, uniforms and signage.", [
  ("note", "Keep it short enough that people use it. Store the logo files and templates in one shared place."),
  ("h", "Logo"), ("ul", ["Approved versions: [full colour, one colour, reversed]", "Clear space and minimum size: [x]", "Do not stretch, recolour, add effects or place on busy backgrounds"]),
  ("h", "Colours"), ("table", ["Colour", "Use", "HEX", "RGB", "CMYK", "Paint / vinyl ref"], rows(5, 6)),
  ("h", "Fonts"), ("table", ["Use", "Font", "Fallback"], [["Headings", "", ""], ["Body text", "", ""], ["Documents and email", "", "e.g. Arial or Calibri"]]),
  ("h", "Tone of voice"), ("ul", ["[e.g. plain English, short sentences, practical, no jargon]"]),
  ("h", "Photography"), ("ul", ["Real people and real sites; safety rules followed in every photo", "Written consent from people pictured", "No customer products or data shown without permission"]),
  ("h", "Applications"), ("table", ["Item", "Standard", "Supplier"], [["Vehicle livery", "", ""], ["Uniforms and PPE", "", ""], ["Site signage", "", ""], ["Email signature", "", ""],
                                                                     ["Document templates", "", ""], ["Website and social profiles", "", ""]])], landscape=True)

doc("mkt-brand-audit", MKT, "Checklist", "Brand audit checklist",
  "Check how your brand looks everywhere customers meet it, from the website to the side of a trailer.", [
  ("note", "In operations businesses, customers see your vehicles, drivers and site more often than your adverts. Audit them first."),
  ("table", ["Touchpoint", "Consistent with brand? (Y/N)", "Condition", "Action", "Owner"], [
    ["Vehicles and trailers (livery, cleanliness, damage)", "", "", "", ""], ["Drivers and staff (uniform, PPE, ID)", "", "", "", ""], ["Site signage and reception", "", "", "", ""],
    ["Paperwork (delivery notes, invoices, POD)", "", "", "", ""], ["Proposals and presentations", "", "", "", ""], ["Email signatures", "", "", "", ""],
    ["Website", "", "", "", ""], ["LinkedIn and other social profiles", "", "", "", ""], ["Online listings and directories", "", "", "", ""], ["Phone greeting and voicemail", "", "", "", ""]])], landscape=True)

doc("mkt-calendar", MKT, "Template", "Content and campaign calendar",
  "Plan posts, emails, case studies and events by month, with owners and status.", [
  ("note", "Plan a mix: useful advice, proof (case studies, results), people and culture, and offers. Tie content to the sales plan."),
  ("table", ["Month", "Theme", "Content / activity", "Channel", "Audience", "Owner", "Due", "Status"], rows(14, 8))], landscape=True)

doc("mkt-linkedin", MKT, "Template", "LinkedIn content plan and post templates",
  "A simple weekly LinkedIn plan for an operations business, with post templates.", [
  ("h", "Weekly rhythm"),
  ("table", ["Day", "Post type", "Example"], [["Tuesday", "Useful tip or lesson", "Three ways we cut dock-to-stock time"], ["Thursday", "Proof", "Case study, KPI milestone, accreditation"],
                                              ["Friday or ad hoc", "People and partners", "Team member, apprentice, supplier or customer spotlight"]]),
  ("h", "Post templates"),
  ("ul", ["Lesson: '[Problem] cost us [x]. Here is what we changed: [1, 2, 3]. Result: [y].'",
          "Proof: '[Customer type] needed [outcome]. We [what we did]. [Result with a number].' (with the customer's written permission)",
          "Spotlight: 'Meet [name], [role]. [One sentence on what they do and why it matters to customers].'",
          "Partner spotlight: 'Great service depends on great partners. [Supplier] helps us [what they do]. Thank you to [team].'"]),
  ("h", "Good practice"),
  ("ul", ["Photos of real people and sites beat stock images", "Tag people and companies only with permission", "Reply to comments the same day", "Never share customer data, prices or confidential information"])])

doc("mkt-case-study", MKT, "Template", "Customer case study template",
  "Turn a customer success into a one-page story with real results, approved by the customer.", [
  ("note", "Get the customer's written approval before publishing their name, logo, quotes or results."),
  ("fields", ["Customer (or description if anonymous)", "Sector", "Services", "Approved by (customer) and date"]),
  ("h", "The challenge"), ("p", "[What problem did the customer have, and what was it costing them?]"),
  ("h", "What we did"), ("p", "[The solution, implementation and people involved.]"),
  ("h", "The results"), ("table", ["Measure", "Before", "After"], rows(4, 3)),
  ("h", "In their words"), ("p", "[A genuine quote, approved by the person quoted.]")])

doc("mkt-testimonial", MKT, "Form", "Customer testimonial and logo use permission form",
  "Record a customer's permission to use their name, logo, quote and results in your marketing.", [
  ("note", "Only publish genuine reviews and testimonials, and say if any incentive was given. Fake or misleading consumer reviews are banned under the Digital Markets, Competition and Consumers Act 2024."),
  ("fields", ["Customer company", "Name and role of the person giving permission", "Quote or content approved (attach the final wording)"]),
  ("table", ["We may use", "Yes / No"], [["Company name", ""], ["Company logo", ""], ["Quote attributed to the named person", ""], ["Quote unattributed", ""], ["Results and figures in the attached case study", ""], ["Photos", ""]]),
  ("table", ["Where", "Yes / No"], [["Website", ""], ["Social media", ""], ["Proposals and presentations", ""], ["Printed material and events", ""]]),
  ("fields", ["Permission valid until (or until withdrawn in writing)", "Signed", "Date"])])

doc("mkt-events", MKT, "Checklist", "Trade show and event checklist",
  "Plan, run and follow up a trade show or industry event so it produces leads, not just a nice day out.", [
  ("table", ["When", "Task", "Owner", "Done"], [
    ["3 months before", "Set objectives (meetings, leads), budget and stand design", "", ""], ["2 months before", "Invite target customers; book meetings in advance", "", ""],
    ["1 month before", "Print material, demo kit, giveaways; brief the team", "", ""], ["Week before", "Lead capture method ready (form or app) with consent wording", "", ""],
    ["On the day", "Log every conversation with a next step", "", ""], ["Within 2 days", "Follow up every lead personally", "", ""],
    ["Within 1 month", "Report results: leads, meetings, opportunities, cost per lead", "", ""]])])

doc("mkt-website", MKT, "Checklist", "Website content checklist",
  "What a B2B logistics or wholesale website needs so prospects can quickly see what you do and contact you.", [
  ("table", ["Item", "In place? (Y/N)", "Action"], [
    ["Clear headline: what you do, for whom, where", "", ""], ["Services pages with capabilities (sites, temperatures, fleet, systems)", "", ""],
    ["Proof: case studies, accreditations, KPIs, customer logos (with permission)", "", ""], ["Locations and coverage map", "", ""],
    ["Contact details on every page and a simple enquiry form", "", ""], ["Careers page", "", ""], ["Privacy notice and cookie banner that meet UK GDPR and PECR", "", ""],
    ["Accessibility: readable text, alt text on images, works on mobile", "", ""], ["Analytics set up to count enquiries", "", ""], ["Content reviewed in the last 6 months", "", ""]])])

doc("mkt-press", MKT, "Template", "Press release template",
  "One-page news release for contract wins, new sites, investments and milestones.", [
  ("p", "FOR IMMEDIATE RELEASE / EMBARGOED UNTIL [date and time]"),
  ("p", "[Headline: who did what, in under 12 words]"),
  ("p", "[Town], [date] – [Opening paragraph: who, what, where, when and why in two sentences.]"),
  ("p", "[Second paragraph: the detail and what it means for customers, jobs or the area.]"),
  ("p", "\"[Quote from your managing director]\" said [name, role]."),
  ("p", "\"[Quote from the customer or partner, approved by them]\" said [name, role, company]."),
  ("p", "[Closing paragraph: what happens next.]"),
  ("p", "Notes to editors: [About your company in 60 words]. Media contact: [name, phone, email]. Images: [link].")])

doc("mkt-data", MKT, "Checklist", "Marketing data and consent checklist (UK GDPR and PECR)",
  "Check your contact lists, consent records and opt-outs before you send marketing.", [
  ("note", "A summary to support compliance, not legal advice. Since 5 February 2026 the ICO can fine up to £17.5 million or 4% of global turnover for breaches of the electronic marketing rules. Read the ICO's direct marketing guidance."),
  ("table", ["Check", "OK? (Y/N)", "Notes"], [
    ["We know where every contact came from and when", "", ""], ["Each contact is marked as corporate subscriber (company, LLP) or individual (sole trader, partnership, consumer)", "", ""],
    ["We have consent or a valid soft opt-in for marketing emails to individuals", "", ""], ["Every marketing email says who it is from and has a working opt-out", "", ""],
    ["Opt-outs are recorded centrally and respected within days", "", ""], ["Marketing calls are screened against the TPS and Corporate TPS", "", ""],
    ["Our privacy notice explains our marketing and the lawful basis we rely on", "", ""], ["Bought-in lists have been checked for how consent was obtained", "", ""],
    ["Email tracking and website cookies follow the cookie rules", "", ""], ["Old contacts are reviewed and removed on a schedule", "", ""]])])

doc("mkt-competitor", MKT, "Template", "Competitor analysis grid",
  "Compare your main competitors on offer, price position, strengths, weaknesses and messaging.", [
  ("note", "Use public information only: websites, published accounts, case studies, customers' feedback. Never seek or share competitors' confidential pricing or plans."),
  ("table", ["Competitor", "Services and sectors", "Sites and coverage", "Price position", "Strengths", "Weaknesses", "How they describe themselves", "How we win against them"], rows(8, 8))], landscape=True)

# ======================= AI TOOLS DIRECTORY =======================
doc("ai-directory", "Leadership", "Guide", "AI tools for sales, marketing, branding and commercial teams",
  "A directory of established AI tools by job, with what they do, and a checklist for adopting AI safely.", [
  ("note", "Examples only, not endorsements. Products, features and prices change quickly: check the vendor's site, run a short trial, and read the data terms before you sign up. Listed December 2026."),
  ("h", "General AI assistants (writing, research, analysis)"),
  ("table", ["Tool", "Good for"], [["ChatGPT (OpenAI)", "Drafting, summarising, research, spreadsheets"], ["Claude (Anthropic)", "Long documents, writing, analysis, coding"],
                                   ["Gemini (Google)", "Works with Google Workspace: Gmail, Docs, Sheets"], ["Microsoft 365 Copilot", "Works inside Outlook, Word, Excel, Teams"]]),
  ("h", "Sales"),
  ("table", ["Tool", "Good for"], [["HubSpot Sales Hub (Breeze AI)", "CRM with AI prospecting, email drafting and meeting notes"], ["Salesforce Agentforce", "AI agents inside Salesforce CRM"],
                                   ["Pipedrive", "Simple CRM with AI sales assistant"], ["Apollo.io", "B2B contact data, prospecting and sequences"], ["Cognism", "B2B contact data with a UK and Europe focus"],
                                   ["ZoomInfo", "B2B data and account intelligence"], ["Gong", "Call recording, analysis and deal risk"], ["Fathom", "AI meeting notes and summaries"],
                                   ["Outreach / Salesloft", "Sales engagement and sequences"], ["Lavender", "Coaching for better sales emails"]]),
  ("h", "Marketing"),
  ("table", ["Tool", "Good for"], [["Canva (Magic Studio)", "Social posts, brochures, presentations with AI design help"], ["Adobe Express and Firefly", "Images and marketing content"],
                                   ["HubSpot Marketing Hub", "Email, landing pages, automation and AI content"], ["Mailchimp / Brevo", "Email marketing with AI writing help"],
                                   ["Semrush / Surfer", "SEO research and content optimisation"], ["Jasper", "Marketing copy at scale in your brand voice"],
                                   ["Buffer", "Scheduling social posts with an AI assistant"], ["Zapier", "Connecting apps and automating workflows"]]),
  ("h", "Branding and design"),
  ("table", ["Tool", "Good for"], [["Looka", "Logo packages and brand kits for small businesses"], ["Canva Brand Kit", "Applying your logo, colours and fonts to every design"],
                                   ["Adobe Express Brand Kit / Illustrator", "Brand assets and final vector logos"], ["Design.com / Tailor Brands / Brandmark", "AI logo and brand kit generators"],
                                   ["Figma", "Design and collaboration with AI features"], ["Midjourney / Ideogram", "Concept images and visual ideas"]]),
  ("h", "Pricing, commercial and planning"),
  ("table", ["Tool", "Good for"], [["Pricefx", "B2B price management and optimisation"], ["Vendavo", "B2B pricing and margin analytics"], ["Zilliant", "Price and deal guidance for manufacturers and distributors"],
                                   ["RELEX", "Demand forecasting, replenishment and pricing for retail and wholesale"]]),
  ("h", "Procurement and contracts"),
  ("table", ["Tool", "Good for"], [["Coupa", "Source-to-pay suite with AI"], ["Zip", "Purchase requests, approvals and orchestration"], ["Fairmarkit", "AI-assisted sourcing"],
                                   ["Keelvar", "Sourcing optimisation, including freight and transport tenders"], ["Pactum", "Automated supplier negotiation"], ["Sievo", "Spend analytics"],
                                   ["Juro", "Contract creation, review and e-signature"], ["Luminance", "AI contract review across a portfolio"], ["Spellbook", "Contract drafting and review inside Word"]]),
  ("h", "Adopting AI safely"),
  ("ol", ["Start with one problem and measure the time or money saved.", "Use business plans with data protection terms; check where data is stored and whether it trains models.",
          "Do not paste personal data, customer prices or confidential contracts into tools your business has not approved.",
          "Check AI output before it goes to a customer. You are responsible for what you send.",
          "AI-generated logos and images may be hard to protect: check the tool's terms and search the trade mark register before adopting a brand.",
          "Write a short AI use policy and train the team."])], landscape=True)
