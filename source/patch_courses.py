import re, sys, json
P = '/home/claude/ops-hub/site/index.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'expected {count}, found {n}: {old[:90]!r}')
    s = s.replace(old, new)
J = lambda x: json.dumps(x, ensure_ascii=False)

LSE = 'London School of Economics and Political Science (LSE)'
OU = 'The Open University (OpenLearn)'
AUDIT = 'Free to audit; certificate costs extra'
OUFREE = 'Free, with a statement of participation'
C = [
 # Finance
 dict(id='lse-accounting', area='Finance', lse=1, b='LSE', by=LSE, on='edX', t='Financial Accounting Fundamentals', len='4 weeks, 2–4 hours a week', lvl='Introductory', cost=AUDIT,
      x='How the main financial statements fit together, why accrual accounting matters, and how accounting numbers support business decisions.',
      url='https://www.edx.org/learn/economics-finance/the-london-school-of-economics-and-political-science-accounting-fundamentals'),
 dict(id='ou-bookkeeping', area='Finance', b='OU', by=OU, on='', t='Introduction to bookkeeping and accounting', len='About 8 hours', lvl='Beginner', cost=OUFREE,
      x='Double-entry bookkeeping, balancing ledgers, the trial balance, and how the balance sheet and profit and loss account are produced.',
      url='https://www.open.edu/openlearn/money-business/introduction-bookkeeping-and-accounting'),
 dict(id='ou-fundamentals', area='Finance', b='OU', by=OU, on='', t='Fundamentals of accounting', len='8 hours over 4 weeks', lvl='Beginner', cost=OUFREE,
      x='The difference between bookkeeping and accounting, the number skills you need, and why a profitable business can still run short of cash.',
      url='https://www.open.edu/openlearn/money-business/fundamentals-accounting'),
 dict(id='hmrc-vat', area='Finance', b='HMRC', by='HMRC', on='GOV.UK', t='HMRC videos and webinars for VAT', len='Live and recorded webinars', lvl='All levels', cost='Free',
      x='HMRC’s own webinars and videos on VAT, from registering and charging VAT to completing returns. Live sessions let you ask questions.',
      url='https://www.gov.uk/guidance/hmrc-email-updates-videos-and-webinars-for-vat'),
 dict(id='hmrc-directors', area='Finance', b='HMRC', by='HMRC', on='GOV.UK', t='HMRC videos and webinars for company directors', len='Recorded webinars and videos', lvl='All levels', cost='Free',
      x='Recorded webinars and short videos from HMRC on the tax responsibilities of a limited company director.',
      url='https://www.gov.uk/guidance/help-and-support-for-company-directors'),
 # Marketing
 dict(id='lse-comms', area='Marketing', lse=1, b='LSE', by=LSE, on='edX', t='Corporate Communication Strategy', len='', lvl='', cost=AUDIT,
      x='How organisations use communication to lead change and protect their reputation when conditions move fast.',
      url='https://www.edx.org/learn/business-management/the-london-school-of-economics-and-political-science-corporate-communication-strategy'),
 dict(id='ed-marketing', area='Marketing', b='UoE', by='University of Edinburgh Business School', on='edX', t='Introduction to Marketing', len='6 weeks, self-paced', lvl='Beginner', cost='Free',
      x='Marketing basics for beginners: how organisations understand customers, create value and compete, studied at your own pace.',
      url='https://shortcourses.ed.ac.uk/course/introduction-to-marketing'),
 dict(id='ou-digital-comms', area='Marketing', b='OU', by=OU, on='', t='Marketing communications in the digital age', len='Self-paced', lvl='', cost=OUFREE,
      x='Models of marketing communication, choosing digital channels and media, writing messages that work, and the ethics of marketing.',
      url='https://www.open.edu/openlearn/money-business/marketing/marketing-communications-the-digital-age'),
 dict(id='ou-marketing21', area='Marketing', b='OU', by=OU, on='', t='Marketing in the 21st century', len='Self-paced', lvl='', cost=OUFREE,
      x='A manager’s view of making marketing work in any organisation, and how marketing practice is changing.',
      url='https://www.open.edu/openlearn/money-business/marketing-the-21st-century'),
 dict(id='google-digital', area='Marketing', b='G', by='Google', on='Skillshop', t='Fundamentals of Digital Marketing', len='Self-paced modules', lvl='Beginner', cost='Free, with a certificate',
      x='Google’s free introduction to online marketing: search, social, email, analytics and building an online presence. Accredited by IAB Europe and The Open University.',
      url='https://skillshop.exceedlms.com/student/collection/1384851'),
 dict(id='hubspot-inbound', area='Marketing', b='HS', by='HubSpot Academy', on='', t='Inbound Marketing Certification', len='About 3 hours', lvl='Beginner', cost='Free, with a certificate',
      x='Building buyer personas, creating content that attracts the right customers, and getting marketing and sales working to shared goals.',
      url='https://academy.hubspot.com/courses/inbound'),
 # Sales
 dict(id='hubspot-sales', area='Sales', b='HS', by='HubSpot Academy', on='', t='Inbound Sales Certification', len='About 3 hours', lvl='Beginner', cost='Free, with a certificate',
      x='Picking the right prospects, personalising outreach, and running sales conversations and presentations that lead to deals.',
      url='https://academy.hubspot.com/courses/inbound-sales'),
 dict(id='hubspot-enablement', area='Sales', b='HS', by='HubSpot Academy', on='', t='Sales training for managers (including Sales Enablement)', len='Several courses', lvl='Intermediate', cost='Free, with certificates',
      x='Free courses for sales managers: building a repeatable sales process and a sales enablement plan that helps reps sell more.',
      url='https://www.hubspot.com/sales/sales-training'),
 dict(id='lse-intercultural', area='Sales', lse=1, b='LSE', by=LSE, on='edX', t='Intercultural Communications in the Workplace', len='10 weeks, 2–3 hours a week', lvl='Intermediate', cost=AUDIT,
      x='How culture shapes the way people communicate and negotiate, and how to adapt your approach to build trust and close agreements.',
      url='https://www.edx.org/learn/business-communications/the-london-school-of-economics-and-political-science-intercultural-communications-in-the-workplace'),
 dict(id='alison-sales', area='Sales', b='A', by='Alison', on='', t='Sales and Negotiation Skills', len='Self-paced', lvl='Beginner', cost='Free to study; certificate costs extra',
      x='An introduction to the sales process and to negotiating, from preparing for a conversation to handling objections and agreeing terms.',
      url='https://alison.com/courses/sales-and-negotiations-skills/content'),
 # Operations and supply chain
 dict(id='ou-understanding-ops', area='Operations & supply chain', b='OU', by=OU, on='', t='Understanding operations management', len='Self-paced', lvl='', cost=OUFREE,
      x='A framework for operations: turning inputs into goods and services, the operations manager’s role, and focusing on suppliers and customers.',
      url='https://www.open.edu/openlearn/money-business/leadership-management/understanding-operations-management'),
 dict(id='ou-intro-ops', area='Operations & supply chain', b='OU', by=OU, on='', t='Introduction to operations management', len='Self-paced', lvl='', cost=OUFREE,
      x='The input, process and output model, what operations managers really do, and why operations decides long-term success.',
      url='https://www.open.edu/openlearn/money-business/business-strategy-studies/introduction-operations-management'),
 dict(id='ou-sc-sustainability', area='Operations & supply chain', b='OU', by=OU, on='', t='Supply chain sustainability', len='Self-paced', lvl='', cost=OUFREE,
      x='What sustainability means across a supply chain, and the environmental, social and economic questions it raises for buyers and suppliers.',
      url='https://www.open.edu/openlearn/money-business/leadership-management/supply-chain-sustainability'),
 dict(id='mit-scm', area='Operations & supply chain', b='MIT', by='MIT Center for Transportation & Logistics', on='edX', t='Supply Chain Management courses (MicroMasters)', len='8–12 hours a week, set course dates', lvl='Intermediate to advanced', cost=AUDIT,
      x='University-level supply chain courses from MIT, covering analytics, fundamentals, network design, dynamics and supply chain technology. Courses run on set dates through the year.',
      url='https://micromasters.mit.edu/scm/'),
 dict(id='lse-sustainability', area='Operations & supply chain', lse=1, b='LSE', by=LSE, on='edX', t='Sustainability Fundamentals: Concepts, Policy, and Navigating Transitions', len='', lvl='', cost=AUDIT,
      x='What sustainability really means, the main policy frameworks, and the politics that shape the move to more sustainable economies.',
      url='https://www.edx.org/learn/business-management/the-london-school-of-economics-and-political-science-sustainability-fundamentals-concepts-policy-and-navigating-transitions'),
 dict(id='skills-bootcamps', area='Operations & supply chain', b='DfE', by='Department for Education', on='GOV.UK', t='Skills Bootcamps: HGV driving, logistics, digital marketing and more', len='Up to 16 weeks', lvl='Varies', cost='Free for individuals in England; employers training their own staff pay a share',
      x='Intensive courses for adults, including HGV driving (category C and C+E) and digital skills. Useful for recruiting and upskilling drivers.',
      url='https://find-employer-schemes.education.gov.uk/schemes/skills-bootcamps'),
 # Leadership and people
 dict(id='lse-people', area='Leadership & people', lse=1, b='LSE', by=LSE, on='edX', t='Practical People Management: Motivating and Engaging Teams', len='4 weeks, 2–4 hours a week', lvl='Introductory', cost=AUDIT,
      x='What really motivates people at work, the role of purpose and job design, and how managers can use them day to day.',
      url='https://www.edx.org/learn/business-management/the-london-school-of-economics-and-political-science-practical-people-management-motivating-and-engaging-teams'),
 dict(id='acas-elearning', area='Leadership & people', b='Acas', by='Acas', on='', t='Acas e-learning for managers and team leaders', len='Most courses about 30 minutes', lvl='All levels', cost='Free',
      x='Short, practical courses from the UK’s workplace relations service on managing people, handling conflict and other employment topics.',
      url='https://elearning.acas.org.uk/'),
 # Data and AI
 dict(id='lse-statistics', area='Data & AI', lse=1, b='LSE', by=LSE, on='edX', t='Statistics 1 Part 1: Introductory statistics, probability and estimation', len='5 weeks, 12–15 hours a week', lvl='Intermediate', cost=AUDIT,
      x='Describing and charting data, probability, the normal distribution, sampling and estimation: the maths behind KPIs and forecasts.',
      url='https://www.edx.org/learn/statistics/the-london-school-of-economics-and-political-science-statistics-1-part-1-introductory-statistics-probability-and-estimation'),
 dict(id='elements-ai', area='Data & AI', b='EoAI', by='University of Helsinki and MinnaLearn', on='', t='Elements of AI', len='Self-paced', lvl='Beginner, no maths or coding', cost='Free, with a certificate',
      x='What AI is, what it can and cannot do, and how it is changing work, explained without programming.',
      url='https://www.elementsofai.com/'),
 dict(id='ms-learn', area='Data & AI', b='MS', by='Microsoft', on='Microsoft Learn', t='Microsoft Learn: Excel, Power BI and Copilot', len='Short modules and learning paths', lvl='All levels', cost='Free',
      x='Thousands of short modules on Microsoft tools, useful for building spreadsheets, dashboards and AI skills in the office team.',
      url='https://learn.microsoft.com/en-gb/training/'),
]
assert len({c['id'] for c in C}) == len(C)

