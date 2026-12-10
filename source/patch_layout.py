import sys, json, re
P = '/home/claude/ops-hub/site/index.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'expected {count}, found {n}: {old[:90]!r}')
    s = s.replace(old, new)
J = lambda x: json.dumps(x, ensure_ascii=False)

# ---------- 1. self-hosted font, page description ----------
rep('<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap">',
    '<meta name="description" content="Free toolkit for UK operations, commercial and sales teams in warehousing, transport, cold chain, wholesale and 3PL: step-by-step workflows, 250+ templates, 28 calculators, compliance checks, free courses and a 3D warehouse planner.">\n'
    '<link rel="preload" href="fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>\n'
    '<style>@font-face{font-family:Inter;font-style:normal;font-display:swap;font-weight:100 900;src:url(fonts/inter-latin-wght-normal.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}</style>')

# ---------- 2. skip link ----------
rep('</head>\n<body>\n', '</head>\n<body>\n<a class="skip" href="#top" id="skip">Skip to content</a>\n')

# ---------- 3. one main heading per page ----------
s, n = re.subn(r'<div class="vh"><div><h2>(.*?)</h2>', r'<div class="vh"><div><h1 class="vtt">\1</h1>', s)
assert n == 14, n
rep('.vh h2::before{', '.vh h1::before,.vh h2::before{')

# ---------- 4. compliance tabs: plain toggle buttons ----------
rep('<div class="tabsr" id="cp-tabs" role="tablist" aria-label="Compliance tools"></div>', '<div class="tabsr" id="cp-tabs" role="group" aria-label="Compliance tools"></div>')
rep('`<button class="chip" role="tab" data-t="${k}" aria-pressed="${k===cpTab}">${l}</button>`', '`<button type="button" class="chip" data-t="${k}" aria-pressed="${k===cpTab}">${l}</button>`')

# ---------- 5. amber contrast (white text needs 4.5:1) ----------
s = s.replace('#a86a00', '#9a6100')

# ---------- 6. scrolling tables reachable by keyboard ----------
rep('<div class="lp-wrap"><table class="lp-in">', '<div class="lp-wrap" tabindex="0" role="region" aria-label="Areas and volumes"><table class="lp-in">')
rep('<div class="lp-wrap"><table class="lp-out">', '<div class="lp-wrap" tabindex="0" role="region" aria-label="Heads needed against available"><table class="lp-out">')

# ---------- 7. KPI table header ----------
rep('<th><span hidden>Remove</span></th>', '<th><span class="vh-only">Remove</span></th>')

# ---------- 8. privacy page, all pages inside main ----------
privacy = '''<section class="view band" id="v-privacy">
  <div class="wrap">
    <div class="vh"><div><h1 class="vtt">Privacy</h1><p>What this site keeps, and where.</p></div></div>
    <div class="prv">
      <div class="panel"><h3>No accounts, cookies or tracking</h3><p>There is no sign-in, no cookies, no analytics and no advertising. Nothing you type is sent to this site.</p></div>
      <div class="panel"><h3>Your work stays on your device</h3><p>Your company and site details, compliance records, KPIs, calculator figures, saved courses and workflow ticks are kept in your browser’s local storage on this device only. Downloads and reports are made in your browser too.</p></div>
      <div class="panel"><h3>Clearing or moving it</h3><p>Clearing your browser data deletes everything saved here. To keep a copy or move it to another device, use Compliance, then Backup, before you clear anything.</p></div>
      <div class="panel"><h3>Hosting and links</h3><p>Fonts and code are served from this site, not from third parties. The web host may keep standard server logs, such as IP addresses, for security. Links to other websites, including course providers and suppliers, are covered by those sites’ own privacy notices.</p></div>
    </div>
  </div>
</section>
'''
rep('</section>\n</main>\n', '</section>\n')
rep('<footer class="band"><div class="wrap">', privacy + '</main>\n<footer class="band"><div class="wrap">')
rep('<a href="#install">Use it on your phone or computer</a></p>\n</div></footer>', '<a href="#install">Use it on your phone or computer</a> · <a href="#privacy">Privacy</a></p>\n</div></footer>')
rep("'updates','install'];", "'updates','install','privacy'];")

