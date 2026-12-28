# -*- coding: utf-8 -*-
"""Le futur (série Société). Texte : textes/module-futur.md."""
from hist_lib import Module
from fonds import asie, plaine, lieu, lieua, habiller, photo, oeuvre, PL, WM, CC0, BYSA, BYSA3, BY2, BY3, DP, commons
LEX = {
'小康': ('xiǎokāng', 'La « petite aisance » : avoir de quoi vivre sans être riche.', 'n'), '大同': ('dàtóng', 'La « Grande Unité », vieux rêve d’un monde juste.', 'n'),
'内卷': ('nèijuǎn', 'la course épuisante où personne ne gagne', 'm'), '躺平': ('tǎngpíng', 's’allonger à plat, refuser la course', 'm'), '松弛感': ('sōngchígǎn', 'l’air détendu', 'm'),
'郝景芳': ('Hǎo Jǐngfāng', 'Hao Jingfang, romancière de science-fiction.', 'n'), '孝': ('xiào', 'La piété filiale : le devoir envers ses parents.', 'n'), '候鸟老人': ('hòuniǎo lǎorén', 'Les « vieux oiseaux migrateurs » : les retraités qui passent l’hiver au sud.', 'n'),
'俞孔坚': ('Yú Kǒngjiān', 'Yu Kongjian, architecte paysagiste, mort en 2025.', 'n'), '海绵城市': ('hǎimián chéngshì', 'la ville éponge', 'm'), '南水北调': ('Nánshuǐ Běidiào', 'Le projet qui mène l’eau du Sud vers le Nord.', 'n'), '雄安': ('Xióng’ān', 'Xiong’an, ville neuve au sud de Pékin.', 'n'),
'阎学通': ('Yán Xuétōng', 'Yan Xuetong, spécialiste des relations internationales.', 'n'), '郑永年': ('Zhèng Yǒngnián', 'Zheng Yongnian, politologue.', 'n'), '金刻羽': ('Jīn Kèyǔ', 'Keyu Jin, économiste.', 'n'), '赵鼎新': ('Zhào Dǐngxīn', 'Zhao Dingxin, sociologue.', 'n'),
'复兴': ('fùxīng', 'le renouveau', 'm'), '复': ('fù', 'Revenir, de nouveau.', 'n'), '兴': ('xīng', 'Se lever, prospérer.', 'n'), '文艺复兴': ('wényì fùxīng', 'La Renaissance européenne.', 'n'),
'质': ('zhì', 'La qualité, la matière.', 'n'), '質': ('zhì', 'Forme traditionnelle de 质.', 'n'), '貝': ('bèi', 'Le coquillage, monnaie ancienne.', 'n'), '人质': ('rénzhì', 'l’otage', 'm'), '质量': ('zhìliàng', 'la qualité', 'm'),
'创': ('chuàng', 'Créer.', 'n'), '刂': ('dāo', 'Le couteau, à droite d’un caractère.', 'n'), '仓': ('cāng', 'Le grenier ; ici, il donne le son.', 'n'), '创伤': ('chuāngshāng', 'la blessure', 'm'), '创新': ('chuàngxīn', 'innover', 'm'),
'统一': ('tǒngyī', 'unifier ; unification', 'm'), '统一价格': ('tǒngyī jiàgé', 'le prix unique', 'm'), '银发经济': ('yínfà jīngjì', 'L’« économie des cheveux d’argent ».', 'n'), '慢慢来': ('mànmàn lái', 'doucement, prends ton temps', 'm'),
# lieux des cartes
'上海': ('Shànghǎi', 'Shanghai.', 'n'), '广州': ('Guǎngzhōu', 'Canton.', 'n'), '天津': ('Tiānjīn', 'Tianjin, grand port près de Pékin.', 'n'), '北京': ('Běijīng', 'Pékin, la capitale.', 'n'),
}
M = Module('futur', 'module-futur.md', LEX, montre='4', titre='Le futur', sous='La Chine d’ici 2049 : objectifs, difficultés, questions ouvertes')
B = lambda t, v, n: [t, v, n]

