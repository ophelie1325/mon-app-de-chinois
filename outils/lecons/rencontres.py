# -*- coding: utf-8 -*-
"""rencontres.py — combien de fois chaque mot est rencontré dans une leçon.

Cahier des charges, section 10 : un mot exigé est rencontré 10 fois ou plus.
Une rencontre = un item, une réplique, une ligne de fiche ou un exemple où
le mot figure en caractères (les répétitions dans le même item ne comptent pas).
Usage : python3 outils/lecons/rencontres.py <id de leçon> mot mot …
"""
import json, os, subprocess, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

def lire(lid):
    js = "global.window=global;require(%r);console.log(JSON.stringify(LECONS[%r]))" % (os.path.join(R, 'lecons', lid + '.js'), lid)
    return json.loads(subprocess.check_output(['node', '-e', js]))

def unites(o, acc):
    """Les feuilles de contenu : une chaîne par item, réplique ou exemple."""
    if isinstance(o, dict):
        if 'toks' in o and 'fr' in o:
            acc.append(''.join(t[0] for t in o['toks'])); return
        if any(k in o for k in ('hz', 'why', 'avant')) and not any(isinstance(o.get(k), list) and o[k] and isinstance(o[k][0], dict) for k in ('items', 'lignes', 'etapes', 'cartes', 'noeuds')):
            acc.append(json.dumps(o, ensure_ascii=False)); return
        for k, v in o.items():
            if k not in ('consigne', 'lexique', 'ouvre', 'cats', 'noms', 'images', 'role', 'lectures_ok'): unites(v, acc)
    elif isinstance(o, list):
        for v in o: unites(v, acc)

if __name__ == '__main__':
    acc = []; unites(lire(sys.argv[1])['parties'], acc)
    n = {m: sum(m in x for x in acc) for m in sys.argv[2:]}
    for m, k in sorted(n.items(), key=lambda t: t[1]): print('%s %d%s' % (m, k, '  ← moins de 10' if k < 10 else ''))