# ---------- 9. start here ----------
start = '''      <div class="start panel" id="start">
        <div class="st-h"><h2 class="ovh">Start here</h2><p>Pick your area and the size of your operation to see the workflows, calculators and templates to begin with.</p></div>
        <p class="st-l" id="strl">Your area</p><div class="chips" id="strole" role="group" aria-labelledby="strl"></div>
        <p class="st-l" id="stsl">Size of operation</p><div class="chips" id="stsize" role="group" aria-labelledby="stsl"></div>
        <div id="stout" aria-live="polite"></div>
      </div>
'''
rep('      <div class="figs" id="figs">', start + '      <div class="figs" id="figs">')

# ---------- 10. 3D warehouse view controls ----------
rep('<div class="btns"><button class="btn o" id="mheat" aria-pressed="false">Show travel heatmap</button>',
    '<div class="btns"><button class="btn" type="button" id="m3dbtn" aria-pressed="false">View in 3D</button><button class="btn o" id="mheat" aria-pressed="false">Show travel heatmap</button>')
m3 = '''<div class="m3d" id="m3d" hidden>
        <div class="m3d-bar">
          <button class="btn o" type="button" id="m3trip">New sample pick trip</button>
          <label class="m3d-h" for="m3rh">Racking height</label><select id="m3rh"><option value="4">4 m</option><option value="6">6 m</option><option value="8" selected>8 m</option><option value="10">10 m</option><option value="12">12 m</option></select>
          <span class="m3d-ctl" role="group" aria-label="Move the 3D view"><button type="button" class="btn o" data-m3="rl" aria-label="Rotate left" title="Rotate left">⟲</button><button type="button" class="btn o" data-m3="rr" aria-label="Rotate right" title="Rotate right">⟳</button><button type="button" class="btn o" data-m3="tu" aria-label="Tilt up" title="Tilt up">▲</button><button type="button" class="btn o" data-m3="td" aria-label="Tilt down" title="Tilt down">▼</button><button type="button" class="btn o" data-m3="zi" aria-label="Zoom in" title="Zoom in">+</button><button type="button" class="btn o" data-m3="zo" aria-label="Zoom out" title="Zoom out">−</button><button type="button" class="btn o" data-m3="home">Reset view</button></span>
          <button class="btn o" type="button" id="m3png">Save image</button>
        </div>
        <div class="m3d-stage" id="m3stage"><p class="m3d-load">Loading the 3D view…</p></div>
        <p class="note" id="m3msg" role="status"></p>
      </div>
      '''
rep('<div class="gridcol"><div class="gridbox" id="mgrid"></div>', '<div class="gridcol">' + m3 + '<div class="gridbox" id="mgrid"></div>')

