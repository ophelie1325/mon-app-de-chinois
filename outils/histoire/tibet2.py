# -*- coding: utf-8 -*-
"""Le Tibet depuis 1950 (série Société). Texte : textes/module-tibet-2.md, sources par passage : sources/tibet2.txt.
Cartes : cartes/tibet2.py et tibet2.json (étapes de 1950 à 1959, Colorado, exil), fonds « tibet-voisins » et « tibet-pays ».
Fiches : « <u>nom</u> » dans le texte, reliées ici par FICHES à frise/personnes.txt.
Figures : uniquement des chiffres et des dates du texte. Flèches schématiques."""
import json, os
from hist_lib import Module, RACINE
from fonds import photo, oeuvre, WM, CC0, BYSA, BYSA2, BYSA3, BY2, BY3, DP, commons
LEX = {
'毛泽东': ('Máo Zédōng', 'Mao Zedong, le chef des communistes chinois.', 'n'),
'昌都': ('Chāngdū', 'Chamdo, la grande ville tibétaine de l’Est, aujourd’hui dans la Région autonome.', 'n'),
'阿沛·阿旺晋美': ('Āpèi Āwàng Jìnměi', 'Ngapoi Ngawang Jigme, gouverneur de Chamdo en 1950.', 'n'),
'十七条协议': ('Shíqī Tiáo Xiéyì', 'L’accord en dix-sept points, signé à Pékin le 23 mai 1951.', 'n'),
'和平解放': ('hépíng jiěfàng', '« Libération pacifique » : les mots de l’État chinois pour 1951.', 'n'),
'人民公社': ('rénmín gōngshè', 'Les communes populaires : de grandes fermes collectives.', 'n'),
'文化大革命': ('Wénhuà Dàgémìng', 'La Révolution culturelle, de 1966 à 1976.', 'n'),
'周恩来': ('Zhōu Ēnlái', 'Zhou Enlai, le Premier ministre de Mao.', 'n'),
'邓小平': ('Dèng Xiǎopíng', 'Deng Xiaoping, le dirigeant des réformes après Mao.', 'n'),
'胡耀邦': ('Hú Yàobāng', 'Hu Yaobang, l’un des principaux dirigeants du Parti en 1980.', 'n'),
'藏': ('zàng', 'Lu zàng : le Tibet. Lu cáng : cacher.', 'n'),
'西藏': ('Xīzàng', 'Le Tibet, au sens de l’administration chinoise : la Région autonome.', 'm'),
'藏语': ('Zàngyǔ', 'La langue tibétaine.', 'm'),
'藏起来': ('cáng qǐlai', 'Se cacher.', 'm'),
'进藏': ('jìn Zàng', 'Aller au Tibet, dans la bouche des voyageurs.', 'm'),
'高原': ('gāoyuán', 'Le haut plateau.', 'm'),
'高原反应': ('gāoyuán fǎnyìng', 'Le mal des montagnes.', 'm'),
'高反': ('gāofǎn', 'Le mal des montagnes, à l’oral.', 'm'),
'青稞': ('qīngkē', 'L’orge du haut plateau.', 'm'),
'酥油茶': ('sūyóuchá', 'Le thé au beurre.', 'm'),
'寺': ('sì', 'Le temple, le monastère.', 'm'),
'大昭寺': ('Dàzhāo Sì', 'Le Jokhang, le temple le plus sacré de Lhassa.', 'm'),
'布达拉宫': ('Bùdálā Gōng', 'Le Potala, l’ancien palais des dalaï-lamas, à Lhassa.', 'm'),
'吐蕃': ('Tǔbō', 'L’Empire tibétain, dans les textes des Tang.', 'n'),
'扎西德勒': ('Zhāxī délè', '« Tashi delek » : un souhait de bonheur, pour saluer.', 'm'),
'你高反了没有？': ('Nǐ gāofǎn le méiyǒu?', 'Tu as eu le mal des montagnes ?', 'm'),
'你去过西藏吗？觉得怎么样？': ('Nǐ qùguo Xīzàng ma? Juéde zěnmeyàng?', 'Tu es déjà allé au Tibet ? Tu as trouvé ça comment ?', 'm'),
'拉萨': ('Lāsà', 'Lhassa, capitale de la Région autonome du Tibet.', 'n'),
'理塘': ('Lǐtáng', 'Lithang, une ville du Kham, aujourd’hui dans le Sichuan.', 'n'),
'果洛': ('Guǒluò', 'Le Golog, une région tibétaine du Qinghai.', 'n'),
}
FICHES = {'Mao Zedong': '毛泽东', 'Ngapoi Ngawang Jigme': '阿沛·阿旺晋美', 'quatorzième dalaï-lama': '十四世达赖喇嘛', 'dixième panchen-lama': '十世班禅', 'Andruk Gonpo Tashi': 'Andruk Gonpo Tashi', 'Jawaharlal Nehru': '尼赫鲁', 'Gyalo Thondup': 'Gyalo Thondup',
 'Tsering Shakya': 'Tsering Shakya', 'Zhou Enlai': '周恩来', 'Patrick French': 'Patrick French', 'Yan Hao': 'Yan Hao', 'Deng Xiaoping': '邓小平', 'Hu Yaobang': '胡耀邦', 'Gedhun Choekyi Nyima': 'Gedhun Choekyi Nyima', 'Human Rights Watch': '人权观察', 'Tashi Wangchuk': 'Tashi Wangchuk'}
