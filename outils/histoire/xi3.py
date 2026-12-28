# -*- coding: utf-8 -*-
"""De 2021 à 2026 (module 13C). Texte : textes/module-13C-2021-2026.md."""
from hist_lib import Module
from fonds import asie, lieua, habiller, photo, oeuvre, WM, CC0, BYSA, BYSA3, BY2, BY3, BY4, DP, commons
LEX = {
'白纸': ('báizhǐ', 'la feuille blanche', 'm'), '恒大': ('Héngdà', 'Evergrande, géant de l’immobilier.', 'n'), '内卷': ('nèijuǎn', 'la course épuisante où personne ne gagne', 'm'), '躺平': ('tǎngpíng', 's’allonger à plat, refuser la course', 'm'),
'共同富裕': ('gòngtóng fùyù', 'La « prospérité commune ».', 'n'), '新三样': ('xīn sān yàng', 'Les « trois nouveaux » : voitures électriques, batteries, panneaux solaires.', 'n'),
'深度求索': ('Shēndù Qiúsuǒ', 'DeepSeek, entreprise d’intelligence artificielle de Hangzhou.', 'n'), '规划': ('guīhuà', 'la programmation, le plan d’ensemble', 'm'), '计划': ('jìhuà', 'le plan, le projet', 'm'),
'稀土': ('xītǔ', 'les terres rares', 'm'), '全球南方': ('quánqiú nánfāng', 'Le « Sud global ».', 'n'), '台湾': ('Táiwān', 'Taïwan.', 'n'), '赖清德': ('Lài Qīngdé', 'Lai Ching-te, président à Taipei.', 'n'),
'卷': ('juǎn', 'enrouler', 'm'), '太卷了': ('tài juǎn le', 'quelle course épuisante !', 'm'), '试卷': ('shìjuàn', 'la copie d’examen', 'm'),
'躺': ('tǎng', 'être allongé', 'm'), '身': ('shēn', 'le corps', 'm'), '尚': ('shàng', 'Encore ; ici, il donne le son.', 'n'), '躺赢': ('tǎngyíng', 'gagner sans se lever', 'm'),
'共': ('gòng', 'ensemble', 'm'), '共同': ('gòngtóng', 'commun', 'm'), '共和国': ('gònghéguó', 'la république', 'm'), '共产党': ('gòngchǎndǎng', 'le parti communiste', 'm'),
'打工人': ('dǎgōngrén', 'les bosseurs', 'm'), '摆烂': ('bǎilàn', 'ne plus faire d’efforts', 'm'), '润': ('rùn', 'Lisse ; en argot, partir vivre à l’étranger.', 'n'), '搭子': ('dāzi', 'le compagnon pour une seule activité', 'm'), '饭搭子': ('fàndāzi', 'le compagnon de repas', 'm'), '旅游搭子': ('lǚyóu dāzi', 'le compagnon de voyage', 'm'),
'未富先老': ('wèi fù xiān lǎo', '« Vieux avant d’être riche ».', 'n'),
# lieux des cartes
'上海': ('Shànghǎi', 'Shanghai.', 'n'), '乌鲁木齐': ('Wūlǔmùqí', 'Urumqi, capitale du Xinjiang.', 'n'), '台北': ('Táiběi', 'Taipei, siège du gouvernement de Taïwan.', 'n'), '北京': ('Běijīng', 'Pékin, la capitale.', 'n'),
}
M = Module('xi3', 'module-13C-2021-2026.md', LEX, montre='3', titre='De 2021 à 2026', sous='Logement, jeunesse, voitures électriques, Taïwan, IA')
B = lambda t, v, n: [t, v, n]

