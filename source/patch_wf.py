import sys, json, re
sys.path.insert(0, '/home/claude/ops-hub')
from workflow_content import WF, TEAMS
P = '/home/claude/ops-hub/site/index.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'expected {count}, found {n}: {old[:90]!r}')
    s = s.replace(old, new)
J = lambda x: json.dumps(x, ensure_ascii=False)
NST = sum(len(w['st']) for w in WF)

# ---------- nav ----------
rep('<a href="#overview">Overview</a>', '<a href="#overview">Home</a><a href="#workflows">Workflows</a>')
rep('<a href="#recruitment">Recruitment</a>', '<a href="#recruitment">Hiring</a>')
rep("const VIEWS=['overview',", "const VIEWS=['overview','workflows',")

# ---------- view ----------
view = '''<section class="view band" id="v-workflows">
  <div class="wrap">
    <div class="vh"><div><h2>Workflows</h2><p>''' + str(len(WF)) + ''' core processes broken into clear stages, from goods-in to getting paid. Pick a workflow, step through it, and open the templates, checks and calculators for each stage. Tick the stages you already have in place to see where the gaps are.</p></div>
      <input class="search" id="wfq" type="search" placeholder="Search workflows" aria-label="Search workflows"></div>
    <div class="chips" id="wfteams" role="group" aria-label="Filter by team"></div>
    <div class="wf-list" id="wflist"></div>
    <div class="wf" id="wfmain"></div>
  </div>
</section>

'''
rep('<section class="view band" id="v-documents">', view + '<section class="view band" id="v-documents">')

