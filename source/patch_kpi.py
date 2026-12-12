import sys, json, re
sys.path.insert(0, '/home/claude/ops-hub')
from kpi_content import METHOD, MEETING, EOS, ROCKTIPS, ROCKEX, PLAY, GUIDES
P = '/home/claude/ops-hub/site/index.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'expected {count}, found {n}: {old[:90]!r}')
    s = s.replace(old, new)
J = lambda x: json.dumps(x, ensure_ascii=False)

# ---------- KPIs page: header, tabs, panels ----------
rep('''<div class="vh"><div><h2>KPI scorecard</h2><p>Set a target and enter this period's actual. Green meets target, amber is within 5%, red is further out. Edit names and add your own rows; it saves on this device only.</p></div></div>
    <div class="tally" id="tally"></div>''',
'''<div class="vh"><div><h2>KPIs, scorecards and rocks</h2><p>Drive your numbers week by week: a weekly scorecard of the few measures that predict results, 90-day rocks to fix the big things, and monthly KPIs to check the results. Everything saves on this device only.</p></div></div>
    <div class="tabsr" id="ktabs" role="group" aria-label="KPI tools"></div>
    <div id="kp-drive" class="kpt"></div>
    <div id="kp-score" class="kpt" hidden></div>
    <div id="kp-rocks" class="kpt" hidden></div>
    <div id="kp-track" class="kpt" hidden>
    <p class="kp-lede">Monthly results: set a target and enter this period’s actual. Green meets target, amber is within 5%, red is further out. Edit names and add your own rows.</p>
    <div class="tally" id="tally"></div>''')
rep('<p class="note">Example figures shown until you enter your own. Indicative targets are common starting points, not standards.</p>\n  </div>\n</section>',
    '<p class="note">Example figures shown until you enter your own. Indicative targets are common starting points, not standards.</p>\n    </div>\n  </div>\n</section>')

