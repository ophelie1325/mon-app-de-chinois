# -*- coding: utf-8 -*-
"""aides.py — petits constructeurs communs aux scripts de leçon (depuis la leçon 2)."""

def Q(q, o, a, why, hint='', **k):
    d = {'q': q, 'o': o, 'a': a, 'why': why, 'hint': hint}
    d.update(k)
    return d

def VF(phrase, vrai, why, hint='', corr=None):
    """corr = (trois corrections, rang de la bonne) pour une affirmation fausse."""
    d = {'q': phrase, 'o': ['Vrai', 'Faux'], 'a': 0 if vrai else 1, 'why': why, 'hint': hint}
    if corr:
        d['corr'] = {'o': corr[0], 'a': corr[1]}
    return d

def CH(hz, py, why, hint, corr=None):
    """Chasse aux erreurs ; corr = ([(hz, py) × 3], rang de la bonne) si la phrase est fautive."""
    d = {'q': 'Cette phrase est-elle correcte ?', 'o': ['Correcte', 'Fautive'], 'a': 1 if corr else 0, 'why': why, 'hint': hint, 'hz': hz, 'py': py}
    if corr:
        d['corr'] = {'o': [x[0] for x in corr[0]], 'py': [x[1] for x in corr[0]], 'a': corr[1]}
    return d

def toks(txt):
    """« 我/wǒ 是/shì 上个月/shàng_ge_yuè » → étiquettes [[caractères, pinyin]]."""
    out = []
    for t in txt.split():
        h, p = t.split('/')
        out.append([h, p.replace('_', ' ')])
    return out

def ET(fr, t, extra, why, hint, alt=None, base=None, sur=None):
    d = {'fr': fr, 'toks': toks(t), 'extra': toks(extra), 'why': why, 'hint': hint}
    if alt: d['alt'] = alt
    if base: d['base'] = list(base)
    if sur: d['sur'] = sur
    return d

def SEGS(n, txt):
    """« morceau|cle / morceau| / morceau|cle! » : le point d’exclamation marque l’exemple."""
    segs = []
    for x in txt.split(' / '):
        t, k = x.rsplit('|', 1)
        s = {'t': t, 'k': k.rstrip('!') or None}
        if k.endswith('!'): s['ex'] = 1
        segs.append(s)
    return {'n': n, 'segs': segs}

def PH(fr, avant, apres, cat, exemple, attendu, why, hint, **k):
    return dict({'fr': fr, 'avant': avant, 'apres': apres, 'cat': cat, 'exemple': exemple, 'attendu': attendu, 'why': why, 'hint': hint}, **k)

def PF(fr, avant, apres, ok, why, hint, py=None, base=None):
    """Phrase à compléter, réponses fermées (le code tranche)."""
    d = {'fr': fr, 'avant': avant, 'apres': apres, 'ok': ok, 'exemple': ok[0], 'why': why, 'hint': hint}
    if py: d['py'] = py
    if base: d['base'] = list(base)
    return d

def OQ(hz, py, fr, attendu, attend=None, struct=None, ex='', **k):
    return dict({'hz': hz, 'py': py, 'fr': fr, 'attendu': attendu, 'ex': ex,
                 'attend': [{'cat': c, 'lab': l} for c, l in (attend or [])],
                 'struct': [{'re': r, 'lab': l} for r, l in (struct or [])]}, **k)

def OBS(qui, hz, py, fr):
    return {'qui': qui, 'hz': hz, 'py': py, 'fr': fr}

def M(hz, py, fr):
    return {'hz': hz, 'py': py, 'fr': fr}

def LG(lab, o, a, why):
    return {'lab': lab, 'o': o, 'a': a, 'why': why}

def DI(hz, py, fr, why):
    return {'hz': hz, 'py': py, 'fr': fr, 'why': why}

def X(hz, py, fr, nat, cl=(), ex=None, th=()):
    d = {'hz': hz, 'py': py, 'fr': fr, 'nat': [nat] if isinstance(nat, str) else list(nat), 'cl': list(cl), 'th': list(th)}
    if ex:
        d['ex'] = {'hz': ex[0], 'py': ex[1], 'fr': ex[2]}
    return d

def PE(i, hz, av, nom, desc, coul, fond, **k):
    return dict({'id': i, 'hz': hz, 'av': av, 'nom': nom, 'desc': desc, 'coul': coul, 'fond': fond, 'fonce': coul, 'bord': '#E2D6C4'}, **k)

def anim(txt, roles, say):
    t = toks(txt)
    assert len(t) == len(roles.split()) and len(say) == 5, txt
    return {'toks': [x + [r] for x, r in zip(t, roles.split())], 'say': say}

def CARTE(nom, sur, titre, fil, html, an=None, ex=None, piege=None):
    d = {'nom': nom, 'sur': sur, 'titre': titre, 'fil': fil, 'html': html}
    if an: d['anim'] = an
    if ex: d['ex'] = ex
    if piege: d['piege'] = piege
    return d

# --- Images : même style partout ------------------------------------------
STYLE_IMG = ('Contemporary Chinese manhua illustration, sober and adult, clean inked line art, flat muted colors, simplified background, '
             'no text, no letters, no writing.')

