# -*- coding: utf-8 -*-
"""Fonds de carte partagés : « plaine » (Chine du Nord et du Yangtze) et « asie » (tout l’espace des Qing)."""
import json, os
from hist_lib import RACINE
_l = lambda n: json.load(open(os.path.join(RACINE, 'outils/histoire/cartes', n), encoding='utf-8'))
PL, AS = _l('plaine.json'), _l('qing.json')['A']
NE = 'Relief, côtes et fleuves : Natural Earth.'
FLEUVES = [['e', 166, 58, 'Fleuve Jaune'], ['e', 236, 226, 'Yangtze']]
def lieu(cle, nom, dx, dy, a='start', hz=None, txt=None, genre=None):
    """Un point du fond « plaine ». hz et txt : seulement si le cours parle du lieu sur cet écran."""
    return [*PL['pts'][cle], nom, dx, dy, a] + ([hz, txt] + ([genre] if genre else []) if hz else [None, None, genre] if genre else [])
def plaine(t, villes, n='', noms=(), fleuves=True, ligne=False):
    f = {'type': 'carte', 't': t, 'img': 'img/histoire/plaine.webp', 'vb': PL['vb'], 'cote': PL['land'], 'eau': PL['riv'], 'noms': (FLEUVES if fleuves else []) + [list(x) for x in noms], 'villes': villes, 'aide': 'Les lieux entourés se touchent.', 'n': (n + ' ' + NE).strip()}
    if ligne: f['trait'] = PL['ligne']
    return f
def asie(t, villes, n='', noms=()):
    return {'type': 'carte', 't': t, 'img': 'img/histoire/qing-etendue.webp', 'vb': '0 0 358 290', 'cote': AS['land'], 'eau': AS['riv'], 'noms': [list(x) for x in noms], 'villes': villes, 'aide': 'Les lieux entourés se touchent.', 'n': (n + ' ' + NE).strip()}
def habiller(M, comp, fil):
    """Composants des fiches de caractère et filigrane de chaque écran."""
    for P in M.parties:
        for e in P['ecrans']:
            e['fil'] = fil[e['id']]
            for b in e['blocs']:
                if b['k'] == 'car': b['comp'] = comp[b['c']]

CC0 = ('domaine public (CC0)', 'https://creativecommons.org/publicdomain/zero/1.0/deed.fr')
def oeuvre(fichier, alt, legende, credit, lien, licence=CC0):
    from PIL import Image
    w, h = Image.open(os.path.join(RACINE, 'img/histoire/oeuvres', fichier + '.webp')).size
    return [fichier, w, h, alt, legende, credit, lien, *licence]
def photo(t, *oe): return {'type': 'photo', 't': t, 'l': list(oe)}
WM = 'https://commons.wikimedia.org/wiki/File:'