css = '''
.kp-lede{margin:0 0 14px;color:var(--mute);max-width:75ch}
.dr h3.dr-h{font-size:21px;margin:30px 0 6px}.dr p.dr-s{margin:0 0 14px;color:var(--mute);max-width:75ch}
.dr-steps{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:12px;counter-reset:st;padding:0;margin:0;list-style:none}
.dr-steps li{position:relative;padding:14px 16px 14px 60px;border:1px solid var(--line);border-radius:10px;background:var(--card)}
.dr-steps li::before{counter-increment:st;content:counter(st);position:absolute;left:14px;top:14px;display:grid;place-items:center;width:32px;height:32px;border-radius:50%;background:var(--hi);color:#0c1e3c;font-weight:700}
.dr-steps b{display:block;margin-bottom:3px}.dr-steps span{color:var(--mute);font-size:15px}
.eos{border:1px solid var(--line);border-left:6px solid var(--hi);border-radius:12px;background:var(--card);padding:18px 20px}
.eos p{margin:0 0 10px;max-width:80ch}.eos dl{display:grid;grid-template-columns:minmax(150px,max-content) 1fr;gap:8px 18px;margin:12px 0}
.eos dt{font-weight:700}.eos dd{margin:0;color:var(--mute)}.eos .tm{font-size:13px;color:var(--mute);margin:10px 0 0}
@media (max-width:640px){.eos dl{grid-template-columns:1fr}.eos dd{margin-bottom:6px}}
.pb{border:1px solid var(--line);border-radius:12px;background:var(--card);padding:18px 20px;margin-top:10px}
.pb-aim{font-size:18px;font-weight:600;margin:0 0 14px}
.pb-g{display:grid;grid-template-columns:1fr 2fr;gap:14px}.pb-g>div{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:12px 14px}
.pb h4{margin:18px 0 8px;font-size:13px;letter-spacing:.04em;text-transform:uppercase;color:var(--mute)}.pb-g h4{margin-top:0}
.pb ul{margin:0;padding-left:18px}.pb li{margin:3px 0}
.pb table{width:100%;border-collapse:collapse;font-size:15px}.pb th,.pb td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--line)}.pb th{font-size:12.5px;color:var(--mute);text-transform:uppercase;letter-spacing:.03em}
.pb-lev{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:12px}
.pb-lev>div{border:1px solid var(--line);border-left:5px solid var(--red);border-radius:10px;padding:12px 14px;background:var(--card)}
.pb-lev b{display:block;margin-bottom:4px}.pb-lev p{margin:0 0 8px;font-size:15px;color:var(--mute)}
.pb-rh{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}.pb-rh>div{border:1px solid var(--line);border-radius:10px;padding:10px 12px;background:var(--panel)}
.pb-rh b{display:block;font-size:13px;color:var(--mute);text-transform:uppercase;letter-spacing:.04em}.pb-rh span{font-size:15px}
@media (max-width:860px){.pb-g{grid-template-columns:1fr}.pb-rh{grid-template-columns:1fr 1fr}}
.mt{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden}
.mt th,.mt td{text-align:left;padding:9px 12px;border-bottom:1px solid var(--line);vertical-align:top}.mt td.n,.mt th.n{text-align:right;white-space:nowrap}
.mt tfoot td{font-weight:700}
.rx{display:grid;grid-template-columns:1fr 1fr;gap:8px 14px;margin-top:12px}.rx div{padding:9px 12px;border-radius:8px;font-size:15px}
.rx .w{background:light-dark(#fdecea,#3a1512)}.rx .s{background:light-dark(#e4f5ec,#10301f)}.rx small{display:block;font-size:12px;font-weight:700;text-transform:uppercase;color:var(--mute)}
@media (max-width:640px){.rx{grid-template-columns:1fr}}
.sc-top{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;margin-bottom:12px}
.sc-sum{display:flex;gap:8px;flex-wrap:wrap}.sc-sum span{padding:6px 12px;border-radius:999px;font-weight:600;font-size:14px;color:#fff}
.sc-wrap{overflow-x:auto;border:1px solid var(--line);border-radius:10px;background:var(--card)}
.sct{border-collapse:separate;border-spacing:0;min-width:100%;font-size:14px}
.sct th,.sct td{padding:5px 4px;border-bottom:1px solid var(--line);white-space:nowrap;text-align:center}
.sct th{font-size:12px;color:var(--mute);font-weight:600;background:var(--panel);position:sticky;top:0}
.sct th small{display:block;font-weight:400}
.sct .c1{position:sticky;left:0;z-index:1;background:var(--card);text-align:left;min-width:205px;box-shadow:1px 0 0 var(--line)}.sct th.c1{background:var(--panel);z-index:2}
.sct input{width:100%;font:inherit;padding:5px 6px;border:1px solid transparent;border-radius:5px;background:transparent;color:inherit}
.sct input:hover,.sct input:focus{border-color:var(--line);background:var(--card)}
.sct .c1 input{font-weight:600}.sct .own input{width:7.2em}.sct .gl{display:flex;gap:2px;align-items:center}.sct .gl select{font:inherit;padding:4px 2px;border:1px solid var(--line);border-radius:5px;background:var(--card)}.sct .gl input{width:4.4em;text-align:right}
.sct td.wk input{width:3.4em;text-align:right;border-color:light-dark(#e1e6ee,#2a3550)}.sct td.wk{padding:3px 2px}
.sct td.cg{background:light-dark(#d9f2e3,#123d27)}.sct td.cr{background:light-dark(#fbdcd8,#4a1a16)}
.sct td.now{box-shadow:inset 2px 0 0 var(--hi),inset -2px 0 0 var(--hi)}.sct th.now{color:var(--ink);box-shadow:inset 0 -3px 0 var(--hi)}
.sct .act{display:flex;gap:4px;justify-content:flex-end;padding-right:6px}.sct .act .btn{padding:5px 8px;font-size:13px}
.iss{margin-top:22px}.iss h3{font-size:19px;margin:0 0 4px}
.iss-add{display:grid;grid-template-columns:2fr 1fr auto;gap:8px;margin:10px 0 12px}
.iss-add input,.iss-i input,.rk-new input,.rk-new select,.rk input,.rk select{font:inherit;padding:8px 10px;border:1px solid var(--line);border-radius:6px;background:var(--card);color:inherit;min-width:0}
.iss-i{border:1px solid var(--line);border-left:5px solid var(--red);border-radius:10px;padding:12px 14px;margin-bottom:10px;background:var(--card)}
.iss-i.ok{border-left-color:var(--grn);opacity:.8}
.iss-i .ih{display:flex;flex-wrap:wrap;gap:8px 10px;align-items:flex-start;justify-content:space-between}.iss-i .ih b{font-size:16px;flex:1 1 220px;min-width:0;overflow-wrap:anywhere}.iss-i .ih .act{flex:none;display:flex;gap:6px;align-items:center}
.iss-g{display:grid;grid-template-columns:1.2fr 1.2fr .8fr .7fr;gap:8px;margin-top:8px}.iss-g label{display:block;font-size:12px;font-weight:600;color:var(--mute);margin-bottom:2px}.iss-g input{width:100%}
@media (max-width:760px){.iss-add,.iss-g{grid-template-columns:1fr}}
.rk-top{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;margin-bottom:12px}
.rk-top select{font:inherit;padding:8px 10px;border:1px solid var(--line);border-radius:6px;background:var(--card)}
.rk-sum{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:10px;margin-bottom:14px}
.rk-sum div{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 12px}.rk-sum b{display:block;font-size:26px;line-height:1.1}.rk-sum span{font-size:13px;color:var(--mute)}
.rk-new{border:1px dashed var(--line);border-radius:12px;padding:14px 16px;margin-bottom:16px;background:var(--panel)}
.rk-new .rf{display:grid;grid-template-columns:3fr 1.2fr 1fr 1fr;gap:8px}.rk-new .rf2{display:grid;grid-template-columns:2fr auto;gap:8px;margin-top:8px}
.rk-new label,.rk label.l{display:block;font-size:12px;font-weight:600;color:var(--mute);margin-bottom:2px}.rk-new input,.rk-new select{width:100%}
.rk-chk{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px;padding:0;list-style:none}
.rk-chk li{font-size:13px;padding:3px 9px;border-radius:999px;border:1px solid var(--line);background:var(--card)}
.rk-chk li.y{border-color:transparent;background:light-dark(#e4f5ec,#10301f);color:var(--grn)}.rk-chk li.n{border-color:transparent;background:light-dark(#fdf0d9,#3a2a0c);color:light-dark(#7a4d00,#ffc72c)}
.rk-list{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,420px),1fr));gap:14px}
.rk{border:1px solid var(--line);border-left:6px solid var(--grn);border-radius:12px;background:var(--card);padding:14px 16px}
.rk.off{border-left-color:var(--red)}.rk.done{border-left-color:#2d5fa8}.rk.miss{border-left-color:var(--mute);opacity:.85}
.rk .rt{width:100%;font-weight:700;font-size:16px}
.rk .rm{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;margin-top:8px}.rk .rm input,.rk .rm select{width:100%}
.rk .rs{display:flex;gap:8px;align-items:center;justify-content:space-between;margin-bottom:8px}
.rk .rs select{font-weight:600}
.rk .ms{margin:10px 0 0;padding:0;list-style:none}.rk .ms li{display:flex;gap:8px;align-items:center;margin:4px 0}.rk .ms li input[type=checkbox]{width:18px;height:18px;flex:none;accent-color:var(--grn)}
.rk .ms li input[type=text]{flex:1}.rk .ms li input[type=date]{width:9.5em;flex:none}
.rk .ms-add{display:flex;gap:6px;margin-top:6px}.rk .ms-add input{flex:1}
.rk .rk-chk{margin-top:8px}
@media (max-width:760px){.rk-new .rf,.rk-new .rf2,.rk .rm{grid-template-columns:1fr}}
'''
rep('.ovnews{margin-top:16px}', '.ovnews{margin-top:16px}' + css)

