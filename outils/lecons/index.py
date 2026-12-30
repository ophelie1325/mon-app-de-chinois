# -*- coding: utf-8 -*-
"""index.py — produit data-lecons.js (window.PARCOURS) : les leçons du
parcours (HSK 2 à 6, une par case thème × niveau du programme), et, pour
celles qui sont écrites, leur résumé (outils/lecons/resumes/<id>.json).

Le HSK 1 est décrit dans le programme mais n’a pas de leçons : sa révision
est intégrée aux leçons du HSK 2. Lancer : python3 outils/lecons/index.py
"""
import json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, '..', '..'))
prog = json.load(open(os.path.join(RACINE, 'outils', 'programme', 'programme.json'), encoding='utf-8'))
E = prog['pistes']['chinois']['etapes']
RES = {}
d = os.path.join(ICI, 'resumes')
for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
    r = json.load(open(os.path.join(d, f), encoding='utf-8'))
    RES[(r['etape'], r['hsk'])] = r

def gram_court(txt):
    """« Fiches de la séquence : g301 La structure 是…的 : … (livrée) » → sans code de fiche."""
    l = txt.split('\n')[0].replace('Fiches de la séquence :', '').strip()
    l = re.sub(r'\((livrée|à écrire|en réserve|HSK \d[^)]*)\)', '', l)
    l = re.sub(r'\bg[O0-9]+\w*\s', '', l)
    return re.sub(r'\s+', ' ', l).strip(' ·')

niveaux = {}
for lv in range(2, 7):
    k, n = 'HSK%d' % lv, 0
    out = []
    for e in E:
        c = e['niveaux'].get(k)
        if not c:
            continue
        n += 1
        r = RES.get((e['id'], lv))
        x = {'n': n, 'etape': e['id'], 'hsk': lv, 'titre': e['theme'], 'id': None,
             'gram_txt': gram_court(c.get('Grammaire', '')),
             'gids': re.findall(r'\bg[O0-9]\w*\b', c.get('Grammaire', '')),
             'situations': ''}
        if r:
            x.update(r)
        out.append(x)
    niveaux[lv] = out

NB = sum(len(v) for v in niveaux.values())
js = ('/* data-lecons.js — produit par outils/lecons/index.py, ne pas modifier à la main.\n'
      '   Les %d leçons du parcours (HSK 2 à 6) et le résumé de celles qui sont écrites. */\n' % NB
      + 'window.PARCOURS=' + json.dumps({'niveaux': niveaux}, ensure_ascii=False, separators=(',', ':')) + ';\n')
open(os.path.join(RACINE, 'data-lecons.js'), 'w', encoding='utf-8').write(js)
print('data-lecons.js :', sum(len(v) for v in niveaux.values()), 'leçons,', len(RES), 'écrite(s)')