M = Module('tibet2', 'module-tibet-2.md', LEX, montre='3', titre='Le Tibet depuis 1950', ordre=True, fiches=FICHES)
_c = lambda n: json.load(open(os.path.join(RACINE, 'outils/histoire/cartes', n), encoding='utf-8'))
T, T2, TP = _c('tibet.json'), _c('tibet2.json'), _c('tibet_pays.json')
NE = 'Relief et fleuves : Natural Earth.'
TOUCHE = 'Les lieux entourés se touchent.'
def vois(t, vb, z, villes, noms=(), n='', type='carte', **plus):
    return {'type': type, 't': t, 'img': 'img/histoire/tibet-voisins.webp', 'vb': vb or T['vb'], 'im': [float(x) for x in T['vb'].split()], 'z': z, 'cote': 'M0 0', 'eau': T['eau'], 'aide': TOUCHE, 'noms': [list(x) for x in noms], 'villes': villes, 'n': (n + ' ' + NE).strip(), **plus}
def pays(t, noms, villes, zones, cle, n):
    """Fond « tibet-pays » : la Région autonome en pointillé rouge, les provinces en trait fin."""
    return {'type': 'carte', 't': t, 'img': 'img/histoire/tibet-pays.webp', 'vb': '0 0 720 494', 'z': 2.1, 'cote': ''.join(TP['prov'].values()), 'eau': '', 'trait': TP['rat'], 'aide': TOUCHE, 'noms': [['l', *x] for x in noms], 'villes': villes, 'zones': zones, 'cle': cle, 'n': n + ' Limites d’aujourd’hui. Relief : Natural Earth ; limites : données ouvertes ECharts.'}
def loin(ou, t, villes, noms=(), n='', **plus):
    O = T2[ou]; return {'type': 'carte', 't': t, 'img': f'img/histoire/tibet-{ou}.webp', 'vb': O['vb'], 'cote': O['land'], 'eau': '', 'aide': TOUCHE, 'noms': [list(x) for x in noms], 'villes': villes, 'n': (n + ' Relief et côtes : Natural Earth.').strip(), **plus}
def p(cle, nom, dx, dy, a='start', *r): return [*T2['pts'][cle], nom, dx, dy, a, *r]
def q(fond, cle, nom, dx, dy, a='start', *r): return [*T2[fond]['pts'][cle], nom, dx, dy, a, *r]
def tp(cle, nom, dx, dy, a='start', *r): return [*T2['tp'][cle], nom, dx, dy, a, *r]
def ph(cle, alt, leg, auteur, fichier, lic, coupe=False): return oeuvre('t2-' + cle, alt, leg, auteur if auteur.startswith('Photo') or auteur.startswith('Revue') or auteur.startswith('Portrait') else commons(auteur, coupe), WM + fichier.replace(' ', '_'), lic)

