# -*- coding: utf-8 -*-
"""Des origines au bronze (module 1). Texte : textes/module-01-origines.md."""
from hist_lib import Module
from fonds import plaine, photo, oeuvre, WM, asie, lieu, habiller
LEX = {
'秦岭': ('Qínlǐng', 'Les monts Qinling.', 'n'), '淮河': ('Huái hé', 'La rivière Huai.', 'n'),
'黄河': ('Huáng Hé', 'Le fleuve Jaune.', 'n'), '黄土': ('huángtǔ', 'lœss, terre jaune', 'm'), '长江': ('Cháng Jiāng', 'Le Yangtze, « long fleuve ».', 'n'),
'半坡': ('Bànpō', 'Banpo, village du Néolithique, près de Xi’an.', 'n'), '河姆渡': ('Hémǔdù', 'Hemudu, village du Néolithique, près de Ningbo.', 'n'),
'顾颉刚': ('Gù Jiégāng', 'Gu Jiegang, historien chinois.', 'n'), '苏秉琦': ('Sū Bǐngqí', 'Su Bingqi, archéologue chinois.', 'n'),
'满天星斗': ('mǎntiān xīngdǒu', '« Un ciel rempli d’étoiles » : l’image de Su Bingqi pour les cultures du Néolithique.', 'n'),
'仰韶': ('Yǎngsháo', 'La culture de Yangshao, dans la Plaine centrale.', 'n'), '红山': ('Hóngshān', 'La culture de Hongshan, au Nord-Est.', 'n'), '良渚': ('Liángzhǔ', 'La culture de Liangzhu, dans le delta du Yangtze.', 'n'),
'璧': ('bì', 'Un disque de jade percé au centre.', 'n'), '琮': ('cóng', 'Un tube de jade, carré à l’extérieur, rond à l’intérieur.', 'n'),
'秦晖': ('Qín Huī', 'Qin Hui, historien chinois.', 'n'),
'龙山': ('Lóngshān', 'Longshan, nom donné à plusieurs cultures, de 2500 à 1800 av. J.-C. environ.', 'n'), '夯土': ('hāngtǔ', 'terre damée', 'm'),
'马家窑': ('Mǎjiāyáo', 'La culture de Majiayao, au Nord-Ouest.', 'n'), '石峁': ('Shímǎo', 'Shimao, grande cité de pierre au bord de la steppe.', 'n'), '宝墩': ('Bǎodūn', 'La culture de Baodun, dans la plaine de Chengdu.', 'n'),
'汉藏语系': ('Hàn-Zàng yǔxì', 'La famille des langues sino-tibétaines.', 'n'),
'夯': ('hāng', 'damer, tasser la terre', 'm'), '大': ('dà', 'grand', 'm'), '力': ('lì', 'force', 'm'), '夯实基础': ('hāngshí jīchǔ', 'poser des bases solides', 'm'),
'巫': ('wū', 'Le médium, qui parle avec les esprits.', 'n'),
'三过家门而不入': ('sān guò jiāmén ér bú rù', '« Passer trois fois devant chez soi sans entrer » : se donner tout entier à sa tâche.', 'n'),
'炎黄子孙': ('Yán-Huáng zǐsūn', '« Descendants de l’empereur Yan et de l’empereur Jaune » : les Chinois.', 'n'),
'愚公移山': ('Yúgōng yí shān', '« Le vieux fou qui déplace les montagnes » : la persévérance finit par l’emporter.', 'n'),
'五千年文明': ('wǔqiān nián wénmíng', '« Cinq mille ans de civilisation ».', 'n'), '大禹': ('Dà Yǔ', 'Yu le Grand, qui guida les eaux vers la mer.', 'n'),
'塔里木': ('Tǎlǐmù', 'Le Tarim, bassin et désert du sud du Xinjiang.', 'n'),
}
M = Module('origines', 'module-01-origines.md', LEX, montre='4', titre='Des origines au bronze', sous='Villages, jades et premières cités')
M.poser('1.1', 2, plaine('La ligne Qinling-Huai', [], 'Tracé schématique de la ligne.', [['l', 226, 118, 'Au nord : le millet'], ['l', 246, 258, 'Au sud : le riz'], ['l', 118, 134, 'Monts Qinling'], ['e', 262, 184, 'Huai']], ligne=True))
M.poser('1.2', 0, photo('Un village entouré d’un fossé', oeuvre('jiangzhai', 'Maquette vue d’en haut : des dizaines de petites maisons rondes ou carrées au toit de chaume, quelques grandes maisons, des enclos, et un fossé sur le bord.', 'Maquette de Jiangzhai, un village de la même époque que Banpo, lui aussi près de Xi’an. Le fossé longe le village, à gauche.', 'Photo Gary Lee Todd, Wikimedia Commons', WM + 'Jiangzhai_settlement_model,_Yangshao_culture,_Lintong,_Shaanxi.jpg', ('CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/deed.fr'))),
 photo('Un visage et des poissons', oeuvre('bol-banpo', 'Bol de terre rouge. À l’intérieur, un visage rond peint en noir, avec des poissons de chaque côté.', 'Bol peint, style de Banpo, 4800-4300 av. J.-C., Musée de la Capitale, Pékin.', 'Photo Rosemania, Wikimedia Commons (recadrée)', WM + 'Banpo_bowl.jpg', ('CC BY 2.0', 'https://creativecommons.org/licenses/by/2.0/deed.fr'))))