# photos : fiches lues, images regardées
F = lambda n: WM + n.replace(' ', '_').replace("'", '%27').replace('"', '%22').replace('?', '%3F').replace('&', '%26')
V = lambda i, alt, leg, titre, lic=DP, auteur='', coupe=False: oeuvre(i, alt, leg, commons(auteur, coupe), F(titre), lic)
M.poser('1.1', 3, photo('Un objectif en fleurs', V('xiaokang-2021', 'Au coin d’une avenue, un décor en plantes et en fleurs : des maisons, des collines, et une stèle avec quatre caractères.', 'Pékin, juin 2021, pour les cent ans du Parti. Sur la stèle : « La petite aisance pour tous ». Rien n’est secret.', '庆祝中国共产党成立100周年北京长安街沿线立体花坛 全面小康.jpg', BYSA, '維基小霸王')))
M.poser('1.2', 2, photo('Le retour d’un fils', V('chunyun-2009', 'Une foule très dense dans le hall d’une gare, sur les escaliers roulants.', 'Rentrer pour le Nouvel An : la gare de l’Ouest, à Pékin, le 25 janvier 2009.', '2009年春运时期的北京西站候车大厅.jpg', BYSA, 'Charlie fong')))
M.poser('2.1', 3, photo('Manger près de chez soi', V('cantine-aines', 'Un bâtiment bas à enseigne rouge, au pied de grands immeubles.', 'Pékin, mars 2023 : une cantine de quartier. Elle propose des repas à petit prix aux personnes âgées.', 'Dongsheng Town Elderly Canteen (20230310102141).jpg', BYSA, 'N509FZ', True)),
  photo('Danser sur la place', V('danse-shenyang', 'Des dizaines de femmes en haut rose et pantalon blanc dansent sur un trottoir, les bras levés.', 'À Shenyang, un soir de juin 2019.', '数十大妈统一着装红衣白裤跳广场舞, 沈阳市, 中国 2019-06-27 19-17-57.jpg', BYSA, 'David290'),
  V('danse-xian', 'La nuit, des gens dansent avec des foulards et des éventails de couleur, devant une pagode éclairée.', 'À Xi’an, un soir d’avril 2016.', "Guangchangwu Xi'an 01.jpg", BYSA, 'KQuhen')),
  photo('L’hiver au chaud', V('sanya-2008', 'Une longue plage de sable, avec quelques baigneurs, des immeubles et des collines au loin.', 'Hainan en plein hiver : une plage de Sanya, en janvier 2008.', 'Dadonghai Beach, Sanya, Hainan Island (10098625104).jpg', CC0, 'Gary Todd')))
M.poser('2.2', 1, photo('Là où naît le Yangtze', V('glacier-tanggula', 'Un grand glacier blanc, tout en pointes, devant une montagne sombre et une plaine verte.', 'Un glacier des monts Tanggula, au Qinghai, en octobre 2008. Il nourrit une des sources du Yangtze.', '长江源头.jpg', auteur='Charlie fong')),
  photo('Le fleuve du grand barrage', V('tsangpo', 'Une rivière claire dans une vallée profonde, sous des montagnes et des nuages.', 'Le Yarlung Tsangpo, au Tibet : c’est le nom du Brahmapoutre du côté chinois.', '雅鲁藏布大峡谷Q30026988.jpg', BYSA, 'Q30026988')))
M.poser('2.2', 5, photo('Les deux en même temps', V('guazhou-eoliennes', 'Des dizaines d’éoliennes blanches alignées sur une plaine noire et sèche.', 'Le vent : à Guazhou, au Gansu, en mai 2013.', 'Guazhou.champs éoliennes.jpg', BYSA3, 'Popolon'),
  V('centrale-shuozhou', 'Des tours de refroidissement et des cheminées qui fument derrière des champs ; un grand pylône.', 'Le charbon : à Shuozhou, au Shanxi, en mai 2010.', 'Shuozhou coal power plant.JPG', BY3, 'Kleineolive')),
  photo('Quand l’eau n’a nulle part où aller', V('zhengzhou-2021', 'Une rue couverte de débris : une armoire électrique arrachée, une voiture échouée.', 'Zhengzhou, le 21 juillet 2021, après de grandes inondations.', 'Damaged Songshan Road in Zhengzhou after Floods.jpg', BYSA, 'Wzl19371')),
  photo('Laisser entrer la pluie', V('yu-kongjian', 'Un homme souriant, en veste noire et chemise rouge.', 'Yu Kongjian, en décembre 2024.', 'Yu Kongjian 2024.jpg', auteur='ambassade des États-Unis en Chine', coupe=True),
  V('parc-qiaoyuan', 'Un parc : une allée de pierre au bord de l’eau, des plantes et de hauts murs couleur de rouille.', 'Le parc Qiaoyuan, à Tianjin, dessiné par son agence. Mai 2011.', 'Tianjin Qiaoyuan Park.jpg', BY2, 'Joshua L')))
