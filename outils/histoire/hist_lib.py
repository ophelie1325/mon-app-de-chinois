# -*- coding: utf-8 -*-
"""hist_lib.py — fabrique un module d’Histoire ou de Société.

Le texte validé (outils/histoire/textes/*.md) n’est jamais recopié à la
main : il est lu, découpé en blocs, et ses mots chinois sont reliés à un
lexique (pinyin, sens). Tout écart bloque l’émission."""
import json, re, os, sys, unicodedata
RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HAN = r'\u3400-\u9fff'
PY = r"A-Za-zÀ-ÿĀ-ǿǍ-ǜ’\- "
echecs = []
def ko(m): echecs.append(m)

# Titres d’encadrés -> type. Le type fixe la couleur, partout la même.
ENC = {'Un débat chinois.': 'debat', 'Comment le raconter ?': 'debat', 'Des Chinois en débattent.': 'debat',
       'Le mot juste.': 'juste', 'Combien de morts ?': 'sait', 'À retenir pour la suite du cours.': 'retenir',
       'Un débat chinois de deux mille ans.': 'debat', 'Un État ?': 'debat', 'Une histoire de mot.': 'juste', 'Nous et les autres.': 'juste',
       'Un réflexe à garder.': 'retenir', 'Et l’écriture ?': 'sait',
       'Fallait-il tout cela ?': 'debat', 'Le mot « Han ».': 'juste', 'La langue des Xiongnu ?': 'sait',
       'Fallait-il ce canal ?': 'debat', 'Et le papier ?': 'retenir', '« L’âge d’or » ?': 'debat',
       'Honte ou bonne affaire ?': 'debat', 'Un grand débat politique.': 'debat', '« Révolution » ?': 'debat', 'Qui raconte ?': 'debat', 'Une question d’aujourd’hui.': 'debat',
       'Une dynastie « faible » ?': 'debat', 'Attention aux raccourcis.': 'retenir', 'Une leçon plus utile.': 'retenir',
       'Pourquoi Pékin ?': 'retenir', 'Mais attention au mot « système ».': 'juste', 'Les lettrés, « neuvièmes » ?': 'debat', '« Paix mongole » ?': 'juste', 'Le Tibet.': 'debat',
       'Une expression à la mode.': 'juste', 'Que faire des voisins ?': 'debat', 'Le mot.': 'juste', 'Paisible ?': 'debat', 'Deux regards.': 'debat', 'Le climat n’a pas renversé les Ming tout seul.': 'retenir',
       'Un désordre fertile.': 'retenir', 'Un regard à corriger.': 'retenir', 'Qui a résisté ?': 'debat', 'Deux noms, deux lectures.': 'juste', 'À retenir.': 'retenir', 'Un piège à éviter.': 'retenir',
       '« Il est glorieux de s’enrichir » ?': 'juste', 'Se juger soi-même.': 'debat', 'Que voulaient-ils ?': 'debat', 'Un « pacte » ?': 'debat', 'Les questions restent ouvertes.': 'debat', 'Pour comprendre une conversation.': 'retenir',
       'Assainir ou écarter des rivaux ?': 'debat', 'Discuter.': 'debat', 'Un « piège de la dette » ?': 'debat', 'Comment en parle-t-on ?': 'retenir',
       'Ce qu’il faut savoir.': 'retenir', 'Ce que disent des critiques, en Chine même.': 'debat', 'Et les Chinois ?': 'debat', 'Une ville divisée.': 'debat', 'Trois voix.': 'debat',
       'Ce qui est établi.': 'retenir', 'Ce qui est disputé.': 'sait', 'Ce que répond Pékin.': 'debat', 'Quelques questions utiles.': 'retenir', 'Attention au portrait unique.': 'retenir', 'Et le climat ?': 'sait', 'Une question de regard.': 'debat', 'Le nœud.': 'retenir', 'D’où vient la question ?': 'retenir',
       'Attention au raccourci.': 'retenir', 'Le mot « cadre ».': 'juste', 'Mots à manier avec soin.': 'juste', 'Ce que dit le Parti.': 'debat', 'Ce que disent d’autres.': 'debat', 'Un modèle ?': 'debat', 'Est-ce la simplification qui a appris à lire aux gens ?': 'debat', 'On peut tenir plusieurs choses ensemble.': 'retenir', 'Une dernière remarque.': 'retenir',
       'Un cas à part ?': 'retenir', 'Qui est responsable ?': 'debat', 'Le dollar est-il fini ?': 'debat', 'Ce que l’on sait.': 'retenir', 'Ce que l’on ne sait pas.': 'sait', 'Trois réflexes à garder.': 'retenir',
       'Un roi chaman ?': 'debat', 'Religion ou non ?': 'debat', '« Belle philosophie » contre « superstition » ?': 'debat', 'Pourquoi cela nous étonne-t-il ?': 'retenir', 'Selon qui l’on est, tout change.': 'prat',
       'Une comparaison, pour commencer.': 'retenir', 'Les Tang, un âge d’or ?': 'debat', 'Un mot nouveau.': 'juste', 'Comment dire « ma femme » ?': 'juste', 'Des désaccords, en Chine.': 'debat', 'Pour vos conversations.': 'retenir',
       'Ce que cela montre.': 'retenir', 'Un pouvoir faible, des idées nombreuses.': 'retenir', 'Confucius est-il la cible ?': 'debat', 'Ce que le 4 mai change.': 'retenir', 'Alors, réussite ou échec ?': 'debat', 'Est-ce la misère qui fait la révolution ?': 'debat', 'Quelle distance ?': 'debat',
       'Une défaite devenue légende.': 'retenir', 'Le classique a-t-il disparu ?': 'retenir', 'Un débat entre historiens.': 'debat', 'Et vu d’Europe ?': 'retenir',
       'La règle.': 'regle', 'La pratique.': 'prat', 'Ce qu’on ne sait pas.': 'sait',
       'Que sait-on de ces massacres ?': 'sait', 'Alors, « unification » ou « conquête » ?': 'debat', 'Attention à deux pièges.': 'retenir', 'Lequel des deux compte le plus ?': 'debat', 'L’opium est-il le seul coupable ?': 'debat',
       'Un héros et un traître ?': 'debat', 'Une guerre de civilisations, ou une guerre d’intérêts ?': 'debat', 'Un débat chinois : patriotes ou foule xénophobe ?': 'debat', 'Alors, pourquoi trente ans d’efforts n’ont-ils pas suffi ?': 'debat',
       'À retenir : il y a deux « Tibet », celui de l’administration et celui des Tibétains.': 'retenir', 'Quand s’est-on installé pour de bon ?': 'debat', 'Et la Chine, dans tout cela ?': 'debat', 'Alors, qui commandait ?': 'debat',
       'Alors, faut-il dire « serf » ?': 'debat', 'Conclusion de l’enquête.': 'retenir', 'Ce que l’on peut dire.': 'retenir', 'Des enfants ont-ils donc été sacrifiés ?': 'sait', 'Alors, indépendant ou non ?': 'debat',
       'Cet accord est-il valable ?': 'debat', 'Un même événement, deux récits.': 'debat', 'La CIA a-t-elle donc créé la révolte ?': 'debat', 'Retenez cette règle pour la suite : une ingérence prouvée n’efface pas une répression prouvée.': 'retenir',
       'L’écart entre French et Yan Hao est énorme. Pourquoi ne peut-on pas trancher ?': 'sait', 'Et donc, la culture tibétaine est-elle libre ?': 'sait', 'Ce que dit l’État.': 'regle', 'Qui a raison, alors ?': 'debat', 'Que sait-on des raisons ?': 'sait',
       'À quoi sert donc cette comparaison ?': 'retenir', 'Et pour nous, que vaut un récit d’exil ?': 'retenir', 'Alors, à qui se fier ?': 'retenir', 'Deux raccourcis à éviter.': 'retenir'}
