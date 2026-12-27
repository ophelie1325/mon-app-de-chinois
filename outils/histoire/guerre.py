# -*- coding: utf-8 -*-
"""Quatorze ans de guerre, puis la guerre civile (module 11B). Texte : textes/module-11B-guerre-revolution.md."""
from hist_lib import Module
from fonds import plaine, asie, lieu, lieua, habiller, RP, NE, _l, photo, oeuvre, WM, CC0, BYSA, BYSA2, BYSA25, BYSA3, BY2, BY3, BY4, DP, commons
LEX = {
'张学良': ('Zhāng Xuéliáng', 'Zhang Xueliang, général qui arrête Tchang Kaï-chek en 1936.', 'n'), '卢沟桥': ('Lúgōuqiáo', 'Le pont Lugou, près de Pékin.', 'n'), '抗日战争': ('Kàng Rì zhànzhēng', 'La guerre de résistance contre le Japon.', 'n'), '南京大屠杀': ('Nánjīng dà túshā', 'Le massacre de Nankin, en 1937.', 'n'),
'重庆': ('Chóngqìng', 'Chongqing, capitale pendant la guerre.', 'n'), '花园口': ('Huāyuánkǒu', 'Huayuankou, où la digue est ouverte en 1938.', 'n'), '刘震云': ('Liú Zhènyún', 'Liu Zhenyun, écrivain du Henan.', 'n'), '傅作义': ('Fù Zuòyì', 'Fu Zuoyi, général qui négocie à Pékin.', 'n'),
'中华人民共和国': ('Zhōnghuá Rénmín Gònghéguó', 'La République populaire de Chine.', 'n'), '台湾': ('Táiwān', 'Taïwan.', 'n'), '二二八': ('Èr-Èrbā', 'Le soulèvement du 28 février 1947. Mot à mot : « deux, deux, huit ».', 'n'),
'军': ('jūn', 'L’armée.', 'n'), '軍': ('jūn', 'Forme traditionnelle de 军.', 'n'), '車': ('chē', 'Le char, la voiture ; forme traditionnelle de 车.', 'n'), '军人': ('jūnrén', 'militaire', 'm'), '冠军': ('guànjūn', 'champion', 'm'),
'权': ('quán', 'Le pouvoir, le droit.', 'n'), '權': ('quán', 'Forme traditionnelle de 权.', 'n'), '木': ('mù', 'L’arbre, élément de sens.', 'n'), '雚': ('guàn', 'L’élément de son de 權.', 'n'), '权力': ('quánlì', 'le pouvoir', 'm'), '权利': ('quánlì', 'un droit', 'm'), '人权': ('rénquán', 'les droits humains', 'm'),
'蒋介石': ('Jiǎng Jièshí', 'Tchang Kaï-chek.', 'n'), '孙中山': ('Sūn Zhōngshān', 'Sun Yat-sen.', 'n'), '七七事变': ('Qī-Qī shìbiàn', '« L’incident du 7 juillet » 1937. 七七 : le 7 du 7ᵉ mois.', 'n'), '统一': ('tǒngyī', 'réunifier ; réunification', 'm'),
# lieux des cartes
'沈阳': ('Shěnyáng', 'Shenyang, dans le Nord-Est.', 'n'), '西安': ('Xī’ān', 'Xi’an.', 'n'), '上海': ('Shànghǎi', 'Shanghai.', 'n'), '南京': ('Nánjīng', 'Nankin, la capitale en 1937.', 'n'), '北京': ('Běijīng', 'Pékin.', 'n'), '天津': ('Tiānjīn', 'Tianjin, le port de Pékin.', 'n'),
'昆明': ('Kūnmíng', 'Kunming, au Yunnan.', 'n'), '河南': ('Hénán', 'Le Henan, province du Centre.', 'n'), '淮海': ('Huáihǎi', 'Huaihai : la région entre la Huai et la mer.', 'n'), '东北': ('Dōngběi', 'Le Nord-Est.', 'n'), '金门': ('Jīnmén', 'L’île de Kinmen, tout près de la côte du Fujian.', 'n'), '缅甸': ('Miǎndiàn', 'la Birmanie', 'm'),
}
M = Module('guerre', 'module-11B-guerre-revolution.md', LEX, montre='3', titre='Quatorze ans de guerre, puis la guerre civile', sous='Une autre Seconde Guerre mondiale')
B = lambda t, v, n: [t, v, n]

