# "How to drive KPIs" content for The Ops Hub. Original wording.
# Weekly measure: [name, unit, better ('higher'|'lower'), example goal, owner]
# Lever: [when this is red, likely causes and what to do, [links]]
# Rock: [rock, owner]

METHOD = [
 ['Choose fewer numbers', 'Results such as margin or OTIF tell you what has already happened. Activities such as orders before cut-off or proposals sent tell you what is about to happen. Put mostly activity numbers on the weekly scorecard: 5 to 15 for the leadership team, 3 to 7 for a department.'],
 ['Give every number one owner', 'One person, not a team. They update it before the meeting and explain it when it is off track.'],
 ['Set a goal and a red line', 'Each week a number is either on track or off track. Agree the goal in advance so there is no debate in the room.'],
 ['Look every week, at the same time', 'Thirteen weeks side by side shows a trend. One week on its own is usually noise.'],
 ['Turn red into action', 'An off-track number goes on the issues list. Find the real cause, agree one action with an owner and a date, then check it next week.'],
 ['Fix the big things as rocks', 'If a number keeps going red, or a result needs a step change, make it one of next quarter’s rocks with one owner and a clear finish line.'],
]

MEETING = [
 ['Good news', 5, 'One personal and one work win each. It starts the meeting on the right foot.'],
 ['Scorecard', 5, 'Each owner says on track or off track. Anything off track goes to the issues list. No discussion yet.'],
 ['Rocks', 5, 'Each owner says on track or off track for each rock. Off-track rocks go to the issues list.'],
 ['Customer and people headlines', 5, 'One-line news about customers and staff. Anything needing a decision goes to the issues list.'],
 ['Last week’s actions', 5, 'Done or not done. Aim for at least nine in ten done.'],
 ['Solve issues', 45, 'Rank the list, take the top three first. For each one: name the real cause, discuss it briefly, agree the action, owner and date.'],
 ['Recap', 5, 'Read back the new actions, agree what to tell the wider team, and score the meeting out of 10.'],
]

EOS = {
 'intro': 'EOS® (the Entrepreneurial Operating System®) is a management system created by Gino Wickman and set out in his 2007 book Traction. It is widely used by owner-led and mid-sized businesses. It covers six areas of a business: vision, people, data, issues, process and traction.',
 'terms': [
  ['Rocks', 'The three to seven most important things to finish in the next 90 days. Each has one owner and a clear finish line, and each is reported on or off track every week.'],
  ['Scorecard', 'Five to fifteen weekly numbers, each with one owner and a weekly goal, with thirteen weeks shown side by side so trends stand out.'],
  ['Level 10 Meeting™', 'The weekly leadership meeting with a fixed agenda: numbers and rocks reported briefly, then most of the time spent solving issues.'],
  ['IDS®', 'Identify, Discuss, Solve: the way issues are worked through, by finding the real cause before agreeing an action.'],
  ['Accountability Chart', 'Who owns each function and its numbers, so every measure and rock has a home.'],
  ['V/TO®', 'A two-page summary of where the business is going and how it will get there, from the long-term goal down to this quarter’s rocks.'],
 ],
 'note': 'You do not need to adopt the whole system to use rocks and a weekly scorecard. Similar ideas appear in OKRs (objectives and key results) and in lean daily management. For the official tools and training, go to EOS Worldwide.',
 'tm': 'EOS®, Entrepreneurial Operating System®, Level 10 Meeting™, IDS®, V/TO® and related terms are trademarks of EOS Worldwide, LLC. The Ops Hub is not connected with or endorsed by EOS Worldwide. The descriptions here are our own.',
}

ROCKTIPS = [
 'One owner. Other people can help, but one name is accountable.',
 'A finish line you can see: a number, or a clear done-state such as signed, live or trained.',
 'Fits inside 90 days. If it is bigger, take the slice you can finish this quarter.',
 'Linked to a number on your scorecard or a goal for the year.',
 'Few of them: three to seven for the company. Fewer, finished, beats many, half-done.',
]
ROCKEX = [
 ['Improve OTIF', 'OTIF at 98% for four weeks running by 31 March'],
 ['Look at agency costs', 'Agency hours below 15% of total hours by 31 March, with a trained pool of ten regular temps'],
 ['New CRM', 'CRM chosen, contract signed and the live pipeline moved across by 31 March'],
 ['Sort out debtors', 'Debtor days down from 52 to 45 by 31 March'],
]