# Encadrés qui gardent la liste qui les suit, même sans « : ».
AVEC_LISTE = {'Quand s’est-on installé pour de bon ?', 'Et la Chine, dans tout cela ?', 'Alors, qui commandait ?', 'Alors, faut-il dire « serf » ?', 'Cet accord est-il valable ?', 'Un même événement, deux récits.', 'Alors, à qui se fier ?', 'Deux raccourcis à éviter.'}

def esc(t): return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def nbsp(t):
    t = re.sub(r' ([:;?!»%])', '\u00a0\\1', t).replace('« ', '«\u00a0')
    t = re.sub(r'(\d) (\d{3})(?!\d)', '\\1\u00a0\\2', t)
    t = re.sub(r'(\d) (millions?|taels|caisses|tonnes|jours|ans|provinces|voix|morts|hectares|mètres|personnes|pièces|langues)\b', '\\1\u00a0\\2', t)
    return t.replace('av. J.-C.', 'av.\u00a0J.\u2011C.')

def insec(t): return t if t.startswith('http') else re.sub(r'(?<=\d)-(?=\d)', '\u2011', t)   # 770-476 ne se coupe pas

class Module:
    def __init__(s, id, md, lexique, montre=(), titre=None, sous=None, ordre=False, fiches=None, tableaux=None, enc=None):
        s.tableaux, s.enc = tableaux or {}, {**ENC, **(enc or {})}   # tableaux : titres, écran par écran ; enc : encadrés propres au module
        s.id, s.lex, s.montre, s.vus = id, lexique, set(montre), set(); s.ordre = ordre; s.fiches = fiches or {}   # fiches : « <u>nom</u> » dans le texte -> clé de la fiche dans data-frise.js
        t = open(os.path.join(RACINE, 'outils/histoire/textes', md), encoding='utf-8').read()
        t, _, s.src = t.partition('\n### Sources principales')
        t, _, s.num = t.partition('\n## Sources du module')   # modules de Société : sources numérotées [1], avec leur note de fiabilité
        if s.num: s.numeroter()
        t = t.split('\n---')[0]
        s.titre = re.search(r'^# Module \S+ — (.+?)(?: \((.+?)\))?$', t, re.M).groups()
        if titre: s.titre = (titre, s.titre[1])
        s.sous = sous or re.search(r'^\*(.+)\*$', t, re.M).group(1)
        s.parties = []
        for p in re.split(r'(?m)^## Partie ', t)[1:]:
            tete, _, corps = p.partition('\n')
            P = {'t': insec(nbsp(tete.split(' — ', 1)[1].strip())), 'ecrans': []}
            for e in re.split(r'(?m)^### Écran ', corps)[1:]:
                h, _, b = e.partition('\n'); num, ti = h.replace('*', '').split(' — ', 1)
                P['ecrans'].append({'id': num, 't': nbsp(ti.strip()), 'mots': len(re.findall(r"[\wÀ-ÿ’\-]+", b)), 'blocs': s.blocs(num, b.strip())})
                if s.num: s.relier(P['ecrans'][-1], re.findall(r'(?m)^Sources : (.+)$', b))
            s.parties.append(P)
        if s.num:
            vus = {x[0] for P in s.parties for e in P['ecrans'] for b in e['blocs'] for x in b.get('s', [])}
            for i in range(len(s.S)):
                if i not in vus: ko(f'source [{i + 1}] jamais citée')

    # ---- sources numérotées : « - [3] [Titre (中文)](adresse) — auteur, date. **●●● Solide** : raison. »
    NOTES = {4: 'Très solide', 3: 'Solide', 2: 'Correcte', 1: 'À prendre avec prudence'}
    def numeroter(s):
        s.S = []
        for l in s.num.strip().split('\n'):
            if not l.startswith('- ['): continue
            m = re.match(r'^- \[(\d+)\] \[(.+?)\]\((https?://\S+)\) — (.+?)\. \*\*(●+) (.+?)\*\* : (.+)$', l)
            if not m: ko('source illisible : ' + l[:90]); continue
            if int(m[1]) != len(s.S) + 1: ko(f'source [{m[1]}] hors de la suite')
            if s.NOTES.get(len(m[5])) != m[6]: ko(f'source [{m[1]}] : note « {m[5]} {m[6]} »')
            if "'" in l.replace(m[3], ''): ko(f'source [{m[1]}] : apostrophe droite')
            z = re.match(rf'^(.+?) \(([^()]*[{HAN}].*)\)$', m[2]); ti, zh = (z[1], z[2]) if z else (m[2], '')
            liens = [[nbsp(ti), m[3]]]
            def extra(x): liens.append([nbsp(x[1][0].upper() + x[1][1:]), x[2]]); return x[1]
            net = lambda x: insec(nbsp(re.sub(r'\*(.+?)\*', r'\1', re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', extra, x))))
            s.S.append([nbsp(ti), liens, {'n': int(m[1]), 'zh': zh, 'o': net(m[4][0].upper() + m[4][1:]), 'f': len(m[5]), 'r': net(m[7][0].upper() + m[7][1:])}])
    def relier(s, e, bas):
        """Chaque passage reçoit les sources dont il porte le numéro ; l’annonce d’une liste les laisse à la liste."""
        B, report, cites = e['blocs'], [], set()
        for i, b in enumerate(B):
            q = [b.get('h', ''), b.get('auj', ''), b.get('ol', ''), *b.get('li', [])]
            if b['k'] == 'fig': q = [x for L in b['f'].get('l', []) + b['f'].get('pts', []) for x in L]
            n = report + [int(x) for g in re.findall(r'class="hs-ref">(.+?)</span>', ' '.join(q)) for x in re.findall(r'\d+', g)]; report = []
            for x in n:
                if not 1 <= x <= len(s.S): ko(f"{e['id']} : source [{x}] inconnue")
            cites |= set(n)
            if b['k'] == 'p' and re.sub('<[^>]+>', '', b['h']).endswith(':') and i + 1 < len(B) and (B[i + 1]['k'] == 'ul' or B[i + 1]['k'] == 'fig'): report = n; continue
            if n: b['s'] = [[x - 1, []] for x in sorted(set(n))]
        pied = {int(x) for l in bas for x in re.findall(r'\d+', l)}
        if pied != cites: ko(f"{e['id']} : pied « Sources » {sorted(pied ^ cites)} en trop ou manquant")

    # ---- texte en ligne
    def mot(s, hz, py=None, apres='', num=''):
        hz2 = hz
        if hz2 not in s.lex: ko(f'{num} : « {hz} » absent du lexique'); return hz
        L = s.lex[hz2]
        if py:
            n = lambda x: re.sub(r'[\s’\-,?!.«»]', '', unicodedata.normalize('NFC', x)).lower()
            if n(py) != n(L[0]): ko(f'{num} : pinyin de {hz} — texte « {py} », lexique « {L[0]} »')
        s.vus.add(hz2)
        aff = f'<i class="hs-py">{nbsp(L[0])}</i>' if num[0] in s.montre and py else ''
        return f'\x01{hz2}\x02{(" " + aff) if aff else ""}{nbsp(apres)}'
    def ligne(s, t, num):
        if "'" in t: ko(f'{num} : apostrophe droite — {t[:50]}')
        t = esc(t); T = []
        def garde(x): T.append(x); return f'\x03{len(T)-1}\x04'
        if s.num: t = re.sub(r' ((?:\[\d+\] ?)+)(?<! )', lambda m: '\u00a0' + garde('<span class="hs-ref">' + m[1].replace(' ', '\u00a0') + '</span>'), t)
        def fi(m):
            if m[1] not in s.fiches: ko(f'{num} : pas de fiche pour « {m[1]} »'); return m[1]
            return garde(f'<span class="hs-fi" data-f="{s.fiches[m[1]]}">{nbsp(m[1])}</span>')
        t = re.sub(r'&lt;u&gt;(.+?)&lt;/u&gt;', fi, t)
        # 汉字 (pinyin, suite)
        def a(m):
            if '，' in m[1]: return garde(s.mot(m[1], m[3] + (m[4] or ''), '', num)) + (m[2] or '')
            return garde(s.mot(m[1], m[3], (' (' + m[4].lstrip(', ') + ')') if m[4] else '', num)) + (m[2] or '')
        t = re.sub(rf'([{HAN}，]+)(\*\*)? \(([{PY}]+?)(, [^)]*)?\)', a, t)
        t = re.sub(rf'([{HAN}，]+？(?:[{HAN}，]+？)?) \(([{PY}?]+\?)\)', lambda m: garde(s.mot(m[1], m[2], '', num)), t)   # une question entière
        t = re.sub(rf'([{HAN}，《》]+[？！。])(\*\*)? \(([{PY}«»]+[?!.])\)', lambda m: garde(s.mot(m[1], m[3], '', num)) + (m[2] or ''), t)   # une phrase entière : ordre, exclamation, titre d’œuvre
        t = re.sub(rf'\(([{HAN}]+·[{HAN}]+), ([{PY}]+)\)', lambda m: '(' + garde(s.mot(m[1], m[2], '', num)) + ')', t)   # nom en deux parties
        # (汉字, pinyin, suite)
        def b(m): return '(' + garde(s.mot(m[1], m[2], m[3] or '', num)) + ')'
        t = re.sub(rf'\(([{HAN}]+), ([{PY}]+?)(, [^)]*)?\)', b, t)
        t = re.sub(rf'\(([{HAN}]+，[{HAN}]+), ([{PY},]+)\)', lambda m: '(' + garde(s.mot(m[1], m[2], '', num)) + ')', t)   # dicton en deux membres
        t = re.sub(rf'[{HAN}]+', lambda m: garde(s.mot(m[0], None, '', num)), t)
        t = nbsp(t)
        t = re.sub(r'\*\*([^*]*)\*([^*]+)\*\*\*', r'<strong>\1<em>\2</em></strong>', t)
        t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t); t = re.sub(r'\*(.+?)\*', r'<em>\1</em>', t)
        # une date par paragraphe ressort, et les grandeurs chiffrées
        avant, n_av = re.subn(r'(?<![\d\u00a0-])(\d{2,4}(?:(?:-| à | et )\d{2,4})?\u00a0av\.\u00a0J\.\u2011C\.)', r'<b class="hs-dt">\1</b>', t.replace(' av.\u00a0J', '\u00a0av.\u00a0J'), count=1)
        if n_av: t = avant
        else: t = re.sub(r'(?<![\d\u00a0-])((?:1er |1ᵉʳ |\d{1,2} )?(?:janvier |février |mars |avril |mai |juin |juillet |août |septembre |octobre |novembre |décembre )?(?:1[5-9]|20)\d\d(?:-1[5-9]\d\d)?)(?![\d\u00a0-])', r'<b class="hs-dt">\1</b>', t, count=1)
        t = re.sub(r'(?<![\w>])(\d[\d\u00a0,]*(?:\u00a0(?:millions?|caisses|tonnes|taels|voix|morts))+)', r'<b class="hs-nb">\1</b>', t)
        while '\x03' in t: t = re.sub('\x03(\\d+)\x04', lambda m: T[int(m[1])], t)
        if '*' in t: ko(f'{num} : astérisque resté — {t[:60]}')
        t = insec(t)
        # les mots deviennent des boutons
        t = re.sub('\\(\x01[^\x02]{1,9}\x02(?:\\)[,.;]?)?', lambda m: f'<span class="hs-np">{m[0]}</span>', t)
        t = re.sub('(\x01[^\x02]{1,9}\x02)([,.;])', r'<span class="hs-np">\1\2</span>', t)   # la ponctuation reste avec le mot
        t = re.sub(r'(<span class="hs-fi"[^>]*>[^<]*</span>)([,.;])', r'<span class="hs-np">\1\2</span>', t)   # pas de virgule seule au début d’une ligne
        return re.sub('\x01(.+?)\x02', lambda m: f'<button class="hs-mot" lang="zh" onclick="hsMot(\'{m[1]}\')">{m[1]}</button>', t)

    def blocs(s, num, b):
        out = []
        ENC = s.enc
        for par in re.split(r'\n\s*\n', b):
            par = par.strip()
            if s.num and (par.startswith('Sources : ') or not par): continue
            m = re.match(r'^> \*\*Et en France \?\*\* (.+)$', par, re.S)
            if m: out.append({'k': 'enc', 'e': 'france', 't': nbsp('Et en France ?'), 'h': s.ligne(m[1], num)}); continue
            if s.num and par.startswith('| '):   # tableau de la maquette « Institutions » : deux ou trois colonnes, mots chinois compris
                T = [[c.strip() for c in x.strip()[1:-1].split('|')] for x in par.split('\n')]; T = [T[0]] + T[2:]
                if len(T[0]) not in (2, 3) or any(len(x) != len(T[0]) for x in T): ko(f'{num} : tableau illisible')
                ti = s.tableaux.get(num)
                if not ti: ko(f'{num} : tableau sans titre')
                out.append({'k': 'fig', 'f': {'type': 'tableau', 't': nbsp(ti or ''), 'c': [nbsp(x) for x in T[0]], 'l': [[s.ligne(c, num) for c in x] for x in T[1:]]}}); continue
            m = re.match(rf'^\*\*([{HAN}]) \(([{PY}]+)\)(?:, (.+?))?\.\*\* (.+)$', par.split('\n')[0])
            if m:
                s.mot(m[1], m[2], '', num); L = par.split('\n')
                if len(L) > 2:   # plusieurs paragraphes, ou une liste numérotée, avant « Aujourd’hui »
                    h, ol = s.ligne(m[4], num), []
                    for x in L[1:-1]:
                        if re.match(r'\d\. ', x): ol.append('<li>' + s.ligne(x[3:], num) + '</li>')
                        else: h += '</p><p>' + s.ligne(x, num)
                    out.append({'k': 'car', 'c': m[1], 'py': m[2], 'sens': nbsp(m[3] or ''), 'h': h, 'auj': s.ligne(re.sub(r'^Aujourd’hui(?: :|,) ', '', L[-1]), num), **({'ol': ''.join(ol)} if ol else {})}); continue
                out.append({'k': 'car', 'c': m[1], 'py': m[2], 'sens': nbsp(m[3] or ''), 'h': s.ligne(m[4], num), 'auj': s.ligne(re.sub(r'^Aujourd’hui(?: :|,) ', '', L[1]), num) if len(L) > 1 else ''})
                if len(L) > 1 and not L[1].startswith('Aujourd’hui'): out[-1]['h'] += '<br>' + out[-1]['auj']; out[-1]['auj'] = ''
                continue
            if par.startswith('| '):   # tableau : deux colonnes comparées, ou qui | quand | comment | limite
                T = [[c.strip() for c in x.strip().strip('|').split('|')] for x in par.split('\n')]; T = [T[0]] + T[2:]
                if par.startswith('| |'): T = [[c.strip() for c in x.strip()[1:-1].split('|')] for x in par.split('\n')]; T = [T[0]] + T[2:]
                if "'" in par or '*' in par or len(T[0]) not in (3, 4) or any(len(x) != len(T[0]) for x in T): ko(f'{num} : tableau illisible')
                L = [[x[0], x[1], x[2]] if len(x) == 3 else [x[0] + ' (' + re.sub('^(Avant|Après|Vers|Surtout) ', lambda m: m[0].lower(), x[1]) + ')', x[2], x[3]] for x in T[1:]]
                out.append({'k': 'fig', 'f': s.typo({'type': 'compare', 't': '', 'c': T[0][-2:], 'l': L})}); continue
            if par.startswith('> '):
                out.append({'k': 'cit', 'h': s.ligne(par[2:], num)}); continue
            if par.startswith('- ') or par.startswith('1. '):
                its = [re.sub(r'^(?:-|\d\.) ', '', x) for x in par.split('\n')]
                lab = [re.match(r'^\*\*(.+?)\*\* : (.+)$', x) for x in its]
                if all(lab) and all(re.match(r'^1[5-9]\d\d|^20\d\d', m[1]) for m in lab):
                    out.append({'k': 'fig', 'f': {'type': 'frise', 'nu': 1, 'pts': [[nbsp(m[1]), s.ligne(m[2][0].upper() + m[2][1:], num)] for m in lab]}}); continue
                li = [s.ligne(x, num) for x in its]
                # une liste annoncée par un encadré (« … : ») reste dans l’encadré
                nb = {'nb': 1} if s.ordre and par.startswith('1. ') else {}   # numérotée : l’ordre compte
                if out and out[-1]['k'] == 'enc' and 'li' not in out[-1] and (not out[-1]['h'] or re.sub('<[^>]+>', '', out[-1]['h']).endswith('\u00a0:') or out[-1]['t'].replace('\u00a0', ' ') in AVEC_LISTE): out[-1].update(li=li, **nb); continue
                out.append({'k': 'ul', 'li': li, **nb}); continue
            m = re.match(r'^\*\*(.+?)\*\*\n- ', par)
            if m and m[1] in ENC:   # titre d’encadré suivi directement d’une liste
                out.append({'k': 'enc', 'e': ENC[m[1]], 't': nbsp(re.sub(r' :$', '', m[1].rstrip('.')).strip()), 'h': '', 'li': [s.ligne(x[2:], num) for x in par.split('\n')[1:]]}); continue
            m = re.match(r'^\*\*([^*]+)\*\*$', par)
            if m and m[1] in ENC:   # titre d’encadré seul, liste au paragraphe suivant
                out.append({'k': 'enc', 'e': ENC[m[1]], 't': nbsp(re.sub(r' :$', '', m[1].rstrip('.')).strip()), 'h': ''}); continue
            m = re.match(r'^\*\*(.+?)\*\* (.+)$', par, re.S)
            if m and m[1] in ENC:
                out.append({'k': 'enc', 'e': ENC[m[1]], 't': nbsp(re.sub(r' :$', '', m[1].rstrip('.')).strip()), 'h': s.ligne(m[2][0].upper() + m[2][1:] if m[1].endswith(' :') else m[2], num)}); continue
            out.append({'k': 'p', 'h': s.ligne(par.replace('\n', ' '), num)})
        return out

    @staticmethod
    def typo(f):
        def g(v): return insec(nbsp(v)) if isinstance(v, str) else [g(x) for x in v] if isinstance(v, list) else v
        return {k: v if k in ('type', 'img', 'vb', 'cote', 'eau', 'route', 'trait', 'tr', 'lien', 'zones', 'svg', 'z', 'bord', 'prov', 'claim') else g(v) for k, v in f.items()}

    def poser(s, num, apres, *figs):
        """Glisse des figures après le bloc n° apres (0 = après le premier)."""
        for P in s.parties:
            for e in P['ecrans']:
                if e['id'] == num:
                    if isinstance(apres, str):   # les premiers mots d’un bloc : la figure le suit, même si le texte bouge
                        nu = lambda b: re.sub('<[^>]+>|[\x01\x02]', '', b['c'] if b['k'] == 'car' else b.get('t', '') + ' ' + b.get('h', '') + ' '.join(b.get('li', []))).replace('\u00a0', ' ').replace('\u2011', '-').strip()
                        k = [i for i, b in enumerate(e['blocs']) if nu(b).startswith(apres)]
                        if len(k) != 1: ko(f'{num} : {len(k)} bloc commence par « {apres} »'); return
                        apres = k[0]
                    if apres >= len(e['blocs']): ko(f'{num} : pas de bloc {apres}')
                    e['blocs'][apres].setdefault('_', []).extend(s.typo(f) for f in figs); return
        ko(f'écran {num} introuvable')

    def sources(s):
        if s.num: return s.S
        out = []
        for l in s.src.strip().split('\n'):
            if not l.startswith('- '): continue
            u = []; titre = None
            for seg in l[2:].split(' ; '):
                m = re.match(r'^(?:(.+?) : )?(https?://\S+)(?: \((.+)\))?$', seg)
                if not m: ko('source illisible : ' + seg[:80]); continue
                nom = m[1] or ''
                if titre is None: titre = nom; nom = ''
                nom = nom or m[3] or ''
                u.append([nbsp(nom[:1].upper() + nom[1:]), m[2]])
            out.append([nbsp(titre or ''), u])
        return out

    def sourcer(s, fichier):
        """Relie chaque passage à ses sources : b['s'] = [[rang du thème, rangs des liens (vide = tous)]…]."""
        S = s.sources(); vus = set(); e = None
        nu = lambda b: re.sub('<[^>]+>|[\x01\x02]', '', b['c'] if b['k'] == 'car' else b.get('t', '') + ' ' + b.get('h', '') + ' '.join(b.get('li', []))).replace('\u00a0', ' ').replace('\u2011', '-').strip()
        for l in open(os.path.join(RACINE, 'outils/histoire/sources', fichier), encoding='utf-8'):
            l = l.strip()
            if not l or l[0] == '#': continue
            if l[0] == '@':
                e = [x for P in s.parties for x in P['ecrans'] if x['id'] == l[1:]]
                if not e: ko('sources : écran ' + l); return
                e = e[0]; continue
            debut, refs = [x.strip() for x in l.split(' | ')]; suite = debut.startswith('ul après '); debut = debut.replace('ul après ', '')
            k = [i for i, b in enumerate(e['blocs']) if nu(b).startswith(debut)]
            if len(k) != 1: ko(f"sources {e['id']} : {len(k)} bloc commence par « {debut} »"); continue
            b = e['blocs'][k[0] + suite] if k[0] + suite < len(e['blocs']) else {}
            if suite and b.get('k') != 'ul': ko(f"sources {e['id']} : pas de liste après « {debut} »"); continue
            if b['k'] == 'p' and re.sub('<[^>]+>', '', b['h']).endswith(':'): ko(f"sources {e['id']} : « {debut} » annonce une liste, mettre « ul après »")
            if 's' in b: ko(f"sources {e['id']} : « {debut} » deux fois")
            b['s'] = []
            for ref in refs.split(' ; '):
                nom, _, n = ref.partition('/'); q = [i for i, x in enumerate(S) if x[0].replace('\u00a0', ' ').startswith(nom)]
                n = [int(x) - 1 for x in n.split(',')] if n else []
                if len(q) != 1 or any(x >= len(S[q[0]][1]) for x in n): ko(f"sources {e['id']} : « {ref} » ({len(q)} thème)"); continue
                b['s'].append([q[0], n]); vus |= {(q[0], x) for x in (n or range(len(S[q[0]][1])))}
        for i, x in enumerate(S):
            for j, u in enumerate(x[1]):
                if (i, j) not in vus: ko(f'source jamais reliée à un passage : {x[0]} / {j + 1}')

    def emettre(s, figs_mots=()):
        for h in list(s.lex):
            if h not in s.vus and h not in figs_mots: ko(f'lexique : « {h} » jamais employé')
        for P in s.parties:
            for e in P['ecrans']:
                L = []
                for b in e['blocs']:
                    f = b.pop('_', []); L.append(b); L += [{'k': 'fig', 'f': x} for x in f]
                e['blocs'] = L
        # contrôle du pinyin contre pypinyin, noms propres compris
        try:
            from pypinyin import pinyin, Style, load_phrases_dict
            load_phrases_dict({'秦桧': [['qín'], ['huì']]})   # erreur de pypinyin (guì) : le nom se lit huì, voir le Xiandai Hanyu cidian
            load_phrases_dict({'困难': [['kùn'], ['nan']]})   # 难 au ton neutre dans ce mot : Xiandai Hanyu cidian, kùn·nan
            load_phrases_dict({'精神': [['jīng'], ['shen']], '知道': [['zhī'], ['dao']], '味道': [['wèi'], ['dao']]})   # ton neutre à l’oral : Xiandai Hanyu cidian, jīng·shen (énergie), zhī·dào, wèi·dào
            load_phrases_dict({'嫁妆': [['jià'], ['zhuang']], '铁姑娘': [['tiě'], ['gū'], ['niang']], '好东西': [['hǎo'], ['dōng'], ['xi']], '妻子': [['qī'], ['zi']], '太太': [['tài'], ['tai']], '爱人': [['ài'], ['ren']], '我爱人': [['wǒ'], ['ài'], ['ren']], '老婆': [['lǎo'], ['po']]})   # tons neutres du Xiandai Hanyu cidian
            load_phrases_dict({'官司': [['guān'], ['si']], '打官司': [['dǎ'], ['guān'], ['si']], '冤枉': [['yuān'], ['wang']], '说法': [['shuō'], ['fa']]})   # ton neutre : Xiandai Hanyu cidian, guān·si, yuān·wang, shuō·fa
            load_phrases_dict({'为人民服务': [['wèi'], ['rén'], ['mín'], ['fú'], ['wù']]})   # erreur de pypinyin (wéi) : 为 « pour » se lit wèi, Xiandai Hanyu cidian
            n = lambda x: re.sub(r'[\s’\-,，?!.«»]', '', x).lower()
            nu = lambda h: re.sub('[，？·！。《》]', '', h)
            for h, (py, *_) in list(s.lex.items()):
                o = pinyin(nu(h), style=Style.TONE, heteronym=True); q = n(py)
                # sandhi de 不 et de 一, notés dans le texte ; 家 et 子 au ton plein ou neutre
                sand = {'不': ['bú'], '一': ['yí', 'yì'], '头': ['tou'], '了': ['le'], '子': ['zǐ'], '系': ['xi'], '来': ['lai'], '过': ['guo'], '么': ['me'], '得': ['de'], '个': ['ge']}   # 关系 : ton neutre courant
                o = [x + [y for y in sand.get(c, []) if y not in x] for c, x in zip(nu(h), o)]
                g = lambda i, r: r == '' if i == len(o) else any(r.startswith(x) and g(i+1, r[len(x):]) for x in o[i])
                if not g(0, q): ko(f'pinyin à vérifier : {h} — {py}')
                # syllabes séparées, pour colorer chaque ton et pour les exercices de vocabulaire
                def coupe(i, r):
                    if i == len(o): return [] if r == '' else None
                    for x in o[i]:
                        if r.startswith(x):
                            z = coupe(i+1, r[len(x):])
                            if z is not None: return [x] + z
                s.lex[h] = (py, *_[:2], ' '.join(coupe(0, q) or []))
        except ImportError: ko('pypinyin absent')
        if echecs:
            print('\n'.join('ÉCHEC ' + e for e in echecs)); sys.exit(1)
        D = {'id': s.id, 'titre': s.titre[0], 'sous': nbsp(s.sous), 'mots': {h: list(v) for h, v in s.lex.items()}, 'parties': s.parties, 'sources': s.sources()}
        j = json.dumps(D, ensure_ascii=False, separators=(',', ':'))
        open(os.path.join(RACINE, 'histoire', s.id + '.js'), 'w', encoding='utf-8').write(
            f'/* Produit par outils/histoire/{s.id}.py : ne pas modifier à la main. */\n(window.HISTMODS=window.HISTMODS||{{}})["{s.id}"]={j};\n')
        R = {'titre': s.titre[0], 'sous': nbsp(s.sous), 'parties': [{'t': P['t'], 'min': max(1, round(sum(e['mots'] for e in P['ecrans']) / 170)), 'ecrans': [[e['id'], e['t']] for e in P['ecrans']]} for P in s.parties]}
        os.makedirs(os.path.join(RACINE, 'outils/histoire/resumes'), exist_ok=True)
        json.dump(R, open(os.path.join(RACINE, 'outils/histoire/resumes', s.id + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(s.id, ':', sum(len(P['ecrans']) for P in s.parties), 'écrans,', len(s.lex), 'mots,', len(j) // 1024, 'Ko')
