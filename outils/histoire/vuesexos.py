# -*- coding: utf-8 -*-
"""Regarde les exercices d’une partie dans un vrai Chrome, téléphone puis tablette.
Usage : python3 outils/histoire/vuesexos.py <dossier de sortie> <id>-<n>
Chaque question avant réponse, en cours et corrigée. Échoue si : erreur JS, débordement en
largeur, texte coupé dans un bouton, noms de carte qui se chevauchent, carte mentale qui défile,
deux lieux trop proches pour le doigt. Les planches PNG sont à REGARDER une par une."""
import sys, os, subprocess, time
from playwright.sync_api import sync_playwright
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
out, k = sys.argv[1], sys.argv[2]; m = k.rsplit('-', 1)[0]; os.makedirs(out, exist_ok=True); KO = []
JS = """()=>{const K=[];if(document.documentElement.scrollWidth>innerWidth)K.push('débordement en largeur');
for(const b of document.querySelectorAll('.hx button,.hx-plein button')){if(b.scrollWidth>b.clientWidth+2)K.push('texte coupé : '+b.textContent.slice(0,40));}
document.querySelectorAll('.hx-bra .fl').forEach(f=>{if(f.children.length<5&&f.scrollHeight>f.clientHeight+2)K.push('branche qui défile ('+(f.scrollHeight-f.clientHeight)+' px)');});
const g=document.querySelector('.hx-dock');if(g&&g.getBoundingClientRect().bottom>innerHeight+1)K.push('panneau hors écran');
const s=document.querySelector('#hx-map');if(s){const Z=s.getBoundingClientRect(),T=[...s.querySelectorAll('text')].map(t=>[t.textContent,t.getBoundingClientRect()]);
 T.forEach(([n,r],a)=>{if(r.left<Z.left-1||r.right>Z.right+1||r.top<Z.top-1||r.bottom>Z.bottom+1)K.push('nom hors carte : '+n);T.slice(a+1).forEach(([o,q])=>{if(Math.min(r.right,q.right)-Math.max(r.left,q.left)>2&&Math.min(r.bottom,q.bottom)-Math.max(r.top,q.top)>4)K.push('noms qui se chevauchent : '+n+' / '+o);});});
 const C=[...s.querySelectorAll('circle')].map(c=>c.getBoundingClientRect()).map(r=>[r.left+r.width/2,r.top+r.height/2]);C.forEach((a,i)=>C.slice(i+1).forEach(b=>{if(Math.hypot(a[0]-b[0],a[1]-b[1])<18)K.push('deux lieux trop proches');}));
 if(!s.querySelector('image').getAttribute('href'))K.push('fond absent');}
return K}"""
# Répondre : moitié juste, moitié faux, pour voir les deux styles.
REP = """q=>{const v=HX.v;if(v.c&&q.o)q.o.forEach((o,j)=>{if(j%2?o[2]:!o[2]||j===0)v.c[j]=1;});
if(v.m)q.i.forEach((x,j)=>{v.m[j]=j===1?(x[2]+1)%q.c.length:x[2];});if(v.r)q.l.forEach((x,j)=>{v.r[j]=j<2?1-j:j;});
if(v.s){v.s=q.l.map((_,j)=>j);v.s[1]=q.l.length;}if('e' in v&&q.f==='ERREUR'){v.e=q.k;v.k=1;v.o=q.o.findIndex(o=>!o[1]);}
if(v.p)HX.gr?q.p.slice(1,7).forEach((_,j)=>{v.p[j+1]=j<5?0:1;}):(v.p={0:0,3:1,2:2});if(v.d)q.l.forEach((x,j)=>{v.d[j]=x[2]+(j===1?25:1);});hxMaj();}"""
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8128'], cwd=R, stdout=-3, stderr=-3); time.sleep(1)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=next((x for x in ('/usr/bin/google-chrome', '/opt/pw-browsers/chromium') if os.path.isfile(x)), None))
        for nom, w, h in (('tel', 390, 844), ('tab', 1180, 820)):
            g = b.new_context(viewport={'width': w, 'height': h}, has_touch=True, reduced_motion='reduce').new_page()
            g.on('pageerror', lambda e: KO.append('erreur JS ' + str(e))); g.goto('http://localhost:8128/histoire.html'); g.wait_for_timeout(800)
            I = []
            def vue(n):
                g.wait_for_timeout(120); g.evaluate('hxTraits()')
                for x in g.evaluate(JS): KO.append(f'{nom} {n} : {x}')
                pl = g.query_selector('.hx-plein'); st = None if pl else g.add_style_tag(content='.hs-bas,.hs-ltete{position:relative!important}')
                f = f'{out}/{nom}_{len(I):02d}_{n}.png'; g.screenshot(path=f, full_page=not pl); I.append(Image.open(f).convert('RGB'))
                if st: st.evaluate('e=>e.remove()')
            g.evaluate(f"hxOuvre('{k}')"); g.wait_for_timeout(700); vue('accueil'); Q = g.evaluate(f"hxD('{k}').q")
            for q in Q:
                g.evaluate("([k,i,g])=>{HXS={k,g,suj:g,L:[{q:i}],i:0,cible:null,touche:{},garde:0};hxQuestion();view='hxo';ctx={m:k.replace(/-\\d+$/,''),k};render();scrollTo(0,0);}", [k, q['id'], q['g']]); vue(q['id'])
                if q['f'] == 'ANNEE':
                    for e in ("HX.v.e=1;hxMaj()", "hxAnFin(true);HX.v.e=2;hxMaj()", "hxAnAn(1);HX.v.e=3;hxMaj()", "HX.v.i=HX.v.L.length-1;hxAnSuite()"): g.evaluate(e); vue(q['id'] + '_suite')
                elif q['f'] == 'TROUS':
                    g.evaluate('hxTrouMet(0);hxTrouMet(2)'); vue(q['id'] + '_encours'); g.evaluate('for(let i=0;i<9;i++)[...document.querySelectorAll(".hx-mots button:not(:disabled)")].slice(0,1).forEach(b=>b.click());hxTrouVerif()'); vue(q['id'] + '_corrige'); g.evaluate('while(!HX.fini){hxTrouVerif();hxTrouSuite();}'); vue(q['id'] + '_fiche')
                else:
                    if q['f'] == 'MENTALE': g.evaluate('for(let i=0;i<5;i++)hxPlace(HX.q.i[hxCourant()][2])'); vue(q['id'] + '_encours')
                    g.evaluate(REP, q); vue(q['id'] + '_rempli'); g.evaluate('hxVerif()'); vue(q['id'] + '_corrige')
                    if q['f'] == 'MENTALE': g.evaluate('hxGarde()'); vue(q['id'] + '_gardee')
            g.evaluate("HXS.g='s1';view='hxb';render()"); vue('bilan'); g.evaluate("hxE('%s').fait.s1=1;HXO=0;view='hxh';render()" % k); vue('tableau'); g.evaluate("view='home';ctx={};render();go('hxr')"); vue('reviser')
            n = 6 if nom == 'tel' else 3
            for a in range(0, len(I), n):
                L = I[a:a + n]; o = Image.new('RGB', (sum(x.width + 8 for x in L), max(x.height for x in L)), '#888'); X = 0
                for x in L: o.paste(x, (X, 0)); X += x.width + 8
                o.save(f'{out}/planche_{nom}_{a // n:02d}.png')
        b.close()
finally: srv.kill()
print('\n'.join(' ✗ ' + x for x in dict.fromkeys(KO))); print('vuesexos.py — échecs :', len(set(KO))); sys.exit(bool(KO))