js = r'''/* ===== KPIs: DRIVE, WEEKLY SCORECARD, ROCKS ===== */
const KMETH=''' + J(METHOD) + ''',KMEET=''' + J(MEETING) + ''',KEOS=''' + J(EOS) + ''',KRT=''' + J(ROCKTIPS) + ''',KREX=''' + J(ROCKEX) + ''',KPLAY=''' + J(PLAY) + r''';
const KTABS=[['drive','How to drive KPIs'],['score','Weekly scorecard'],['rocks','Rocks: 90-day priorities'],['track','Monthly KPIs']];
let kTab=load('k.tab','drive'),kPa=load('k.pa','ops');if(!KTABS.some(t=>t[0]===kTab))kTab='drive';
const kLinks=(refs,key)=>{const L=refs.map(stRef).filter(Boolean);window['__KL'+key]=L;return`<div class="wf-links">${L.map((l,j)=>`<button type="button" class="wf-l" data-kl="${key}:${j}"><span>${esc(l.k)}</span>${esc(l.t)}</button>`).join('')}</div>`};
const kMsg=(t)=>{const m=$('#kpmsg');if(m){m.textContent=t;setTimeout(()=>{if(m.textContent===t)m.textContent=''},6000)}};
/* --- dates --- */
const isoYear=d=>{const t=new Date(Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())),day=t.getUTCDay()||7;t.setUTCDate(t.getUTCDate()+4-day);return t.getUTCFullYear()};
const monday=d=>{const x=new Date(d.getFullYear(),d.getMonth(),d.getDate());x.setDate(x.getDate()-((x.getDay()+6)%7));return x};
const wkKey=d=>isoYear(d)+'-'+String(isoWeek(d)).padStart(2,'0');
const ymd=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const qOf=d=>d.getFullYear()+'-Q'+(Math.floor(d.getMonth()/3)+1);
const qParts=q=>{const [y,n]=q.split('-Q').map(Number);return{y,n,start:new Date(y,(n-1)*3,1),end:new Date(y,n*3,0)}};
const qShift=(q,k)=>{const p=qParts(q);return qOf(new Date(p.y,(p.n-1)*3+k*3,1))};
const QM=['Jan–Mar','Apr–Jun','Jul–Sep','Oct–Dec'];
const qLabel=q=>{const p=qParts(q);return`Q${p.n} ${p.y} (${QM[p.n-1]})`};
const dShort=d=>d.toLocaleDateString('en-GB',{day:'numeric',month:'short'});
/* --- tabs --- */
const kDraw=()=>{$('#ktabs').innerHTML=KTABS.map(([k,l])=>`<button type="button" class="chip" data-kt="${k}" aria-pressed="${k===kTab}">${l}</button>`).join('');
 for(const [k] of KTABS)$('#kp-'+k).hidden=k!==kTab;
 if(kTab==='drive')drDraw();else if(kTab==='score')scDraw();else if(kTab==='rocks')rkDraw()};
$('#ktabs').addEventListener('click',e=>{const b=e.target.closest('[data-kt]');if(!b)return;kTab=b.dataset.kt;save('k.tab',kTab);kDraw();$(`#ktabs [data-kt="${kTab}"]`).focus()});
$('#v-kpis').addEventListener('click',e=>{const b=e.target.closest('[data-kl]');if(!b)return;const [k,j]=b.dataset.kl.split(':'),x=(window['__KL'+k]||[])[+j];if(x)x.go()});
/* --- how to drive KPIs --- */
const drDraw=()=>{const p=KPLAY.find(x=>x.id===kPa)||KPLAY[0],tot=KMEET.reduce((a,m)=>a+m[1],0);
 $('#kp-drive').innerHTML=`<div class="dr">
 <h3 class="dr-h" style="margin-top:4px">Six steps to drive any KPI</h3><p class="dr-s">Numbers improve when someone owns them, looks at them every week and acts when they go off track. This works the same in finance, sales and operations.</p>
 <ol class="dr-steps">${KMETH.map(([t,x])=>`<li><b>${esc(t)}</b><span>${esc(x)}</span></li>`).join('')}</ol>
 <h3 class="dr-h">Rocks, scorecards and EOS in brief</h3><p class="dr-s">Many owner-led businesses run these steps through EOS. Here is what the main terms mean.</p>
 <div class="eos"><p>${esc(KEOS.intro)}</p><dl>${KEOS.terms.map(([t,x])=>`<dt>${esc(t)}</dt><dd>${esc(x)}</dd>`).join('')}</dl><p>${esc(KEOS.note)} <a href="https://www.eosworldwide.com/" target="_blank" rel="noopener">EOS Worldwide ↗</a></p><p class="tm">${esc(KEOS.tm)}</p></div>
 <h3 class="dr-h">Playbooks by area</h3><p class="dr-s">What to measure each week, what to do when a number goes red, and example rocks. Load any set straight into your scorecard or rocks.</p>
 <div class="chips" id="kpa" role="group" aria-label="Choose an area">${KPLAY.map(x=>`<button type="button" class="chip" data-pa="${x.id}" aria-pressed="${x.id===p.id}">${esc(x.t)}</button>`).join('')}</div>
 <div class="pb"><p class="pb-aim">${esc(p.t)}: ${esc(p.aim)}</p>
  <div class="pb-g"><div><h4>Results to check monthly</h4><ul>${p.res.map(r=>`<li>${esc(r)}</li>`).join('')}</ul></div>
  <div><h4>Weekly measures that drive them</h4><table><thead><tr><th>Measure</th><th>Example goal</th><th>Owner</th></tr></thead><tbody>${p.wk.map(w=>`<tr><td>${esc(w[0])}</td><td>${w[2]==='higher'?'≥':'≤'} ${esc(w[3])}${w[1]==='%'?'%':' '+esc(w[1])}</td><td>${esc(w[4])}</td></tr>`).join('')}</tbody></table></div></div>
  <div class="btns" style="margin-top:12px"><button type="button" class="btn" id="kpaddsc">Add these to my weekly scorecard</button><button type="button" class="btn o" id="kpaddrk">Add the example rocks to this quarter</button><span class="note" id="kpmsg" role="status"></span></div>
  <h4>When a number goes red</h4><div class="pb-lev">${p.lev.map((l,j)=>`<div><b>${esc(l[0])}</b><p>${esc(l[1])}</p>${kLinks(l[2],'lv'+j)}</div>`).join('')}</div>
  <h4>Example rocks</h4><ul>${p.rocks.map(r=>`<li>${esc(r[0])} <span class="note">(${esc(r[1])})</span></li>`).join('')}</ul>
  <h4>Rhythm</h4><div class="pb-rh">${p.rhythm.map(r=>`<div><b>${esc(r[0])}</b><span>${esc(r[1])}</span></div>`).join('')}</div>
  <h4>Tools for this area</h4>${kLinks(p.links,'pl')}</div>
 <h3 class="dr-h">The weekly meeting that drives the numbers</h3><p class="dr-s">Same day, same time, same agenda. Reports are one word, on track or off track, so most of the time goes on solving issues. This follows the pattern of the Level 10 Meeting™ in EOS.</p>
 <div class="scroll"><table class="mt"><thead><tr><th>Section</th><th class="n">Minutes</th><th>What happens</th></tr></thead><tbody>${KMEET.map(m=>`<tr><td><b>${esc(m[0])}</b></td><td class="n">${m[1]}</td><td>${esc(m[2])}</td></tr>`).join('')}</tbody><tfoot><tr><td>Total</td><td class="n">${tot}</td><td></td></tr></tfoot></table></div>
 <h3 class="dr-h">Writing a good rock</h3><p class="dr-s">A rock is a priority you will finish this quarter, not a task list or a wish.</p>
 <div class="pb" style="margin-top:0"><ul>${KRT.map(t=>`<li>${esc(t)}</li>`).join('')}</ul><div class="rx">${KREX.map(([w,s])=>`<div class="w"><small>Weak</small>${esc(w)}</div><div class="s"><small>Strong</small>${esc(s)}</div>`).join('')}</div></div>
 </div>`};
$('#kp-drive').addEventListener('click',e=>{const a=e.target.closest('[data-pa]');if(a){kPa=a.dataset.pa;save('k.pa',kPa);drDraw();$(`#kpa [data-pa="${kPa}"]`).focus();return}
 const p=KPLAY.find(x=>x.id===kPa);
 if(e.target.id==='kpaddsc'){let n=0;for(const w of p.wk)if(!SC.rows.some(r=>r.n.toLowerCase()===w[0].toLowerCase())){SC.rows.push({id:cpId(),n:w[0],u:w[1],d:w[2],g:w[3],o:w[4],v:{}});n++}scSave();kMsg(n?`Added ${n} measures to your weekly scorecard.`:'These measures are already on your scorecard.')}
 if(e.target.id==='kpaddrk'){const q=qOf(new Date()),end=ymd(qParts(q).end);let n=0;for(const [t,o] of p.rocks)if(!RK.list.some(r=>r.q===q&&r.t===t)){RK.list.push({id:cpId(),q,t,o,a:p.t,due:end,m:'',st:'on',ms:[]});n++}rkSave();kMsg(n?`Added ${n} example rocks to ${qLabel(q)}. Edit them on the Rocks tab.`:'These rocks are already in this quarter.')}});
/* --- weekly scorecard --- */
let SC=Object.assign({rows:null,iss:[],off:0},load('sc',{}));
if(!SC.rows)SC.rows=KPLAY[2].wk.slice(0,5).map(w=>({id:cpId(),n:w[0],u:w[1],d:w[2],g:w[3],o:w[4],v:{}}));
const scSave=()=>save('sc',{rows:SC.rows,iss:SC.iss});
const scWeeks=()=>{const m=monday(new Date()),off=SC.off||0,a=[];for(let k=12;k>=0;k--){const d=new Date(m);d.setDate(d.getDate()-7*(k+off));a.push(d)}return a};
const scSt=(r,v)=>{if(v===''||v==null||!isFinite(+v)||r.g===''||!isFinite(+r.g))return'';return(r.d==='lower'?+v<=+r.g:+v>=+r.g)?'g':'r'};
const scDraw=()=>{const W=scWeeks(),K=W.map(wkKey),cur=K[12],now=wkKey(new Date());let g=0,r=0,n=0;
 for(const row of SC.rows){const s=scSt(row,row.v[now]);s==='g'?g++:s==='r'?r++:n++}
 const open=SC.iss.filter(i=>!i.x),done=SC.iss.filter(i=>i.x);
 $('#kp-score').innerHTML=`<p class="kp-lede">The few weekly numbers that tell you early whether the business is on track. Give each one an owner and a goal, enter the number each week, and send anything off track to the issues list for your weekly meeting.</p>
 <div class="sc-top"><div class="sc-sum" aria-label="This week"><span style="background:var(--grn)">${g} on track</span><span style="background:var(--red)">${r} off track</span><span style="background:var(--mute)">${n} not entered</span></div>
 <div class="btns"><button type="button" class="btn o" id="scold" aria-label="Show earlier weeks">← Earlier</button><button type="button" class="btn o" id="scnew"${SC.off?'':' disabled'} aria-label="Show later weeks">Later →</button></div></div>
 <div class="sc-wrap" tabindex="0" role="region" aria-label="Weekly scorecard, 13 weeks"><table class="sct"><thead><tr><th class="c1" scope="col">Measure</th><th scope="col">Owner</th><th scope="col">Goal</th>${W.map((d,j)=>`<th scope="col" class="${K[j]===now?'now':''}">W${isoWeek(d)}<small>${dShort(d)}</small></th>`).join('')}<th scope="col"><span class="vh-only">Actions</span></th></tr></thead>
 <tbody>${SC.rows.map((row,i)=>`<tr data-i="${i}"><td class="c1"><input data-f="n" value="${esc(row.n)}" aria-label="Measure name"></td><td class="own"><input data-f="o" value="${esc(row.o||'')}" placeholder="Owner" aria-label="Owner of ${esc(row.n)}"></td>
 <td><span class="gl"><select data-f="d" aria-label="Better when for ${esc(row.n)}"><option value="higher"${row.d!=='lower'?' selected':''}>≥</option><option value="lower"${row.d==='lower'?' selected':''}>≤</option></select><input data-f="g" type="number" step="any" value="${esc(row.g)}" aria-label="Weekly goal for ${esc(row.n)}"></span></td>
 ${K.map((k,j)=>{const v=row.v[k]??'',s=scSt(row,v);return`<td class="wk${s?' c'+s:''}${k===now?' now':''}"><input data-w="${k}" type="number" step="any" value="${esc(v)}" aria-label="${esc(row.n)}, week ${isoWeek(W[j])}${s?s==='g'?', on track':', off track':''}"></td>`}).join('')}
 <td><span class="act">${scSt(row,row.v[now])==='r'?`<button type="button" class="btn o" data-issue="${i}" title="Add to the issues list">Add issue</button>`:''}<button type="button" class="del" data-scdel="${i}" aria-label="Remove ${esc(row.n)}">✕</button></span></td></tr>`).join('')}</tbody></table></div>
 <div class="btns" style="margin-top:12px"><button type="button" class="btn" id="scadd">Add a measure</button>${KPLAY.map(p=>`<button type="button" class="btn o" data-scset="${p.id}">Add ${esc(p.t.toLowerCase())} measures</button>`).join('')}<button type="button" class="btn o" id="screp">Download scorecard report</button><span class="note" id="scmsg" role="status"></span></div>
 <p class="note">Aim for 5 to 15 measures on a leadership scorecard and 3 to 7 for a department. The highlighted column is this week.</p>
 <div class="iss"><h3>Issues list</h3><p class="kp-lede">For each issue: find the real cause, discuss it briefly, then agree one action with an owner and a date. Tick it solved when the fix is in place.</p>
 <form class="iss-add" id="issadd"><input id="isst" placeholder="Issue, for example: short picks up on night shift" aria-label="New issue"><input id="isso" placeholder="Owner" aria-label="Owner"><button class="btn" type="submit">Add issue</button></form>
 <div id="isslist">${open.length?open.map(issCard).join(''):'<p class="note">No open issues. Off-track numbers can be added with the Add issue button in the scorecard.</p>'}</div>
 ${done.length?`<details><summary>Solved issues (${done.length})</summary>${done.map(issCard).join('')}</details>`:''}</div>`;
 const sw=$('#kp-score .sc-wrap');if(sw&&!SC.off)sw.scrollLeft=sw.scrollWidth};
const issCard=x=>`<div class="iss-i${x.x?' ok':''}" data-id="${x.id}"><div class="ih"><b>${esc(x.t)}</b><span class="act"><label class="wf-in" style="padding:4px 10px"><input type="checkbox" data-if="x"${x.x?' checked':''}> Solved</label><button type="button" class="del" data-idel="${x.id}" aria-label="Delete issue">✕</button></span></div>
 <div class="iss-g"><div><label for="ic-${x.id}">Real cause</label><input id="ic-${x.id}" data-if="c" value="${esc(x.c||'')}"></div><div><label for="ia-${x.id}">Action</label><input id="ia-${x.id}" data-if="a" value="${esc(x.a||'')}"></div><div><label for="io-${x.id}">Owner</label><input id="io-${x.id}" data-if="o" value="${esc(x.o||'')}"></div><div><label for="id-${x.id}">Due</label><input id="id-${x.id}" type="date" data-if="d" value="${esc(x.d||'')}"></div></div></div>`;
$('#kp-score').addEventListener('change',e=>{const t=e.target,tr=t.closest('tr[data-i]');
 if(tr){const row=SC.rows[+tr.dataset.i];if(t.dataset.w){const v=t.value.trim();if(v==='')delete row.v[t.dataset.w];else row.v[t.dataset.w]=+v;scSave();const td=t.closest('td'),s=scSt(row,row.v[t.dataset.w]);td.classList.remove('cg','cr');if(s)td.classList.add('c'+s);if(t.dataset.w===wkKey(new Date())){const f=t.dataset.w;scDraw();const el=$(`#kp-score tr[data-i="${tr.dataset.i}"] input[data-w="${f}"]`);if(el)el.focus()}return}
  if(t.dataset.f){row[t.dataset.f]=t.dataset.f==='g'?(t.value===''?'':+t.value):t.value;scSave();if(t.dataset.f==='g'||t.dataset.f==='d'){const f=t.dataset.f,i=tr.dataset.i;scDraw();const el=$(`#kp-score tr[data-i="${i}"] [data-f="${f}"]`);if(el)el.focus()}}return}
 const card=t.closest('.iss-i');if(card&&t.dataset.if){const x=SC.iss.find(i=>i.id===card.dataset.id);if(!x)return;x[t.dataset.if]=t.type==='checkbox'?t.checked:t.value;scSave();if(t.type==='checkbox')scDraw()}});
$('#kp-score').addEventListener('click',e=>{const t=e.target,b=t.closest('button');if(!b)return;
 if(b.id==='scold'){SC.off=(SC.off||0)+4;scDraw();$('#scold').focus();return}
 if(b.id==='scnew'){SC.off=Math.max(0,(SC.off||0)-4);scDraw();($('#scnew').disabled?$('#scold'):$('#scnew')).focus();return}
 if(b.id==='scadd'){SC.rows.push({id:cpId(),n:'New measure',u:'',d:'higher',g:'',o:'',v:{}});scSave();scDraw();const ins=document.querySelectorAll('#kp-score tbody tr:last-child input');ins[0]&&ins[0].select();return}
 if(b.dataset.scset){const p=KPLAY.find(x=>x.id===b.dataset.scset);let n=0;for(const w of p.wk)if(!SC.rows.some(r=>r.n.toLowerCase()===w[0].toLowerCase())){SC.rows.push({id:cpId(),n:w[0],u:w[1],d:w[2],g:w[3],o:w[4],v:{}});n++}scSave();scDraw();$('#scmsg').textContent=n?`Added ${n} ${p.t.toLowerCase()} measures.`:'Those measures are already here.';return}
 if(b.dataset.scdel!=null){SC.rows.splice(+b.dataset.scdel,1);scSave();scDraw();return}
 if(b.dataset.issue!=null){const row=SC.rows[+b.dataset.issue],k=wkKey(new Date()),t2=`${row.n} off track in week ${isoWeek(new Date())}: ${fmt(row.v[k],1)} against a goal of ${row.d==='lower'?'≤':'≥'} ${row.g}`;
  if(!SC.iss.some(i=>i.t===t2&&!i.x))SC.iss.unshift({id:cpId(),t:t2,o:row.o||'',c:'',a:'',d:'',x:false});scSave();scDraw();$('#scmsg').textContent='Added to the issues list below.';return}
 if(b.dataset.idel){SC.iss=SC.iss.filter(i=>i.id!==b.dataset.idel);scSave();scDraw();return}
 if(b.id==='screp')repSC($('#scmsg'))});
$('#kp-score').addEventListener('submit',e=>{if(e.target.id!=='issadd')return;e.preventDefault();const t=$('#isst').value.trim();if(!t){$('#isst').focus();return}SC.iss.unshift({id:cpId(),t,o:$('#isso').value.trim(),c:'',a:'',d:'',x:false});scSave();scDraw();$('#isst').focus()});
const repSC=el=>{const W=scWeeks(),K=W.map(wkKey),now=wkKey(new Date());
 const body=`<h2>Weekly scorecard</h2><table><thead><tr><th>Measure</th><th>Owner</th><th>Goal</th>${W.map(d=>`<th>W${isoWeek(d)}</th>`).join('')}</tr></thead><tbody>${SC.rows.map(r=>`<tr><td>${esc(r.n)}</td><td>${esc(r.o||'')}</td><td>${r.d==='lower'?'≤':'≥'} ${esc(r.g)}</td>${K.map(k=>{const v=r.v[k],s=scSt(r,v);return`<td>${v==null?'':`<span class="tag ${s==='g'?'g':s==='r'?'r':''}">${esc(v)}</span>`}</td>`}).join('')}</tr>`).join('')}</tbody></table>
 <h2>Open issues</h2>${SC.iss.filter(i=>!i.x).length?`<table><thead><tr><th>Issue</th><th>Real cause</th><th>Action</th><th>Owner</th><th>Due</th></tr></thead><tbody>${SC.iss.filter(i=>!i.x).map(i=>`<tr><td>${esc(i.t)}</td><td>${esc(i.c||'')}</td><td>${esc(i.a||'')}</td><td>${esc(i.o||'')}</td><td>${esc(i.d||'')}</td></tr>`).join('')}</tbody></table>`:'<p>No open issues.</p>'}`;
 repSave('Weekly scorecard',repDoc('Weekly scorecard','Weekly scorecard to week '+isoWeek(W[12]),body),el)};
/* --- rocks --- */
let RK=Object.assign({list:[]},load('rocks',{}));let rkQ=load('rk.q',qOf(new Date()));
const rkSave=()=>save('rocks',RK);
const RKST=[['on','On track'],['off','Off track'],['done','Done'],['miss','Not done']],RKA=['Company','Finance','Sales','Operations','People','Other'];
const RKDONE=/\b(signed|live|launched|complete|completed|in place|trained|issued|chosen|agreed|written|installed|approved|certified|passed|delivered|opened|hired|recruited|moved|closed|published|selected|implemented|rolled out|achieved|running|set up|fitted|replaced)\b/i;
const RKVAGUE=/^(improve|work on|working on|look at|looking at|review|sort|explore|investigate|try|help|support|continue|progress|develop|start|focus on|think about|research)\b/i;
const rkCheck=(r)=>{const p=qParts(r.q),n=RK.list.filter(x=>x.q===r.q&&x.o&&r.o&&x.o.trim().toLowerCase()===r.o.trim().toLowerCase()).length,t=(r.t||'').trim();
 return[[!!(r.o||'').trim()&&!/\b(and|team|all|everyone)\b|&|\/|,/i.test(r.o),'One owner'],[/\d/.test(t)||RKDONE.test(t),'Finish line you can see'],[!!t&&!RKVAGUE.test(t),'Says what done looks like'],[!!r.due&&r.due>=ymd(p.start)&&r.due<=ymd(p.end),'Due within the quarter'],[n<=7,'Owner has 7 or fewer rocks']]};
const rkChk=(r,all)=>`<ul class="rk-chk" aria-label="Rock check">${rkCheck(r).filter(c=>all||!c[0]).map(([ok,l])=>`<li class="${ok?'y':'n'}">${ok?'✓':'!'} ${esc(l)}</li>`).join('')}</ul>`;
const rkDraft={t:'',o:'',a:'Company',due:'',m:''};
const rkDraw=()=>{const cq=qOf(new Date()),qs=new Set([qShift(cq,-1),cq,qShift(cq,1),...RK.list.map(r=>r.q)]),Q=[...qs].sort(),L=RK.list.filter(r=>r.q===rkQ),end=ymd(qParts(rkQ).end);
 const c={on:0,off:0,done:0,miss:0};L.forEach(r=>c[r.st]++);const fin=L.length?Math.round(c.done/L.length*100):0,own={};L.forEach(r=>{const k=(r.o||'No owner').trim();own[k]=(own[k]||0)+1});
 const comp=L.filter(r=>r.a==='Company').length;if(!rkDraft.due||rkDraft.q!==rkQ){rkDraft.due=end;rkDraft.q=rkQ}
 $('#kp-rocks').innerHTML=`<p class="kp-lede">Rocks are the few priorities you will finish this quarter. Give each one owner and a finish line, report it on or off track every week, and mark it done or not done at the end of the quarter.</p>
 <div class="rk-top"><label class="m3d-h" for="rkq">Quarter <select id="rkq">${Q.map(q=>`<option value="${q}"${q===rkQ?' selected':''}>${qLabel(q)}${q===cq?' · this quarter':''}</option>`).join('')}</select></label>
 <div class="btns"><button type="button" class="btn o" id="rkcarry">Carry unfinished rocks to next quarter</button><button type="button" class="btn o" id="rkrep">Download rocks report</button><span class="note" id="rkmsg" role="status"></span></div></div>
 <div class="rk-sum"><div><b>${L.length}</b><span>rocks this quarter</span></div><div><b>${c.on}</b><span>on track</span></div><div><b>${c.off}</b><span>off track</span></div><div><b>${c.done}</b><span>done</span></div><div><b>${fin}%</b><span>finished</span></div></div>
 ${comp>7?`<p class="note" role="alert">You have ${comp} company rocks. Three to seven keeps the focus.</p>`:''}${Object.entries(own).filter(([,n])=>n>7).map(([o,n])=>`<p class="note">${esc(o)} owns ${n} rocks this quarter. Consider handing some on or moving them to next quarter.</p>`).join('')}
 <form class="rk-new" id="rknew"><div class="rf"><div><label for="rkt">New rock</label><input id="rkt" value="${esc(rkDraft.t)}" placeholder="For example: OTIF at 98% for four weeks running by 31 March"></div><div><label for="rko">Owner</label><input id="rko" value="${esc(rkDraft.o)}" placeholder="One name"></div><div><label for="rka">Area</label><select id="rka">${RKA.map(a=>`<option${a===rkDraft.a?' selected':''}>${a}</option>`).join('')}</select></div><div><label for="rkd">Due</label><input id="rkd" type="date" value="${esc(rkDraft.due)}"></div></div>
 <div class="rf2"><div><label for="rkm">Linked measure (optional)</label><input id="rkm" list="rkml" value="${esc(rkDraft.m)}" placeholder="A number on your scorecard"><datalist id="rkml">${SC.rows.map(r=>`<option value="${esc(r.n)}">`).join('')}</datalist></div><div style="align-self:end"><button class="btn" type="submit">Add rock</button></div></div>
 <div id="rkdc" aria-live="polite">${rkDraft.t?rkChk({...rkDraft,q:rkQ},true):''}</div></form>
 <div class="rk-list">${L.length?L.map(rkCard).join(''):`<p class="note">No rocks for ${qLabel(rkQ)} yet. Add one above, or load example rocks from a playbook on the How to drive KPIs tab.</p>`}</div>`};
const rkCard=r=>{const md=r.ms.filter(m=>m.x).length;return`<div class="rk ${r.st}" data-id="${r.id}"><div class="rs"><select data-rf="st" aria-label="Status">${RKST.map(([k,l])=>`<option value="${k}"${k===r.st?' selected':''}>${l}</option>`).join('')}</select><span class="note">${r.ms.length?`${md} of ${r.ms.length} milestones`:''}</span><button type="button" class="del" data-rdel="${r.id}" aria-label="Delete rock">✕</button></div>
 <input class="rt" data-rf="t" value="${esc(r.t)}" aria-label="Rock">
 <div class="rm"><div><label class="l" for="ro-${r.id}">Owner</label><input id="ro-${r.id}" data-rf="o" value="${esc(r.o||'')}"></div><div><label class="l" for="ra-${r.id}">Area</label><select id="ra-${r.id}" data-rf="a">${RKA.map(a=>`<option${a===r.a?' selected':''}>${a}</option>`).join('')}</select></div><div><label class="l" for="rd-${r.id}">Due</label><input id="rd-${r.id}" type="date" data-rf="due" value="${esc(r.due||'')}"></div></div>
 ${r.m?`<p class="note" style="margin:8px 0 0">Linked measure: ${esc(r.m)}</p>`:''}${rkChk(r,false)}
 <ul class="ms">${r.ms.map((m,j)=>`<li><input type="checkbox" data-mx="${j}"${m.x?' checked':''} aria-label="Milestone done"><input type="text" data-mt="${j}" value="${esc(m.t)}" aria-label="Milestone"><input type="date" data-md="${j}" value="${esc(m.d||'')}" aria-label="Milestone date"></li>`).join('')}</ul>
 <form class="ms-add" data-msadd="${r.id}"><input placeholder="Add a milestone" aria-label="New milestone"><button class="btn o" type="submit">Add</button></form></div>`};
$('#kp-rocks').addEventListener('input',e=>{const t=e.target;if(t.closest('#rknew')){rkDraft.t=$('#rkt').value;rkDraft.o=$('#rko').value;rkDraft.a=$('#rka').value;rkDraft.due=$('#rkd').value;rkDraft.m=$('#rkm').value;$('#rkdc').innerHTML=rkDraft.t?rkChk({...rkDraft,q:rkQ},true):''}});
$('#kp-rocks').addEventListener('change',e=>{const t=e.target;if(t.id==='rkq'){rkQ=t.value;save('rk.q',rkQ);rkDraw();$('#rkq').focus();return}
 const card=t.closest('.rk');if(!card)return;const r=RK.list.find(x=>x.id===card.dataset.id);if(!r)return;
 if(t.dataset.rf){r[t.dataset.rf]=t.value;rkSave();const f=t.dataset.rf,id=r.id;rkDraw();const el=$(`.rk[data-id="${id}"] [data-rf="${f}"]`);if(el)el.focus();return}
 for(const k of ['mx','mt','md'])if(t.dataset[k]!=null){const m=r.ms[+t.dataset[k]];if(k==='mx')m.x=t.checked;else if(k==='mt')m.t=t.value;else m.d=t.value;rkSave();if(k==='mx'){const id=r.id,j=t.dataset.mx;rkDraw();const el=$(`.rk[data-id="${id}"] [data-mx="${j}"]`);if(el)el.focus()}}});
$('#kp-rocks').addEventListener('submit',e=>{e.preventDefault();const f=e.target;
 if(f.id==='rknew'){const t=$('#rkt').value.trim();if(!t){$('#rkt').focus();return}RK.list.push({id:cpId(),q:rkQ,t,o:$('#rko').value.trim(),a:$('#rka').value,due:$('#rkd').value,m:$('#rkm').value.trim(),st:'on',ms:[]});Object.assign(rkDraft,{t:'',o:'',m:''});rkSave();rkDraw();$('#rkt').focus();return}
 if(f.dataset.msadd){const r=RK.list.find(x=>x.id===f.dataset.msadd),inp=f.querySelector('input'),v=inp.value.trim();if(!r||!v){inp.focus();return}r.ms.push({t:v,d:'',x:false});rkSave();const id=r.id;rkDraw();const el=$(`.rk[data-id="${id}"] .ms-add input`);if(el)el.focus()}});
$('#kp-rocks').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
 if(b.dataset.rdel){RK.list=RK.list.filter(r=>r.id!==b.dataset.rdel);rkSave();rkDraw();return}
 if(b.id==='rkcarry'){const nq=qShift(rkQ,1),end=ymd(qParts(nq).end);let n=0;for(const r of RK.list.filter(x=>x.q===rkQ&&(x.st==='on'||x.st==='off')))if(!RK.list.some(x=>x.q===nq&&x.t===r.t)){RK.list.push({...r,id:cpId(),q:nq,due:end,st:'on',ms:r.ms.map(m=>({...m}))});n++}
  rkSave();rkQ=nq;save('rk.q',rkQ);rkDraw();$('#rkmsg').textContent=n?`Copied ${n} unfinished rocks into ${qLabel(nq)}. Mark the originals done or not done.`:'No unfinished rocks to carry over.';return}
 if(b.id==='rkrep'){const L=RK.list.filter(r=>r.q===rkQ),by={};L.forEach(r=>{const k=(r.o||'No owner').trim();(by[k]=by[k]||[]).push(r)});const SN=Object.fromEntries(RKST),TG={on:'g',off:'r',done:'g',miss:'a'};
  const body=`<section class="rhero"><div><div class="big">${L.filter(r=>r.st==='done').length}<small> of ${L.length} rocks done</small></div><p class="lead">${qLabel(rkQ)}</p></div></section>${Object.entries(by).map(([o,rs])=>`<h2>${esc(o)}</h2><table><thead><tr><th>Rock</th><th>Area</th><th>Due</th><th>Milestones</th><th>Status</th></tr></thead><tbody>${rs.map(r=>`<tr><td>${esc(r.t)}</td><td>${esc(r.a)}</td><td>${esc(r.due||'')}</td><td>${r.ms.filter(m=>m.x).length} of ${r.ms.length}</td><td><span class="tag ${TG[r.st]}">${SN[r.st]}</span></td></tr>`).join('')}</tbody></table>`).join('')||'<p>No rocks set for this quarter.</p>'}`;
  repSave('Rocks '+qLabel(rkQ),repDoc('Rocks',`Rocks for ${qLabel(rkQ)}`,body),$('#rkmsg'))}});
'''
rep("const VIEWS=['overview'", js + "const VIEWS=['overview'")