# ---- Partie 1
M.poser('1.0', 'Enfin, nous verrons', vois('De Chamdo à la fuite', '160 58 190 120', .56, [
  p('lhassa', 'Lhassa', -4, 6, 'end', '拉萨', 'L’accord de 1951 y laisse le gouvernement tibétain en place, jusqu’en mars 1959.'), p('chamdo', 'Chamdo', 0, -5, 'middle', '昌都', 'La grande ville tibétaine de l’Est. L’armée chinoise la prend en octobre 1950.'), p('lithang', 'Lithang', 4, 6, 'start', '理塘', 'En 1956, pendant la révolte, l’armée chinoise bombarde son monastère.')],
  [['l', 184, 170, 'Inde'], ['l', 218, 106, 'Plateau tibétain'], ['e', 330, 104, 'Yangtze']], 'Flèches et cercles schématiques.', 'glisse', haut=1, ans=['1950', '1951', '1956', '1958', '10 mars 1959', '17 mars 1959'], tr=T2['etapes'], debut=1, jouer='Suivre les étapes',
  leg=['En octobre, l’armée chinoise passe le fleuve et prend Chamdo.', 'Un accord est signé à Pékin en mai. L’armée chinoise s’installe ensuite dans le Tibet de Lhassa.', 'À l’est, les réformes provoquent une révolte. Le monastère de Lithang est bombardé.', 'Des combattants et des familles ont fui vers le centre. Les groupes armés s’unissent.', 'À Lhassa, des milliers de gens entourent le palais du dalaï-lama.', 'Le soir, le dalaï-lama s’enfuit en secret. L’Inde l’accueille.']))
M.poser('1.1', 'La bataille de Chamdo.', vois('Le fleuve, puis Chamdo', '172 76 160 80', .47, [
  p('lhassa', 'Lhassa', 0, -4, 'middle', '拉萨', 'Le gouvernement tibétain y siège. Après Chamdo, il envoie des délégués à Pékin.'), p('chamdo', 'Chamdo', -3, 1.5, 'end', '昌都', 'La grande ville tibétaine de l’Est. Elle tombe vers le 19 octobre 1950, et son gouverneur se rend.')],
  [['l', 254, 128, 'Côté de Lhassa'], ['l', 314, 128, 'Côté chinois'], ['e', 292, 92, 'Fleuve Jinsha']], 'En rouge : le fleuve Jinsha, nom du haut Yangtze, qui sépare les deux moitiés du Kham.', trait=T['jinsha']),
  photo('L’armée chinoise en route', ph('mekong', 'Photo ancienne : une longue file de soldats chargés traverse une rivière à pied, entre des montagnes.', 'Des soldats chinois traversent le haut Mékong, avant la bataille de Chamdo. La photo a paru en avril 1951 dans une revue officielle chinoise.', 'Revue La Chine en images (人民画报), Wikimedia Commons', '195104 昌都战役之前解放军通过澜沧江.png', DP)))
M.poser('1.1', 'il fait partie de la', photo('Octobre 1951 : l’armée chinoise à Lhassa', ph('entree', 'Photo ancienne : des soldats défilent avec de grands drapeaux au pied du Potala.', 'L’armée chinoise entre à Lhassa, le 26 octobre 1951. Au fond, le Potala.', 'Photo du Quotidien de l’armée chinoise, Wikimedia Commons', 'PLA marching into Lhasa.jpg', DP)))
M.poser('1.1', 'L’accord. Après', photo('La signature', ph('accord', 'Photo ancienne : des hommes assis signent des papiers à une longue table, sous un grand drapeau chinois.', 'À Pékin, le 23 mai 1951. Les délégués de Lhassa signent l’accord, sous le drapeau de la République populaire.', 'Photo de presse chinoise, auteur inconnu, Wikimedia Commons', 'Signing the Treaty of Liberation of Tibet (3).jpg', DP)))
Zr = lambda dedans: ''.join(z['d'] for z in TP['Z'] if (z['p'] == 'xizang') == dedans)
M.poser('1.2', 'Parce que l’accord', pays('Protégé à l’ouest, pas à l’est', [[245, 262, 'L’accord s’applique'], [520, 120, 'Amdo'], [560, 268, 'Kham'], [672, 366, 'Sichuan'], [420, 62, 'Qinghai']],
  [tp('lhassa', 'Lhassa', 0, 36, 'middle', '拉萨', 'L’accord de 1951 protège l’ancien ordre ici, mais pas dans les provinces voisines.'), tp('chamdo', 'Chamdo', -12, 6, 'end'), tp('lithang', 'Lithang', 0, -16, 'middle', '理塘', 'L’armée chinoise bombarde son monastère pendant la révolte. Gonpo Tashi, qui réunira les combattants, est un marchand de cette ville.')],
  [['or', Zr(True)], ['bleu', Zr(False)]], [['or', 'À peu près la zone de l’accord'], ['bleu', 'Régions tibétaines des autres provinces']], 'La zone de l’accord est approchée : on a pris la Région autonome.'))