PLAY = [
 dict(id='fin', t='Finance', aim='Cash in on time, costs under control, and numbers everyone trusts by working day five.',
  res=['EBITDA margin','Cash against forecast','Debtor days','Cost lines against budget','Gross margin'],
  wk=[['Cash collected against forecast','%','higher',100,'Credit controller'],
      ['Debt over 60 days','% of ledger','lower',5,'Credit controller'],
      ['Invoices raised within one working day','%','higher',98,'Finance assistant'],
      ['Credit notes','% of sales','lower',1,'Finance lead'],
      ['Supplier invoices waiting over 7 days','count','lower',10,'Accounts payable'],
      ['Cash forecast accuracy','%','higher',95,'Finance lead']],
  lev=[['Debtor days rising','Look at disputes by reason first: missing proof of delivery or purchase order numbers are common. Chase before the due date, use the stop-supply rules agreed with sales, and check whether one large customer is behind the change.',['d:fin-chasing','t:latepay','w:oc']],
       ['Margin falling','Split the change into price, mix and cost. Check for cost increases not passed on, agency and overtime, and waste. Review prices for your lowest-margin customers.',['t:margin','t:variance','d:com-margin-review']],
       ['Cash below forecast','Check the timing of receipts, stock building up, suppliers paid early and spending on equipment. Act from the 13-week cash view, not the bank balance.',['t:wc','d:fin-cashflow','d:cash-visibility']],
       ['Month-end closes late','Usually missing accruals and late approvals. Set a close timetable by working day with a named owner for each task.',['d:fin-month-end','w:close']]],
  rocks=[['Debtor days down from 52 to 45 by 31 March, with stop-supply rules agreed with sales','Finance manager'],
         ['Site P&L issued to every site manager by working day five, three months running','Finance lead'],
         ['Every supplier bank detail change confirmed by call-back, with the process written and trained by 31 March','Accounts payable lead']],
  rhythm=[['Daily','Cash position and receipts'],['Weekly','Scorecard, aged debt and the 13-week cash forecast'],['Monthly','Close by working day five, management pack and variance review'],['Quarterly','Forecast reset, pricing review and rocks']],
  links=['t:sitepl','t:variance','t:wc','d:fin-mgmt-pack','d:fin-site-pl','w:close']),
 dict(id='sal', t='Sales', aim='Enough qualified pipeline to hit target, priced at the right margin and handed over cleanly to operations.',
  res=['New business revenue against target','Margin on new business','Win rate','Customer retention','Growth from existing customers'],
  wk=[['New qualified opportunities','count','higher',3,'Sales lead'],
      ['Discovery meetings and site visits held','count','higher',4,'Sales'],
      ['Proposals sent','count','higher',2,'Sales'],
      ['Pipeline coverage of next quarter’s target','×','higher',3,'Sales manager'],
      ['Deals past their expected close date','count','lower',2,'Sales manager'],
      ['Key account reviews held','count','higher',2,'Account manager']],
  lev=[['Pipeline coverage low','Fix activity first: block prospecting time in diaries, work a named list of ideal-fit prospects and ask happy customers for referrals. Then check the pipeline is qualified, not just listed.',['d:sal-icp','t:pipeline','t:funnel']],
       ['Win rate falling','Review losses honestly: price, fit, relationship or timing. Qualify out earlier, bring operations to site visits and write proposals around what the customer said they need.',['d:sal-discovery','d:sal-proposal','d:sal-site-tour']],
       ['Margin on new business low','Price from the cost to serve, keep to the discount authority and be ready to walk away from work that loses money.',['t:cts','d:com-pricing-policy','t:margin']],
       ['Sales cycle getting longer','Map how the customer decides and who signs. Agree a next step with a date at every meeting, and share a simple plan to go-live.',['d:sal-discovery','w:cust']]],
  rocks=[['Pipeline coverage at 3× next quarter’s target by 31 March, from 40 named ideal-fit prospects','Sales manager'],
         ['Every new customer goes live with a signed handover form, all quarter','Commercial lead'],
         ['Quarterly reviews held with our top 10 customers by 31 March, with actions logged','Account manager']],
  rhythm=[['Daily','Activity and follow-ups'],['Weekly','Pipeline review: every deal has a next step and a date'],['Monthly','Forecast and win/loss review'],['Quarterly','Account plans, pricing review and rocks']],
  links=['t:pipeline','t:funnel','t:cts','d:sal-handover','d:com-qbr','w:cust']),
 dict(id='ops', t='Operations', aim='Orders out on time and right first time, at a known cost per unit, safely.',
  res=['OTIF','Cost per case or unit','Pick accuracy','Stock accuracy','Lost-time injuries','Labour cost against budget'],
  wk=[['Orders received before cut-off','%','higher',95,'Customer service lead'],
      ['Actual hours against plan','%','lower',102,'Shift manager'],
      ['Units per labour hour','units','higher',125,'Shift manager'],
      ['Vehicles leaving on time','%','higher',95,'Transport planner'],
      ['Short picks per 1,000 lines','count','lower',2,'Stock controller'],
      ['Near misses reported','count','higher',5,'Health and safety lead'],
      ['Training sign-offs overdue','count','lower',0,'Training lead']],
  lev=[['OTIF falling','Split the misses by cause (shorts, late departures, damage, wrong items) and fix the biggest first. Shorts point to replenishment timing and stock accuracy; late departures point to planning and cut-off.',['t:otif','d:otif-log','w:od']],
       ['Cost per case rising','Compare hours with plan by area. Check the agency and overtime share, waiting time and rework, and whether labour was flexed when volume dropped.',['t:labour','t:labourmix','t:cost']],
       ['Units per hour down','Look at travel and slotting, pick faces running empty, new starters still learning, and equipment out of action.',['g:Slotting for pick efficiency','v:map','v:matrix']],
       ['Few near misses reported','A low count usually means people are not reporting, not that the site is safer. Walk the floor, thank people who report, fix things quickly and show it.',['w:inc','d:incident-form','d:huddle']]],
  rocks=[['OTIF at 98% for four weeks running by 31 March, by halving short picks','Operations manager'],
         ['Fast-moving lines re-slotted to the best pick positions by 28 February, with travel per pick down 15%','Warehouse manager'],
         ['Every lift truck operator has an in-date competence sign-off on the training matrix by 31 March','Training lead']],
  rhythm=[['Daily','Shift huddle: safety, quality, delivery, cost and people'],['Weekly','Scorecard and next week’s labour plan'],['Monthly','Site P&L and KPI review'],['Quarterly','Layout and capacity review, and rocks']],
  links=['t:labour','t:otif','t:cost','d:huddle','d:op-rhythm','w:od']),
]