M.poser('1.2', 1, photo('Des maisons sur pilotis', oeuvre('hemudu', 'Maquette de longues maisons de bois et de chaume, posées sur des pilotis, avec des arbres et des habitants.', 'Hemudu, maquette du Field Museum de Chicago. C’est une reconstitution.', 'Photo Adelehant, Wikimedia Commons (recadrée)', WM + 'Hemudu-Diorama-Aaron-Delehanty.jpg', ('CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/deed.fr'))),
 photo('Des bois qui s’emboîtent', oeuvre('bois-hemudu', 'Trois vieux poteaux de bois, taillés en pointe carrée au sommet ; celui du milieu est percé d’un trou.', 'Pièces de bois trouvées à Hemudu. L’extrémité taillée entre dans le trou d’une autre pièce.', 'Photo Siyuwj, Wikimedia Commons (recadrée)', WM + 'Wood_component_unearthed_at_Hemudu_Site.jpg', ('CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/deed.fr'))))
M.poser('1.2', 1, plaine('Deux villages, il y a 6 000 ans', [
  lieu('banpo', 'Banpo', 0, -13, 'middle', '半坡', 'Un village entouré d’un fossé, près de l’actuelle Xi’an. On y mange du millet, du porc et du poisson.'),
  lieu('hemudu', 'Hemudu', -4, 21, 'middle', '河姆渡', 'Un village sur pilotis, près de l’actuelle Ningbo. On y mange du riz, du poisson et des châtaignes d’eau.')]))
M.poser('1.3', 3, plaine('Trois foyers parmi d’autres', [
  lieu('yangshao', 'Yangshao', 0, -13, 'middle', '仰韶', 'Dans la Plaine centrale, vers 5000-3000 av. J.-C. : de grandes poteries peintes.'),
  lieu('hongshan', 'Hongshan', 0, 23, 'middle', '红山', 'Au Nord-Est, vers 4700-2900 av. J.-C. : des dragons de jade enroulés et des lieux de culte.'),
  lieu('liangzhu', 'Liangzhu', -11, 4, 'end', '良渚', 'Dans le delta du Yangtze, vers 3300-2300 av. J.-C. : une cité, des barrages, des jades finement gravés.')], 'Chaque point est le lieu qui a donné son nom à la culture.'),
 {'type': 'durees', 't': 'Ils se succèdent et se croisent', 'de': -5000, 'a': -2000, 'bornes': ['5000 av. J.-C.', '2000 av. J.-C.'], 'l': [['Yangshao', '5000-3000', -5000, -3000], ['Hongshan', '4700-2900', -4700, -2900], ['Liangzhu', '3300-2300', -3300, -2300]], 'n': 'Dates approximatives, av. J.-C.'})
M.poser('2.1', 0, {'type': 'chiffres', 't': 'Un chantier de 5 000 ans', 'l': [['300', 'hectares environ pour la ville'], ['2,88 millions', 'de mètres cubes de terre remués'], ['3 000', 'personnes, pendant près de huit ans']]})
M.poser('2.2', 0, {'type': 'chaine', 't': 'Un raisonnement trop simple', 'l': ['Le fleuve Jaune est dangereux.', 'Il faut des digues géantes.', 'Donc un chef tout-puissant.', 'Donc un État autoritaire, hier comme aujourd’hui.'], 'n': 'C’est l’idée que cet écran discute. Les faits lui résistent mal.'})
M.poser('2.3', 1, {'type': 'chaine', 't': 'La terre damée', 'l': ['On verse la terre entre des planches.', 'On la frappe.', 'On recommence, couche après couche.', 'Le mur devient très dur.']})
M.poser('3.1', 3, asie('Au milieu de l’Asie', [
  [172.7, 161.9, 'Majiayao', -4, 21, 'middle', '马家窑', 'Environ 3300-2000 av. J.-C. : des jarres couvertes de spirales noires.'],
  [207.1, 138.7, 'Shimao', 11, 4, 'start', '石峁', 'Une immense cité de pierre, vers 2300-1800 av. J.-C., là où l’on croyait qu’il n’y avait presque rien.']],
  noms=[['l', 180, 86, 'Steppes'], ['l', 84, 175, 'Plateau tibétain'], ['l', 62, 118, 'Oasis du Tarim'], ['l', 238, 160, 'Plaine centrale']]),
 {'type': 'durees', 't': 'Du Néolithique au métal', 'de': -3500, 'a': -1500, 'bornes': ['3500 av. J.-C.', '1500 av. J.-C.'], 'l': [['Majiayao', '3300-2000', -3300, -2000], ['Longshan', '2500-1800', -2500, -1800], ['Shimao', '2300-1800', -2300, -1800], ['Le métal au Nord-Ouest', '2200-1600', -2200, -1600]], 'n': 'Dates approximatives, av. J.-C.'})