# photos : fiches lues, images regardées
F = lambda n: WM + n.replace(' ', '_').replace("'", '%27').replace('"', '%22').replace('?', '%3F')
V = lambda i, alt, leg, titre, lic=DP, auteur='', coupe=False: oeuvre(i, alt, leg, commons(auteur, coupe), F(titre), lic)
M.poser('1.1', 1, photo('Septembre 1931, près de Shenyang', V('rail-1931', 'Photo ancienne : des hommes en costume debout près d’une voie ferrée.', 'Des experts japonais montrent le « sabotage » : un prétexte fabriqué par leur propre armée.', '193109 mukden incident railway sabotage.jpg'),
  V('shenyang-1931', 'Photo ancienne : des cavaliers casqués, vus de dos, dans une rue de vieilles maisons.', 'La cavalerie japonaise entre dans Shenyang.', 'Mukden 1931 japan shenyang.jpg')),
  photo('Un État fantoche', V('manzhouguo-1932', 'Photo ancienne : une cérémonie, avec des hommes en costume et en uniforme autour d’une estrade.', 'Mars 1932 : Puyi devient le chef du Manzhouguo.', 'Inauguration Ceremony of Chief Executive of Manchukuo.JPG')))
M.poser('1.1', 2, photo('Deux mois avant', V('jiang-zhang', 'Photo ancienne : deux hommes en uniforme, côte à côte ; l’un regarde devant lui, l’autre baisse les yeux.', 'Octobre 1936 : Tchang Kaï-chek, à gauche, et Zhang Xueliang. En décembre, le second arrêtera le premier.', 'Zhang Xueliang and Chiang Kai-shek5.jpg')))
M.poser('1.1', 3, photo('Le pont Lugou', V('pont-lugou-1937', 'Photo aérienne ancienne : une rivière, un long pont et une petite ville entourée d’un mur.', 'Le pont et la petite ville fortifiée, photographiés par l’armée japonaise pendant l’affrontement.', 'Marco Polo Bridge air view.PNG'),
  V('pont-lugou-auj', 'Un long pont de pierre, avec des dalles usées au milieu et des lions sculptés de chaque côté.', 'Le pont aujourd’hui.', 'Lugou Bridge 1.jpg', CC0, 'H2v5o68z')))
M.poser('1.2', 0, photo('Shanghai, automne 1937', V('shanghai-feu-1937', 'Photo ancienne : une ville basse, à perte de vue, sous d’énormes fumées noires.', 'Fin octobre, un quartier chinois de la ville brûle.', 'Shanghai1937city zhabei fire.jpg'),
  V('shanghai-fuite-1937', 'Photo ancienne : une foule pressée passe un pont de fer, avec des paquets.', 'Des habitants fuient les tirs japonais et entrent dans la Concession internationale.', 'Citizens of Shanghai fleeing into Shanghai International Settlement - Battle of Shanghai (1937).png')))
M.poser('1.2', 1, photo('Nankin, décembre 1937', V('matsui-nankin', 'Photo ancienne : des officiers à cheval avancent entre deux longues rangées de soldats.', 'Le général japonais Matsui entre dans la ville. Album d’un journal japonais, 1938.', 'Iwane Matsui rides into Nanjing.jpg'),
  V('prisonniers-nankin', 'Photo ancienne : des centaines d’hommes assis par terre, serrés les uns contre les autres ; un soldat les garde.', 'Des prisonniers chinois, dans une revue japonaise de janvier 1938.', 'Chinese captives in Nanking.jpg')),
  photo('Les morts, au bord de l’eau', V('nankin-riviere', 'Photo ancienne : au bord d’une rivière, une barque et de très nombreux corps ; un soldat debout les regarde.', 'Des victimes du massacre, près de la porte ouest de Nankin. La photo est d’un soldat japonais, Murase Moriyasu.', 'Nanking bodies 1937.jpg', auteur='Murase Moriyasu')))
