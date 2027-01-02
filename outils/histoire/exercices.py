# -*- coding: utf-8 -*-
"""Exercices d’Histoire et société : lit outils/histoire/exercices/<id>-<n° de partie>.md,
contrôle tout, et écrit histoire/exos/<id>-<n>.js. Zéro échec, sinon rien n’est écrit.
Usage : python3 outils/histoire/exercices.py [<id>-<n> …]   (sans argument : tous)
Puis : python3 outils/histoire/index.py, et NODE_PATH=… node outils/diagexos.js
Format du texte : outils/LISEZMOI.md, « Exercices d’histoire »."""
import re, sys, os, json, math, glob
from collections import defaultdict
from pypinyin import pinyin, Style
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hist_lib import RACINE, nbsp, insec
DOS = os.path.join(RACINE, 'outils/histoire/exercices')
FORMES = ('PLUS', 'DOC', 'CLASSER', 'RELIER', 'CHAINE', 'ERREUR', 'CARTE', 'DATE', 'ANNEE', 'MENTALE', 'TROUS')
_q = json.load(open(os.path.join(RACINE, 'outils/histoire/cartes/qing.json'), encoding='utf-8'))
_tp, _tv = (json.load(open(os.path.join(RACINE, 'outils/histoire/cartes', f), encoding='utf-8')) for f in ('tibet_pays.json', 'tibet.json'))
# Fonds de carte sans noms. im : l’image et le rectangle qu’elle couvre ; vb : ce qu’on montre.
# lieux : x, y, décalage du nom, ancrage, et un rayon pour une région (cercle en pointillé).
FONDS = {
 'ports': {'img': 'img/histoire/ports-1842.webp', 'im': [178, 56, 164, 132], 'vb': [214, 70, 98, 106], 'cote': _q['B']['land'], 'eau': _q['B']['riv'], 'lieux': {
   'Canton': (234.6, 160.6, -4, -3, 'end'), 'Hong Kong': (242.4, 168, 4, 1.5, 'start'), 'Macao': (237.4, 169.1, -4, 3, 'end'), 'Nankin': (271.6, 76.2, -4, 1, 'end'), 'Taïwan': (295.5, 149.8, 0, 8, 'middle'),
   'Shanghai': (292.4, 81.7, 0, -4, 'middle'), 'Ningbo': (294.2, 94, 0, 7, 'middle'), 'Fuzhou': (280.3, 130.2, -4, 1, 'end'), 'Xiamen': (272, 145.6, -4, 1, 'end')}},
 'empire': {'img': 'img/histoire/qing-etendue.webp', 'im': [0, 0, 358, 290], 'vb': [0, 0, 358, 290], 'cote': _q['A']['land'], 'eau': _q['A']['riv'], 'lieux': {
   'Rive gauche de l’Amour': (281, 30, -16, -14, 'end', 14), 'Terres à l’est de l’Oussouri': (321, 67, 30, 31, 'end', 14), 'Île de Hong Kong': (237.8, 249.3, 9, 9, 'start'),
   'Taïwan': (279.6, 233.6, 10, 4, 'start'), 'Mongolie': (172, 80.9, 0, -20, 'middle', 14), 'île de Hainan': (210.8, 272, -10, 4, 'end')}},
 'quatre': {'img': 'img/histoire/qing-etendue.webp', 'im': [0, 0, 358, 290], 'vb': [0, 0, 358, 290], 'cote': _q['A']['land'], 'eau': _q['A']['riv'], 'lieux': {
   'Mongolie du Sud': (218.6, 105.6, 0, 27, 'middle', 12), 'Mongolie du Nord': (172, 77.5, 0, -18, 'middle', 14), 'Tibet': (86.9, 181.3, 0, 30, 'middle', 16), 'Dzoungarie et Tarim': (73.2, 107.8, 0, 31, 'middle', 16),
   'Nord-Est': (279, 80.7, 0, -18, 'middle', 13), 'Taïwan': (279.6, 233.6, 10, 4, 'start'), 'Bas Yangtze': (265.2, 180.8, 0, 22, 'middle', 9)}},
 'nordest': {'img': 'img/histoire/qing-etendue.webp', 'im': [0, 0, 358, 290], 'vb': [218, 34, 104, 104], 'cote': _q['A']['land'], 'eau': _q['A']['riv'], 'lieux': {
   'Monts du Grand Khingan': (252.1, 64.8, -2, -7, 'middle', 14), 'Monts Changbai': (293.9, 102.2, 0, 9, 'middle', 14), 'Fleuve Amour': (278.8, 47.8, 0, -4, 'middle'),
   'Pékin': (238, 126.8, 0, 7, 'middle'), 'Passe de Shanhai': (255.2, 123.8, 4, 1, 'start')}},
 'crises': {'img': 'img/histoire/qing-etendue.webp', 'im': [0, 0, 358, 290], 'vb': [142, 106, 156, 150], 'cote': _q['A']['land'], 'eau': _q['A']['riv'], 'lieux': {
   'Guangxi': (203, 241.3, -13, 2, 'end', 10), 'Nankin': (257.9, 179.4, 0, 9, 'middle'), 'Shanxi': (218.1, 145.5, -13, 2, 'end', 10), 'Shandong': (251.2, 150.5, 13, 5, 'start', 10), 'Sichuan': (172, 194.2, 0, 21, 'middle', 13),
   'Taïwan': (279.7, 234.3, 0, 10, 'middle'), 'Canton': (231.5, 244.1, 4, 1, 'start'), 'Pékin': (238, 126.8, 0, -5, 'middle')}},
 'guerre1894': {'img': 'img/histoire/qing-etendue.webp', 'im': [0, 0, 358, 290], 'vb': [204, 104, 130, 144], 'cote': _q['A']['land'], 'eau': _q['A']['riv'], 'lieux': {
   'Séoul': (295.7, 133.5, 0, -5, 'middle'), 'Port-Arthur': (264.1, 130.7, 0, -4, 'middle'), 'Weihaiwei': (270.3, 139, 0, 8, 'middle'), 'Taïwan': (279.7, 234.3, -5, 2, 'end'), 'Shanghai': (274.1, 182.7, 4, 1, 'start'), 'Pékin': (238, 126.8, 0, -5, 'middle')}},
 'module': {'img': 'img/histoire/qing-etendue.webp', 'im': [0, 0, 358, 290], 'vb': [0, 0, 358, 290], 'cote': _q['A']['land'], 'eau': _q['A']['riv'], 'lieux': {
   'Dzoungarie et Tarim': (73.2, 107.8, 0, 31, 'middle', 16), 'Terres à l’est de l’Oussouri': (321, 67, 30, 31, 'end', 14), 'Nankin': (257.9, 179.4, 9, 4, 'start'), 'Canton': (231.5, 244.1, 4, 18, 'middle'),
   'Taïwan': (279.7, 234.3, 10, 4, 'start'), 'Sichuan': (172, 194.2, 0, 27, 'middle', 13), 'Mongolie du Nord': (172, 77.5, 0, -18, 'middle', 14), 'Shandong': (251.2, 150.5, 15, 4, 'start', 10), 'Guangxi': (203, 241.3, -13, 2, 'end', 10)}},
 # La République : points de cartes/republique.json (pA).
 'republique': {'img': 'img/histoire/qing-etendue.webp', 'im': [0, 0, 358, 290], 'vb': [150, 106, 140, 146], 'cote': _q['A']['land'], 'eau': _q['A']['riv'], 'lieux': {
   'Canton': (231.5, 244.1, 4, 1, 'start'), 'Nankin': (257.9, 179.4, 0, -5, 'middle'), 'Ruijin': (246.9, 223.7, 4, 1, 'start'), 'Zunyi': (190.7, 214.7, 0, 9, 'middle'), 'Wuqi': (196.2, 150.6, -4, 1, 'end'),
   'Pékin': (238, 126.8, 0, -5, 'middle'), 'Wuhan': (233.2, 192.6, -4, 1, 'end')}},
 # Le Tibet : Lhassa, Ladakh (Leh) par la projection de cartes/tibet_pays.py et cartes/tibet.py ; les régions sont des cercles posés à peu près, comme les noms de la carte du cours.
 'tibet-pays': {'img': 'img/histoire/tibet-pays.webp', 'im': [0, 0, 720, 494], 'vb': [0, 0, 720, 494], 'cote': ''.join(_tp['pays'].values()), 'eau': '', 'src': 'Limites des trois pays approchées. Relief : Natural Earth ; limites : données ouvertes ECharts.', 'lieux': {
   'Ü-Tsang': (236, 285, 0, 50, 'middle', 15), 'Kham': (556.7, 301.1, 0, -38, 'middle', 15), 'Amdo': (520, 150, 0, 50, 'middle', 15), 'Lhassa': (363.5, 346.8, 0, 38, 'middle'),
   'Ladakh': (16.8, 184.9, 20, 8, 'start'), 'Bassin du Sichuan': (690, 310, 24, 48, 'end', 11)}},
 'tibet-voisins': {'img': 'img/histoire/tibet-voisins.webp', 'im': [0, 0, 358, 198], 'vb': [0, 0, 358, 198], 'cote': '', 'eau': _tv['eau'], 'src': 'Relief et fleuves : Natural Earth.', 'lieux': {
   'Ladakh': (51.6, 65.7, 0, -11, 'middle'), 'Népal': (115.8, 147.5, 0, 24, 'middle', 11), 'Sichuan': (334.6, 112.7, 0, 25, 'middle', 12), 'Prairies du Nord': (146.4, 85.2, 0, 26, 'middle', 13),
   'Plaine de l’Inde': (172.6, 179.1, 15, 4, 'start', 11), 'Bassin du Tarim': (112.9, 17.4, 17, 4, 'start', 13)}},
}
PT = r'\(([A-Z]\d(?:, [A-Z]\d)*)\)'
typo = lambda t: insec(nbsp(t.strip()))
def lire(cle):
    KO = []; t = open(os.path.join(DOS, cle + '.md'), encoding='utf-8').read(); ident, np = cle.rsplit('-', 1)
    js = open(os.path.join(RACINE, 'histoire', ident + '.js'), encoding='utf-8').read()
    M = json.loads(re.search(r'\]=(\{.*\});?\s*$', js, re.S)[1])
    # <id>-0 : la synthèse du module entier. « Modèle : court » : une petite partie, sans repères ni exercice final.
    synt = np == '0'; court = bool(re.search(r'^Modèle : court$', t, re.M))
    part = {'t': 'Tout le module', 'ecrans': [e for p in M['parties'] for e in p['ecrans']]} if synt else M['parties'][int(np) - 1]; ecr = {e['id']: e for e in part['ecrans']}
    # --- sujets et points
    haut, suite = t.split('\n## Sujet 1\n', 1); suite = '\n## Sujet 1\n' + suite
    S, P = [], {}
    for b in re.split(r'^### ', haut, flags=re.M)[1:]:
        m = re.match(r'Sujet (\d+) — (.+?) \(écran (\S+), (\d+) min\)\n', b)
        if not m: KO.append('titre de sujet illisible : ' + b[:60]); continue
        if m[3] not in ecr: KO.append('écran inconnu : ' + m[3])
        s = {'n': 's' + m[1], 't': typo(m[2]), 'e': m[3], 'min': int(m[4]), 'pts': []}; S.append(s)
        for c, g, x in re.findall(r'^- ([A-Z]\d) \[([^\]]+)\] (.*)$', b, re.M):
            if c in P: KO.append('point en double : ' + c)
            if g not in ('fait', 'mécanisme', 'débat', 'limite'): KO.append(c + ' : genre inconnu ' + g)
            P[c] = [g[0], typo(x)]; s['pts'].append(c)
    termes = {a: typo(b) for a, b in re.findall(r'^- ([^:\n]+?) : (.*)$', haut.split('## Termes', 1)[1], re.M)} if '## Termes' in haut else {}
    # --- questions
    Q, app, n, hasard, mini = [], defaultdict(dict), 0, [], {}
    for sec in re.split(r'^## ', suite, flags=re.M)[1:]:
        ti = sec.split('\n')[0]; g = 's' + ti[6:] if ti.startswith('Sujet ') else 'syn' if ti.startswith('Synthèse') else 'fin' if ti.startswith('Exercice final') else None
        if not g: KO.append('section inconnue : ' + ti); continue
        m = re.search(r'\((\d+) min\)', ti)
        if m: mini[g] = int(m[1])
        for b in re.split(r'^### ', sec, flags=re.M)[1:]:
            tete, *L = [l for l in b.split('\n') if l.strip()]; num, f, titre = tete.split(' · ', 2); n += 1
            q = {'id': num.lower(), 'f': f, 'g': g, 't': typo(titre)}; Q.append(q); e = lambda m: KO.append(num + ' ' + m); lu = set()
            if num != f'Q{n}': e('numéro inattendu')
            if f not in FORMES: e('forme inconnue ' + f); continue
            r = [l for l in L if l.startswith('Retour : ')]
            if len(r) != 1: e('un retour exigé')
            else: q['r'] = typo(r[0][9:]); lu.add(r[0])
            def pts(l, v=None):
                m = re.search(PT, l)
                if not m: e('sans point : ' + l); return []
                for p in m[1].split(', '):
                    if p not in P: e('point inconnu ' + p)
                    app[p][num] = f
                return m[1].split(', ')
            sans = lambda l: typo(re.split(r' ' + PT, l)[0])
            expl = lambda l: typo(l.split(' — ', 1)[1]) if re.search(PT + ' — ', l) and ' — ' in l else ''
            def prend(rx): 
                o = [(l, re.match(rx, l)) for l in L]; o = [(l, m) for l, m in o if m]; lu.update(l for l, _ in o); return o
            if f in ('PLUS', 'DOC'):
                q['o'] = [[sans(m[2]), pts(l), int(m[1] == 'x'), expl(l)] for l, m in prend(r'- \[([x ])\] (.*)')]
                x = [o for o in q['o'] if o[2]]; o = [o for o in q['o'] if not o[2]]
                for z in o:
                    if not z[3]: e('réponse fausse sans explication : ' + z[0])
                if not x or not o: e('il faut du juste et du faux')
                else:
                    k = sum(len(z[0]) for z in x) / len(x) / (sum(len(z[0]) for z in o) / len(o))
                    if not .6 < k < 1.5: e(f'longueurs déséquilibrées ({k:.2f})')
                p = 2 ** len(q['o']) - 1
                for l, m in prend(r'Figure : (\S+) (\S+)(?: (\d))?$'):   # « 1.2 photo 2 » : la deuxième photo de l’écran
                    F = [b['f'] for b in ecr.get(m[1], {'blocs': []})['blocs'] if b['k'] == 'fig' and b['f']['type'] == m[2]]
                    if not (len(F) == 1 and not m[3] or m[3] and 0 < int(m[3]) <= len(F)): e('figure introuvable ou ambiguë : ' + l)
                    else: q['fig'] = [m[1], m[2]] + ([int(m[3]) - 1] if m[3] else [])
                if f == 'DOC' and 'fig' not in q and 'Document' not in titre: e('DOC sans document')
            elif f in ('CLASSER', 'MENTALE'):
                q['c'] = [typo(m[2]) if f == 'CLASSER' else [typo(z) for z in m[2].split(' | ')] for _, m in prend(r'([A-D]) : (.*)')]
                q['i'] = [[sans(m[2]), pts(l), 'ABCD'.index(m[1])] + ([typo(z) for z in l.split(' — ', 1)[1].split(' | ')] if f == 'MENTALE' else []) for l, m in prend(r'- \[([A-D])\] (.*)')]
                cpt = [sum(i[2] == k for i in q['i']) for k in range(len(q['c']))]
                if not all(cpt) or sum(cpt) != len(q['i']): e('catégorie vide ou inconnue')
                p = len(q['c']) ** len(q['i'])
                if f == 'MENTALE':
                    c = prend(r'Centre : (.*)')
                    if len(c) != 1: e('centre exigé')
                    else: q['m'] = [typo(z) for z in c[0][1][1].split(' | ')]
                    if len(q['c']) != 4 or not 8 <= len(q['i']) <= 12 or max(cpt) > 4: e('carte mentale : 4 branches, 8 à 12 éléments, 4 au plus par branche')
                    for i in q['i']:
                        if len(i) != 5: e('mot-clé et explication exigés : ' + i[0])
                        elif len(i[3]) > 24: e('mot-clé trop long : ' + i[3])
            elif f == 'RELIER':
                q['l'] = [[typo(m[1]), sans(m[2]), pts(l)] for l, m in prend(r'- (?!en trop : )(.*?) → (.*)')]
                q['x'] = [[sans(m[1]), pts(l)] for l, m in prend(r'- en trop : (.*)')]
                if len({z[1] for z in q['l']} | {z[0] for z in q['x']}) != len(q['l']) + len(q['x']): e('deux moitiés identiques')
                if not q['x']: e('aucun élément en trop')
                p = math.perm(len(q['l']) + len(q['x']), len(q['l']))
            elif f == 'CHAINE':
                q['l'] = [[sans(m[2]), pts(l)] for l, m in prend(r'(\d)\. (.*)')]
                q['x'] = [[sans(m[1]), pts(l), expl(l)] for l, m in prend(r'- intrus : (.*)')]
                if not q['x'] or not all(z[2] for z in q['x']): e('intrus expliqués exigés')
                p = math.perm(len(q['l']) + len(q['x']), len(q['l']))
            elif f == 'ERREUR':
                Z = prend(r'(\d)\. (✗ )?(.*)'); q['l'] = [[sans(m[3]), pts(l)] for l, m in Z]; k = [i for i, (_, m) in enumerate(Z) if m[2]]
                q['o'] = [[typo(m[2]), int(m[1] == 'x')] for _, m in prend(r'- \[([x ])\] (.*)')]
                if len(k) != 1 or sum(z[1] for z in q['o']) != 1 or len(q['o']) < 3: e('une étape fausse et une bonne correction sur trois au moins')
                q['k'] = k[0] if k else 0; p = len(q['l']) * len(q['o'])
            elif f == 'CARTE':
                fd = prend(r'Fond : (\S+)$'); F = FONDS.get(fd[0][1][1]) if fd else None
                q['l'] = [[typo(m[1]), sans(m[2]), pts(l)] for l, m in prend(r'- (?!piège : )(.*?) → (.*)')]; q['x'] = [[sans(m[1]), pts(l)] for l, m in prend(r'- piège : (.*)')]
                if not F: e('fond de carte inconnu'); continue
                q['fd'] = {k: typo(v) if k == 'src' else v for k, v in F.items() if k != 'lieux'}; Lx = {typo(k): v for k, v in F['lieux'].items()}
                for z in q['l'] + q['x']:
                    if z[0] not in Lx: e('lieu absent du fond : ' + z[0])
                q['p'] = [list(Lx.get(z[0], (0, 0, 0, 0, 'start'))) for z in q['l'] + q['x']]
                cp = defaultdict(int)
                for z in q['l']: cp[z[1]] += 1
                p, reste = 1, len(q['p'])
                for v in (cp.values() if max(cp.values()) > 1 else [1] * len(q['l'])): p *= math.comb(reste, v); reste -= v
            elif f == 'DATE':
                m = re.search(r'de (−?\d+)(?: av\. J\.-C\.)? à (−?\d+)', titre); an = lambda z: int(z.replace('−', '-'))
                b0 = re.search(r'^Bornes : (−?\d+) à (−?\d+)$', b, re.M) or m; prend(r'Bornes : ')
                if not b0: e('bornes de la frise introuvables'); continue
                q['b'] = [an(b0[1]), an(b0[2])]; q['l'] = [[typo(m[1]), pts(l), an(m[2]), int(m[3])] for l, m in prend(r'- (.*) → (−?\d+) ± (\d+)')]; p = 1
                for z in q['l']:
                    p *= (q['b'][1] - q['b'][0]) / (2 * z[3] + 1)
                    if not q['b'][0] <= z[2] <= q['b'][1]: e('date hors de la frise : ' + z[0])
            elif f == 'ANNEE':
                q['l'] = [[typo(m[1]), pts(l), int(m[2].replace('−', '-')), expl(l)] for l, m in prend(r'- (.*) → (−?\d+) \(')]; p = 20
                if not all(z[3].startswith('Repère') for z in q['l']): e('repère exigé pour chaque date')
                if len(q['l']) > 8: e('8 dates au plus')
            elif f == 'TROUS':
                T = prend(r'\d\. (.*)'); I = [[typo(z) for z in m[1].split(',')] for _, m in prend(r'- intrus : (.*)')]; q['l'] = []; p = 10 ** 9
                if len(T) != len(I): e('une liste d’intrus par paragraphe')
                for (l, m), i in zip(T, I):
                    seg = []; W = []
                    for z in re.split(r'(\{[^}]*\})', m[1]):
                        if z.startswith('{'):
                            w = re.match(r'\{(.*?):([A-Z]\d(?:,[A-Z]\d)*)\}$', z)
                            if not w: e('trou illisible : ' + z); continue
                            W.append(typo(w[1])); c = pts('(' + w[2].replace(',', ', ') + ')'); seg.append([typo(w[1]), c])
                        elif z: seg.append(insec(nbsp(z)))
                    if len(set(W + i)) != len(W + i): e('mot en double')
                    nu = ' '.join(z for z in seg if isinstance(z, str))
                    for w in W + i:
                        if re.search(r'\b' + re.escape(w) + r'\b', nu, re.I): e('mot donné dans le texte : ' + w)
                    p = min(p, math.perm(len(W) + len(i), len(W))); q['l'].append([seg, i])
            for l in L:
                if l not in lu: e('ligne non lue : ' + l)
            if p < 15: e(f'trop facile au hasard : une chance sur {p}')
            hasard.append((round(p), num, f))
    gr = [s['n'] for s in S]
    if court:
        if any(q['g'] in ('syn', 'fin') for q in Q) or not 6 <= len(Q) <= 9: KO.append('format court : 6 à 9 questions, sans synthèse ni exercice final')
    for g in gr + ([] if court else ['syn', 'fin']):
        if not any(q['g'] == g for q in Q): KO.append('section sans question : ' + g)
    for g in () if court else ('MENTALE', 'TROUS'):
        if sum(q['f'] == g and q['g'] == 'fin' for q in Q) != 1: KO.append('exercice final : une question ' + g + ' exigée')
    for p in P:
        # Moins de questions (Ophélie, 1er janvier 2027) : deux pour un mécanisme, sous deux formes ; une peut suffire pour un point secondaire.
        mn = 2 if P[p][0] == 'm' else 1
        if len(app[p]) < mn or len(set(app[p].values())) < mn: KO.append(f'point {p} : {mn} question(s) et forme(s) au moins — {dict(app[p])}')
        elif len(set(app[p].values())) < 2: print(f'   À SAVOIR : point {p} sous une seule forme : acquis après une réussite, puis une autre un autre jour.')
    if re.search(r"'|\"|…\.|  \S", t): KO.append('apostrophe droite, guillemet droit ou espace double : ' + re.search(r".{0,20}('|\"|…\.|  \S)", t)[0])
    # --- pinyin
    for hz, py in re.findall(r'([\u4e00-\u9fff]+)(?:,| \() ?([a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü’A-ZĀÁǍÀĒÉĚÈ ]+)\)', t):
        att = ''.join(v[0] for v in pinyin(hz, style=Style.TONE)); lu = py.replace(' ', '').replace('’', '').lower()
        demi = {h: [p] for k, v in M['mots'].items() if '，' in k for h, p in zip(k.split('，'), re.split('[,，]', v[0]))}  # moitiés d’une formule du lexique
        lex = M['mots'].get(hz, demi.get(hz, ['', '', '', '']))[0].replace(' ', '').replace('’', '').lower()
        if lu not in (att, lex): KO.append(f'pinyin à juger : {hz} {py} (attendu {att})')
    seuls = set(re.findall(r'[\u4e00-\u9fff]+(?![\u4e00-\u9fff]*(?:, | \())', t))
    if seuls: KO.append('chinois sans pinyin : ' + ' '.join(sorted(seuls)))
    # --- mots qui trahissent la réponse (remarque de l’agent élève, 27 décembre 2026) : « tous », « jamais »… surtout dans les réponses fausses
    ABS = r'\b(tou(?:s|te|tes|t)|jamais|seulement|exactement|aucune?|seule?s?|suffit|personne|rien)\b'
    part_ = lambda v: [o[0] for q in Q if q['f'] in ('PLUS', 'DOC') for o in q['o'] if o[2] == v]; ab = lambda L: sum(bool(re.search(ABS, x, re.I)) for x in L) / max(1, len(L))
    if ab(part_(0)) - ab(part_(1)) > .1: print(f'   À REVOIR : mots absolus dans {ab(part_(0)):.0%} des réponses fausses, contre {ab(part_(1)):.0%} des justes : on peut deviner.')
    D = {'cle': cle, 'm': ident, 'p': int(np), 't': part['t'], 'sujets': S, 'pts': P, 'q': Q, 'termes': termes, 'min': mini}
    print(cle, ':', len(P), 'points,', len(Q), 'questions ; les plus faciles au hasard :', sorted(hasard)[:4])
    print('   questions par point :', {p: len(app[p]) for p in P})
    return D, KO
if __name__ == '__main__':
    os.makedirs(os.path.join(RACINE, 'histoire/exos'), exist_ok=True); mal = 0
    for cle in sys.argv[1:] or sorted(os.path.basename(f)[:-3] for f in glob.glob(DOS + '/*.md')):
        D, KO = lire(cle); mal += len(KO)
        for k in KO: print(' ✗', k)
        if not KO:
            with open(os.path.join(RACINE, 'histoire/exos', cle + '.js'), 'w', encoding='utf-8') as f:
                f.write('/* Produit par outils/histoire/exercices.py : ne pas modifier à la main. */\n(window.HISTEXOS=window.HISTEXOS||{})["' + cle + '"]=' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print('exercices.py — échecs :', mal); sys.exit(bool(mal))