# draw the KPI page when it is opened
rep("if(v==='overview'){drawWeek();hello()}closeDoc();", "if(v==='overview'){drawWeek();hello()}if(v==='kpis')kDraw();closeDoc();")
# links into the KPI tabs from workflows, start here and playbooks
rep(" if(k==='v'){if(v==='matrix')", " if(k==='v'){const KT={drive:'How to drive KPIs',score:'Weekly scorecard',rocks:'Rocks: 90-day priorities',track:'Monthly KPIs'};if(KT[v])return{k:'Page',t:KT[v],go:()=>{kTab=v;save('k.tab',v);goV('kpis')}};if(v==='matrix')")
# start here: point owners and managers at the new tabs
m = re.search(r'const ROLES=(\[.*?\]),SIZES=', s, re.S)
roles = json.loads(m.group(1))
for r in roles:
    if r[0] == 'md': r[5] = ['v:drive', 'v:rocks', 'v:healthcheck', 'v:score', 'd:op-rhythm']
    if r[0] in ('fi', 'sa', 'wh'): r[5] = r[5] + ['v:drive']
s = s[:m.start(1)] + J(roles) + s[m.end(1):]
# workflows: month-end review and the incident close-out can feed rocks and the scorecard
s = s.replace('"l": ["d:fin-mgmt-pack", "d:fin-cashflow", "d:op-rhythm"]', '"l": ["d:fin-mgmt-pack", "d:fin-cashflow", "d:op-rhythm", "v:rocks"]', 1)