def IM(i, desc, prompt, *verif):
    """verif : « Question en anglais ?|oui » ou « …?|non »."""
    v = []
    for x in verif:
        q, r = x.rsplit('|', 1)
        v.append({'qen': q, 'oui': r == 'oui'})
    return {'id': i, 'desc': desc, 'prompt': STYLE_IMG + ' ' + prompt, 'verif': v}

# --- Consignes communes ---------------------------------------------------
C_GLOB = ['Écoutez <b>toute</b> la conversation une première fois, sans vous arrêter, pour comprendre la situation. Le texte reste caché : on comprend à l’oreille.',
          'Lisez la question, puis <b>touchez la réponse</b> qui vous semble juste. Elle s’entoure de rouge.',
          'Touchez <b>Vérifier</b>. Si c’est faux, réécoutez puis changez votre réponse.',
          'Réécoutez autant que vous voulez : l’audio <b>continue</b> quand vous passez à la question suivante.']
C_GLOBL = ['Lisez le document <b>en entier</b> une première fois, sans chercher chaque mot.',
           'Lisez la question, puis touchez la réponse qui vous semble juste.',
           'Touchez <b>Vérifier</b>. Si c’est faux, relisez le passage indiqué, puis changez votre réponse.']
C_VF = ['Écoutez de nouveau la conversation, en entier ou par passages.',
        'Lisez chaque phrase : est-elle <b>vraie</b> ou <b>fausse</b> d’après ce que vous entendez ?',
        'Si elle est <b>fausse</b>, choisissez ensuite parmi trois propositions ce qu’il faut dire à la place.',
        'Touchez votre réponse, puis <b>Vérifier</b>. L’explication cite la réplique qui donne la réponse.']
C_VFL = ['Relisez le document autant que vous voulez : il reste affiché.',
         'Lisez chaque phrase : est-elle <b>vraie</b> ou <b>fausse</b> d’après le document ?',
         'Si elle est <b>fausse</b>, choisissez ensuite parmi trois propositions ce qu’il faut dire à la place.',
         'Touchez votre réponse, puis <b>Vérifier</b>. L’explication cite la phrase qui donne la réponse.']
C_LIGNES = 'Touchez une ligne vide : <b>trois réponses</b> s’ouvrent juste en dessous.'
C_FICHE = 'Quand toutes les lignes sont remplies, touchez <b>Vérifier</b>.'
C_ATEL = ['Voici <b>les phrases que vous venez de surligner</b>. Les morceaux en bleu sont construits de la même façon.',
          'Écoutez-les (bouton rouge) et regardez ce qui revient à chaque fois.',
          'Répondez ensuite aux petites questions, <b>une par une</b>. Chaque réponse ouvre la question suivante.',
          'À la fin, vous complétez vous-même la règle, avant de voir la fiche.']
C_ORDRE = ['Lisez la phrase en français. Vous allez l’écrire en chinois avec les étiquettes du bas.',
           'Touchez les étiquettes <b>dans l’ordre de la phrase</b> : chacune monte dans la ligne du haut. Pour en retirer une, touchez-la dans la ligne du haut.',
           'Attention : <b>plusieurs étiquettes sont en trop</b>. Quand la phrase vous semble juste, touchez <b>Vérifier</b>.']
C_RELIER = ['Chaque mot a <b>trois faces</b> : ses caractères, sa prononciation (pinyin) et son sens. Ici, elles sont mélangées dans trois colonnes.',
            'Pour relier, touchez un mot, puis son pinyin : <b>un trait</b> les relie. Touchez ensuite ce pinyin, puis le sens qui va avec.',
            'Regardez bien les tons. Touchez un mot pour l’entendre.',
            'Pour défaire un trait, touchez de nouveau ses deux bouts. Quand chaque mot est relié jusqu’au sens, touchez <b>Vérifier</b>.']
C_DICTEE = ['Touchez le bouton rouge pour entendre un mot de la leçon. Réécoutez autant que vous voulez.',
            'Écrivez-le <b>en caractères</b> dans la case, avec le clavier chinois de votre téléphone (tapez le pinyin, puis choisissez le bon caractère dans la liste).',
            'Touchez <b>Vérifier</b>. Si un caractère est faux, il est souligné en rouge : vous pouvez le corriger.']
C_CHASSE = ['Lisez chaque phrase (touchez le haut-parleur pour l’entendre) : est-elle <b>correcte</b> ou <b>fautive</b> ?',
            'Si elle est <b>fautive</b>, choisissez ensuite parmi trois propositions la phrase corrigée.',
            'Touchez votre réponse, puis <b>Vérifier</b>. L’explication dit ce qui ne va pas et comment corriger.']
C_VU = 'Vous voyez ce que la machine a compris. Si ce n’est pas ce que vous avez dit, réessayez en articulant un peu plus.'
C_TAPER = ['Lisez la phrase de départ, puis complétez celle du bas : tapez <b>les mots qui manquent</b> avec le clavier chinois.',
           'Touchez <b>Vérifier</b>. En cas d’erreur, un indice s’affiche et vous pouvez corriger.']
C_FORME = ['Lisez la phrase française, puis choisissez <b>la seule phrase chinoise correcte</b>.', 'Les deux autres sont des erreurs fréquentes chez les francophones. Touchez <b>Vérifier</b>.']
