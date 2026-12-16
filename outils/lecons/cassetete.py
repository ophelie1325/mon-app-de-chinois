# -*- coding: utf-8 -*-
"""cassetete.py — liens de parenté calculés sur un arbre, et vérification
d’un casse-tête : tous les placements possibles sont essayés, une seule
solution doit tenir. Mêmes règles que lxLien / lxIndiceOk (page-lecon-types.js).

Arbre : {'noeuds': [{id, x, y, s: 'h'|'f', …}], 'couples': [[a, b]] ou [[a, b, 'bas', x]],
         'enfants': [{'p': [parents], 'e': [enfants]}]}
Règles d’un indice : {'de': ego, 'lien': mot, 'a': autre, 'non': 1 facultatif}
                  ou {'de': ego, 'liens': [mots], 'nb': n}
                  ou {'de': A, 'lien': x, 'puis': B, 'alors': y} (le x de A est le y de B).
"""

def outils(T):
    N = {n['id']: n for n in T['noeuds']}
    fam = {e: f for f in T['enfants'] for e in f['e']}
    conj = {}
    for a, b in [c[:2] for c in T['couples']]:
        conj[a] = b; conj[b] = a
    par = lambda i: fam[i]['p'] if i in fam else []
    fr = lambda i: [x for x in fam[i]['e'] if x != i] if i in fam else []
    return N, conj, par, fr

def lien(T, ego, alter, _c={}):
    cle = id(T)
    if cle not in _c:
        N, conj, par, fr = outils(T)
        h = lambda i: N[i]['s'] != 'f'
        def f(e, a):
            if e == a: return ''
            if conj.get(e) == a: return '丈夫' if h(a) else '妻子'
            if a in par(e): return '爸爸' if h(a) else '妈妈'
            if e in par(a): return '儿子' if h(a) else '女儿'
            if a in fr(e):
                av = N[a]['x'] < N[e]['x']
                return ('哥哥' if av else '弟弟') if h(a) else ('姐姐' if av else '妹妹')
            for p in par(e):
                if a in par(p): return ('爷爷' if h(a) else '奶奶') if h(p) else ('外公' if h(a) else '外婆')
                if a in fr(p):
                    if not h(a): return '姑姑' if h(p) else '阿姨'
                    return ('伯伯' if N[a]['x'] < N[p]['x'] else '叔叔') if h(p) else '舅舅'
            return ''
        _c[cle] = {(e, a): f(e, a) for e in N for a in N}
    return _c[cle][(ego, alter)]

def tient(T, ou, g):
    if 'nb' in g:
        return sum(1 for n in T['noeuds'] if lien(T, ou[g['de']], n['id']) in g['liens']) == g['nb']
    if 'puis' in g:      # le « lien » de « de » est le « alors » de « puis »
        return any(lien(T, ou[g['de']], n['id']) == g['lien'] and lien(T, ou[g['puis']], n['id']) == g['alors'] for n in T['noeuds'])
    return (lien(T, ou[g['de']], ou[g['a']]) == g['lien']) == (not g.get('non'))

def solutions(T, donne, noms, regles, maxi=3):
    """Placements {nom: case} qui respectent toutes les règles (au plus maxi)."""
    cases = [n['id'] for n in T['noeuds']]
    ou = {nom: c for c, nom in donne.items()}
    out = []
    def coherent(nom):
        for g in regles:
            q = [g['de']] + [g[c] for c in ('a', 'puis') if c in g]
            if nom in q and all(x in ou for x in q) and not tient(T, ou, g):
                return False
        return True
    def poids(nom):      # le nom le plus contraint d’abord
        return -sum(1 for g in regles if nom in (g['de'], g.get('a'), g.get('puis')) and any(x in ou for x in (g['de'], g.get('a'), g.get('puis')) if x and x != nom))
    def va():
        if len(out) >= maxi: return
        reste = [n for n in noms if n not in ou]
        if not reste:
            out.append(dict(ou)); return
        nom = min(reste, key=lambda n: (poids(n), noms.index(n)))
        pris = set(ou.values())
        for c in cases:
            if c in pris: continue
            ou[nom] = c
            if coherent(nom): va()
            del ou[nom]
    va()
    return out

def arbre_ok(T, ou, echec):
    ids = [n['id'] for n in T['noeuds']]
    if len(set(ids)) != len(ids): echec(ou + ' : case en double dans l’arbre')
    if len({(n['x'], n['y']) for n in T['noeuds']}) != len(ids): echec(ou + ' : deux personnes au même endroit')
    for q in [x for c in T['couples'] for x in c[:2]] + [x for f in T['enfants'] for x in f['p'] + f['e']]:
        if q not in ids: echec('%s : case inconnue dans l’arbre %s' % (ou, q))

def controle(A, ou, echec):
    T, sol = A['arbre'], A['sol']
    noms = list(sol.values())
    if set(sol) != {n['id'] for n in T['noeuds']}: echec(ou + ' : la solution ne remplit pas l’arbre')
    for x in A['indices']:
        for n in x['noms']:
            if n not in x['hz']: echec('%s : le nom %s n’est pas dans l’indice %s' % (ou, n, x['hz']))
            if n not in noms: echec('%s : nom hors de l’arbre %s' % (ou, n))
    cites = {n for x in A['indices'] for n in x['noms']} | set(A['donne'].values())
    for n in noms:
        if n not in cites: echec('%s : %s n’est cité dans aucun indice' % (ou, n))
    regles = [g for x in A['indices'] for g in x['regles']]
    s = solutions(T, A['donne'], noms, regles)
    if len(s) != 1:
        echec('%s : %s solutions au lieu d’une' % (ou, 'aucune' if not s else 'au moins %d' % len(s)))
    elif {c: n for n, c in s[0].items()} != sol:
        echec(ou + ' : la solution déclarée n’est pas celle des indices')
    utiles = [k + 1 for k in range(len(A['indices'])) if len(solutions(T, A['donne'], noms, [g for j, x in enumerate(A['indices']) if j != k for g in x['regles']], 2)) > 1]
    print('%s : une seule solution ; indices indispensables : %s' % (ou, utiles))