# ---------- navigation and route ----------
rep('<a href="#guides">Guides</a><a href="#links">Links</a>', '<a href="#guides">Guides</a><a href="#courses">Courses</a><a href="#links">Links</a>')
rep("const VIEWS=['overview','documents','guides',", "const VIEWS=['overview','documents','guides','courses',")

# ---------- view markup ----------
view = '''<section class="view band" id="v-courses">
  <div class="wrap">
    <div class="vh"><div><h2>Free courses</h2><p>Free online courses for finance, marketing, sales and operations, picked for warehouse, transport, cold chain and wholesale teams. Each course runs on its provider’s own site. The descriptions here are ours; the course content belongs to the provider.</p></div>
      <input class="search" id="csearch" type="search" placeholder="Search courses" aria-label="Search courses"></div>
    <div class="lsef">
      <div class="lsef-h"><p class="lsef-k">Featured provider</p><h3>Free courses from the London School of Economics</h3>
        <p>LSE publishes short courses on edX that anyone can study free by choosing the audit option; a certificate costs extra. Course content belongs to LSE and edX, so the hub links to each course rather than copying it.</p></div>
      <div class="lsef-g" id="lsecards"></div>
      <p class="note">For free reading, LSE Business Review publishes articles by LSE researchers and business leaders under a Creative Commons licence (CC BY-NC-ND). You can share an article unaltered and non-commercially, as long as you credit the author and LSE Business Review. <a href="https://blogs.lse.ac.uk/businessreview/" target="_blank" rel="noopener">Read LSE Business Review</a></p>
    </div>
    <div class="chips" id="ccats" role="group" aria-label="Filter by area"></div>
    <p class="note" id="cmsg" role="status"></p>
    <div class="crs-grid" id="crslist"></div>
    <p class="note" style="margin-top:18px">Checked December 2026. Providers change prices, dates and what is free, so check the course page before you enrol. “Free to audit” means the learning is free but the certificate and some graded work cost extra. Mark a course done to add it to your training records in Compliance.</p>
  </div>
</section>

'''
rep('<section class="view band" id="v-links">', view + '<section class="view band" id="v-links">')