# photos : fiches lues, images regardées
F = lambda n: WM + n.replace(' ', '_').replace("'", '%27').replace('"', '%22').replace('?', '%3F').replace('&', '%26')
V = lambda i, alt, leg, titre, lic=DP, auteur='', coupe=False: oeuvre(i, alt, leg, commons(auteur, coupe), F(titre), lic)
M.poser('1.1', 0, photo('Shanghai, fermée puis rouverte', V('shanghai-yu-2022', 'Vue du ciel : des toits gris anciens et des cours vides.', 'Avril 2022 : le quartier du jardin Yu, sans personne dans les cours.', 'Yu Garden during lockdown-202204 by CNS.png', BY3, 'China News Service'),
  V('shanghai-barrieres-2022', 'La nuit, un policier de dos devant des barrières.', 'Le 31 mai 2022, tard le soir : on enlève les barrières.', 'Police remove blocks at the Bund-20220531.png', BY3, 'China News Service')))
M.poser('1.1', 1, photo('Des bougies pour les morts d’Urumqi', V('bougies-2022', 'La nuit, des étudiants en cercle autour de bougies posées en forme de cœur ; les visages sont floutés.', 'Le 27 novembre 2022, des étudiants de l’université Jiaotong du Sud-Ouest. Les visages ont été floutés.', '西南交通大学学生悼念乌鲁木齐火灾逝者 10.jpg', CC0, 'Date20221127')),
  photo('Des feuilles blanches sur un mot', V('feuilles-blanches', 'De grands caractères rouges sur une pelouse ; des feuilles blanches sont collées sur deux d’entre eux.', 'Le 27 novembre 2022, à l’université Xidian : les feuilles sont collées sur le mot « liberté », une des valeurs officielles affichées par l’État.', 'Blank Paper Stuck on “Freedom” the Slogan Board in Xidian University as Protest, Nov 27 2022 (cropped).jpg', BYSA, 'A Chinese ID', True)))
M.poser('1.2', 1, photo('Des tours signées Evergrande', V('evergrande-tours', 'Une dizaine de tours beiges très hautes au bord d’un carrefour ; de grands caractères rouges sur les façades.', 'Au Henan, en mars 2021. Le nom du constructeur et un numéro de téléphone sont écrits sur les façades.', '20210305 Residential buildings developed by Evergrande in Yuanyang.jpg', BYSA, 'Windmemories')))
M.poser('1.2', 2, photo('Un chantier abandonné', V('evergrande-inacheve', 'Des dizaines de maisons et d’immeubles en béton nu, sans fenêtres, au pied d’une montagne.', 'Au Henan, en juillet 2025 : un grand projet d’Evergrande, laissé inachevé.', '20250719 Yuntaishan Evergrande Healthy Land 04.jpg', BYSA, 'Windmemories')),
  photo('Devant le siège', V('evergrande-siege', 'Une grille avec le mot « police » devant un mur qui porte le nom de l’entreprise.', 'Canton, avril 2022 : des barrières de police devant l’entrée d’Evergrande.', 'Evergrande Guangzhou headquarters fenced by police.jpg', BYSA, 'Nrya')))
M.poser('1.3', 3, photo('En bleu, en jaune', V('livreurs-yanji', 'Deux livreurs à scooter, de dos, l’un avec un casque bleu, l’autre avec un casque jaune.', 'Avril 2024, à Yanji : deux livreurs attendent le feu vert.', 'Two Meituan and Eleme food delivery workers in Yanji 20240428161440.jpg', BYSA, 'TurnOnTheNight'),
  V('livreur-repos', 'La nuit, un livreur en jaune est couché sur son scooter et regarde son téléphone.', 'Février 2024 : une pause sur le scooter.', 'Meituan delivery rider resting on his scooter, China (2024).jpg', BY4, 'Kristoffer Trolle')))
