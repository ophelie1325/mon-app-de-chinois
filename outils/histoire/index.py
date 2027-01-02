# -*- coding: utf-8 -*-
"""Produit data-histoire.js : les époques, les familles, et le résumé de chaque module codé."""
import json, os, glob
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# nom, dates, matière, repère, texture, modules [id, titre, dates]
EP = [
 ['Premiers royaumes', 'Des origines à 221 av. J.-C.', '铜', '−2000', 'bronze', [['origines', 'Des origines au bronze', 'Vers 8000 à 1800 av. J.-C.'], ['shang', 'Shang et Zhou', 'Vers 2000 à 771 av. J.-C.'], ['combattants', 'Royaumes combattants', '770 à 221 av. J.-C.']]],
 ['Premiers empires', '221 av. J.-C. à 589', '漆', '−221', 'laque', [['han', 'Qin et Han', '221 av. J.-C. à 220'], ['troisroyaumes', 'Trois Royaumes, Nord et Sud', '220 à 589']]],
 ['Des Sui aux Yuan', '581 à 1368', '瓷', '581', 'celadon', [['tang', 'Sui et Tang', '581 à 907'], ['song', 'Song, Liao, Xia et Jin', '907 à 1279'], ['yuan', 'Yuan', '1271 à 1368']]],
 ['Ming et Qing', '1368 à 1911', '绢', '1368', 'soie', [['ming', 'Les Ming', '1368 à 1644'], ['qing', 'Les Qing', '1644 à 1911']]],
 ['République et révolution', '1911 à 1978', '纸', '1911', 'papier', [['republique', 'Une république à construire', '1911 à 1937'], ['guerre', 'Quatorze ans de guerre, puis la guerre civile', '1931 à 1949'], ['mao', 'La Chine de Mao', '1949 à 1978']]],
 ['La Chine d’aujourd’hui', 'De 1978 à 2026', '璃', '1978', 'verre', [['reforme', 'Réforme et ouverture', '1978 à 2012'], ['xi1', 'De 2012 à 2017', 'Première partie'], ['xi2', 'De 2017 à 2021', 'Deuxième partie'], ['xi3', 'De 2021 à 2026', 'Troisième partie']]],
]
FA = [
 ['L’État et le droit', '国', [['institutions', 'Institutions'], ['habitants', 'Habitants et administrations'], ['justice', 'La justice'], ['communisme', 'Communisme']]],
 ['Grandir et se soigner', '学', [['ecole', 'L’école'], ['gaokao', 'Gaokao et université'], ['sante', 'La santé'], ['droits', 'Droits sociaux et impôts']]],
 ['Travailler et se loger', '家', [['loger', 'Se loger'], ['travailler', 'Travailler'], ['argent', 'L’argent et le téléphone']]],
 ['La famille et les gens', '人', [['famille', 'La famille et la loi'], ['femmes', 'Femmes'], ['minorites1', 'Minorités, première partie'], ['minorites2', 'Minorités, deuxième partie'], ['tibet1', 'Le Tibet jusqu’en 1950'], ['tibet2', 'Le Tibet depuis 1950'], ['religions', 'Religions'], ['provinces', 'D’où viens-tu ?']]],
 ['Le territoire', '地', [['geographie', 'La géographie'], ['campagne', 'Vivre à la campagne'], ['environnement', 'L’environnement'], ['transports', 'Les transports']]],
 ['Cultures et médias', '文', [['informer', 'S’informer'], ['cuisine', 'La cuisine'], ['oeuvres', 'Les grandes œuvres']]],
 ['Et aussi', '望', [['taiwan', 'Taïwan'], ['futur', 'Le futur']]],
]
SCEAU = {'origines': '源', 'shang': '鼎', 'combattants': '战', 'han': '汉', 'troisroyaumes': '魏', 'tang': '唐', 'song': '宋', 'yuan': '元', 'ming': '明', 'qing': '清', 'republique': '民', 'guerre': '抗', 'mao': '毛', 'reforme': '改', 'xi1': '梦', 'xi2': '疫', 'xi3': '卷', 'justice': '法', 'communisme': '党', 'futur': '望', 'religions': '神', 'femmes': '女', 'tibet1': '藏', 'tibet2': '雪'}
nb = lambda t: t.replace('av. J.-C.', 'av.\u00a0J.\u2011C.').replace(' ?', '\u00a0?')
P = {}
for f in sorted(glob.glob(os.path.join(R, 'outils/histoire/resumes/*.json'))):
    i = os.path.basename(f)[:-5]; assert os.path.exists(os.path.join(R, 'histoire', i + '.js')); P[i] = dict(json.load(open(f, encoding='utf-8')), zh=SCEAU[i])
# Exercices : par partie, le nombre de points du cours (outils/histoire/exercices.py).
for f in sorted(glob.glob(os.path.join(R, 'histoire/exos/*.js'))):
    i, n = os.path.basename(f)[:-3].rsplit('-', 1); x = open(f, encoding='utf-8').read(); X = json.loads(x[x.index(']=') + 2:x.rindex(';')]); P[i].setdefault('exos', {})[n] = len(X['pts'])
    # Pages de questions dans la lecture : après chaque écran, ses sujets ; après le dernier écran de la partie, l’essentiel.
    if n != '0':
        E = [e[0] for e in P[i]['parties'][int(n) - 1]['ecrans']]; Z = P[i].setdefault('pauses', {})
        for s in X['sujets']: assert s['e'] in E, (f, s['e']); Z.setdefault(s['e'], []).append([n, s['n']])
        if any(q['g'] in ('syn', 'fin') for q in X['q']): Z.setdefault(E[-1], []).append([n, 'bilan'])
# Petite frise de la lecture : les années racontées par chaque écran, tirées de son texte (frise/periodes.json).
for i, E in json.load(open(os.path.join(R, 'outils/histoire/frise/periodes.json'), encoding='utf-8')).items():
    if i not in P: continue
    I = {e[0] for p in P[i]['parties'] for e in p['ecrans']}
    assert set(E) <= I and all(len(q) == 1 or q[0] < q[1] for q in E.values()), i
    P[i]['per'] = E
D = {'epoques': [{'n': n, 'd': nb(d), 'z': z, 'r': r, 'm': m, 'mods': [[a, b, nb(c)] for a, b, c in L]} for n, d, z, r, m, L in EP], 'familles': [{'n': n, 'z': z, 'mods': [[a, nb(b)] for a, b in L]} for n, z, L in FA], 'prets': P}
ids = [m[0] for e in D['epoques'] + D['familles'] for m in e['mods']]
assert len(ids) == len(set(ids)) == 45 and set(P) <= set(ids)
open(os.path.join(R, 'data-histoire.js'), 'w', encoding='utf-8').write('/* Produit par outils/histoire/index.py : ne pas modifier à la main. */\nwindow.HISTOIRE=' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n')
print(len(ids), 'modules,', len(P), 'codé(s)')