css = '''
.lsef{border:1px solid var(--line);border-left:6px solid var(--hi);border-radius:12px;background:var(--card);padding:18px 20px;margin:6px 0 18px}
.lsef-k{margin:0;font-size:12.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:light-dark(#8a6a00,var(--hi))}
.lsef-h h3{margin:4px 0 6px;font-size:20px}.lsef-h p{margin:0 0 12px;color:var(--mute);max-width:75ch}
.lsef-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));gap:10px;margin-bottom:12px}
.lsec{display:block;padding:12px 14px;border:1px solid var(--line);border-radius:8px;text-decoration:none;color:var(--ink);background:var(--panel)}
.lsec:hover{border-color:var(--ink)}.lsec b{display:block;font-size:15px;line-height:1.3}.lsec span{font-size:13px;color:var(--mute)}
.crs-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr));gap:14px;margin-top:6px}
.crs{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px 18px}
.crs-lse{border-top:4px solid var(--hi)}
.crs-p{display:flex;align-items:center;gap:10px;font-size:13.5px;color:var(--mute);font-weight:600}
.crs-b{display:grid;place-items:center;min-width:38px;height:30px;padding:0 6px;border-radius:7px;background:#0c1e3c;color:var(--hi);font-size:12px;font-weight:700;letter-spacing:.02em}
.crs h3{margin:10px 0 6px;font-size:17px;line-height:1.3}
.crs p{margin:0 0 10px;color:var(--mute);font-size:15px}
.crs-m{display:flex;flex-wrap:wrap;gap:6px;margin:auto 0 12px}
.crs-m span{font-size:12.5px;padding:3px 9px;border-radius:999px;background:var(--panel);border:1px solid var(--line)}
.crs-m .crs-free{background:light-dark(#e4f5ec,#10301f);border-color:transparent;color:var(--grn);font-weight:600}
.crs .btns{margin:0}.crs .btns .btn{font-size:14px;padding:8px 12px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
'''
rep('.ovnews{margin-top:16px}', '.ovnews{margin-top:16px}' + css)