css = '''
.skip{position:absolute;left:-9999px;top:8px;z-index:100;background:var(--hi);color:#0c1e3c;padding:10px 16px;border-radius:8px;font-weight:700;text-decoration:none}
.skip:focus{left:16px}
h1.vtt{font-size:clamp(26px,3.4vw,34px);font-weight:700}
main{min-height:100vh}
.wk{min-height:196px}
.prv{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:14px}.prv h3{margin-bottom:6px}.prv p{margin:0;color:var(--mute)}
.start{margin-bottom:22px;border-top:4px solid var(--hi)}
.start .st-h p{margin:6px 0 4px;color:var(--mute)}.start .ovh{margin:0}
.st-zs{font-weight:400;color:var(--mute)}[aria-pressed=true] .st-zs{color:inherit;opacity:.85}
.st-l{margin:12px 0 6px;font-size:13px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--mute)}
.st-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:16px}
.st-g>div{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 14px}
.st-g h3{font-size:13px;letter-spacing:.04em;text-transform:uppercase;color:var(--mute);margin:0 0 8px}
.st-g .wf-links{flex-direction:column}.st-g .wf-l{width:100%;flex-direction:column;align-items:flex-start;gap:2px}
.st-tip{margin:14px 0 0;padding:10px 14px;border-radius:8px;background:var(--card);border:1px dashed var(--line);font-size:15px}
@media (max-width:1100px){.st-g{grid-template-columns:1fr}}
.m3d{margin-bottom:10px}
.m3d-bar{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-bottom:10px}
.m3d-bar select{padding:8px;border:1px solid var(--line);border-radius:6px;background:var(--card)}
.m3d-h{font-size:14px;font-weight:600}
.m3d-ctl{display:inline-flex;flex-wrap:wrap;gap:4px}.m3d-ctl .btn{min-width:42px;padding:8px 10px;justify-content:center}
.m3d-stage{position:relative;height:min(62vh,520px);min-height:320px;border-radius:12px;overflow:hidden;border:1px solid var(--line);background:var(--panel)}
.m3d-stage canvas{display:block;outline:none;touch-action:none}
.m3d-stage canvas:focus-visible{box-shadow:inset 0 0 0 3px var(--hi)}
@media (max-width:600px){.m3d-stage{height:400px}}
.m3d-load{position:absolute;inset:0;display:grid;place-items:center;margin:0;color:var(--mute)}
.gridcol.on3d #mgrid,.gridcol.on3d #mlegend{display:none}
#m3dbtn[aria-pressed=true]{background:var(--sel);color:var(--selink)}
.hero-art{perspective:900px}.hero-art svg{transition:transform .25s ease-out;transform-style:preserve-3d;will-change:transform}
.sec{transition:transform .18s ease,box-shadow .18s ease}
.sec:hover{transform:translateY(-3px);box-shadow:0 10px 24px -14px rgba(12,30,60,.45)}
@media (prefers-reduced-motion:reduce){.hero-art svg,.sec{transition:none}.sec:hover{transform:none}}
'''
rep('.ovnews{margin-top:16px}', '.ovnews{margin-top:16px}' + css)

ROLES = [
 ['wh','Warehouse','Running a warehouse or distribution centre',['w:gi','w:od','w:stock'],['t:labour','t:space','t:cost'],['d:sop-goods-in','d:racking-check','c:rack','v:map']],
 ['tr','Transport','Running vehicles and drivers',['w:tr'],['t:trailer','t:otif','t:cost'],['d:drivers-hours-check','d:tr-olicence','c:walk','d:walkaround']],
 ['cc','Cold chain and food','Chilled, frozen and food safety',['w:cold','w:gi'],['t:temp','t:stock'],['d:haccp-sd','d:excursion-form','c:cold','d:fs-brcgs']],
 ['fi','Finance','Accounts, invoicing and reporting',['w:close','w:oc','w:p2p'],['t:sitepl','t:variance','t:vat','t:wc'],['d:fin-month-end','d:fin-vat','d:fin-invoice']],
 ['sa','Sales and commercial','Winning, pricing and growing accounts',['w:cust','w:oc'],['t:cts','t:margin','t:pipeline','t:cpl'],['d:sal-handover','d:com-contract-review','d:com-qbr']],
 ['pe','People and HR','Hiring, training and rotas',['w:hire'],['t:empcost','t:labourmix','t:trainroi'],['d:recruit-checklist','v:matrix','d:tpl-rota','v:courses']],
 ['hs','Health and safety','Risk, incidents and inspections',['w:inc'],[],['d:ra-template','d:incident-form','c:inspect','c:fire','v:compliance','v:healthcheck']],
 ['md','Running the business','Owners, managing directors and directors',['w:close','w:cust'],['t:sitepl','t:wc','t:breakeven'],['v:healthcheck','v:kpis','d:op-rhythm','d:fin-cashflow']],
]
SIZES = [['s','Small','One site, under 50 people','Start with one workflow and the checks that keep you legal. Paper or a phone is fine: doing it every time matters more than the system.'],
         ['m','Medium','One or two sites, 50 to 250 people','Give each workflow a named owner, and review its measure every month as part of your management meeting.'],
         ['l','Large','Several sites, or over 250 people','Run the same workflows on every site, compare the measures between sites, and use the health check for each site.']]