M.poser('1.2', 'En 1956, une révolte', photo('Le monastère de Lithang', ph('lithang', 'Des yaks noirs chargés de sacs, dans la cour d’un monastère aux murs blancs et aux fenêtres colorées.', 'Des yaks dans le monastère de Lithang, en avril 2000.', 'Doron', 'LitangMonastery.jpg', BYSA3)))
M.poser('1.2', 'Le 10. Le', photo('Le palais que la foule entoure', ph('norbulingka', 'Un palais aux toits dorés et aux rideaux colorés, derrière un parterre de fleurs.', 'Le Norbulingka, le palais d’été du dalaï-lama, à Lhassa, en 2017. C’est lui que la foule entoure en mars 1959.', 'travel oriented', 'Norbulingka on a sunny day.jpg', BYSA2)))
M.poser('1.3', 'en 1957, elle forme', loin('colorado', 'D’un haut plateau à l’autre', [q('colorado', 'kham', 'Kham', 0, 15, 'middle'), q('colorado', 'mustang', 'Mustang', 0, -8, 'middle'), q('colorado', 'hale', 'Colorado', 0, 16, 'middle')],
  [['e', 200, 66, 'Océan Pacifique']], 'Flèche schématique.', zones=[['or', T2['colorado']['fl']]]),
  photo('Les deux camps', ph('camp-hale', 'Des ruines de béton alignées dans une vallée enneigée, au pied d’une montagne couverte de sapins.', 'Colorado : les ruines de Camp Hale, à près de 3 000 mètres, où la CIA entraîne des Tibétains.', '', 'DSCN3059 camphaleruins e 600.jpg', BYSA3),
  ph('mustang', 'Une petite ville aux toits plats, serrée au milieu de montagnes sèches.', 'Lo Manthang, la vieille capitale du Mustang, en 2022.', 'Megaurab09', 'The Walled City of Lo Manthang.jpg', BYSA)))
