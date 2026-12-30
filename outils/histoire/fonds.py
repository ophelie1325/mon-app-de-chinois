# -*- coding: utf-8 -*-
"""Fonds de carte partagés : « plaine » (Chine du Nord et du Yangtze) « asie » (tout l’espace des Qing) et « ouest » (de Xi’an à la Bactriane)."""
import json, os
from hist_lib import RACINE
_l = lambda n: json.load(open(os.path.join(RACINE, 'outils/histoire/cartes', n), encoding='utf-8'))
PL, AS = _l('plaine.json'), _l('qing.json')['A']
EM = _l('empires.json'); PL['pts'].update(EM['pP'])
DY = _l('dynasties.json'); DA, DO = DY['dA'], DY['dO']; PL['pts'] = {**DY['dP'], **PL['pts']}; EM.update({k: DY[k] for k in ('tang', 'song', 'yuan')})
MG = _l('ming.json'); PL['pts'].update({k: v for k, v in MG['pP'].items() if k not in PL['pts']})   # Ming : océan, Pacifique, canal, Muraille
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
def ouest(t, villes, n='', noms=()):
    O = EM['ouest']
    return {'type': 'carte', 't': t, 'img': 'img/histoire/ouest.webp', 'vb': O['vb'], 'cote': O['land'], 'eau': O['riv'], 'noms': [list(x) for x in noms], 'villes': villes, 'aide': 'Les lieux entourés se touchent.', 'n': (n + ' ' + NE).strip()}
def fond_ming(cle, t, villes, n='', noms=()):
    """« ocean » : de l’Afrique à la Chine. « argent » : le Pacifique. Avec leur route, schématique."""
    O = MG[cle]
    return {'type': 'carte', 't': t, 'img': 'img/histoire/' + {'ocean': 'zheng-he.webp', 'argent': 'route-argent.webp'}[cle], 'vb': O['vb'], 'cote': O['land'], 'eau': O['riv'], 'route': O['route'], 'noms': [list(x) for x in noms], 'villes': villes, 'aide': 'Les lieux entourés se touchent.', 'n': (n + ' ' + NE).strip()}
def glisse(fond, cle, leg, ans=None, **plus):
    """Change un fond en carte qui glisse, avec les contours de empires.json (Cliopatria)."""
    f = dict(fond, type='glisse', ans=ans or list(EM[cle]), tr=list(EM[cle].values()), leg=leg, **plus)
    f['n'] = f['n'].replace(NE, 'Données : Cliopatria (Bennett et al., 2025, CC BY 4.0), simplifiées. ' + NE)
    f['lien'] = ['Cliopatria', 'https://github.com/Seshat-Global-History-Databank/cliopatria', 'Licence CC BY 4.0', 'https://creativecommons.org/licenses/by/4.0/']
    return f
def habiller(M, comp, fil):
    """Composants des fiches de caractère et filigrane de chaque écran."""
    for P in M.parties:
        for e in P['ecrans']:
            e['fil'] = fil[e['id']]
            for b in e['blocs']:
                if b['k'] == 'car': b['comp'] = comp[b['c']]

CC0 = ('domaine public (CC0)', 'https://creativecommons.org/publicdomain/zero/1.0/deed.fr')
BYSA = ('CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/deed.fr')
BYSA3 = ('CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0/deed.fr')
BY3 = ('CC BY 3.0', 'https://creativecommons.org/licenses/by/3.0/deed.fr')
BYSA2 = ('CC BY-SA 2.0', 'https://creativecommons.org/licenses/by-sa/2.0/deed.fr')
BYSA25 = ('CC BY-SA 2.5', 'https://creativecommons.org/licenses/by-sa/2.5/deed.fr')
BY2 = ('CC BY 2.0', 'https://creativecommons.org/licenses/by/2.0/deed.fr')
BY4 = ('CC BY 4.0', 'https://creativecommons.org/licenses/by/4.0/deed.fr')
BYSA3DE = ('CC BY-SA 3.0 DE', 'https://creativecommons.org/licenses/by-sa/3.0/de/deed.fr')
DP = ('domaine public', '')
def commons(auteur, coupe=False): return ('Photo ' + auteur + ', ' if auteur else '') + 'Wikimedia Commons' + (' (recadrée)' if coupe else '')
def oeuvre(fichier, alt, legende, credit, lien, licence=CC0):
    from PIL import Image
    w, h = Image.open(os.path.join(RACINE, 'img/histoire/oeuvres', fichier + '.webp')).size
    return [fichier, w, h, alt, legende, credit, lien, *licence]
def photo(t, *oe): return {'type': 'photo', 't': t, 'l': list(oe)}
WM = 'https://commons.wikimedia.org/wiki/File:'

# République et révolution (1911-1978) : lieux et tracés schématiques, voir cartes/republique.py.
RP = _l('republique.json'); PL['pts'].update({k: v for k, v in RP['pP'].items() if k not in PL['pts']})
def lieua(cle, nom, dx, dy, a='start', hz=None, txt=None, genre=None):
    """Un point du fond « asie »."""
    return [*RP['pA'][cle], nom, dx, dy, a] + ([hz, txt] + ([genre] if genre else []) if hz else [])

# La Chine d’aujourd’hui (depuis 1978) : voir cartes/aujourdhui.py.
AJ = _l('aujourdhui.json'); PL['pts'].update({k: v for k, v in AJ['pP'].items() if k not in PL['pts']}); RP['pA'].update({k: v for k, v in AJ['pA'].items() if k not in RP['pA']})
BYSA3NL = ('CC BY-SA 3.0 NL', 'https://creativecommons.org/licenses/by-sa/3.0/nl/deed.nl')
def fond_aj(cle, t, villes, n='', noms=()):
    """« delta » : la côte du Guangdong. « nordest ». « mer » : la mer de Chine méridionale, sans aucune limite en mer."""
    O = AJ[cle]
    return {'type': 'carte', 't': t, 'img': 'img/histoire/' + {'delta': 'delta.webp', 'nordest': 'nord-est.webp', 'mer': 'mer-du-sud.webp'}[cle], 'vb': O['vb'], 'cote': O['land'], 'eau': '', 'noms': [list(x) for x in noms], 'villes': villes, 'aide': 'Les lieux entourés se touchent.', 'n': (n + ' ' + NE.replace(', côtes et fleuves', ' et côtes')).strip()}
def lieuj(fond, cle, nom, dx, dy, a='start', hz=None, txt=None):
    """Un point des fonds « delta », « nordest » et « mer »."""
    return [*AJ[fond]['pts'][cle], nom, dx, dy, a] + ([hz, txt] if hz else [])

# Modules de Société (Religions, Femmes) : lieux seulement, voir cartes/societe.py.
SO = _l('societe.json'); PL['pts'].update({k: v for k, v in SO['pP'].items() if k not in PL['pts']}); RP['pA'].update({k: v for k, v in SO['pA'].items() if k not in RP['pA']})