M.poser('3.2', 2, asie('Deux mondes loin de la Plaine centrale', [
  [95.1, 120.2, 'Tarim', 0, -13, 'middle', '塔里木', 'La sécheresse a conservé des corps vieux d’environ 4 000 ans, avec leurs vêtements de laine et leurs chapeaux de feutre.'],
  [171.7, 196.0, 'Baodun', 0, 22, 'middle', '宝墩', 'Dans la plaine de Chengdu : de grandes enceintes, du riz dans les terres humides et du millet sur les terres sèches.']],
  noms=[['l', 180, 92, 'Désert de Gobi'], ['e', 178, 137, 'Fleuve Jaune'], ['e', 214, 212, 'Yangtze']]))
M.poser('4.1', 1, {'type': 'chiffres', 't': 'Ce que dit l’étude de 2019', 'l': [['109', 'langues comparées'], ['5 900 ans', 'environ depuis la séparation de la famille'], ['Plusieurs siècles', 'de marge d’erreur']]})
M.poser('2.1', 1, photo('Le disque et le tube', 
  oeuvre('bi', 'Disque de jade vert sombre, percé d’un trou rond au centre.', 'Disque bi, culture de Liangzhu, 3300-2200 av. J.-C. Il mesure 32 centimètres.', 'Musée de Cleveland', 'https://clevelandart.org/art/1917.974'),
  oeuvre('cong', 'Haut tube de jade noir, carré à l’extérieur, avec des bandes gravées aux angles.', 'Tube cong, culture de Liangzhu, vers 2400 av. J.-C. Des visages simples ornent les angles.', 'Metropolitan Museum, New York', 'https://www.metmuseum.org/art/collection/search/72376')))
M.poser('2.3', 0, photo('Une coupe noire de Longshan', oeuvre('longshan', 'Coupe noire à haut pied, aux parois très fines.', 'Coupe à pied, Shandong, 2400-1900 av. J.-C. Elle mesure 17,8 centimètres.', 'Metropolitan Museum, New York', 'https://www.metmuseum.org/art/collection/search/42698')))
M.poser('3.1', 2, photo('Des spirales noires', oeuvre('majiayao', 'Grande jarre de terre ocre couverte de spirales noires.', 'Jarre de Majiayao, 3300-2650 av. J.-C.', 'Musée de Cleveland', 'https://clevelandart.org/art/2004.64')))
M.poser('1.3', 3, photo('Un dragon enroulé', oeuvre('dragon', 'Petit jade pâle, en forme d’animal enroulé sur lui-même, avec un trou au milieu.', 'Dragon de jade, culture de Hongshan, musée de Shanghai.', 'Photo Gary Lee Todd, Wikimedia Commons (recadrée)', WM + 'Hongshan_Culture_Jade_Pig_Dragon_01.jpg')))
M.poser('2.3', 1, photo('Les couches se voient encore', oeuvre('terre-damee', 'Mur de terre jaune, haut et droit, fait de dizaines de couches horizontales très régulières.', 'Mur de terre damée à Xinzheng, dans le Henan. Il est plus récent, 770-230 av. J.-C. environ, mais la technique est la même.', 'Photo Gary Todd, Wikimedia Commons (recadrée)', WM + 'Xinzheng_Ancient_City_Wall_of_Rammed_Earth,_Eastern_Zhou,_c._770-230_BC.jpg')))
M.poser('3.1', 3, photo('Les pierres de Shimao', oeuvre('shimao', 'Bas d’un mur de grosses pierres ; l’une d’elles est sculptée de visages et d’animaux.', 'Mur de Shimao, avec une pierre sculptée.', 'Photo Bilaterian, Wikimedia Commons', WM + 'Wall_at_the_Shimao_Neolithic_Site_in_Shaanxi,_China.jpg', ('CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/deed.fr'))))
habiller(M, {'夯': [['大', 'dà', 'en haut', 'grand'], ['力', 'lì', 'en bas', 'la force']], '巫': []},
 {'1.1': '米', '1.2': '村', '1.3': '星', '2.1': '玉', '2.2': '水', '2.3': '土', '3.1': '路', '3.2': '沙', '4.1': '语', '4.2': '夯', '5.1': '禹'})
M.emettre(figs_mots=('塔里木',))