M.poser('2.3', 0, photo('Une rivière fabriquée', V('canal-taocha', 'Vue du ciel : un large canal bleu part d’un barrage et traverse une plaine.', 'Le départ du canal, en août 2015. Au fond, le réservoir d’où vient l’eau.', 'South–North Water Transfer Project Central route starting point taocha.jpg', BYSA, 'Nsbdgc')),
  photo('Le canal traverse les villes', V('canal-jiaozuo', 'Un canal aux bords de béton, une clôture, et une longue rangée de tours d’habitation.', 'À Jiaozuo, au Henan, en mars 2023.', '20230331 Central Line of South–North Water Transfer in Jiaozuo.jpg', BYSA, 'Windmemories')))
M.poser('2.3', 1, photo('Une vitrine et un chantier', V('xiongan-gare', 'Une gare immense et très basse, derrière un terrain couvert de filets verts.', 'La gare de Xiong’an, en décembre 2020.', 'West facade of Xiongan Railway Station (20201227143758).jpg', BYSA, 'N509FZ'),
  V('xiongan-chantier', 'Un long bâtiment à toit brun derrière des palissades de chantier vertes.', 'Janvier 2026 : une autre gare de la ville, en construction.', 'South facade of Xiongzhou Station under construction (20260103164554).jpg', BYSA, 'N509FZ')))
M.poser('3.1', 4, photo('Des trains chinois, ailleurs', V('train-bandung', 'Un train à grande vitesse au long nez gris et rouge, le long d’un quai ; une montagne derrière.', 'En Indonésie, en septembre 2023 : le train rapide de Jakarta à Bandung.', 'KCIC400AF and Mount Manglayang.jpg', BYSA, 'NFarras'),
  V('train-nairobi', 'Un train rouge et blanc sur un pont de béton, au-dessus d’une terre rouge.', 'Au Kenya, en juin 2022 : la ligne de Mombasa à Nairobi.', 'Express passenger train on the Mombasa - Nairobi Standard Gauge Railway (SGR).jpg', BYSA, 'TTC dude')))
M.poser('3.2', 3, photo('Un village qui s’est vidé', V('houtouwan', 'Des dizaines de maisons grises et sans vie sur une colline, au bord de la mer.', 'Houtouwan, un village abandonné sur une île, au large de Shanghai, en décembre 2018.', 'Houtouwan 01.jpg', BYSA, 'Milkomède')))
M.poser('3.2', 5, photo('Une plage face au continent', V('kinmen-pieux', 'Une plage à marée basse, traversée par des rangées de pieux pointus ; un îlot et des tours au loin.', 'Kinmen, île tenue par Taïwan, en septembre 2014 : des pieux contre un débarquement.', '遍布反登陆桩的上林海滩 - Anti-landing Spikes on Shanglin Coast - 2014.09 - panoramio.jpg', BYSA3, 'rheins')))
M.poser('3.3', 2, photo('Boire le thé sans regarder l’heure', V('the-chengdu', 'Un jardin ombragé avec un portail à toits relevés ; des gens assis à de petites tables.', 'Une maison de thé dans un parc de Chengdu, en septembre 2015.', 'Teahouse in Peoples Park - Chengdu, China - DSC05348.jpg', CC0, 'Daderot')))
M.poser('4.1', 0, photo('Un train nommé « Renouveau »', V('train-fuxing', 'Un train blanc et rouge à long nez sur un pont, avec des arbres en fleur.', 'Près de Pékin, en mars 2025. Son nom, 复兴号, est écrit sur le côté.', 'CR400AF-2014 with prunus blossoms near Shijingshannan (20250320111231).jpg', BYSA, 'N509FZ')))
M.poser('4.1', 1, photo('Le coquillage qui servait de monnaie', V('cauris', 'Des rangées de petits coquillages percés, dans une vitrine.', 'Des cauris de l’époque des Shang, au musée d’Anyang.', 'Shang Cowrie Money (10197686463).jpg', CC0, 'Gary Todd')))
M.poser('5.1', 2, photo('Vous les avez croisés dans ce cours', V('sogdien-chameau', 'Statuettes vernissées : un homme barbu en manteau jaune et un grand chameau chargé.', 'Un Sogdien et son chameau, en terre cuite, époque des Tang.', 'Tang_Dynasty_sancai_pottery_camel_and_man.JPG', BYSA, 'Gary Lee Todd', True),
  V('kubilai-chasse', 'Peinture : des cavaliers dans une plaine jaune ; au centre, un homme en manteau de fourrure blanche.', 'Kubilai, empereur mongol, à la chasse. Peinture de 1280.', 'Liu-Kuan-Tao-Jagd.JPG')))