M.poser('1.3', 'Comment le sait-on', {'type': 'barres', 't': 'Le budget de 1964', 'l': [['Total', '1,7 million de dollars', 1700], ['Pour les 2 100 combattants du Népal', '500 000 dollars', 500], ['Pour le dalaï-lama', '180 000 dollars', 180]], 'max': 1700, 'n': 'D’après la note américaine sur le budget. Le reste n’est pas détaillé ici.'})
M.poser('1.3', 'La CIA a-t-elle', {'type': 'frise', 't': 'La révolte d’abord, l’aide ensuite', 'pts': [['1956', 'La révolte éclate à l’est.'], ['1957', 'La CIA forme ses six premiers combattants.'], ['1960', 'Elle paie une base au Mustang.'], ['1972-1974', 'L’aide s’arrête.']]})
def bon(x, y, c): return f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/><path d="M{x - 9} {y + 22}c0-9 4-13 9-13s9 4 9 13z" fill="{c}"/>'
def champ(x, c): return f'<rect x="{x}" y="96" width="92" height="56" rx="3" fill="{c}" stroke="#5E7F2C" stroke-width="2"/><path d="M{x + 8} 110h76M{x + 8} 124h76M{x + 8} 138h76" stroke="#5E7F2C" stroke-width="1.5"/>'
H, F_ = '#3B6152', '#B3201A'
ch = '<svg viewBox="0 0 340 200" xmlns="http://www.w3.org/2000/svg">' + ''.join(f'<text x="{54 + 116 * i}" y="18" text-anchor="middle" class="f">{t}</text>' for i, t in enumerate(['Avant 1959', '1960', '1975']))
ch += champ(8, '#F3E3C0') + champ(124, '#A9D46A') + champ(240, '#F1C9BF') + '<path d="M30 84V56h12v-10h24v10h12v28z" fill="#8E2622"/>' + bon(158, 50, H) + bon(182, 50, F_) + ''.join(bon(x, y, c) for x, y, c in ((262, 36, H), (286, 36, F_), (310, 36, H), (274, 62, F_), (298, 62, H)))
ch += ''.join(f'<text x="{54 + 116 * i}" y="174" text-anchor="middle">Le champ est</text><text x="{54 + 116 * i}" y="192" text-anchor="middle" class="f">{t}</text>' for i, t in enumerate(['au seigneur', 'à la famille', 'à la commune'])) + '</svg>'
M.poser('1.4', 'Second temps,', {'type': 'dessin', 't': 'Le même champ, trois maîtres', 'svg': ch, 'alt': 'Le champ d’une famille pauvre : avant 1959, il est au seigneur ; en 1960, il est à la famille ; en 1975, il est à la commune.', 'n': 'Le cas d’une famille pauvre.'},
  photo('Du blé sur le plateau', ph('ble-1964', 'Deux hommes examinent des épis dans un grand champ de blé mûr, au pied de montagnes.', 'Un champ de blé « amélioré » au Tibet, dans une revue officielle chinoise de juin 1964. L’image montre une réussite ; elle ne dit rien de la faim.', 'Revue La Chine en images (人民画报), Wikimedia Commons', '1964-06 1964年 西藏 改良麦田.jpg', DP)))
M.poser('1.4', 'Dès 1959-1961', photo('Des traces longtemps visibles', ph('drepung-1993', 'Des murs de pierre sans toit, aux fenêtres vides, au pied d’une pente couverte de rochers.', 'Des bâtiments détruits au monastère de Drepung, près de Lhassa, en 1993.', 'John Hill', 'Destroyed buildings at Drepung, 1993.jpg', BYSA, True),
  ph('samye', 'Un petit temple sombre en travaux : une échelle, des gravats par terre, des piliers rouges.', 'Un petit temple du monastère de Samye, encore en réparation en 2011.', 'yuen yan', 'Samye Monastery is still under maintenance because of the destruction by cultural revolution.jpg', BYSA2)))
M.poser('1.5', 'La révolte, la faim,', {'type': 'barres', 't': 'Ces chiffres ne mesurent pas la même chose', 'l': [['Le gouvernement en exil, 1950-1979', '1,2 million de morts, toutes causes', 1200], ['Patrick French', 'jusqu’à 500 000 morts, répression et faim', 500], ['Les recensements chinois, 1953-1964', '270 000 personnes de moins : morts, départs, erreur', 270], ['Un rapport militaire chinois, 1960', '87 000 ennemis « éliminés »', 87], ['Yan Hao', 'moins de 30 000 morts de faim', 30], ['La base d’Oslo, combats de 1959', 'environ 12 000 morts des deux camps', 12]], 'max': 1200, 'n': 'Chaque ligne dit qui parle, et ce qui est compté.'})