# ---------- guides, search, front page, what's changed, meta ----------
rep('G.push(...[["Finance", "Reading a site P&L"', 'G.push(...' + J(GUIDES) + ');\nG.push(...[["Finance", "Reading a site P&L"')
KPX = [['How to drive KPIs','Six steps, leading and lagging measures, and playbooks for finance, sales and operations','drive','drive kpi kpis leading lagging measures playbook finance sales operations performance improve numbers'],
       ['Weekly scorecard','13-week scorecard with owners, goals and an issues list','score','weekly scorecard measurables 13 week issues list ids eos red green'],
       ['Rocks: 90-day priorities','Set and track quarterly rocks with owners, milestones and a quality check','rocks','rocks 90 day priorities quarterly goals objectives okr eos traction milestones'],
       ['EOS explained','Rocks, Scorecard, Level 10 Meeting and IDS in plain words','drive','eos entrepreneurial operating system traction gino wickman level 10 meeting l10 ids identify discuss solve v/to accountability chart'],
       ['Weekly leadership meeting','A fixed agenda that spends most of the time solving issues','drive','weekly meeting agenda leadership team l10 level 10 issues solve'],
       ['Monthly KPIs','Targets and actuals with red, amber and green status','track','kpi kpis monthly targets actuals rag red amber green']]