M.poser('1.3', 4, photo('Un café', V('cafe-fuzhou', 'Un bâtiment rond en brique, avec une enseigne de café et des plantes devant.', 'À Fuzhou, en juin 2025. L’enseigne dit « le café de la poste ».', 'Post Coffee, Taijiang, Fuzhou, 2025-06-20.jpg', BY4, 'CatOnMars')))
M.poser('1.4', 3, photo('Tous les âges en une image', V('pyramide-2026', 'Un graphique : une barre par âge, les hommes en bleu à gauche, les femmes en rouge à droite. Les barres du bas sont courtes.', 'La population par âge en 2026, d’après des données de l’ONU : les plus jeunes en bas, les plus vieux en haut. En bas, les barres raccourcissent.', 'Population pyramid China 2026.png', CC0, 'Mishomp')))
M.poser('2.1', 1, photo('Une voiture, une prise', V('byd-seagull', 'Une petite voiture jaune vif dans un salon, entourée de visiteurs.', 'Un petit modèle électrique chinois, présenté en avril 2023.', 'BYD Seagull 001.jpg', BYSA, 'JustAnotherCarDesigner'),
  V('borne-recharge', 'Une borne verte et blanche avec un câble noir, au bord d’une pelouse.', 'Une borne de recharge à Dalian, en mai 2021.', '国家电网充电桩.jpg', BYSA, 'Super Wang')))
M.poser('2.1', 2, photo('Une centrale au charbon', V('centrale-shuozhou', 'Des tours de refroidissement et des cheminées qui fument derrière des champs ; un grand pylône.', 'À Shuozhou, au Shanxi, en mai 2010.', 'Shuozhou coal power plant.JPG', BY3, 'Kleineolive')))
M.poser('2.1', 3, photo('Le vent du désert', V('guazhou-eoliennes', 'Des dizaines d’éoliennes blanches alignées sur une plaine noire et sèche.', 'À Guazhou, au Gansu, en mai 2013 : plus de deux cents éoliennes.', 'Guazhou.champs éoliennes.jpg', BYSA3, 'Popolon')),
  photo('Le soleil, vu de l’espace', V('tengger-solaire', 'Image de satellite : un désert brun, avec de grands rectangles sombres.', 'Le désert de Tengger, en février 2018. Les rectangles sombres sont des panneaux solaires.', 'Tengger Desert Solar Park.jpg', auteur='USGS et NASA, Landsat', coupe=True)))
M.poser('3.1', 0, photo('Des poudres très recherchées', V('terres-rares', 'Six petits tas de poudre, blancs, jaunes, gris et noirs.', 'Six terres rares, dont le néodyme et le samarium.', 'Rareearthoxides.jpg', auteur='Peggy Greb, ministère américain de l’Agriculture')),
  photo('D’où elles viennent', V('bayan-obo', 'Image de satellite : deux grands trous gris et des tas en forme de feuilles, dans une steppe sèche.', 'La mine de Bayan Obo, en Mongolie-Intérieure, vue de l’espace en 2006. En haut, deux immenses trous. La végétation apparaît en rouge.', 'Baiyunebo ast 2006181.jpg', auteur='NASA')))
M.poser('3.2', 0, photo('La voix de Pékin, face à la mer', V('xiamen-slogan', 'Le soir, d’immenses caractères rouges sur une armature de métal, derrière des palmiers.', 'Au bord de la mer, à Xiamen, en 2017 : « Un pays, deux systèmes : unifier la Chine ». Le panneau date de 1999.', 'Xiamen 一国两制统一中国 20170725.jpg', BYSA, 'Tyg728')))
M.poser('3.2', 1, photo('Le palais présidentiel, à Taipei', V('taipei-presidence', 'Un grand bâtiment de brique rouge et de pierre, avec une haute tour au centre.', 'Le bureau du président, en mai 2014.', 'Taipei Taiwan Presidential-Office-Building-01.jpg', BYSA3, 'CEphoto, Uwe Aranas')))
M.poser('3.2', 2, photo('Un jour ordinaire', V('taipei-marche', 'Un étal de fruits dans une rue : des pommes, des mangues, des sacs roses.', 'Un marchand de fruits à Taipei, en juin 2019.', 'Fruit stall on a market street, Taipei, June 2019.jpg', BYSA, 'NevinThompson')))
M.poser('4.1', 0, photo('Un livre qui s’enroule', V('livre-bambou', 'Un livre fait de fines lamelles de bambou attachées par des fils, couvertes de caractères.', 'Une copie de L’Art de la guerre sur des lamelles de bambou, ouverte. Un tel livre se range roulé.', 'Bamboo book - unfolded - UCR.jpg', BY2, 'vlasta2')))
M.poser('5.1', 4, photo('L’envoyé anglais attend l’empereur', V('qianlong-1793', 'Aquarelle : une longue file de gens en costume devant une grande tente ronde, au pied de collines.', '1793 : l’empereur arrive vers sa tente pour recevoir l’ambassade. Dessin de William Alexander.', 'The Approach of the Emperor of China to His Tent in Tartary to Receive the British Ambassador (brightened).jpg')))