# ---- Partie 2
M.poser('2.0', 'Enfin, nous suivrons', {'type': 'frise', 't': 'Quarante-cinq ans en sept dates', 'pts': [['1980', 'Hu Yaobang visite Lhassa. Des temples rouvrent.'], ['1987-1989', 'Des manifestations, puis la loi martiale.'], ['1995', 'Deux enfants pour une seule place de panchen-lama.'], ['2008', 'Lhassa explose. Le contrôle se resserre.'], ['2012', 'Les habitants doivent rendre leur passeport.'], ['2021', 'Les maternelles passent au chinois standard.'], ['2025', 'Le dalaï-lama a 90 ans. Qui choisira le prochain ?']]})
M.poser('2.1', '1980 : une respiration.', photo('Des fidèles de nouveau en public', ph('panchen-1987', 'Une file serrée de Tibétains avance devant un balcon plein de fleurs.', 'Au début d’août 1987, des milliers de Tibétains font la queue pour être bénis par le dixième panchen-lama. Les troubles commencent un mois plus tard.', 'Mark DeSimone', 'PanchenLamaBlessingTibetans1987.JPG', BY3)))
M.poser('2.1', '1987-1989 : la colère.', photo('Drepung, d’où partent les premiers moines', ph('drepung-1987', 'Un grand monastère blanc au pied d’une montagne nue.', 'Le monastère de Drepung, près de Lhassa, en 1987.', 'Jan Kranendonk', 'Drepung monastery outside Lhasa, Tibet.jpg', BYSA)),
  photo('Un avertissement de la police', ph('police-1993', 'Un panneau en tibétain, en chinois et en anglais, avec un policier dessiné.', 'Au Tibet, en 1993, au-dessus de la porte d’un petit café : « Interdit de diffuser des idées ou des objets malsains ».', 'John Hill', 'Police notice, Tibet, 1993.jpg', BYSA3)))
M.poser('2.1', '2000-2008 : l’argent', photo('Le train de Lhassa', ph('train', 'Un long train vert passe sur un pont, entre des yaks et de hautes montagnes enneigées.', 'Un train sur la ligne de Lhassa, en septembre 2008.', 'Jan Reurink', 'Qingzang railway Train 01.jpg', BY2)))
M.poser('2.2', 'Ce qui a changé :', {'type': 'barres', 't': 'L’espérance de vie dans la Région autonome', 'l': [['2010', '68,2 ans', 68.2], ['2020', '72,2 ans', 72.2]], 'max': 80, 'n': 'Source : État chinois.'})
def emploi(x, t, cases):
    o = f'<text x="{x + 78}" y="18" text-anchor="middle" class="f">{t}</text>'
    for i, (m, tib) in enumerate(cases): o += f'<rect x="{x}" y="{28 + 32 * i}" width="156" height="28" rx="4" fill="{"#CFE0F0" if tib else "#F1C9BF"}" stroke="{"#3B6EA5" if tib else "#B3201A"}" stroke-width="1.5"/><text x="{x + 78}" y="{47 + 32 * i}" text-anchor="middle">{m}</text>'
    return o
ed = '<svg viewBox="0 0 340 224" xmlns="http://www.w3.org/2000/svg">' + emploi(8, 'Apprendre LE tibétain', [('Mathématiques', 0), ('Sciences', 0), ('Histoire', 0), ('Chinois', 0), ('Tibétain', 1)]) + emploi(176, 'Apprendre EN tibétain', [('Mathématiques', 1), ('Sciences', 1), ('Histoire', 1), ('Chinois', 0), ('Tibétain', 1)])
ed += '<rect x="22" y="204" width="14" height="14" rx="3" fill="#F1C9BF" stroke="#B3201A" stroke-width="1.5"/><text x="42" y="216">Cours en chinois</text><rect x="186" y="204" width="14" height="14" rx="3" fill="#CFE0F0" stroke="#3B6EA5" stroke-width="1.5"/><text x="206" y="216">Cours en tibétain</text></svg>'
M.poser('2.3', 'Choisir un maître,', {'type': 'dessin', 't': 'Deux emplois du temps', 'svg': ed, 'alt': 'À gauche, tous les cours sont en chinois, sauf un cours de tibétain. À droite, les mathématiques, les sciences et l’histoire sont en tibétain.', 'n': 'Exemples simplifiés, pour comprendre la différence.'})
M.poser('2.3', 'En 2021 et en 2024', vois('Le Golog, loin de Lhassa', '160 20 198 124', .58, [p('lhassa', 'Lhassa', 0, -6, 'middle'), p('golog', 'Golog', 0, -7, 'middle', '果洛', 'Une région tibétaine du Qinghai, en Amdo. Cinq écoles tibétaines y ont fermé, en 2021, en 2024 et en 2026.'), p('xining', 'Xining', 5, 3), p('chengdu', 'Chengdu', 0, 12, 'middle')],
  [['l', 254, 40, 'Qinghai'], ['l', 212, 90, 'Plateau tibétain'], ['e', 322, 134, 'Yangtze']], 'Le point du Golog est son chef-lieu.'))