css = '''
.wf-list{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));gap:10px;margin:14px 0 22px}
.wf-c{display:flex;flex-direction:column;gap:4px;text-align:left;padding:12px 14px;border:1px solid var(--line);border-radius:10px;background:var(--card);color:var(--ink);font:inherit;cursor:pointer}
.wf-c:hover{border-color:var(--ink)}
.wf-c[aria-pressed=true]{border-color:var(--ink);box-shadow:inset 0 0 0 2px var(--ink);background:var(--panel)}
.wf-c small{font-size:12.5px;color:var(--mute);font-weight:600}.wf-c b{font-size:15.5px;line-height:1.3}
.wf-c .wf-bar{height:5px;border-radius:3px;background:var(--line);overflow:hidden;margin-top:6px}
.wf-c .wf-bar i{display:block;height:100%;background:var(--grn)}
.wf-c em{font-style:normal;font-size:12.5px;color:var(--mute)}
.wf{border:1px solid var(--line);border-radius:14px;background:var(--card);padding:22px 22px 24px}
.wf-head{display:grid;grid-template-columns:1fr auto;gap:18px 28px;align-items:start}
.wf-k{margin:0;font-size:12.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:light-dark(#8a6a00,var(--hi))}
.wf-head h3{margin:4px 0 6px;font-size:24px;line-height:1.2}.wf-head>div>p{margin:0;color:var(--mute);max-width:70ch}
.wf-roles{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}
.wf-roles span{font-size:13px;padding:3px 10px;border-radius:999px;background:var(--panel);border:1px solid var(--line)}
.wf-cov{min-width:230px;padding:14px 16px;border-radius:10px;background:var(--panel);border:1px solid var(--line)}
.wf-cov b{display:block;font-size:30px;line-height:1}.wf-cov span{display:block;font-size:13.5px;color:var(--mute);margin:4px 0 10px}
.wf-cov .wf-bar{height:8px;border-radius:4px;background:var(--line);overflow:hidden;margin-bottom:12px}.wf-cov .wf-bar i{display:block;height:100%;background:var(--grn);transition:width .4s}
.wf-cov .btn{width:100%;justify-content:center}
.wf-scale{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:18px 0 6px}
.wf-scale div{padding:12px 14px;border-radius:8px;border:1px dashed var(--line)}
.wf-scale b{font-size:13.5px}.wf-scale p{margin:4px 0 0;font-size:14.5px;color:var(--mute)}
.wf-pipe{--p:0%;position:relative;display:flex;list-style:none;margin:22px 0 0;padding:0;gap:6px}
.wf-pipe::before,.wf-pipe::after{content:"";position:absolute;top:21px;left:22px;height:4px;border-radius:2px}
.wf-pipe::before{right:22px;background:var(--line)}
.wf-pipe::after{width:calc((100% - 44px) * var(--p));background:var(--hi);transition:width .35s ease}
.wf-pipe li{flex:1 1 0;min-width:0;position:relative;z-index:1}
.wf-st{display:flex;flex-direction:column;align-items:center;gap:6px;width:100%;padding:0 2px 6px;border:0;background:none;color:var(--ink);font:inherit;cursor:pointer;text-align:center;border-radius:8px}
.wf-n{display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:var(--card);border:3px solid var(--line);font-weight:700;font-size:16px;transition:transform .2s,background .2s,border-color .2s}
.wf-st:hover .wf-n{border-color:var(--ink)}
.wf-st.done .wf-n{background:var(--grn);border-color:var(--grn);color:#fff}
.wf-st.past .wf-n{border-color:var(--hi)}
.wf-st[aria-current=step] .wf-n{background:var(--hi);border-color:#0c1e3c;color:#0c1e3c;transform:scale(1.12)}
.wf-st[aria-current=step].done .wf-n{box-shadow:0 0 0 3px var(--grn)}
.wf-t{font-weight:600;font-size:14px;line-height:1.25}.wf-o{font-size:12.5px;color:var(--mute);line-height:1.2}
.wf-det{margin-top:14px;border-top:1px solid var(--line);padding-top:18px;animation:wfin .25s ease}
@keyframes wfin{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.wf-dh small{font-size:13px;color:var(--mute);font-weight:600}.wf-dh h4{margin:4px 0 6px;font-size:21px}.wf-dh p{margin:0;max-width:75ch}
.wf-g{display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:14px;margin-top:16px}
.wf-g>div{padding:14px 16px;border-radius:10px;background:var(--panel);border:1px solid var(--line)}
.wf-g h5{margin:0 0 6px;font-size:13px;letter-spacing:.04em;text-transform:uppercase;color:var(--mute)}
.wf-g ul{margin:0;padding-left:18px}.wf-g li{margin:3px 0}.wf-g p{margin:0}
.wf-g .wf-warn{border-left:5px solid #c4281c}.wf-g .wf-meas{border-left:5px solid var(--grn)}
.wf-use{margin-top:16px}.wf-use h5{margin:0 0 8px;font-size:13px;letter-spacing:.04em;text-transform:uppercase;color:var(--mute)}
.wf-links{display:flex;flex-wrap:wrap;gap:8px}
.wf-l{display:inline-flex;align-items:center;gap:8px;padding:8px 12px;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--ink);font:inherit;font-size:14.5px;cursor:pointer;text-align:left}
.wf-l:hover{border-color:var(--ink)}.wf-l span{font-size:11.5px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;color:var(--mute)}
.wf-foot{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;margin-top:18px}
.wf-in{display:inline-flex;align-items:center;gap:10px;padding:10px 14px;border-radius:8px;border:1px solid var(--line);background:var(--panel);font-weight:600;cursor:pointer}
.wf-in input{width:20px;height:20px;accent-color:var(--grn)}
@media (max-width:860px){.wf-head{grid-template-columns:1fr}.wf-g{grid-template-columns:1fr}.wf-scale{grid-template-columns:1fr}
 .wf-pipe{flex-direction:column;gap:2px;margin-left:2px}.wf-pipe::before,.wf-pipe::after{top:22px;left:21px;width:4px;right:auto}
 .wf-pipe::before{bottom:22px;height:auto}.wf-pipe::after{width:4px;height:calc((100% - 44px) * var(--p));transition:height .35s ease}
 .wf-st{flex-direction:row;text-align:left;gap:12px;padding:4px 0}.wf-st .wf-n{flex:none}.wf-st>span:last-child{display:block}
 .wf-st .wf-txt{display:flex;flex-direction:column;gap:2px}.wf{padding:16px}}
@media (min-width:861px){.wf-st .wf-txt{display:flex;flex-direction:column;gap:3px}}
@media (prefers-reduced-motion:reduce){.wf-pipe::after,.wf-n,.wf-cov .wf-bar i{transition:none}.wf-det{animation:none}}
'''
rep('.ovnews{margin-top:16px}', '.ovnews{margin-top:16px}' + css)