M.poser('1.2', 3, photo('Un témoin étranger', V('sindberg', 'Photo ancienne : un homme à bonnet noir tient un drapeau danois devant des abris de paille ; des enfants près de lui.', 'Bernhard Sindberg, un Danois, dans le camp de réfugiés près de Nankin, pendant l’hiver 1937-1938.', 'Sindberg on inspection in the refugee camp, Nanjing Massacre.jpg')))
M.poser('1.2', 4, photo('L’unité 731, près de Harbin', V('unite-731', 'Photo aérienne ancienne : une plaine nue, un grand bâtiment carré et de longs bâtiments autour.', 'Le site pendant la guerre, vu d’avion.', 'Unit 731 Complex.jpg'),
  V('unite-731-auj', 'Un long bâtiment jaune à étage, dans la brume, avec des arbres nus.', 'Un des bâtiments, en 2008.', 'Building on the site of the Harbin bioweapon facility of Unit 731 関東軍防疫給水部本部731部隊（石井部隊）日軍第731部隊旧址 PB121201.JPG', BYSA3, '松岡明芳')))
M.poser('1.3', 0, photo('Chongqing sous les bombes', V('chongqing-1940', 'Photo aérienne ancienne : l’aile d’un avion japonais ; en bas, une ville entre deux rivières, couverte de fumées blanches.', 'Un avion japonais au-dessus de la ville, en juin 1940. Chongqing est là où deux rivières se rejoignent.', '轟炸重慶.jpg'),
  V('chongqing-1941', 'Photo ancienne : une rue en feu ; des hommes tiennent une lance à eau.', 'Une rue de la ville, en 1941.', 'Chongqing bomb.jpg')))
M.poser('1.3', 1, photo('Deux armées chinoises, en 1938', V('taierzhuang', 'Photo ancienne : des soldats avec de gros sacs avancent dans des maisons détruites.', 'Des soldats nationalistes se battent de maison en maison, à Tai’erzhuang, dans le Shandong.', 'Taierzhuang.jpg'),
  V('muraille-1938', 'Photo ancienne : deux soldats couchés avec une mitrailleuse ; derrière eux, la Grande Muraille.', 'Des soldats communistes sur la Grande Muraille, au Hebei.', 'Eighth Route Army fighting on Futuyu Great Wall, 1938.jpg', auteur='Sha Fei')))
M.poser('1.3', 3, photo('La route, à la main', V('route-birmanie', 'Photo ancienne : au flanc d’une montagne, une foule d’ouvriers creuse avec des pioches et des paniers.', 'Des ouvriers chinois et birmans remettent la route en état, en 1944.', 'Workers with hand tools building Burma Road2.jpg', auteur='U.S. Army Signal Corps')))
M.poser('1.4', 1, photo('Les paysans du fleuve Jaune', V('fleuve-1938', 'Photo ancienne : une foule immense dans une plaine, avec des vaches ; quelques soldats au premier rang.', 'Des habitants chassés par l’eau, en 1938. La photo vient d’une revue japonaise, qui veut montrer des soldats sauveurs.', 'Refugees of Yellow River Flood.JPG')))
M.poser('1.4', 3, photo('L’université de Kunming', V('lianda', 'Photo ancienne : une porte simple en brique et en bois, avec le nom de l’université en chinois ; derrière, un terrain nu.', 'L’entrée de l’université, en 1938.', 'The Gate, National Southwestern Associated University, 1938.jpg')))
M.poser('1.5', 0, photo('Le Caire, 25 novembre 1943', V('caire-1943', 'Photo ancienne : trois hommes assis dans un jardin, dont un en uniforme et un en costume blanc.', 'De gauche à droite : Tchang Kaï-chek, Roosevelt et Churchill.', 'Franklin D. Roosevelt, Chiang Kai-shek, and Winston Churchill at the Cairo Conference, 1943.jpg')))
M.poser('1.5', 1, photo('Chongqing, 3 septembre 1945', V('victoire-chongqing', 'Photo ancienne : une foule des deux côtés d’une rue, des voitures, un grand arc décoré.', 'La fête de la victoire.', '3 September 1945 - Chungking Victory Parade.jpg')))
M.poser('1.5', 2, photo('Un compte resté ouvert', V('tribunal-tokyo', 'Photo ancienne : un grand bâtiment et un panneau en anglais, « International Military Tribunal Far East ».', 'Le tribunal de Tokyo, en 1946.', 'International Military Tribunal Ichigaya Court.jpg'),
  V('yasukuni', 'Un grand sanctuaire de bois à toit vert, avec un rideau blanc à fleurs.', 'Le sanctuaire Yasukuni, à Tokyo, en 2018.', '2018 Haiden (Yasukuni Shrine).jpg', BYSA, 'Kakidai')))