GUIDES = [
 ['Lean & CI','Rocks: setting 90-day priorities','Pick the few things that must be finished this quarter, give each one owner and a visible finish line, and check them every week.',
  ['Three to seven company rocks a quarter is a common limit (the EOS® approach); fewer, finished, beats many, half-done','Write the finish line: a number or a done-state, such as signed, live or trained','One owner per rock; others can help','Slice big projects into the part you can finish in 90 days','Report each rock as on or off track every week; off-track rocks go to the issues list','At quarter end mark each rock done or not done, then set the next quarter’s rocks']],
 ['Lean & CI','Building a weekly scorecard','A one-page set of 5 to 15 weekly numbers, each with an owner and a goal, that warns you early when the business is off track.',
  ['Mostly activity numbers that lead to results, not only the results themselves','One owner and one weekly goal for each number','Show 13 weeks side by side so trends stand out','Mark each number on or off track; no amber debates','Off-track numbers go to the issues list for the weekly meeting','Review the scorecard itself each quarter and drop numbers nobody uses']],
 ['Lean & CI','Running the weekly leadership meeting','Same day, same time, same agenda: brief reports on numbers and rocks, then most of the time solving the top issues.',
  ['Keep reports to on track or off track; discussion waits for the issues section','Spend most of the meeting solving the top three issues','For each issue: find the real cause, discuss briefly, agree an action, owner and date','Check last week’s actions: aim for nine in ten done','Finish with a recap and a score out of 10, and act on low scores']],
]