js = r'''/* ===== WORKFLOWS ===== */
const WFS=''' + J(WF) + r''',WFT=''' + J(TEAMS) + r''';
let WFX=Object.assign({cur:WFS[0].id,st:0,cov:{}},load('wf',{})),wft='All',wfq='';
if(!WFS.some(w=>w.id===WFX.cur))WFX.cur=WFS[0].id;
const wfSave=()=>save('wf',WFX);
const wfCov=id=>(WFX.cov[id]||[]);
const WFVN={kpis:'KPI tracker',map:'Warehouse map',recruitment:'Hiring',links:'Official sources',compliance:'Compliance actions',healthcheck:'Health check',matrix:'Training matrix',courses:'Free courses'};
const wfRef=r=>{const i=r.indexOf(':'),k=r.slice(0,i),v=r.slice(i+1);
 if(k==='d'){const d=DOCS.find(x=>x.id===v);return d&&{k:'Template',t:d.title,go:()=>openDoc(v)}}
 if(k==='t'){const t=TOOLS[v];return t&&{k:'Calculator',t:t.name,go:()=>{tcur=v;save('tool',v);for(const x of $('#ttabs').querySelectorAll('button'))x.setAttribute('aria-pressed',x.dataset.t===v);goV('tools',drawT)}}}
 if(k==='c'){const c=CP_T[v];return c&&{k:'Check',t:c.n,go:()=>{cpTab='checks';save('cp.tab','checks');goV('compliance')}}}
 if(k==='g'){const g=G.find(x=>x[1]===v);return g&&{k:'Guide',t:v,go:()=>goV('guides',()=>{kq=v;$('#ksearch').value=v;drawK()})}}
 if(k==='v'){if(v==='matrix')return{k:'Page',t:WFVN.matrix,go:()=>{cpTab='matrix';save('cp.tab','matrix');goV('compliance')}};return{k:'Page',t:WFVN[v]||v,go:()=>goV(v)}}
 return null};
const wfList=()=>{const q=wfq.trim().toLowerCase();
 $('#wfteams').innerHTML=['All',...WFT].map(t=>`<button type="button" class="chip" data-wt="${esc(t)}" aria-pressed="${t===wft}">${esc(t)}</button>`).join('');
 const L=WFS.filter(w=>(wft==='All'||w.team===wft)&&(!q||(w.t+' '+w.sum+' '+w.team+' '+w.st.map(x=>x.n+' '+x.x+' '+x.o).join(' ')).toLowerCase().includes(q)));
 $('#wflist').innerHTML=L.length?L.map(w=>{const c=wfCov(w.id).length,n=w.st.length;return`<button type="button" class="wf-c" data-wf="${w.id}" aria-pressed="${w.id===WFX.cur}"><small>${esc(w.team)}</small><b>${esc(w.t)}</b><em>${n} stages · ${c} in place</em><span class="wf-bar" aria-hidden="true"><i style="width:${Math.round(c/n*100)}%"></i></span></button>`}).join(''):'<p class="empty">No workflows match.</p>'};
const wfDraw=(focus)=>{const w=WFS.find(x=>x.id===WFX.cur),n=w.st.length;if(WFX.st>=n)WFX.st=0;const i=WFX.st,st=w.st[i],cov=wfCov(w.id),c=cov.length;
 const links=st.l.map(wfRef).filter(Boolean);window.__WFL=links;
 $('#wfmain').innerHTML=`<div class="wf-head"><div><p class="wf-k">${esc(w.team)} workflow</p><h3>${esc(w.t)}</h3><p>${esc(w.sum)}</p><div class="wf-roles" aria-label="Who is involved">${w.roles.map(r=>`<span>${esc(r)}</span>`).join('')}</div></div>
  <div class="wf-cov"><b>${c} of ${n}</b><span>stages in place at your site</span><div class="wf-bar" aria-hidden="true"><i style="width:${Math.round(c/n*100)}%"></i></div><button type="button" class="btn o" id="wfrep">Download workflow report</button><p class="note" id="wfmsg" role="status"></p></div></div>
  <div class="wf-scale"><div><b>Smaller operation</b><p>${esc(w.sm)}</p></div><div><b>Larger site</b><p>${esc(w.lg)}</p></div></div>
  <ol class="wf-pipe" id="wfpipe" style="--p:${n>1?i/(n-1):0}" aria-label="Stages">${w.st.map((x,j)=>`<li><button type="button" class="wf-st${cov.includes(j)?' done':''}${j<i?' past':''}" data-s="${j}"${j===i?' aria-current="step"':''} aria-label="Stage ${j+1} of ${n}: ${esc(x.n)}${cov.includes(j)?', in place':''}"><span class="wf-n" aria-hidden="true">${cov.includes(j)?'✓':j+1}</span><span class="wf-txt"><span class="wf-t">${esc(x.n)}</span><span class="wf-o">${esc(x.o)}</span></span></button></li>`).join('')}</ol>
  <div class="wf-det" aria-live="polite"><div class="wf-dh"><small>Stage ${i+1} of ${n} · Owner: ${esc(st.o)}</small><h4>${esc(st.n)}</h4><p>${esc(st.x)}</p></div>
   <div class="wf-g"><div><h5>Checks at this stage</h5><ul>${st.ck.map(x=>`<li>${esc(x)}</li>`).join('')}</ul></div><div class="wf-warn"><h5>Watch out for</h5><p>${esc(st.w)}</p></div><div class="wf-meas"><h5>Measure</h5><p>${esc(st.m)}</p></div></div>
   ${links.length?`<div class="wf-use"><h5>Use in the hub</h5><div class="wf-links">${links.map((l,j)=>`<button type="button" class="wf-l" data-wl="${j}"><span>${esc(l.k)}</span>${esc(l.t)}</button>`).join('')}</div></div>`:''}
   <div class="wf-foot"><label class="wf-in"><input type="checkbox" id="wfhave"${cov.includes(i)?' checked':''}> We have this in place at our site</label><div class="btns"><button type="button" class="btn o" id="wfprev"${i===0?' disabled':''}>← Previous stage</button><button type="button" class="btn" id="wfnext"${i===n-1?' disabled':''}>Next stage →</button></div></div></div>`;
 if(focus){const b=$(`#wfpipe [data-s="${i}"]`);if(b)b.focus()}};
const wfGo=(id,st,focus)=>{WFX.cur=id;WFX.st=st||0;wfSave();wfList();wfDraw(focus)};
$('#wfteams').addEventListener('click',e=>{const b=e.target.closest('[data-wt]');if(!b)return;wft=b.dataset.wt;wfList();const f=$(`#wfteams [data-wt="${CSS.escape(wft)}"]`);if(f)f.focus()});
$('#wfq').addEventListener('input',e=>{wfq=e.target.value;wfList()});
$('#wflist').addEventListener('click',e=>{const b=e.target.closest('[data-wf]');if(!b)return;wfGo(b.dataset.wf,0);const m=$('#wfmain');if(m.getBoundingClientRect().top>innerHeight*.6||m.getBoundingClientRect().top<0)m.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'})});
$('#wfmain').addEventListener('click',e=>{const s=e.target.closest('[data-s]');if(s){WFX.st=+s.dataset.s;wfSave();wfDraw(true);return}
 const l=e.target.closest('[data-wl]');if(l){const x=(window.__WFL||[])[+l.dataset.wl];if(x)x.go();return}
 if(e.target.id==='wfprev'||e.target.id==='wfnext'){WFX.st+=e.target.id==='wfnext'?1:-1;wfSave();wfDraw();const b=$(e.target.id==='wfnext'&&!$('#wfnext').disabled?'#wfnext':!$('#wfprev').disabled?'#wfprev':'#wfnext');if(b)b.focus();return}
 if(e.target.id==='wfrep')repWF($('#wfmsg'))});
$('#wfmain').addEventListener('change',e=>{if(e.target.id!=='wfhave')return;const id=WFX.cur,c=new Set(wfCov(id));e.target.checked?c.add(WFX.st):c.delete(WFX.st);WFX.cov[id]=[...c].sort((a,b)=>a-b);wfSave();wfList();wfDraw();$('#wfhave').focus()});
$('#wfmain').addEventListener('keydown',e=>{const s=e.target.closest('[data-s]');if(!s)return;const n=WFS.find(x=>x.id===WFX.cur).st.length;let i=+s.dataset.s;
 if(e.key==='ArrowRight'||e.key==='ArrowDown')i=Math.min(n-1,i+1);else if(e.key==='ArrowLeft'||e.key==='ArrowUp')i=Math.max(0,i-1);else if(e.key==='Home')i=0;else if(e.key==='End')i=n-1;else return;
 e.preventDefault();WFX.st=i;wfSave();wfDraw(true)});
const repWF=el=>{const w=WFS.find(x=>x.id===WFX.cur),cov=wfCov(w.id),n=w.st.length,gaps=w.st.map((x,j)=>[x,j]).filter(([,j])=>!cov.includes(j));
 const body=`<section class="rhero"><div><div class="big">${cov.length}<small> of ${n} stages in place</small></div><p class="lead">${esc(w.sum)}</p></div></section>
 <h2>Stages</h2><table><thead><tr><th>#</th><th>Stage</th><th>Owner</th><th>Measure</th><th>At our site</th></tr></thead><tbody>${w.st.map((x,j)=>`<tr><td>${j+1}</td><td>${esc(x.n)}</td><td>${esc(x.o)}</td><td>${esc(x.m)}</td><td>${cov.includes(j)?'<span class="tag g">In place</span>':'<span class="tag a">Gap</span>'}</td></tr>`).join('')}</tbody></table>
 <h2>${gaps.length?'Gaps to close first':'Every stage is in place'}</h2>${gaps.length?gaps.map(([x,j])=>`<h3>${j+1}. ${esc(x.n)}</h3><p>${esc(x.x)}</p><ul>${x.ck.map(c=>`<li>${esc(c)}</li>`).join('')}</ul><p><b>Watch out for:</b> ${esc(x.w)}</p>`).join(''):'<p>Pick the stage with the weakest measure and set a 90-day target for it.</p>'}
 <h2>Who is involved</h2><p>${w.roles.map(esc).join(', ')}</p><h2>Scale</h2><p><b>Smaller operation:</b> ${esc(w.sm)}</p><p><b>Larger site:</b> ${esc(w.lg)}</p>`;
 repSave(w.t+' workflow',repDoc('Workflow',w.t,body),el)};
wfList();wfDraw();
'''
rep("const VIEWS=['overview'", js + "const VIEWS=['overview'")