js = r'''/* ===== START HERE ===== */
const ROLES=''' + J(ROLES) + r''',SIZES=''' + J(SIZES) + r''';
let ST=Object.assign({r:'',z:''},load('start',{}));
const stRef=r=>{if(r.startsWith('w:')){const w=WFS.find(x=>x.id===r.slice(2));return w&&{k:'Workflow',t:w.t,go:()=>goV('workflows',()=>wfGo(w.id,0))}}return wfRef(r)};
const stDraw=()=>{$('#strole').innerHTML=ROLES.map(r=>`<button type="button" class="chip" data-sr="${r[0]}" aria-pressed="${r[0]===ST.r}" title="${esc(r[2])}">${esc(r[1])}</button>`).join('');
 $('#stsize').innerHTML=SIZES.map(z=>`<button type="button" class="chip" data-sz="${z[0]}" aria-pressed="${z[0]===ST.z}" title="${esc(z[2])}">${esc(z[1])}<span class="st-zs"> · ${esc(z[2])}</span></button>`).join('');
 const r=ROLES.find(x=>x[0]===ST.r);if(!r){$('#stout').innerHTML='';window.__STL=[];return}
 const z=SIZES.find(x=>x[0]===ST.z),cols=[['Workflows',r[3]],['Calculators',r[4]],['Templates, checks and pages',r[5]]].filter(c=>c[1].length),L=[];
 const w0=WFS.find(x=>x.id===r[3][0].slice(2));
 $('#stout').innerHTML=`<div class="st-g">${cols.map(([h,refs])=>`<div><h3>${h}</h3><div class="wf-links">${refs.map(stRef).filter(Boolean).map(l=>{L.push(l);return`<button type="button" class="wf-l" data-sl="${L.length-1}"><span>${esc(l.k)}</span>${esc(l.t)}</button>`}).join('')}</div></div>`).join('')}</div>${z?`<p class="st-tip"><b>${esc(z[1])} operation:</b> ${esc(z[3])}${w0&&z[0]!=='m'?` For ${esc(w0.t.toLowerCase())}: ${esc(z[0]==='s'?w0.sm:w0.lg)}`:''}</p>`:''}`;
 window.__STL=L};
$('#start').addEventListener('click',e=>{const a=e.target.closest('[data-sr]'),b=e.target.closest('[data-sz]'),l=e.target.closest('[data-sl]');
 if(a){ST.r=ST.r===a.dataset.sr?'':a.dataset.sr;save('start',ST);stDraw();$(`#strole [data-sr="${a.dataset.sr}"]`).focus();return}
 if(b){ST.z=ST.z===b.dataset.sz?'':b.dataset.sz;save('start',ST);stDraw();$(`#stsize [data-sz="${b.dataset.sz}"]`).focus();return}
 if(l){const x=(window.__STL||[])[+l.dataset.sl];if(x)x.go()}});
stDraw();
/* skip link: focus the heading of the page on screen */
$('#skip').addEventListener('click',e=>{e.preventDefault();const v=document.querySelector('.view.on');const h=v&&v.querySelector('h1');if(h){h.tabIndex=-1;h.focus();h.scrollIntoView({block:'center'})}});
/* hero picture: gentle 3D tilt that follows the pointer */
(()=>{const a=document.querySelector('.hero-art'),sv=a&&a.querySelector('svg');if(!sv||matchMedia('(prefers-reduced-motion: reduce)').matches||!matchMedia('(hover: hover)').matches)return;
 const h=document.querySelector('.hero');h.addEventListener('pointermove',e=>{const r=a.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;sv.style.transform=`rotateY(${(x*10).toFixed(2)}deg) rotateX(${(-y*8).toFixed(2)}deg)`});
 h.addEventListener('pointerleave',()=>{sv.style.transform=''})})();
'''
rep("const VIEWS=['overview'", js + "const VIEWS=['overview'")