# figures : uniquement des chiffres et des dates du texte
M.poser('1.1', 1, {'type': 'frise', 't': 'Les rendez-vous', 'pts': [['2021', 'Cent ans du Parti : la « petite aisance », déclarée atteinte.'], ['2026-2030', 'Le plan actuel : vingt objectifs, pas de chiffre de croissance.'], ['2035', 'Une étape : doubler la production par habitant de 2020.'], ['2049', 'Cent ans de la République populaire.']]})
M.poser('2.1', 0, {'type': 'foule', 't': '« 4-2-1 »', 'l': [['Les parents âgés', '4', 4, 0], ['Le couple', '2', 2, 2], ['L’enfant', '1', 1, 0]], 'n': 'En foncé : le couple, entre les deux.'})
M.poser('2.2', 3, asie('Trois villes basses', [
  lieua('tianjin', 'Tianjin', 8, 4, 'start', '天津', 'La ville est basse, comme Shanghai et Canton.'),
  lieua('shanghai', 'Shanghai', 8, 4, 'start', '上海', 'La ville est basse, comme Canton et Tianjin.'),
  lieua('canton', 'Canton', -8, 4, 'end', '广州', 'La ville est basse, comme Shanghai et Tianjin.')], '', [['e', 160, 137, 'Fleuve Jaune'], ['e', 206, 184, 'Yangtze'], ['l', 92, 178, 'Plateau tibétain']]))
M.poser('2.2', 4, {'type': 'barres', 't': 'Le CO₂ émis depuis 1850, par habitant d’aujourd’hui', 'l': [B('États-Unis', '1 570 tonnes', 1570), B('Union européenne', '680 tonnes', 680), B('Chine', '227 tonnes', 227)], 'max': 1590})
CANAL = 'M188.4 171.6L205.2 161.7L207.7 152.5L211.8 137.8L207.5 130.3L220.8 115.7L221 84.1L231.4 69.1L236.5 60.5L243.5 53.5'
M.poser('2.3', 0, dict(plaine('De l’eau du Sud pour le Nord', [
  lieu('pekin', 'Pékin', 8, -3, 'start', '北京', 'Depuis 2014, l’eau d’un affluent du Yangtze arrive ici, par un canal de plus de mille kilomètres.')], 'Tracé schématique du canal ; il part de la limite du Henan et du Hubei.', [['l', 176, 186, 'Départ du canal']]), trait=CANAL),
  {'type': 'chiffres', 't': 'Le projet en trois nombres', 'l': [['1 000 km', 'et plus : la longueur du canal'], ['90 milliards', 'de mètres cubes et plus déjà transportés en août 2026, par les deux routes'], ['300 000', 'personnes et plus déplacées']]})
habiller(M, {'质': [], '创': [['刂', 'dāo', 'le sens', 'le couteau'], ['仓', 'cāng', 'le son', 'le grenier']]},
  {'1.1': '百', '1.2': '盼', '2.1': '老', '2.2': '冰', '2.3': '水', '3.1': '球', '3.2': '望', '3.3': '问', '4.1': '新', '5.1': '听'})
if __name__ == '__main__':
    import sys, re
    if 'blocs' in sys.argv:
        for P in M.parties:
            for e in P['ecrans']:
                print(e['id'], [(i, b['k'], re.sub('<[^>]+>', '', b.get('t', '') or b.get('h', '') or b.get('c', ''))[:28], len(b.get('_', []))) for i, b in enumerate(e['blocs'])])
        sys.exit()
    M.emettre(figs_mots=('上海', '广州', '天津', '北京'))