# ---------- search ----------
rep("  for(const c of COURSES)r.push(",
    "  for(const w of WFS){r.push({k:'Workflows',t:w.t,s:w.team+' · '+w.st.length+' stages',x:(w.t+' '+w.sum+' '+w.team+' workflow process pipeline stages').toLowerCase(),go:()=>{goV('workflows',()=>wfGo(w.id,0))}});w.st.forEach((x,j)=>r.push({k:'Workflows',t:x.n,s:w.t+' · stage '+(j+1),x:(x.n+' '+x.x+' '+x.o+' '+x.ck.join(' ')+' '+w.t).toLowerCase(),go:()=>goV('workflows',()=>wfGo(w.id,j))}))}\n  for(const c of COURSES)r.push(")
rep("['Free courses',", "['Workflows','Step-by-step processes: goods-in, order to despatch, order to cash, purchase to pay and more','workflows','workflow workflows process processes pipeline stages steps order to cash purchase to pay p2p o2c goods-in despatch month-end returns claims incident hiring onboarding'],['Free courses',")

# ---------- overview ----------
rep('<a class="sec" href="#courses" data-ic="cap">',
    '<a class="sec" href="#workflows" data-ic="flow"><b>Workflows</b><span>' + str(len(WF)) + ' processes broken into ' + str(NST) + ' clear stages, from goods-in to getting paid, each linked to the templates and tools you need.</span></a>\n        <a class="sec" href="#courses" data-ic="cap">')