js3 = r'''
/* ---------- Warehouse map: 3D view ---------- */
let m3=null,m3on=false,m3trip=null,m3lib=null;
const isDark=()=>{const t=document.documentElement.dataset.theme;return t?t==='dark':matchMedia('(prefers-color-scheme: dark)').matches};
const m3col=()=>{const d=isDark(),o={};for(const [k,v] of Object.entries(Z)){const m=/light-dark\(([^,]+),([^)]+)\)/.exec(v[1]);o[k]=m?(d?m[2]:m[1]).trim():v[1]}return o};
const m3load=()=>new Promise((res,rej)=>{if(window.OH3D)return res(window.OH3D);const sc=document.createElement('script');sc.src='js/ops3d.js';sc.async=true;sc.onload=()=>window.OH3D?res(window.OH3D):rej(new Error('missing'));sc.onerror=()=>rej(new Error('load'));document.head.appendChild(sc)});
const m3path=(src,targets)=>{const T=new Set(targets),prev=new Int32Array(MW*MH).fill(-1),seen=new Uint8Array(MW*MH),q=[src];seen[src]=1;
 for(let h=0;h<q.length;h++){const i=q[h];for(const j of nb(i))if(T.has(j)){const p=[];let k=i;while(k!==-1){p.push(k);k=prev[k]}return[p.reverse(),j]}
  for(const j of nb(i))if(!seen[j]&&walk(M[j])){seen[j]=1;prev[j]=i;q.push(j)}}return null};
const m3makeTrip=()=>{const D=[...M].map((z,i)=>z==='D'?i:-1).filter(i=>i>=0);if(!D.length)return null;
 const F={A:[],B:[],C:[]};for(let i=0;i<M.length;i++)if(F[M[i]]&&nb(i).some(j=>walk(M[j])))F[M[i]].push(i);
 const sh={A:MS.a/100,B:MS.b/100,C:Math.max(0,1-(MS.a+MS.b)/100)},av=['A','B','C'].filter(c=>F[c].length&&sh[c]>0);if(!av.length)return null;
 const n=Math.max(1,Math.min(20,Math.round(MS.lines||8))),tot=av.reduce((a,c)=>a+sh[c],0),P=new Set();let g=0;
 while(P.size<n&&g++<400){let r=Math.random()*tot,c=av[av.length-1];for(const k of av){r-=sh[k];if(r<=0){c=k;break}}const L=F[c];P.add(L[Math.floor(Math.random()*L.length)])}
 const start=D[Math.floor(D.length/2)],route=[start],left=[...P],picks=[];let cur=start;
 while(left.length){const r=m3path(cur,left);if(!r)break;const [p,f]=r;route.push(...p.slice(1));cur=p[p.length-1];picks.push(f);left.splice(left.indexOf(f),1)}
 const back=m3path(cur,D);if(back){route.push(...back[0].slice(1),back[1])}
 return{route,picks,m:(route.length-1)*(MS.cell||1)}};
const m3opts=()=>{const c=MS.cell||2.5,cnt=k=>[...M].filter(z=>k.includes(z)).length;
 return{M,MW,MH,col:m3col(),cell:c,rackH:+$('#m3rh').value,heat:heat&&lastD?lastD:null,route:m3trip&&m3trip.route,picks:m3trip&&m3trip.picks,dark:isDark(),
  alt:`3D view of your warehouse layout, ${Math.round(MW*c)} by ${Math.round(MH*c)} metres, with ${cnt('RABC')} racking bays${m3trip?` and a sample pick trip of ${Math.round(m3trip.m)} metres`:''}.`}};
const m3say=()=>{$('#m3msg').textContent=(m3trip?`Sample pick trip: ${m3trip.picks.length} picks, about ${fmt(m3trip.m,0)} m walked from despatch and back. `:'Add a despatch dock and pick faces to see a sample pick trip. ')+'Drag to rotate, scroll or pinch to zoom, right-drag to pan, or use the buttons. Go back to 2D to edit the layout.'};
const m3sync=keep=>{if(m3){m3.update(m3opts(),keep);m3say()}};
const m3open=async()=>{const st=$('#m3stage');
 try{m3lib=await m3load()}catch(e){st.innerHTML='<p class="m3d-load">The 3D view could not load here. Open the hub in a web browser to use it.</p>';return}
 if(!m3on)return;if(!m3lib.supported()){st.innerHTML='<p class="m3d-load">This browser or device does not support 3D graphics (WebGL).</p>';return}
 st.innerHTML='';if(!m3trip)m3trip=m3makeTrip();m3=m3lib.mount(st,m3opts());m3say()};
$('#m3dbtn').addEventListener('click',e=>{m3on=!m3on;const b=e.currentTarget;b.setAttribute('aria-pressed',m3on);b.textContent=m3on?'Back to 2D':'View in 3D';
 $('#m3d').hidden=!m3on;document.querySelector('.gridcol').classList.toggle('on3d',m3on);
 if(m3on)m3open();else{if(m3){m3.dispose();m3=null}$('#m3stage').innerHTML='<p class="m3d-load">Loading the 3D view…</p>'}});
$('#m3trip').addEventListener('click',()=>{m3trip=m3makeTrip();m3sync(true)});
$('#m3rh').addEventListener('change',()=>m3sync(true));
$('#m3d').addEventListener('click',e=>{const b=e.target.closest('[data-m3]');if(!b||!m3)return;const a=b.dataset.m3;
 ({rl:()=>m3.rotate(-20),rr:()=>m3.rotate(20),tu:()=>m3.tilt(-8),td:()=>m3.tilt(8),zi:()=>m3.zoom(.8),zo:()=>m3.zoom(1.25),home:()=>m3.home()})[a]()});
$('#m3png').addEventListener('click',async()=>{if(!m3)return;const blob=await (await fetch(m3.png())).blob();saveFile(fnSafe(`Warehouse 3D view - ${ME.co||'Ops Hub'} - ${cpToday()}`)+'.png',blob,'image/png',$('#m3msg'))});
window.__m3=()=>{if(m3on&&m3){m3trip=m3makeTrip();m3sync(true)}};
'''
rep("analyse();\n\n/* ---------- KPIs ---------- */", "analyse();\n" + js3 + "\n/* ---------- KPIs ---------- */")
# rebuild 3D after layout changes (undo, example, clear) and when the heatmap is toggled
rep("$('#mheat').addEventListener('click',e=>{heat=!heat;e.currentTarget.setAttribute('aria-pressed',heat);e.currentTarget.textContent=heat?'Hide travel heatmap':'Show travel heatmap';paintGrid()});",
    "$('#mheat').addEventListener('click',e=>{heat=!heat;e.currentTarget.setAttribute('aria-pressed',heat);e.currentTarget.textContent=heat?'Hide travel heatmap':'Show travel heatmap';paintGrid();if(m3on&&m3)m3sync(true)});")