M.poser('2.1', 0, photo('Le verre de la victoire', V('mao-jiang-1945', 'Photo ancienne : deux hommes lèvent leur verre l’un vers l’autre, par-dessus une table.', 'Mao, à gauche, et Tchang Kaï-chek, à Chongqing, en septembre 1945. L’année suivante, c’est la guerre.', '1945 Mao and Chiang.jpg')))
M.poser('2.1', 2, photo('Quand l’argent ne vaut plus rien', V('sacs-billets', 'Photo ancienne : des hommes chargent un énorme sac dans un camion, sous l’œil de gardes.', 'Des sacs remplis de billets de banque, dans les années 1940.', 'Carrying Cash in Republican China - Loading bags of money into a truck.jpg', coupe=True),
  V('shanghai-1948', 'Photo ancienne : une foule très serrée, vue de dos, devant un comptoir.', 'Shanghai, 1948 : on se presse pour acheter du tissu avant que les prix montent.', '1948年上海市民抢购布匹.jpg')))
M.poser('2.1', 3, photo('La fin de la guerre civile', V('huaihai-1948', 'Photo ancienne : dans la neige, des soldats couchés ; devant eux, un char.', 'L’armée communiste attaque avec un char, pendant la bataille de Huaihai.', 'PLAHuaihai.jpg'),
  V('pekin-1949', 'Photo ancienne : une avenue noire de monde ; des camions passent au milieu.', 'Début 1949 : l’armée communiste entre dans Pékin, sans combat.', 'PLA Enters Peking.jpg')))
M.poser('2.2', 0, photo('Pékin, 1ᵉʳ octobre 1949', V('tiananmen-1949', 'Photo ancienne : un homme lit une feuille devant des micros, entouré d’autres hommes.', 'Mao proclame la République populaire, du haut de la porte Tiananmen.', 'Mao Proclaiming New China.JPG')))
M.poser('2.2', 1, photo('Partir pour Taïwan', V('bateau-taiwan', 'Photo ancienne : une longue file de soldats monte sur un bateau à vapeur.', 'Des soldats nationalistes embarquent, en 1949.', 'Members of the Republic of China Army board a ship bound for Taiwan in 1949.jpg')))
M.poser('2.2', 2, photo('Le 28 février 1947', V('taipei-1947', 'Photo ancienne : une foule devant un bâtiment d’où sort de la fumée.', 'À Taipei, la foule devant un bureau du monopole de l’État.', '228 Incident h.jpg'),
  V('gravure-228', 'Gravure en noir et blanc : des soldats sur un camion tirent sur des gens sans armes.', 'Le massacre, gravé sur bois peu après par l’artiste Huang Rongcan.', '228 by Li Jun.jpg')))
M.poser('2.2', 3, photo('Se souvenir de la bataille', V('kinmen-arc', 'Une porte grise en forme de mur fortifié, avec une statue de soldat et un drapeau en haut.', 'À Kinmen, un arc rappelle la bataille d’octobre 1949.', 'Kinmen Guningtou Arch.jpg', BYSA3, 'Rolfmueller')))
M.poser('4.1', 0, photo('Deux lieux de mémoire', V('memorial-nankin', 'Un long mur gris avec, en plusieurs langues, le mot « victimes » et le nombre 300000.', 'À Nankin, le mémorial du massacre.', 'Victims 300000, Nanjing massacre memorial.jpg', BYSA2, 'x li', True),
  V('musee-resistance', 'Un grand bâtiment blanc et rouge, avec une longue inscription chinoise au-dessus de l’entrée.', 'Près du pont Lugou, le musée de la guerre de résistance, en 2025.', "Memorial Hall of the Chinese People's War of Resistance Against Japanese Aggression 3.jpg", CC0, 'H2v5o68z')))

# figures : uniquement des chiffres et des dates du texte
M.poser('1.1', 3, plaine('Trois lieux, six ans', [
  lieu('shenyang', 'Shenyang', -10, 7, 'end', '沈阳', 'Le 18 septembre 1931, des officiers japonais font sauter un bout de leur propre voie ferrée près d’ici et accusent les Chinois.'),
  lieu('xian', 'Xi’an', 0, 22, 'middle', '西安', 'En décembre 1936, le général Zhang Xueliang y fait prisonnier Tchang Kaï-chek pour le forcer à changer de politique.'),
  lieu('lugou', 'Pont Lugou', -9, 5, 'end', '卢沟桥', 'Le 7 juillet 1937, un affrontement y éclate, près de Pékin. C’est la guerre générale.')], '', fleuves=False, noms=[['e', 160, 74, 'Fleuve Jaune'], ['e', 236, 226, 'Yangtze']]))