# figures : uniquement des chiffres et des dates du texte
M.poser('1.1', 1, asie('Deux villes en 2022', [
  lieua('shanghai', 'Shanghai', 9, 5, 'start', '上海', 'Au printemps 2022, ses 25 millions d’habitants sont enfermés environ deux mois.'),
  lieua('urumqi', 'Urumqi', 0, -9, 'middle', '乌鲁木齐', 'En novembre 2022, un incendie y fait dix morts. La ville est confinée depuis des mois.'),
  lieua('pekin', 'Pékin', -7, -2, 'end')], '', [['e', 160, 137, 'Fleuve Jaune'], ['e', 206, 184, 'Yangtze']]))
M.poser('1.1', 3, {'type': 'barres', 't': 'Un bilan, des estimations', 'l': [B('État : morts à l’hôpital', '59 938', 60), B('Études, au moins', '0,7 million', 700), B('Études, au plus', '1,9 million', 1900)], 'max': 1920, 'n': 'On ne compte pas la même chose : l’État laisse de côté les morts à domicile.'})
M.poser('1.2', 0, {'type': 'foule', 't': 'La richesse des familles des villes, en 2019', 'l': [['Le logement', 'près de 60 sur 100', 100, 60]], 'n': 'En foncé : la part du logement.'})
M.poser('1.2', 3, {'type': 'frise', 't': 'La chute d’un géant', 'pts': [['2020', 'L’État limite les dettes des constructeurs.'], ['2021', 'Evergrande ne peut plus payer.'], ['2022', 'Des familles cessent de rembourser leur prêt.'], ['Août 2026', 'Le fondateur est condamné à la prison à vie.']]})
M.poser('1.3', 0, {'type': 'foule', 't': 'Les jeunes qui cherchent un emploi', 'l': [['Novembre 2026', 'environ 17 sur 100', 100, 17]], 'n': 'Citadins de 16 à 24 ans qui ne sont plus étudiants. Chiffre exact : 16,7 %.'})
M.poser('1.4', 0, {'type': 'barres', 't': 'Une année, 2025', 'l': [B('Naissances', '7,9 millions', 7.9), B('Décès', '11,3 millions', 11.3)], 'max': 11.4})
M.poser('1.5', 1, {'type': 'barres', 't': 'Ce que l’on gagne en moyenne, en 2025', 'l': [B('À la campagne', '1', 10), B('En ville', '2,3 fois plus', 23)], 'max': 23.2})
M.poser('1.5', 2, {'type': 'frise', 't': 'Au sommet du pouvoir', 'pts': [['Octobre 2022', 'Xi Jinping commence un troisième mandat à la tête du Parti.'], ['À partir de 2023', 'Des ministres, puis les plus hauts généraux sont écartés.'], ['Septembre 2026', 'Le premier vice-président de la Commission militaire est exclu du Parti.']]})
M.poser('2.1', 1, {'type': 'foule', 't': 'Les voitures neuves, en novembre 2026', 'l': [['Sur trois voitures', 'deux', 3, 2]], 'n': 'En foncé : électriques ou hybrides rechargeables.'})
M.poser('2.1', 3, asie('Le vent à l’ouest, les villes à l’est', [
  lieua('guazhou', 'Guazhou', 0, -8, 'middle'), lieua('tengger', 'Désert de Tengger', -8, 12, 'end'), lieua('pekin', 'Pékin', 7, -3), lieua('shanghai', 'Shanghai', 8, 4), lieua('canton', 'Canton', 7, 12)],
  'À l’ouest, les lieux des deux photos. À l’est, trois grandes villes.', [['l', 84, 92, 'Soleil et vent'], ['l', 226, 160, 'Villes et usines']]))