M.poser('2.4', '1794. En', photo('L’abbé Grégoire', ph('gregoire', 'Tableau : un homme en habit noir, aux cheveux gris, assis à son bureau, une plume à la main.', 'Peint vers 1800. Il veut que tous les citoyens comprennent la même langue.', 'Portrait par Pierre Joseph Célestin François, Wikimedia Commons (recadré)', 'Henri Gregoire (cropped).jpg', DP)),
  photo('Écrit sur le mur d’une école', ph('parlez-francais', 'Sur un vieux mur blanc, en grandes lettres noires : « Parlez français, soyez propres ».', '« Parlez français, soyez propres » : une inscription ancienne dans l’école d’Ayguatébia-Talau, dans les Pyrénées-Orientales, où l’on parle catalan. Photo de 2010.', 'PimPamPoom', 'SpeakFrenchBeClean.jpg', DP, True)),
  photo('Une école où l’on apprend en breton', ph('diwan', 'Le mur d’une école, avec une grande enseigne rouge : « Skol Diwan ».', 'L’école Diwan de Saint-Pol-de-Léon, en 2013. Dans ces écoles, l’enseignement est immersif.', 'Jérémy Kergourlay', 'Skol Diwan Kastell Paol.JPG', BYSA3)))
M.poser('2.4', 'L’époque. En', {'type': 'compare', 't': 'Se ressembler sans être pareil', 'c': ['En France', 'Au Tibet'], 'l': [['L’école', 'En français', 'De plus en plus en chinois standard'], ['L’époque', 'Des punitions surtout entre 1870 et 1940', 'Aujourd’hui'], ['Les raisons', 'Une décision de juge, publiée', 'Au Golog, connues par des associations'], ['Protester', 'On peut contester en public', 'Cinq ans de prison pour Tashi Wangchuk']]})
M.poser('2.5', 'Revenons au Tibet.', loin('exil', 'Deux départs', [q('exil', 'lhassa', 'Lhassa', 0, -8, 'middle', '拉萨', 'Le dalaï-lama s’enfuit d’ici le 17 mars 1959. Plus de 80 000 personnes le suivront.'), q('exil', 'dharamshala', 'Dharamsala', -5, -5, 'end'), q('exil', 'katmandou', 'Népal', -5, 11, 'end'), q('exil', 'paris', 'France', 0, -8, 'middle'), q('exil', 'berne', 'Suisse', 4, 13)],
  [['l', 266, 128, 'Inde'], ['l', 150, 96, 'Arabie'], ['l', 322, 66, 'Chine']], 'Flèches schématiques. Le gouvernement en exil siège à Dharamsala.', zones=[['rouge', T2['exil']['fl'][0]], ['bleu', T2['exil']['fl'][1]]], cle=[['rouge', 'Vers l’Inde et le Népal'], ['bleu', 'Puis vers l’Europe']]))
M.poser('2.5', 'La frontière est', photo('Les pays du premier départ', ph('ecole-exil', 'Un bâtiment blanc à grandes fenêtres, au milieu des arbres, sur une pente.', 'Un village d’enfants tibétains à McLeod Ganj, dans le nord de l’Inde, en 2008.', 'Simon', 'Tibetan Children\'s Village, McLeod Ganj.jpg', BYSA2),
  ph('boudha', 'Un grand dôme blanc surmonté d’une tour dorée, avec des drapeaux de prière.', 'Au Népal : le grand stupa de Bodnath, à Katmandou, en 2026, un lieu sacré pour les bouddhistes.', 'Sufe', 'Boudha Stupa or Boudhanath Stupa.jpg', BYSA, True)))