M.poser('1.1', 4, {'type': 'durees', 't': 'Quand commence la guerre ?', 'de': 1931, 'a': 1945, 'bornes': ['1931', '1945'], 'l': [['En Chine, d’après l’école', '1931 à 1945', 1931, 1945], ['Dont la guerre générale', '1937 à 1945', 1937, 1945], ['En Europe', '1939 à 1945', 1939, 1945]]})
M.poser('1.2', 0, plaine('1937, ville après ville', [
  lieu('pekin', 'Pékin', -9, 4, 'end', '北京', 'La ville tombe en juillet 1937.'),
  lieu('tianjin', 'Tianjin', 10, 5, 'start', '天津', 'Elle tombe en juillet 1937, comme Pékin.'),
  lieu('nankin', 'Nankin', -9, 2, 'end', '南京', 'La capitale est prise le 13 décembre 1937. Le massacre dure environ six semaines.'),
  lieu('shanghai', 'Shanghai', -2, 21, 'middle', '上海', 'L’armée nationaliste y résiste trois mois. La ville est prise en novembre.')], '', fleuves=False, noms=[['e', 160, 74, 'Fleuve Jaune'], ['e', 196, 226, 'Yangtze']]))
M.poser('1.2', 2, {'type': 'barres', 't': 'Ce que deux tribunaux ont retenu', 'l': [B('Nankin, en 1947', 'plus de 300 000 morts', 300), B('Tokyo, en 1948', 'plus de 200 000 morts', 200)], 'max': 303, 'n': 'Le tribunal de Tokyo ne compte pas les corps brûlés ou jetés au fleuve.'})
M.poser('1.3', 0, dict(asie('Se replier derrière les gorges', [
  lieua('nankin', 'Nankin', 8, -4, 'start'),
  lieua('wuhan', 'Wuhan', 2, 18, 'start'),
  lieua('chongqing', 'Chongqing', -6, 18, 'middle', '重庆', 'Le gouvernement s’y installe. Le Japon bombarde la ville, surtout de 1939 à 1941. Les habitants creusent des abris dans la roche.')], 'En pointillé : la remontée du Yangtze, tracé schématique.', [['e', 172, 137, 'Fleuve Jaune'], ['l', 204, 176, 'Monts Qinling']]), trait=RP['yangtze']))
M.poser('1.3', 3, dict(asie('Une porte de sortie, au sud-ouest', [
  lieua('kunming', 'Kunming', 9, 5, 'start', '昆明', 'Plus de 200 000 travailleurs, au Yunnan et en Birmanie, ouvrent à la main une route de plus de 1 100 km pour faire passer du matériel.'),
  lieua('lashio', 'Birmanie', -8, 6, 'end', '缅甸', 'La route part d’ici vers le Yunnan.'),
  lieua('chongqing', 'Chongqing', 6, -6, 'start')], 'Tracé schématique de la route.', [['e', 178, 137, 'Fleuve Jaune'], ['e', 226, 176, 'Yangtze']]), trait=RP['birmanie']),
  {'type': 'chiffres', 't': 'La route de Birmanie', 'l': [['200 000', 'travailleurs et plus'], ['1 100 km', 'et plus, ouverts à la main']]})
M.poser('1.4', 3, dict(asie('Fuir, avoir faim, étudier', [
  lieua('huayuankou', 'Huayuankou', 6, -8, 'start', '花园口', 'En juin 1938, l’armée nationaliste y ouvre la digue du fleuve Jaune pour ralentir l’ennemi. Les paysans ne sont pas prévenus à temps.'),
  lieua('henan', 'Henan', -9, 10, 'end', '河南', 'En 1942-1943, la sécheresse et les sauterelles y détruisent les récoltes, et l’armée continue à prendre le grain.'),
  lieua('kunming', 'Kunming', -8, 8, 'end', '昆明', 'Trois universités de Pékin et de Tianjin y déménagent. Une partie des étudiants fait la route à pied.')], 'En pointillé : le chemin de Pékin à Kunming, très simplifié.', [['e', 160, 137, 'Fleuve Jaune'], ['e', 192, 210, 'Yangtze']]), trait=RP['lianda']))
