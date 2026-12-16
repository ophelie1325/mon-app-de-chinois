# -*- coding: utf-8 -*-
"""lecon_lib.py — fabrication et vérification d’une leçon du parcours.

Une leçon s’écrit en Python (outils/lecons/<id>.py) ; ce module émet
lecons/<id>.js (chargé à la demande par page-lecon.js) et le résumé
outils/lecons/resumes/<id>.json (lu par index.py pour data-lecons.js).
Le JavaScript n’est jamais écrit à la main.

Vérifications (cahier des charges, section 10) : pinyin et tons (port
de pinyinCheck, sandhi de 不 et 一, lectures comparées à pypinyin),
typographie française, nombre d’items, explications, rang de la bonne
réponse, longueur des distracteurs, non-révélation de la question 1,
voix, temps estimés. Zéro échec exigé avant livraison.
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import gram_lib as G

RACINE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
ECHECS, AVIS = [], []

def echec(m): ECHECS.append(m)
def avis(m): AVIS.append(m)

# --- Chinois -----------------------------------------------------------
def zh(hz, py, ou=''):
    """Contrôle d’une paire caractères / pinyin : bloquant."""
    ok, why, _ = G.pinyin_check(hz, py)
    if not ok:
        echec('pinyin %s : %s / %s → %s' % (ou, hz, py, why))
        return
    for m in G.sandhi(hz, py, ou):
        if 'à relire' in m:
            avis('sandhi ' + ou + ' : ' + m)
        else:
            echec('sandhi ' + ou + ' : ' + m)
    G.lectures(hz, py, ou)

def L(w, hz, py, fr):
    return {'w': w, 'hz': hz, 'py': py, 'fr': fr}

# --- Typographie française --------------------------------------------
def _fr_textes(o, ch=''):
    CLES_ZH = {'hz', 'py', 'h', 'p', 'w', 'id', 'type', 'k', 'coul', 'fond', 'fonce', 'bord', 'av', 'voix',
               'cache', 're', 'cat', 'gid', 'fil', 'cn', 'cache_av', 'nature', 'etape', 'theme', 'prompt', 'qen'}
    if isinstance(o, dict):
        for k, v in o.items():
            if (k in CLES_ZH and isinstance(v, str)) or k in ('base', 'etiq'):
                continue
            yield from _fr_textes(v, ch + '.' + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from _fr_textes(v, ch + '[%d]' % i)
    elif isinstance(o, str):
        t = re.sub('<[^>]+>', '', o)
        if re.search('[A-Za-zÀ-ÿ]', t):
            yield ch, t

def typo(o):
    for ch, t in _fr_textes(o):
        if "'" in t:
            echec('apostrophe droite %s : %s' % (ch, t))
        if '  ' in t:
            echec('double espace %s : %s' % (ch, t))
        if re.search(r' [,.]', t):
            echec('espace avant , ou . %s : %s' % (ch, t))
        if re.search(r'[A-Za-zÀ-ÿ0-9»)…][?!:;]', t):
            echec('espace manquante avant ? ! : ; %s : %s' % (ch, t))
        if re.search(r'«[^  ]|[^  ]»', t):
            echec('guillemets sans espace %s : %s' % (ch, t))
        if re.search(r'\.\.\.', t):
            echec('trois points au lieu de … %s : %s' % (ch, t))

# --- Vérification de la leçon (section 10) -----------------------------
import cassetete as K

def deplier(acts):
    """Chaque activité, puis chacune de ses étapes (série, « Appliquer », suite
    d’une fiche) comme une activité à part, avec un plancher de 5 items."""
    for A in acts:
        yield A
        for k, e in enumerate(A.get('etapes') or []):
            yield dict({'nom': A['nom'], 'sous': A['sous'], 'comp': A['comp'], 'min': A['min'], 'obj': A.get('obj')},
                       **dict(e, id='%s.%d' % (A['id'], k + 1), _sub=1))

NB_MIN = {'repondre': 8,'qcm': 10, 'vf': 10, 'choisir': 10, 'ordre': 10, 'dictee': 10, 'ecrit': 10, 'oral': 5}

def _longueurs(opts):
    n = [len(re.sub('<[^>]+>', '', o)) for o in opts]
    return min(n), max(n)

def verifier(lec):
    lid = lec['id']
    acts_ids = set()
    for P in lec['parties']:
        d = P.get('doc')
        if d and d.get('lignes'):
            pers = {p['id'] for p in d.get('perso', [])}
            if lec['hsk'] <= 2 and d.get('nature') != 'ecrit' and len(pers) > 3:
                echec('%s : plus de 3 voix dans un document HSK %d' % (P['id'], lec['hsk']))
            for i, l in enumerate(d['lignes']):
                zh(l['hz'], l['py'], '%s ligne %d' % (P['id'], i + 1))
                if l['w'] not in pers and d.get('nature') != 'ecrit':
                    echec('%s ligne %d : personnage inconnu %s' % (P['id'], i + 1, l['w']))
        for b in (d or {}).get('blocs', []):
            for l in b['lignes']:
                zh(l['hz'], l['py'], P['id'] + ' bloc')
        if not P.get('acts'):
            echec(P['id'] + ' : aucune activité')
        if len([a for a in P['acts'] if a['type'] not in ('intro',)]) < 4:
            echec(P['id'] + ' : moins de 4 activités')
        for A in deplier(P['acts']):
            ou = A['id']
            plancher = lambda n: 5 if A.get('_sub') else n
            if A.get('arbre'):
                K.arbre_ok(A['arbre'], ou, echec)
                for nd in A['arbre']['noeuds']:
                    if nd.get('hz'):
                        zh(nd['hz'], nd['py'], ou + ' arbre')
            for im in [A.get('img')] + [x.get('img') for x in A.get('items') or []] + [y for x in A.get('items') or [] for y in x.get('oi', [])]:
                if im and im not in {i['id'] for i in lec.get('images', [])}:
                    echec('%s : image non déclarée %s' % (ou, im))
            if A['type'] == 'atelier':
                import os as _os
                gid = A['fiche']['gid']
                if ("id:'%s'" % gid) not in open(_os.path.join(RACINE, 'data-gram.js'), encoding='utf-8').read():
                    echec('%s : la fiche %s n’existe pas dans data-gram.js' % (ou, gid))
                if len([q for q in A['ded']]) < 3:
                    echec(ou + ' : moins de 3 questions à déduire')
            if A['type'] == 'serie' and not A.get('etapes'):
                echec(ou + ' : série sans étapes')
            if A['type'] == 'arbre':
                ids = {nd['id'] for nd in A['arbre']['noeuds']}
                if sum(len(q['poser']) for q in A['pas']) < 10:
                    echec(ou + ' : moins de 10 étiquettes à placer')
                for q in A['pas']:
                    if not q.get('why') or not (1 <= q['de'] <= q['a'] <= len(P['doc']['lignes'])):
                        echec(ou + ' : passage sans explication ou hors du dialogue')
                    for x in q['poser']:
                        if x[0] not in ids:
                            echec('%s : case inconnue %s' % (ou, x[0]))
                        if not A['etiq'].get(x[1]):
                            echec('%s : étiquette sans pinyin %s' % (ou, x[1]))
                for h, p in A['etiq'].items():
                    zh(h, p, ou + ' étiquette')
            if A['type'] == 'casse':
                for x in A['indices']:
                    zh(x['hz'], x['py'], ou + ' indice')
                K.controle(A, ou, echec)
            if A['id'] in acts_ids:
                echec('identifiant en double : ' + ou)
            acts_ids.add(A['id'])
            for k in ('nom', 'sous', 'comp', 'min'):
                if not A.get(k) and A.get(k) != 0:
                    echec(ou + ' : champ manquant ' + k)
            if A['type'] not in ('intro', 'bilan'):
                for k in ('obj', 'consigne'):
                    if not A.get(k):
                        echec(ou + ' : champ manquant ' + k)
            T = A['type']
            items = A.get('items') or []
            if T in ('qcm', 'vf', 'choisir'):
                mini = 4 if A.get('globale') else plancher(NB_MIN[T])
                if len(items) < mini:
                    echec('%s : %d items (au moins %d)' % (ou, len(items), mini))
                if A.get('globale') and len(items) > 5:
                    echec(ou + ' : compréhension globale de plus de 5 questions')
                _qcm(ou, items, A)
                if T == 'vf' or A.get('vf'):
                    _corrections(ou, items, A)
            if T == 'atelier':
                if A.get('etapes'):
                    if len(A['etapes']) < 2 or not any(e['type'] in ('oral', 'repondre') for e in A['etapes']):
                        echec(ou + ' : « Appliquer » demande plusieurs étapes, dont une à l’oral')
                else:
                    _qcm(ou + '.appl', A['appl'], A)
                if sum(len(e['items']) for e in A['etapes']) < 20 if A.get('etapes') else len(A['appl']) < 10:
                    echec(ou + ' : moins de 10 items à appliquer')
                for q in A['ded']:
                    if q.get('type') != 'ranger':
                        _qcm(ou + '.ded', [dict(q, why=q['rep'])], A, rang=False)
                for o in A['obs']:
                    zh(re.sub(r'\[[bo]:([^\]]+)\]', r'\1', o['hz']), o['py'], ou + ' obs')
                for c in A['fiche']['cartes']:
                    for e in c.get('ex', []):
                        zh(e['hz'], e['py'], ou + ' fiche')
                    if c.get('anim'):
                        for h, p, r in c['anim']['toks']:
                            zh(h, p, ou + ' anim')
            if T == 'fiche':
                n = sum(len(c['lignes']) for c in A['cartes'])
                if n < 10:
                    echec('%s : %d lignes (au moins 10)' % (ou, n))
                rangs = []
                for c in A['cartes']:
                    for l in c['lignes']:
                        rangs.append(l['a'])
                        if not l.get('why'):
                            echec(ou + ' : ligne sans explication ' + l['lab'])
                        a, b = _longueurs(l['o'])
                        if b > 3 * a + 4:
                            avis('%s : réponses de longueurs inégales (%s)' % (ou, ' / '.join(l['o'])))
                if len(set(rangs)) < 3:
                    echec(ou + ' : la bonne réponse ne change pas assez de rang')
            if T == 'relier':
                n = sum(len(g) for g in A['groupes'])
                if n < 10:
                    echec('%s : %d mots (au moins 10)' % (ou, n))
                for g in A['groupes']:
                    for m in g:
                        zh(m['hz'], m['py'], ou)
            if T == 'ordre':
                if len(items) < plancher(10):
                    echec('%s : %d items (au moins %d)' % (ou, len(items), plancher(10)))
                for it in items:
                    if it.get('base') and it['base'][1]:
                        zh(it['base'][0], it['base'][1], ou + ' départ')
                    phr = ''.join(t[0] for t in it['toks'])
                    for h, p in it['toks'] + it.get('extra', []):
                        zh(h, p, ou + ' étiquette')
                    if len(it.get('extra', [])) < 2:
                        echec(ou + ' : moins de 2 étiquettes en trop pour ' + phr)
                    if not it.get('why'):
                        echec(ou + ' : sans explication ' + phr)
            if T == 'dictee':
                if len(items) < 10:
                    echec('%s : %d items (au moins 10)' % (ou, len(items)))
                for it in items:
                    zh(it['hz'], it['py'], ou)
            if T == 'reperer':
                for x in A['lignes']:
                    if x.get('segs'):
                        l = P['doc']['lignes'][x['n'] - 1]
                        if ''.join(s['t'] for s in x['segs']).replace(' ', '') != l['hz'].replace(' ', ''):
                            echec('%s : les morceaux de la ligne %d ne refont pas la réplique' % (ou, x['n']))
            if T in ('oral', 'repondre'):
                if len(items) < (5 if T == 'oral' or A.get('_sub') else NB_MIN['repondre']):
                    echec('%s : %d items, trop peu' % (ou, len(items)))
                for it in items:
                    zh(it['hz'], it['py'], ou)
                    for a in it.get('attend', []):
                        if a['cat'] not in lec['cats']:
                            echec(ou + ' : catégorie inconnue ' + a['cat'])
            if T == 'ecrit':
                if len(items) < plancher(NB_MIN['ecrit']):
                    echec('%s : %d phrases (au moins %d)' % (ou, len(items), plancher(NB_MIN['ecrit'])))
                for it in items:
                    if it.get('base'):
                        zh(it['base'][0], it['base'][1], ou + ' départ')
                    if it.get('ok'):
                        if it['exemple'] not in it['ok']:
                            echec(ou + ' : exemple absent des réponses acceptées ' + it['exemple'])
                        if not it.get('why'):
                            echec(ou + ' : sans explication ' + it['avant'])
                        if it.get('py'):
                            zh(it['avant'] + it['exemple'] + it['apres'], it['py'], ou)
                        continue
                    if it['cat'] not in lec['cats']:
                        echec(ou + ' : catégorie inconnue ' + it['cat'])
            if T == 'tache':
                zh(A['message']['hz'], A['message']['py'], ou)
            if T == 'conv':
                zh(A['ouverture']['hz'], A['ouverture']['py'], ou)
            if T in ('qcm', 'vf', 'choisir'):
                for it in items:
                    if it.get('hz') and not it.get('py'):
                        echec(ou + ' : phrase sans pinyin ' + it['hz'])
            if T in ('oral', 'oral_libre', 'repondre'):
                for it in items:
                    for a in it.get('attend', []):
                        if a['cat'] not in lec['cats']:
                            echec(ou + ' : catégorie inconnue ' + a['cat'])
    # Images générées (outils/images/images.py) : description française, prompt anglais, traits vérifiables
    ids_img = set()
    for im in lec.get('images', []):
        for k in ('id', 'desc', 'prompt'):
            if not im.get(k):
                echec('image sans ' + k + ' : ' + str(im.get('id')))
        if im.get('id') in ids_img:
            echec('image en double : ' + im['id'])
        ids_img.add(im.get('id'))
        if not re.match(r'^[a-z0-9-]+$', im.get('id', '')):
            echec('identifiant d’image : lettres minuscules, chiffres et tirets seulement : ' + str(im.get('id')))
        if re.search('[一-鿿]', im.get('prompt', '')):
            echec('prompt d’image en anglais, sans caractères chinois : ' + im['id'])
        for v in im.get('verif', []):
            if not v.get('qen', '').endswith('?') or 'oui' not in v:
                echec('vérification d’image mal formée : ' + im['id'])
    # Révélation : aucun mot-clé de la réponse de la question 1 dans le titre,
    # l’écran d’introduction ou les noms affichés avant elle.
    for P in lec['parties']:
        g = next((A for A in P['acts'] if A.get('globale')), None)
        intro = next((A for A in P['acts'] if A['type'] == 'intro'), None)
        if not g:
            continue
        cles = g['items'][0].get('cles', [])
        visibles = [P['titre'], P.get('desc', '')]
        if intro:
            visibles += [intro.get('entendre', ''), intro.get('sert', '')] + intro.get('questions', [])
        for p in (P.get('doc') or {}).get('perso', []):
            if p.get('cache'):
                visibles += [p.get('cache_hz', ''), p.get('cache_desc', ''), p.get('cache_fr', '')]
            else:
                visibles += [p['hz'], p['nom'], p['desc']]
        txt = ' '.join(visibles).lower()
        for c in cles:
            if c.lower() in txt:
                echec('%s : « %s » (réponse de la question 1) visible avant la question' % (P['id'], c))
    # Temps
    for P in lec['parties']:
        for A in P['acts']:
            if not isinstance(A.get('min'), (int, float)):
                echec(A['id'] + ' : temps estimé manquant')
    typo(lec)

def _qcm(ou, items, A, rang=True):
    rangs = []
    for k, it in enumerate(items):
        o = it['o']
        if not (0 <= it['a'] < len(o)):
            echec('%s item %d : bonne réponse hors liste' % (ou, k + 1))
        if not it.get('why'):
            echec('%s item %d : sans explication' % (ou, k + 1))
        if A['type'] != 'vf' and not A.get('vf'):
            if len(o) < 3:
                echec('%s item %d : moins de 3 réponses' % (ou, k + 1))
            a, b = _longueurs(o)
            if b > a * 1.34 + 3 and not it.get('zh'):
                avis('%s item %d : distracteurs de longueur inégale (%d à %d signes) : %s' % (ou, k + 1, a, b, ' / '.join(o)))
        if it.get('hz') and it.get('py'):
            zh(it['hz'], it['py'], ou)
        if it.get('zh'):
            for x in o:
                if re.search('[一-鿿]', x) and it.get('pys'):
                    pass
        rangs.append(it['a'])
    if rang and len(items) >= 4 and len(set(rangs)) < 2:
        echec(ou + ' : la bonne réponse est toujours au même rang')
    if rang and len(items) >= 5:
        for i in range(len(rangs) - 3):
            if len(set(rangs[i:i + 4])) == 1:
                echec(ou + ' : quatre fois de suite la même place pour la bonne réponse')

def _corrections(ou, items, A):
    """Vrai / faux avec correction (11 décembre 2026) : toute affirmation fausse
    (ou phrase fautive) a trois corrections plausibles, de longueur comparable,
    la bonne à des rangs variés ; une affirmation vraie n’en a pas."""
    rangs = []
    for k, it in enumerate(items):
        lieu = '%s item %d' % (ou, k + 1)
        C = it.get('corr')
        if it['a'] == 0:
            if C:
                echec(lieu + ' : affirmation vraie avec des corrections')
            continue
        if not C:
            echec(lieu + ' : affirmation fausse sans les trois corrections')
            continue
        o = C.get('o') or []
        if len(o) != 3:
            echec(lieu + ' : il faut exactement trois corrections')
            continue
        if not (0 <= C.get('a', -1) < 3):
            echec(lieu + ' : bonne correction hors liste')
            continue
        if len(set(o)) < 3:
            echec(lieu + ' : deux corrections identiques')
        nu = lambda s: re.sub(r'[\s。，、！？.,!?«»  ]', '', s)
        for x in o:
            if nu(x) == nu(it.get('hz') or it['q']):
                echec(lieu + ' : une correction reprend la phrase telle quelle : ' + x)
        a, b = _longueurs(o)
        if b > a * 1.34 + 3:
            echec('%s : corrections de longueur inégale (%d à %d signes) : %s' % (lieu, a, b, ' / '.join(o)))
        if C.get('py'):
            if len(C['py']) != 3:
                echec(lieu + ' : pinyin des corrections incomplet')
            else:
                for x, y in zip(o, C['py']):
                    zh(x, y, lieu + ' correction')
        elif any(re.search('[一-鿿]', x) for x in o) and A.get('vf'):
            echec(lieu + ' : correction en chinois sans pinyin')
        rangs.append(C['a'])
    if len(rangs) >= 3 and len(set(rangs)) < 2:
        echec(ou + ' : la bonne correction est toujours au même rang')
    if len(rangs) >= 4 and len(set(rangs)) < 3:
        avis(ou + ' : la bonne correction n’occupe pas les trois rangs')
    for i in range(len(rangs) - 2):
        if len(set(rangs[i:i + 3])) == 1:
            echec(ou + ' : trois fois de suite le même rang pour la bonne correction')

# --- Émission ------------------------------------------------------------
def versement(lec):
    """Mots de la leçon (règle du 11 décembre 2026) : tout mot absent de WORDS
    doit être glosé dans le lexique ; chaque partie débloque tous ses mots."""
    sys.argv = sys.argv[:1]
    import mots as M
    for x in lec.get('lexique', []):
        zh(x['hz'], x['py'], 'lexique')
        if x.get('ex'):
            zh(x['ex']['hz'], x['ex']['py'], 'lexique, exemple de ' + x['hz'])
            if x['hz'] not in x['ex']['hz']:
                echec('lexique : l’exemple de %s ne contient pas le mot' % x['hz'])
    manque, relire, lx = M.lecon_manque(lec)
    for (hz, py), o in manque:
        echec('mot absent de Vocabulaire et du lexique : %s %s (%s) — le gloser dans LEXIQUE ou le mettre dans NOMS' % (hz, py, ', '.join(sorted(o['parties']))))
    for r in relire:
        echec('à relire : ' + ' '.join(r))
    for x in lec.get('lexique', []):
        k = next((k for k in lx if k[0] == x['hz']), None)
        if not k:
            echec('lexique : %s n’apparaît pas dans la leçon' % x['hz'])
        elif not x.get('ex') and not any(len(e['hz']) >= 4 for e in lx[k]['ex']):
            echec('lexique : %s n’a pas de phrase d’exemple dans la leçon, donner « ex »' % x['hz'])
    for P in lec['parties']:
        o = P.setdefault('ouvre', {})
        o['mots'] = list(dict.fromkeys(o.get('mots', []) + [hz for (hz, py), v in lx.items() if P['id'] in v['parties']]))
    return M

def emettre(lec, resume):
    verifier(lec)
    M = versement(lec)
    ecarts = G.rapport_lectures(exceptions=lec.get('lectures_ok', ()))
    for e in ecarts:
        avis('lecture à relire : ' + e)
    out = os.path.join(RACINE, 'lecons', lec['id'] + '.js')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    js = ('/* ' + lec['id'] + '.js — produit par outils/lecons/' + lec['source'] +
          ', ne pas modifier à la main. */\nwindow.LECONS=window.LECONS||{};\nLECONS[' +
          json.dumps(lec['id']) + ']=' + json.dumps(lec, ensure_ascii=False, separators=(',', ':')) + ';\n')
    rs = os.path.join(RACINE, 'outils', 'lecons', 'resumes', lec['id'] + '.json')
    os.makedirs(os.path.dirname(rs), exist_ok=True)
    print('Avis (%d) :' % len(AVIS))
    for a in AVIS:
        print('  · ' + a)
    print('Échecs (%d) :' % len(ECHECS))
    for e in ECHECS:
        print('  ✗ ' + e)
    if ECHECS:
        print('Rien n’est écrit : zéro échec exigé.')
        sys.exit(1)
    open(out, 'w', encoding='utf-8').write(js)
    json.dump(resume, open(rs, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('Écrit : lecons/%s.js (%d octets) et le résumé.' % (lec['id'], len(js.encode())))
    # Versement automatique dans Vocabulaire (WORDS) et Caractères (CHARS)
    neufs = M.poser_lecon(lec)
    if neufs:
        import subprocess
        r = subprocess.run([sys.executable, os.path.join(RACINE, 'outils', 'chars.py'), '--poser'] + neufs)
        if r.returncode:
            print('✗ Caractères nouveaux non versés : compléter outils/chars-gloses.json, puis relancer.')
            sys.exit(1)
    print('Vocabulaire et Caractères à jour.')

def resume_de(lec, extra):
    """Ce que le Parcours et « Voir le plan » affichent sans charger la leçon."""
    parts = []
    for P in lec['parties']:
        acts = [{'id': A['id'], 'nom': A['nom'], 'court': A.get('court_nom', ''), 'sous': A['sous'],
                 'min': A['min'], 'num': 0 if A['type'] in ('intro',) else 1} for A in P['acts']]
        parts.append({'id': P['id'], 'titre': P['titre'], 'meta': P['meta'], 'desc': P['desc'], 'acts': acts})
    r = {'id': lec['id'], 'titre': lec['titre'], 'hsk': lec['hsk'], 'etape': lec['etape'],
         'duree': sum(a['min'] for p in parts for a in p['acts']), 'parties': parts}
    r.update(extra)
    return r