rep("  for(const [t,d,v,kw] of VIEWX)r.push(", "  for(const [t,d,tab,kw] of " + J(KPX) + ")r.push({k:'Pages',t,s:d,x:(t+' '+d+' '+kw).toLowerCase(),go:()=>{kTab=tab;save('k.tab',tab);goV('kpis')}});\n  for(const [t,d,v,kw] of VIEWX)r.push(")
rep('<a class="sec" href="#kpis" data-ic="gauge"><b>KPI scorecard</b><span>Targets and actuals with red, amber and green status, and a report to share.</span></a>',
    '<a class="sec" href="#kpis" data-ic="gauge"><b>KPIs, scorecards and rocks</b><span>How to drive KPIs in finance, sales and operations, a 13-week scorecard with an issues list, and 90-day rocks, with EOS explained.</span></a>')
APPU_NEW = {"d":"2026-12-12","t":"Drive your KPIs: weekly scorecard, rocks and EOS explained","x":"The KPIs page now has playbooks for finance, sales and operations (what to measure weekly, what to do when a number goes red, example rocks), a 13-week scorecard with an issues list, 90-day rocks with milestones and a quality check, a weekly meeting agenda, and a plain-words guide to EOS terms.","go":"kpis"}
rep('APPU=[', 'APPU=[' + J(APPU_NEW) + ', ')
meta = ("A free toolkit for operations, commercial and sales teams in warehousing, transport, cold chain, wholesale and 3PL: step-by-step workflows, how to drive KPIs with a weekly scorecard and 90-day rocks, 250+ Word templates, "
        "free courses including LSE, compliance checks, 28 calculators with charts, a 3D warehouse planner, guides, AI tools, UK sources, suppliers and search.")
s, n = re.subn(r'(<meta name="claude:search" content=")[^"]*(")', lambda mm: mm.group(1) + meta + mm.group(2), s)
assert n == 1 and len(meta) < 600, len(meta)
open(P, 'w', encoding='utf-8').write(s)
print('KPI patch applied')
