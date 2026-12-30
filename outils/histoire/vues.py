# -*- coding: utf-8 -*-
"""Regarde un module dans un vrai Chrome, téléphone puis tablette.
Usage : python3 outils/histoire/vues.py <dossier de sortie> <id> [<id>…]
Échoue si : erreur JS, débordement en largeur, image absente, noms qui se chevauchent
ou sortent d’une carte, bouton rond illisible. Les planches PNG sont à REGARDER une par une."""
import sys, os, subprocess, time
from playwright.sync_api import sync_playwright
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
out, mods = sys.argv[1], sys.argv[2:]; os.makedirs(out, exist_ok=True); KO = []
JS = """()=>{const K=[];if(document.documentElement.scrollWidth>innerWidth)K.push('débordement en largeur');
for(const b of document.querySelectorAll('.hs-rond')){const c=getComputedStyle(b.querySelector('svg')).stroke.match(/\\d+/g);if(c&&+c[0]>150)K.push('bouton rond illisible');}
document.querySelectorAll('.hs-carte').forEach(C=>{const i=C.querySelector('img');if(!i.naturalWidth)K.push('image absente');const Z=C.getBoundingClientRect();
 const T=[...C.querySelectorAll('text:not(.detail)')].map(t=>[t.textContent,t.getBoundingClientRect()]);
 T.forEach(([n,r],a)=>{if(r.left<Z.left-1||r.right>Z.right+1||r.top<Z.top-1||r.bottom>Z.bottom+1)K.push('nom hors carte : '+n);
  T.slice(a+1).forEach(([m,s])=>{const x=Math.min(r.right,s.right)-Math.max(r.left,s.left),y=Math.min(r.bottom,s.bottom)-Math.max(r.top,s.top);if(x>2&&y>4)K.push('noms qui se chevauchent : '+n+' / '+m);});
  C.querySelectorAll('circle:not(.cible):not(.halo)').forEach(c=>{const s=c.getBoundingClientRect(),x=s.left+s.width/2,y=s.top+s.height/2;if(x>r.left+2&&x<r.right-2&&y>r.top+3&&y<r.bottom-3)K.push('point caché par un nom : '+n);});});});return K}"""
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8127'], cwd=R, stdout=-3, stderr=-3); time.sleep(1)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=next((x for x in ('/usr/bin/google-chrome', '/opt/pw-browsers/chromium') if os.path.isfile(x)), None))
        for nom, w, h in (('tel', 390, 844), ('tab', 1180, 820)):
            g = b.new_context(viewport={'width': w, 'height': h}, has_touch=True, reduced_motion='reduce').new_page()
            g.on('pageerror', lambda e: KO.append('erreur JS ' + str(e)))
            g.goto('http://localhost:8127/histoire.html'); g.wait_for_timeout(800)
            for m in mods:
                I = []; g.evaluate(f"hsLire('{m}',0)"); g.wait_for_timeout(700); n = g.evaluate('hsPlat(hsMod()).length')
                for i in range(-1, n + 1):
                    if i < 0: g.evaluate(f"go('plan',{{m:'{m}'}})")
                    else: g.evaluate(f"go('lire',{{m:'{m}',i:{i}}})" if i == 0 else f'ctx.i={i};render()')
                    g.wait_for_timeout(300); g.wait_for_function('[...document.images].every(i=>i.complete)')
                    KO += [f'{nom} {m} écran {i + 1} : {k}' for k in g.evaluate(JS)]
                    g.add_style_tag(content='.hs-bas{position:static!important}')
                    f = f'{out}/{nom}_{m}_{i + 1:02d}.png'; g.screenshot(path=f, full_page=True); I.append(Image.open(f).convert('RGB'))
                q = 5 if nom == 'tel' else 3
                for k in range(0, len(I), q):
                    L = I[k:k + q]; o = Image.new('RGB', (sum(x.width + 8 for x in L), max(x.height for x in L)), '#888'); X = 0
                    for x in L: o.paste(x, (X, 0)); X += x.width + 8
                    o.save(f'{out}/planche_{nom}_{m}_{k // q}.png')
        b.close()
finally: srv.kill()
print('\n'.join(' ✗ ' + k for k in dict.fromkeys(KO))); print('vues.py — échecs :', len(set(KO))); sys.exit(bool(KO))