M.poser('1.4', 4, {'type': 'barres', 't': 'Deux façons de compter', 'l': [B('Victimes, bilan officiel', 'plus de 35 millions', 35), B('Morts, estimations', '14 à 20 millions', 20)], 'max': 35.4, 'n': 'Le bilan officiel réunit les morts et les blessés.'})
M.poser('1.5', 1, {'type': 'frise', 't': 'La fin de la guerre, vue de Chine', 'pts': [['1943', 'Les États-Unis et la Grande-Bretagne renoncent à leurs privilèges judiciaires.'], ['Novembre 1943', 'Au Caire, les Alliés prévoient que le Japon rende le Nord-Est, Taïwan et les Pescadores.'], ['Août 1945', 'Le Japon capitule.']]})
M.poser('2.1', 0, {'type': 'frise', 't': 'De la victoire à la guerre civile', 'pts': [['Août 1945', 'Mao et Tchang Kaï-chek négocient à Chongqing.'], ['Juin 1946', 'La guerre générale reprend.'], ['1948', 'L’État force les habitants à échanger leur or contre des billets, qui s’effondrent.'], ['Septembre 1948 à janvier 1949', 'Trois grandes batailles décident de tout.']]})
M.poser('2.1', 3, plaine('Trois batailles', [
  lieu('jinzhou', 'Nord-Est', -8, 0, 'end', '东北', 'Les Soviétiques y laissent aux communistes une partie des armes japonaises, mais emportent beaucoup de machines.'),
  lieu('pekin', 'Pékin', -9, 9, 'end', '北京', 'Le général Fu Zuoyi préfère négocier : la vieille ville est sauvée.'),
  lieu('tianjin', 'Tianjin', 8, 13, 'start', '天津', 'La ville est prise d’assaut.'),
  lieu('huaihai', 'Huaihai', 9, 4, 'start', '淮海', 'Pendant cette bataille, 5,43 millions de paysans portent grains et munitions, souvent à la brouette.')], 'Lieux approximatifs : chaque bataille couvre une région.', fleuves=False, noms=[['e', 160, 74, 'Fleuve Jaune'], ['e', 236, 226, 'Yangtze']]))
P2 = _l('qing.json')['B']; Q = RP['pB']
M.poser('2.2', 2, {'type': 'durees', 't': 'Taïwan : deux longues périodes', 'de': 1895, 'a': 1987, 'bornes': ['1895', '1987'], 'l': [['Colonie japonaise', '1895 à 1945', 1895, 1945], ['Loi martiale', '1949 à 1987', 1949, 1987]]})
M.poser('2.2', 3, {'type': 'carte', 't': 'Le détroit de Taïwan', 'img': 'img/histoire/ports-1842.webp', 'vb': '178 56 164 132', 'z': 0.55, 'cote': P2['land'], 'eau': P2['riv'],
  'noms': [['e', 222, 86, 'Yangtze'], ['l', 262, 131, 'Fujian'], ['l', 238, 152, 'Guangdong']],
  'villes': [[*Q['taiwan'], 'Taïwan', 6, 6, 'start', '台湾', 'Tchang Kaï-chek s’y replie en 1949. L’île a déjà sa propre histoire : des peuples autochtones y vivent depuis des millénaires.'],
             [*Q['kinmen'], 'Kinmen', -2, 11, 'middle', '金门', 'Un débarquement communiste y échoue en octobre 1949.']], 'aide': 'Les lieux entourés se touchent.', 'n': NE})
M.poser('4.1', 3, {'type': 'frise', 't': 'Quatre dates, quatre débuts', 'pts': [['1895', 'Le Japon prend l’île.'], ['1945', 'Le Japon perd l’île, la Chine la reprend.'], ['1947', 'Le soulèvement du 28 février est écrasé.'], ['1949', 'Tchang Kaï-chek se replie sur l’île.']]})
habiller(M, {'军': [['車', 'chē', 'le sens', 'un char']], '权': [['木', 'mù', 'le sens', 'un arbre'], ['雚', 'guàn', 'le son', 'autrefois']]}, {'1.1': '桥', '1.2': '京', '1.3': '山', '1.4': '民', '1.5': '胜', '2.1': '战', '2.2': '岸', '3.1': '军', '4.1': '忆'})
M.emettre(figs_mots=('沈阳', '西安', '上海', '南京', '北京', '天津', '昆明', '河南', '淮海', '东北', '金门', '缅甸'))
