import re, sys
P='/home/claude/ops-hub/site/index.html'
s=open(P,encoding='utf-8').read()
def rep(old,new,count=1):
    global s
    n=s.count(old)
    if n!=count: sys.exit(f'expected {count}, found {n}: {old[:80]!r}')
    s=s.replace(old,new)
# skip link inside the banner landmark, pointing at main
rep('<a class="skip" href="#top" id="skip">Skip to content</a>\n','')
rep('<header class="top">\n  <div class="wrap">\n','<header class="top">\n  <a class="skip" href="#main" id="skip">Skip to content</a>\n  <div class="wrap">\n')
rep('</style>\n<main>\n','</style>\n<main id="main" tabindex="-1">\n<h1 class="vh-only" id="pgh">The Ops Hub</h1>\n')
# page titles back to h2 under one page heading
s,n=re.subn(r'<div class="vh"><div><h1 class="vtt">(.*?)</h1>',r'<div class="vh"><div><h2>\1</h2>',s)
assert n==15,n
rep("$('#skip').addEventListener('click',e=>{e.preventDefault();const v=document.querySelector('.view.on');const h=v&&v.querySelector('h1');",
    "$('#skip').addEventListener('click',e=>{e.preventDefault();const v=document.querySelector('.view.on');const h=v&&v.querySelector('.hero h1,.vh h2');")
# page heading and tab title follow the page on screen
rep("if(v==='overview'){drawWeek();hello()}closeDoc()};",
    "if(v==='overview'){drawWeek();hello()}closeDoc();\n  const pn={overview:'',updates:'What’s changed',install:'Use it on your phone or computer',privacy:'Privacy',map:'Warehouse map',recruitment:'Hiring'}[v]??((document.querySelector(`#tabs a[href=\"#${v}\"]`)||{}).textContent||'');\n  const pg=$('#pgh');pg.hidden=v==='overview';pg.textContent=pn?pn+' · The Ops Hub':'The Ops Hub';try{document.title=pn?pn+' · The Ops Hub':'The Ops Hub'}catch(_){}};")
s=s.replace('main{min-height:100vh}','main{min-height:100vh}main:focus{outline:none}',1)
open(P,'w',encoding='utf-8').write(s);print('ok')
# --- speed: draw the Tools page when it is opened, not at start-up
s=open(P,encoding='utf-8').read()
a="x.setAttribute('aria-pressed',x===b);drawT()});\ndrawT();"
if s.count(a)==1:
    s=s.replace(a,"x.setAttribute('aria-pressed',x===b);drawT()});\n")
    open(P,'w',encoding='utf-8').write(s);print('deferred drawT')

# --- make the visually-hidden class global
s=open(P,encoding='utf-8').read()
a='.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}'
if s.count(a)==1:
    s=s.replace(a,'.sr,.vh-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;margin:0;padding:0}');open(P,'w',encoding='utf-8').write(s)
