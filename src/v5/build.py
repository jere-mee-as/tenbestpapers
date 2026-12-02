import json,re,sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from shell5 import page4
P=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tenbestpapers.json')))
# Groups are disciplines (Mathematics); items are fields (Algebra) — so every page is exactly ten papers.
tree=[];units=[];FP={}
for gi,g in enumerate(P):
    for ui,u in enumerate(g['u']):
        G={'n':u['n'],'i':g.get('i',''),'items':[]}
        for fi,ti in enumerate(u['t']):
            f=g['t'][ti]; iid=f'{gi}.{ui}.{fi}'; G['items'].append({'id':iid,'n':f['t'],'i':''}); FP[iid]=f.get('p','')
            n=0
            for k in f['k']:
                parts=[p.strip() for p in k.get('q','').split('·')]
                y=next((p for p in parts if re.fullmatch(r'\d{4}',p)),'')
                x=1 if k.get('x') else 0
                if not x: n+=1
                units.append({'it':iid,'g':'Further reading' if x else '','t':k['f'],'au':parts[0] if parts else '','y':y,'v':parts[-1] if len(parts)>2 else '','m':k.get('m',''),'c':k.get('c',k['f']),'x':x,'n':0 if x else n,'d':u['n']})
        tree.append(G)
site={'tree':tree,'units':units,'noun':['paper','papers'],'TABS':[['By field','./'],['By question','questions.html']],'LINKS':[['So you want to understand →','https://jere-mee-as.github.io/understanding/','Each field’s big fights']],'FP':FP,'by':'discipline','GRID':1,
 'INTRO':'Pick a field. Get the ten papers its research runs on, each with why it matters and a link to find it. Read them and you’re caught up.'}
theme=r'''
:root{--bg:#fdfdfb;--fg:#141414;--fg2:#2a2a2a;--dim:#5f5f5f;--line:#e0dfda;--line2:#ecebe6;--acc:#b31b1b;--hov:#f6f5f0;--sel:#fbf1ea;--hl:#fff3a8;--panel:#f8f6f2;--bar:#fdfdfb;
--display:"STIX Two Text",Times,serif;--text:"STIX Two Text",Times,serif;--dispw:600}
body{font-size:15.5px}#say{font-size:25px}#say small{font-size:15px;color:var(--dim);font-weight:400;margin-left:8px}
.pr{display:grid;grid-template-columns:30px 44px minmax(0,1fr) auto;gap:12px;align-items:baseline;max-width:820px}
.pr .rk{font:600 20px var(--text);color:var(--acc);text-align:right}
.pr .ti{font-style:italic;font-size:16.5px;line-height:1.35}
.pr .au{display:block;font-size:13.5px;color:var(--dim);font-variant:small-caps;letter-spacing:.02em}
.pr .fd{font:500 12px var(--mono);white-space:nowrap}
.row.x .pr .rk{color:var(--line)}.row.x .ti{color:var(--fg2);font-size:15.5px}
.sub{font:600 14px var(--text)}
.sub.fx{cursor:pointer;color:var(--acc);user-select:none}.sub.fx::after{content:" ▸";}.sub.fx.open::after{content:" ▾"}
.mh .lead{font-size:15px;line-height:1.55}
.d h3{font:italic 400 22px/1.3 var(--text)}
.d .cite{font-size:14.5px;color:var(--dim)}
.d .why{font-size:16px;line-height:1.6}
.fp{font-size:14.5px;color:var(--fg2);line-height:1.6}
.btns{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0 4px}
.btn{font:600 13.5px var(--text);padding:7px 13px;border-radius:4px;background:var(--acc);color:#fff;text-decoration:none}
.btn.g{background:none;color:var(--acc);border:1px solid #e7c4bb}.btn:hover{filter:brightness(1.08)}
.nw .pr{padding:8px 0;border-bottom:1px solid var(--line2);width:100%;text-align:left;grid-template-columns:44px minmax(0,1fr)}.nw button:hover .ti{color:var(--acc)}
.hg .hgr h4 .ic{font-size:13px}
@media (max-width:860px){.pr{grid-template-columns:24px 40px minmax(0,1fr)}.pr .fd{grid-column:3}}
'''
js=r'''
const sch=u=>'https://scholar.google.com/scholar?q='+encodeURIComponent(u.t+' '+(u.au||'').replace(/ et al\.?/,''));
SITE.BLOB=u=>[u.t,u.au,u.y,u.v,u.m,u.d].join(' ');
SITE.COUNT=u=>!u.x;
SITE.RC=u=>u.x?'x':'';
SITE.SUBC=g=>/Further reading$/.test(g)?'fx':'';
SITE.SAY=(it,u,q)=>q?`The ten best papers on “${esc(q)}”`:!it?'The ten best papers for…':`The ten best papers for <b>${esc(it.n)}</b><small>${esc(it.g.n)}</small>`;
SITE.ROW=(u,Q)=>`<div class="pr"><span class="rk">${u.x?'·':u.n}</span><span class="m">${u.y}</span><span><span class="ti">${hl(u.t,Q)}</span>${cpb(u.c)}<span class="au">${hl(u.au,Q)}</span></span><a class="lk fd" href="${sch(u)}" target="_blank" rel="noopener" title="Find it on Google Scholar">find ↗</a></div>`;
SITE.HEAD=it=>SITE.FP[it.id]?`<p class="lead">${esc(SITE.FP[it.id])}</p>`:'';
SITE.DETAIL=(u,Q)=>`<p class="m">${esc(u.d)} · ${esc(ITEMS[u.it].n)}${u.x?' · further reading':' · '+u.n+' of 10'}</p><h3>${hl(u.t,Q)}</h3><p class="cite">${esc(u.au)} (${esc(u.y)})${u.v?'. '+esc(u.v):''}.</p>
 <div class="btns"><a class="btn" href="${sch(u)}" target="_blank" rel="noopener">Find the paper ↗</a><span class="btn g cp" style="opacity:1;width:auto;height:auto;margin:0" role="button" tabindex="0" data-c="${esc(u.c)}">Copy citation</span></div>
 ${u.m?lab('Why it matters')+`<p class="why">${hl(u.m,Q)}</p>`:''}`;
SITE.AFTER=(m,Q)=>{if(Q)return;m.querySelectorAll('.sub.fx').forEach(s=>{const n=[];let e=s.nextElementSibling;while(e&&!e.classList.contains('sub')){n.push(e);e=e.nextElementSibling}
 s.textContent=`Further reading · ${n.length} more`;const set=o=>{s.classList.toggle('open',o);n.forEach(r=>r.hidden=!o)};set(n.includes(m.querySelector('.row[aria-selected=true]')));s.onclick=()=>set(!s.classList.contains('open'))})};
SITE.FEATURE=()=>{const N=SITE.units.filter(u=>!u.x&&u.y).sort((a,b)=>b.y-a.y).slice(0,8);
 return `<h3>The newest papers on the lists</h3><div class="nw">${N.map(u=>`<button class="pr" data-jump="${u.ix}"><span class="m">${u.y}</span><span><span class="ti">${esc(u.t)}</span><span class="au">${esc(u.au)} · ${esc(ITEMS[u.it].n)}</span></span></button>`).join('')}</div>`};
'''
page4('tenbestpapers','The ten best papers for…','family=STIX+Two+Text:ital,wght@0,400;0,600;0,700;1,400',theme,site,js)