# ---- Partie 3
M.poser('3.1', 'Que remarque-t-on', photo('Charles Bell et le treizième dalaï-lama', ph('bell', 'Photo ancienne : un officier britannique et le dalaï-lama assis, un jeune homme debout entre eux.', 'À Calcutta, vers mars 1910. Bell, à gauche, voit donc l’élite de près : c’est la force et la limite de son témoignage.', 'Photo Johnston et Hoffmann, Wikimedia Commons', '13th Dalai Lama, Sir Charles Bell and Maharaj Kumar Sidkeong Trul-ku.jpg', DP)))
M.poser('3.2', 'Parce qu’il faut un', pays('Où faut-il un permis ?', [[245, 262, 'Permis obligatoire'], [520, 130, 'Pas de permis spécial'], [420, 62, 'Qinghai'], [672, 366, 'Sichuan']], [tp('lhassa', 'Lhassa', 0, 36, 'middle')],
  [['rouge', Zr(True)], ['foret', Zr(False)]], [['rouge', 'La Région autonome'], ['foret', 'Les autres régions tibétaines, plus ouvertes']], 'Même dans les régions sans permis spécial, des journalistes disent être surveillés.'))
M.poser('3.2', 'En 2025, au moins', photo('Une porte du Tibet', ph('gyirong', 'Un pont mène à un grand bâtiment officiel, au fond d’une vallée étroite et verte.', 'Le poste frontière de Gyirong, entre le Népal et le Tibet, en 2019. La coulée de boue d’août 2026 a ravagé cet endroit.', 'Amitbalani', 'Nepal China Border.jpg', CC0)))
M.poser('3.3', '青稞 qīngkē', photo('L’orge et le thé au beurre', ph('orge', 'Des épis d’orge verts et dorés, vus de près.', '青稞, l’orge. Ici, un champ d’essai aux États-Unis : c’est la même céréale que sur le plateau.', 'Cliff', 'Barley (Hordeum vulgare) - United States National Arboretum - 24 May 2009.jpg', BY2),
  ph('the', 'Un bol décoré, rempli d’un thé clair et épais.', '酥油茶, le thé au beurre : du thé, du sel et du beurre.', 'Yosomono', 'Tibetan butter tea.jpg', BY2)),
  photo('Le Jokhang et le Potala', ph('jokhang', 'Un grand temple blanc et rouge aux toits dorés, au bout d’une place.', '大昭寺, le Jokhang, en 2004.', 'onwardtibet.org', 'Jokhang Temple in Tibet.jpg', BYSA2),
  ph('potala', 'Un immense palais blanc et rouge sur une colline rocheuse.', '布达拉宫, le Potala, en 2013.', 'Coolmanjackey', '布达拉宫.jpg', BYSA3)))
M.poser('3.4', 'Deux raccourcis à', {'type': 'compare', 't': 'Deux questions, deux réponses', 'c': ['La société', 'L’armée'], 'l': [['La question', 'Était-elle injuste ?', 'Avait-elle le droit d’entrer ?'], ['Où regarder', 'Les terres, les dettes, les corvées', 'Les traités, l’accord de 1951'], ['Le piège', 'Dire que la réponse à l’une…', '… répond aussi à l’autre']]})
TIT = {'2.1': 'Mars 2008 : deux récits', '3.1': 'Qui a enquêté, et comment'}
fil = {'1.0': '变', '1.1': '约', '1.2': '走', '1.3': '山', '1.4': '田', '1.5': '数', '1.6': '变', '2.0': '开', '2.1': '火', '2.2': '寺', '2.3': '学', '2.4': '语', '2.5': '路', '2.6': '传', '3.0': '问', '3.1': '听', '3.2': '门', '3.3': '话', '3.4': '问', '3.5': '史'}
for P in M.parties:
    for e in P['ecrans']:
        e['fil'] = fil[e['id']]
        for b in e['blocs']:
            if b['k'] == 'fig' and b['f'].get('t') == '': b['f']['t'] = TIT[e['id']].replace(' :', '\u00a0:')
if __name__ == '__main__':
    M.sourcer('tibet2.txt')
    M.emettre({'拉萨', '理塘', '果洛'})