M.poser('2.2', 2, {'type': 'chiffres', 't': 'Deux mots, deux façons de planifier', 'l': [['计划', 'le mot d’avant ; dans les années 1950, un ordre à chaque usine'], ['规划', 'le mot d’aujourd’hui : une programmation']]})
M.poser('3.1', 0, {'type': 'frise', 't': 'Coup pour coup', 'pts': [['Octobre 2022', 'Washington interdit de vendre à la Chine les puces les plus avancées.'], ['2025', 'Les droits de douane dépassent un moment 100 %. Pékin répond avec les terres rares.'], ['2026', 'Des trêves sont prolongées. Les deux présidents se rencontrent quatre fois.']]})
M.poser('3.1', 3, {'type': 'chiffres', 't': 'La Chine et le Sud', 'l': [['5 à 11', 'pays : les BRICS s’agrandissent'], ['53', 'pays africains vendent en Chine sans droits de douane, depuis mai 2026']]})
M.poser('3.2', 0, asie('De chaque côté du détroit', [
  lieua('taipei', 'Taipei', 8, 0, 'start', '台北', 'Siège du gouvernement de Taïwan. Le président Lai Ching-te a été élu en 2024 avec 40 % des voix.'),
  lieua('pekin', 'Pékin', -8, 4, 'end', '北京', 'Pékin dit que Taïwan fait partie de la Chine. Il préfère une réunification pacifique et n’exclut pas la force.')], 'Aucune limite n’est tracée : le statut de l’île est disputé.', [['l', 298, 246, 'Taïwan'], ['e', 160, 137, 'Fleuve Jaune'], ['e', 206, 184, 'Yangtze']]))
M.poser('3.2', 2, {'type': 'barres', 't': 'Que veulent les habitants de Taïwan ?', 'l': [B('Garder la situation actuelle', '63 %', 63), B('Une indépendance rapide', '7 %', 7), B('Une unification rapide', '4 %', 4)], 'max': 64, 'n': 'Sondage du quotidien United Daily News, mai 2026. Le reste : d’autres réponses.'})
M.poser('3.2', 3, {'type': 'frise', 't': 'L’île en quatre temps', 'pts': [['Bien avant', 'Des peuples austronésiens y vivent.'], ['Sous les Qing', 'L’île est chinoise.'], ['De 1895 à 1945', 'Elle est japonaise.'], ['1949', 'Le gouvernement battu s’y réfugie.']]})
habiller(M, {'卷': [], '躺': [['身', 'shēn', 'le sens', 'le corps'], ['尚', 'shàng', 'le son', 'encore']], '共': []},
  {'1.1': '纸', '1.2': '房', '1.3': '卷', '1.4': '老', '1.5': '富', '2.1': '电', '2.2': '智', '3.1': '南', '3.2': '岛', '4.1': '躺', '5.1': '问'})
if __name__ == '__main__':
    import sys, re
    if 'blocs' in sys.argv:
        for P in M.parties:
            for e in P['ecrans']:
                print(e['id'], [(i, b['k'], re.sub('<[^>]+>', '', b.get('t', '') or b.get('h', '') or b.get('c', ''))[:28], len(b.get('_', []))) for i, b in enumerate(e['blocs'])])
        sys.exit()
    M.emettre(figs_mots=('上海', '乌鲁木齐', '台北', '北京'))