for k in ["$('#mundo').addEventListener('click',()=>{if(hist.length){M=hist.pop();save('map',M);analyse()}});",
          "$('#mexample').addEventListener('click',()=>{hist.push(M);M=example();save('map',M);analyse()});",
          "$('#mclear').addEventListener('click',()=>{hist.push(M);M='.'.repeat(MW*MH);save('map',M);analyse()});"]:
    rep(k, k[:-3] + ";window.__m3&&window.__m3()});")
for k in ["const el=$(id);el.value=MS[k];el.addEventListener('input',()=>{MS[k]=+el.value||0;save('mapset',MS);analyse()})"]:
    rep(k, k[:-2] + ";window.__m3&&window.__m3()})")
rep("<h1 class=\"vtt\">Warehouse map</h1><p>Pick a zone type, then click or drag on the grid to draw your layout.",
    "<h1 class=\"vtt\">Warehouse map</h1><p>Pick a zone type, then click or drag on the grid to draw your layout. Use View in 3D to walk round it and see a sample pick trip.")

# ---------- search, what's changed ----------
rep("['Workflows','Step-by-step", "['3D warehouse view','See your drawn layout in 3D with racking heights and a sample pick trip','map','3d three d warehouse layout racking visual model walk round pick route trip'],['Start here','Pick your area and size of operation to see where to begin','overview','start here role beginner where to begin'],['Privacy','What this site keeps and where','privacy','privacy cookies data tracking local storage gdpr'],['Workflows','Step-by-step")
APPU_NEW = {"d":"2026-12-10","t":"3D warehouse view, Start here and a faster, more accessible site","x":"See your warehouse layout in 3D with racking heights and an animated sample pick trip. Start here on the front page points you to the right workflows and tools for your role and size of operation. The site now loads its own font, works better with screen readers and the keyboard, and has a privacy page.","go":"map"}
rep('APPU=[', 'APPU=[' + J(APPU_NEW) + ', ')
open(P, 'w', encoding='utf-8').write(s)
print('layout patch applied')