rep(" cap:ic(", " flow:ic('<circle cx=\"5\" cy=\"12\" r=\"2.5\"/><circle cx=\"12\" cy=\"12\" r=\"2.5\"/><circle cx=\"19\" cy=\"12\" r=\"2.5\"/><path d=\"M7.5 12h2M14.5 12h2\"/>'),\n cap:ic(")

# ---------- what's changed, meta ----------
APPU_NEW = {"d":"2026-12-10","t":"Workflows: " + str(len(WF)) + " processes, stage by stage","x":"Goods-in, order to despatch, stock control, returns, temperature control, transport, order to cash, purchase to pay, month-end, new customers, hiring and incidents. Each stage has its owner, checks, what to watch out for and a measure, with links to the templates and calculators. Tick what you have in place and download a gap report.","go":"workflows"}
rep('APPU=[', 'APPU=[' + J(APPU_NEW) + ', ')
meta = ("A free toolkit for operations, commercial and sales teams in warehousing, transport, cold chain, wholesale and 3PL: step-by-step workflows from goods-in to getting paid, 250+ Word templates that fill in your company and site, "
        "free online courses including LSE, compliance checks and a training matrix, 28 calculators with charts from labour planning to site P&amp;L, one-page reports, guides, AI tools, UK sources, suppliers, KPIs, health check and search.")
s, n = re.subn(r'(<meta name="claude:search" content=")[^"]*(")', lambda m: m.group(1) + meta + m.group(2), s)
assert n == 1 and len(meta) < 600, len(meta)
open(P, 'w', encoding='utf-8').write(s)
print('patched', len(WF), 'workflows,', NST, 'stages')