# ---------- logic ----------
js = '''/* ===== FREE COURSES ===== */
const COURSES=''' + J(C) + ''';
const CAREAS=['Finance','Marketing','Sales','Operations & supply chain','Leadership & people','Data & AI'];
let CRS=Object.assign({plan:[],done:[]},load('crs',{})),ccat='All',cq='';
const crsCard=c=>{const p=CRS.plan.includes(c.id),d=CRS.done.includes(c.id);return`<article class="crs${c.lse?' crs-lse':''}"><div class="crs-p"><span class="crs-b" aria-hidden="true">${esc(c.b)}</span><span>${esc(c.by)}${c.on?' · '+esc(c.on):''}</span></div><h3>${esc(c.t)}</h3><p>${esc(c.x)}</p><div class="crs-m">${c.len?`<span>${esc(c.len)}</span>`:''}${c.lvl?`<span>${esc(c.lvl)}</span>`:''}<span class="crs-free">${esc(c.cost)}</span><span>${esc(c.area)}</span></div><div class="btns"><a class="btn" href="${esc(c.url)}" target="_blank" rel="noopener">Go to course ↗<span class="sr"> (opens the provider’s site)</span></a><button type="button" class="btn o" data-cplan="${c.id}" aria-pressed="${p}">${p?'In my plan':'Add to my plan'}</button><button type="button" class="btn o" data-cdone="${c.id}" aria-pressed="${d}">${d?'Done ✓':'Mark done'}</button>${d?`<button type="button" class="btn o" data-crec="${c.id}">Add to training records</button>`:''}</div></article>`};
const drawC=()=>{const n=CRS.plan.length,q=cq.trim().toLowerCase();
 $('#ccats').innerHTML=['All',...CAREAS,'My plan'].map(a=>`<button type="button" class="chip" data-c="${esc(a)}" aria-pressed="${a===ccat}">${esc(a)}${a==='My plan'?` (${n})`:''}</button>`).join('');
 const list=COURSES.filter(c=>(ccat==='All'||(ccat==='My plan'?CRS.plan.includes(c.id):c.area===ccat))&&(!q||(c.t+' '+c.by+' '+c.on+' '+c.x+' '+c.area).toLowerCase().includes(q)));
 $('#crslist').innerHTML=list.length?list.map(crsCard).join(''):`<p class="empty">${ccat==='My plan'?'Nothing in your plan yet. Use “Add to my plan” on any course.':'No courses match.'}</p>`;
 $('#lsecards').innerHTML=COURSES.filter(c=>c.lse).map(c=>`<a class="lsec" href="${esc(c.url)}" target="_blank" rel="noopener"><b>${esc(c.t)}</b><span>${esc(c.area)}${c.len?' · '+esc(c.len):''}</span></a>`).join('')};
$('#ccats').addEventListener('click',e=>{const b=e.target.closest('[data-c]');if(!b)return;ccat=b.dataset.c;drawC();const f=$(`#ccats [data-c="${CSS.escape(ccat)}"]`);if(f)f.focus()});
$('#csearch').addEventListener('input',e=>{cq=e.target.value;drawC()});
$('#crslist').addEventListener('click',e=>{const b=e.target.closest('[data-cplan],[data-cdone],[data-crec]');if(!b)return;let sel='';
 if(b.dataset.cplan){const id=b.dataset.cplan;CRS.plan=CRS.plan.includes(id)?CRS.plan.filter(x=>x!==id):[...CRS.plan,id];sel=`[data-cplan="${id}"]`}
 else if(b.dataset.cdone){const id=b.dataset.cdone;CRS.done=CRS.done.includes(id)?CRS.done.filter(x=>x!==id):[...CRS.done,id];sel=`[data-cdone="${id}"]`}
 else{const c=COURSES.find(x=>x.id===b.dataset.crec);if(!c)return;const who=(ME.name||'').trim()||'Me',other=c.t+' ('+c.by+')';
  if(CP.train.some(r=>r.who===who&&r.other===other))$('#cmsg').textContent='This course is already in the training records for '+who+'.';
  else{CP.train.push({id:cpId(),who,role:ME.role||'',course:'Other',other,done:cpToday(),exp:'',ref:c.url});cpSave('train');cpSummary();$('#cmsg').textContent='Added to the training records for '+who+'. See Compliance, Training.'}
  setTimeout(()=>$('#cmsg').textContent='',6000);return}
 save('crs',CRS);drawC();const f=$('#crslist '+sel);if(f)f.focus()});
drawC();
'''
rep("const VIEWS=['overview'", js + "const VIEWS=['overview'")

