# -*- coding: utf-8 -*-
"""Produit data-frise.js : dynasties, souverains, événements et fiches de personnes et de peuples.
Sources à modifier : souverains.txt, evenements.txt, personnes.txt (une ligne chacun, colonnes en tête de fichier).
Les périodes des écrans (periodes.json) passent, elles, par index.py dans data-histoire.js."""
import json, os, re, sys, html
from pypinyin import pinyin as pp
I = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(os.path.dirname(I)))
lit = lambda f: [l.split('|') for l in open(os.path.join(I, f), encoding='utf-8').read().strip().split('\n') if not l.startswith('#')]
x = open(os.path.join(R, 'data-histoire.js'), encoding='utf-8').read(); H = json.loads(x[x.index('{'):x.rindex(';')])['prets']
pb = []
def nb(t):
    t = re.sub(r' ([:;?!»%])', '\u00a0\\1', t).replace('« ', '«\u00a0').replace('av. J.-C.', 'av.\u00a0J.\u2011C.')
    return re.sub(r'(?<=\d) (?=\d{3})', '\u00a0', t)
def riche(t): return re.sub(r'\*(.+?)\*', r'<i>\1</i>', re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', html.escape(nb(t), quote=False)))
def ou(m):
    m = m.strip()
    if not m: return 0
    i, e = m.split(); E = [q[0] for P in H[i]['parties'] for q in P['ecrans']]
    if e not in E: pb.append('écran inconnu : ' + m); return 0
    return [i, E.index(e)]
# Lectures que pypinyin ne donne pas, vérifiées une par une.
PY_OK = {'共王', '慎靓王', '刘禅', '吕后', '成吉思汗'}
sans = lambda s: re.sub(r"[ ’']", '', s).lower()
def py_ok(z, p):
    z = z.replace('·', '')
    if z in PY_OK: return
    if sans(p) not in {''.join(c).lower() for c in __import__('itertools').product(*pp(z, heteronym=True))}: pb.append(f'pinyin {z} {p}')
def texte(t, qui):
    if "'" in t: pb.append('apostrophe droite : ' + qui)
PO = json.load(open(os.path.join(I, 'portraits.json'), encoding='utf-8')); CLE = list(PO['portraits'])
AR = json.load(open(os.path.join(I, 'articles.json'), encoding='utf-8'))  # article de Wikipédia où vérifier, par caractères + début
S = []; A = {}
for d, g, n, z, p, a, b, k, m, t, al in lit('souverains.txt'):
    py_ok(z, p); texte(t, n); a, b = int(a), int(b)
    if a >= b: pb.append('dates : ' + n)
    S.append([g, nb(d), n, z, p, a, b, CLE.index(k) if k else -1, nb(t).replace('*', ''), ou(m), AR[z + str(a)]])
    for hz in al.split(','):
        if hz: A[hz] = len(S) - 1
    if len(z) > 1 and sum(q[3] == z for q in lit('souverains.txt')) == 1: A[z] = len(S) - 1
# Deux souverains du même groupe ne règnent pas en même temps.
for g in {s[0] for s in S}:
    L = sorted((s for s in S if s[0] == g), key=lambda s: s[5])
    for u, v in zip(L, L[1:]):
        if v[5] < u[6]: pb.append(f'règnes qui se chevauchent : {g} {u[2]} {u[6]} / {v[2]} {v[5]}')
V = []
for n, a, b, i, m, g, t in lit('evenements.txt'):
    texte(n + t, n)
    if g and not os.path.exists(os.path.join(R, 'img/histoire/oeuvres', g + '.webp')) and not os.path.exists(os.path.join(R, 'img/histoire/frise', g + '.webp')): pb.append('image ' + g)
    V.append([nb(n), int(a), int(b) if b else None, int(i), nb(t), g, ou(m)])
    if not V[-1][6]: pb.append('événement sans module : ' + n)
F = []; NV = [v[0] for v in V]
for ty, n, z, p, al, une, na, mo, g, ev, im, m, fa, op in lit('personnes.txt'):
    py_ok(z, p); texte(une + fa + op, n); E = []
    for q in [q for q in ev.split(';;') if q]:
        if nb(q) not in NV: pb.append(f'{n} : événement inconnu {q}')
        else: E.append(NV.index(nb(q)))
    noms = [y.split('~') for y in op.split(';;')] if ty == 'peu' and '~' in op else []
    F.append(dict(ty=ty, n=n, z=z, p=p, u=riche(une), a=int(na) if na else None, b=int(mo) if mo else None, g=g, ev=E, im=im, m=ou(m), f=[riche(q) for q in fa.split(';;')], o='' if noms else riche(op), noms=[[q[0].split(' ', 1)[0], q[0].split(' ', 1)[1], q[1], nb(q[2])] for q in noms]))
    for hz in [z] + [q for q in al.split(',') if q]: A[hz] = 'f%d' % (len(F) - 1)
# On ne garde que les mots présents dans un module, ou les noms propres sans ambiguïté.
D = [['Shang', '商', -1600, -1046, 0], ['Zhou', '周', -1046, -256, 0], ['Qin', '秦', -221, -206, 0], ['Han', '汉', -206, 220, 0], ['Trois Royaumes', '三国', 220, 280, 0], ['Jin', '晋', 265, 420, 1], ['Nord et Sud', '南北朝', 420, 589, 0], ['Sui', '隋', 581, 618, 1], ['Tang', '唐', 618, 907, 0], ['Cinq Dynasties', '五代', 907, 960, 1], ['Song', '宋', 960, 1279, 0], ['Liao', '辽', 916, 1125, 2], ['Jin', '金', 1115, 1234, 2], ['Yuan', '元', 1271, 1368, 1], ['Ming', '明', 1368, 1644, 0], ['Qing', '清', 1644, 1912, 0], ['République', '民国', 1912, 1949, 0], ['République populaire', '人民共和国', 1949, 2026, 0]]
C = [[p[0], '' if p[1] in ('Public domain', 'CC0') else p[1], p[2] if p[1] not in ('Public domain', 'CC0') else ''] for p in PO['portraits'].values()]
if pb: sys.exit('\n'.join(pb))
CP = json.load(open(os.path.join(I, 'portraits-personnes.json'), encoding='utf-8'))
for f in F:
    f['cr'] = CP.get(f['im'], '')
    if f['im'] and not f['im'].startswith('carte') and not os.path.exists(os.path.join(R, 'img/histoire/frise', f['im'] + '.webp')) and not os.path.exists(os.path.join(R, 'img/histoire/oeuvres', f['im'] + '.webp')): sys.exit('image ' + f['im'])
O = {'D': D, 'S': S, 'V': V, 'F': F, 'A': A, 'C': C, 'K': PO['colonnes'], 'L': -(-len(CLE) // PO['colonnes'])}
open(os.path.join(R, 'data-frise.js'), 'w', encoding='utf-8').write('/* Produit par outils/histoire/frise/frise.py : ne pas modifier à la main. */\nwindow.FRISE=' + json.dumps(O, ensure_ascii=False, separators=(',', ':')) + ';\n')
print(len(S), 'souverains,', len(V), 'événements,', len(F), 'fiches,', len(A), 'mots reliés')