# ---------- search ----------
rep("  for(const [t,d,v,kw] of VIEWX)r.push(",
    "  for(const c of COURSES)r.push({k:'Courses',t:c.t,s:c.by+' · '+c.area,x:(c.t+' '+c.by+' '+c.on+' '+c.x+' '+c.area+' free course training learning').toLowerCase(),go:()=>goV('courses',()=>{ccat='All';cq=c.t;$('#csearch').value=c.t;drawC()})});\n  for(const [t,d,v,kw] of VIEWX)r.push(")
rep("['Training matrix',", "['Free courses','Free online courses for finance, marketing, sales and operations, including LSE','courses','free course courses training learning lse london school of economics edx openlearn open university hubspot google elearning'],['Training matrix',")

# ---------- front page ----------
rep('<div><b>1</b><span>layout mapper</span></div>', '<div><b>' + str(len(C)) + '</b><span>free courses</span></div>')
rep('<a class="sec" href="#links" data-ic="gov">',
    '<a class="sec" href="#courses" data-ic="cap"><b>Free courses</b><span>' + str(len(C)) + ' free online courses for finance, marketing, sales and operations, including six from LSE. Save a plan and log what you finish.</span></a>\n        <a class="sec" href="#links" data-ic="gov">')
rep(" dl:ic('<path d=\"M12 4v11M7 10l5 5 5-5M5 20h14\"/>')",
    " dl:ic('<path d=\"M12 4v11M7 10l5 5 5-5M5 20h14\"/>'),\n cap:ic('<path d=\"M2 9l10-5 10 5-10 5z\"/><path d=\"M6 11v5c3 2 9 2 12 0v-5M22 9v6\"/>')")

# ---------- what's changed and page description ----------
APPU_NEW = {"d":"2026-12-10","t":"Free courses, including six from LSE","x":str(len(C)) + " free online courses for finance, marketing, sales, operations, leadership and data, from LSE, The Open University, MIT, HMRC, Acas, Google, HubSpot and others. Filter by area, save a learning plan, and add finished courses to your training records.","go":"courses"}
rep('APPU=[', 'APPU=[' + J(APPU_NEW) + ', ')
meta = ("A free toolkit for operations, commercial and sales teams in warehousing, transport, cold chain, wholesale and 3PL: 250+ Word templates that fill in your company and site "
        "(risk assessments, toolbox talks, policies, finance, training, commercial, sales, marketing), free online courses including LSE, compliance checks and a training matrix, "
        "28 calculators with charts from labour planning and site P&amp;L to cost to serve, one-page reports, guides, AI tools, official UK sources, suppliers, KPIs, health check and search.")
s, n = re.subn(r'(<meta name="claude:search" content=")[^"]*(")', lambda m: m.group(1) + meta + m.group(2), s)
assert n == 1 and len(meta) < 600, len(meta)

open(P, 'w', encoding='utf-8').write(s)
print('patched', len(C), 'courses')
