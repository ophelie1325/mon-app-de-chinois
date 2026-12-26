# -*- coding: utf-8 -*-
"""Sui et Tang (module 6). Texte : textes/module-06-sui-tang.md."""
from hist_lib import Module
from fonds import plaine, asie, ouest, glisse, lieu, habiller, DY, DA, DO, EM, photo, oeuvre, WM, CC0, BYSA, BYSA2, BYSA25, BYSA3, BY2, BY3, DP, commons
LEX = {
'杨坚': ('Yáng Jiān', 'Yang Jian, fondateur des Sui.', 'n'), '隋': ('Suí', 'Les Sui (581-618).', 'n'), '科举': ('kējǔ', 'Les examens impériaux, jusqu’en 1905.', 'n'),
'隋炀帝': ('Suí Yángdì', 'Yangdi, second empereur des Sui.', 'n'), '大运河': ('Dà Yùnhé', 'Le Grand Canal.', 'n'),
'高句丽': ('Gāogōulí', 'Goguryeo, royaume du nord de la Corée et du Nord-Est.', 'n'), '李渊': ('Lǐ Yuān', 'Li Yuan, fondateur des Tang.', 'n'), '唐': ('Táng', 'Les Tang (618-907).', 'n'),
'长安': ('Cháng’ān', 'Chang’an, l’actuelle Xi’an.', 'n'), '武则天': ('Wǔ Zétiān', 'Wu Zetian, la seule femme à avoir régné sous son propre nom.', 'n'), '唐太宗': ('Táng Tàizōng', 'Taizong, empereur des Tang.', 'n'),
'敦煌': ('Dūnhuáng', 'Dunhuang, oasis au bord du désert.', 'n'), '女人社': ('nǚrénshè', 'Une association de femmes, à Dunhuang.', 'n'),
'安禄山': ('Ān Lùshān', 'An Lushan, général révolté en 755.', 'n'), '杨贵妃': ('Yáng Guìfēi', 'Yang Guifei, compagne de l’empereur Xuanzong.', 'n'), '潼关': ('Tóngguān', 'La passe de Tongguan, entre Luoyang et Chang’an.', 'n'),
'荣新江': ('Róng Xīnjiāng', 'Rong Xinjiang, historien chinois.', 'n'),
'李白': ('Lǐ Bái', 'Li Bai, poète (701-762).', 'n'), '杜甫': ('Dù Fǔ', 'Du Fu, poète (712-770).', 'n'), '白居易': ('Bái Jūyì', 'Bai Juyi, poète qui veut être compris de tous.', 'n'), '王维': ('Wáng Wéi', 'Wang Wei, poète des Tang.', 'n'),
'每逢佳节倍思亲': ('měi féng jiājié bèi sī qīn', '« À chaque fête, les absents nous manquent deux fois plus. » Vers de Wang Wei.', 'n'),
'两税法': ('liǎngshuìfǎ', 'L’impôt payé en deux fois dans l’année, vers 780.', 'n'), '茶': ('chá', 'thé', 'm'), '陆羽': ('Lù Yǔ', 'Lu Yu, auteur d’un livre sur le thé.', 'n'), '黄巢': ('Huáng Cháo', 'Huang Chao, marchand de sel révolté.', 'n'),
'切韵': ('Qièyùn', 'Le Qieyun, livre de rimes de 601.', 'n'), '变文': ('biànwén', 'Des récits en prose et en chant, trouvés à Dunhuang.', 'n'),
'胡': ('hú', 'Mot ancien pour des peuples du Nord et de l’Ouest.', 'n'), '古': ('gǔ', 'ancien', 'm'), '胡椒': ('hújiāo', 'poivre', 'm'), '胡说': ('húshuō', 'dire n’importe quoi', 'm'),
'番': ('fān', 'Étranger, dans des mots anciens.', 'n'), '番茄': ('fānqié', 'tomate', 'm'), '洋': ('yáng', 'L’océan ; puis ce qui vient d’outre-mer.', 'n'),
'口蜜腹剑': ('kǒu mì fù jiàn', '« Du miel dans la bouche, une épée dans le ventre » : un hypocrite dangereux.', 'n'), '请君入瓮': ('qǐng jūn rù wèng', '« Veuillez entrer dans la jarre » : être pris à son propre piège.', 'n'),
'罄竹难书': ('qìng zhú nán shū', '« Tous les bambous ne suffiraient pas pour l’écrire » : des crimes sans nombre.', 'n'), '唐人街': ('Tángrénjiē', 'quartier chinois, à l’étranger', 'm'),
# lieux des cartes
'洛阳': ('Luòyáng', 'Luoyang, au Henan.', 'n'), '杭州': ('Hángzhōu', 'Hangzhou.', 'n'), '平壤': ('Píngrǎng', 'Pyongyang.', 'n'), '高昌': ('Gāochāng', 'Gaochang, royaume d’une oasis de l’Ouest.', 'n'),
'拉萨': ('Lāsà', 'Lhassa.', 'n'), '怛罗斯': ('Dáluósī', 'Talas.', 'n'), '石国': ('Shí guó', 'Un nom de Tachkent sous les Tang.', 'n'),
}
M = Module('tang', 'module-06-sui-tang.md', LEX, montre='4', titre='Sui et Tang', sous='Un empire ouvert, puis une guerre qui change tout')

# photos : musées et Wikimedia Commons, fiches lues, images regardées
M.poser('1.1', 2, photo('Le jour des résultats', oeuvre('resultats-examen', 'Peinture : une foule d’hommes en robe se presse devant un long mur couvert de listes.', 'Des candidats cherchent leur nom sur le mur des résultats. Peinture de Qiu Ying, vers 1540 : c’est l’époque des Ming, bien après les Sui.', commons(''), WM + 'Civilserviceexam1_(colour_correction).jpg', DP)))
M.poser('1.2', 0, photo('Le canal aujourd’hui', oeuvre('canal-yangzhou', 'Un canal tranquille bordé de saules, avec des immeubles au loin.', 'L’ancien canal, à Yangzhou, près du Yangtze.', commons('Vmenkov'), WM + 'Yangzhou-Old-Grand-Canal-3301.JPG', BYSA3),
  oeuvre('canal-peniches', 'De longues files de péniches chargées se suivent sur un large canal.', 'Plus au sud, en 2006 : les péniches y passent toujours.', commons('Tomtom08', True), WM + 'Gcjiangnan1.JPG', BYSA3)))
M.poser('1.2', 2, photo('L’empereur Yangdi', oeuvre('yangdi', 'Peinture : un homme barbu en robe noire et rouge, entre deux serviteurs plus petits.', 'Yangdi entre deux serviteurs. Rouleau attribué à Yan Liben, un peintre du VIIᵉ siècle.', commons('', True), WM + 'Sui_Yangdi_Tang.jpg', DP)))
M.poser('1.3', 0, photo('Les cavaliers de Goguryeo', oeuvre('goguryeo-chasse', 'Peinture murale : des cavaliers tirent à l’arc sur des cerfs et sur un tigre.', 'Des chasseurs, sur le mur d’une tombe de Goguryeo.', commons(''), WM + 'Goguryeo_tomb_mural.jpg', DP),
  oeuvre('goguryeo-cavalier', 'Peinture murale : un cavalier en armure tient une longue lance ; son cheval porte aussi une armure.', 'Un guerrier et son cheval, tous deux en armure.', commons(''), WM + 'Goguryeo_armor.jpg', DP)))
M.poser('2.1', 0, photo('La ville en maquette', oeuvre('changan-maquette', 'Maquette d’une immense ville : des avenues droites découpent des centaines de cours et de maisons.', 'Maquette de l’ancienne Chang’an : les avenues découpent des quartiers carrés. Musée de la ville de Xi’an.', commons('Gary Todd', True), WM + 'Ancient_Chang%27an_City_Model_(9923723913).jpg')))
M.poser('2.1', 2, photo('Des marchands venus de l’Ouest', oeuvre('sogdien-chameau', 'Statuettes vernissées : un homme barbu en manteau jaune et un grand chameau chargé.', 'Un Sogdien et son chameau, en terre cuite, époque des Tang.', commons('Gary Lee Todd', True), WM + 'Tang_Dynasty_sancai_pottery_camel_and_man.JPG', BYSA),
  oeuvre('marchand-outre', 'Statuette vernissée : un homme barbu à genoux tient une grosse outre dans ses bras.', 'Un étranger, sans doute un Sogdien, avec une outre de vin. Vers 675-750. Musée royal de l’Ontario, Toronto.', commons('Captmondo'), WM + 'ForeignerWithWineskin-Earthenware-TangDynasty-ROM-May8-08.png', BYSA3)),
  photo('Le polo et l’église', oeuvre('polo', 'Statuette : une femme penchée sur un cheval au galop, le bras levé.', 'Une joueuse de polo, première moitié du VIIIᵉ siècle. Musée Guimet, Paris.', commons('Vassil'), WM + 'Joueuse_de_polo_Tang_Guimet_29101.jpg', DP),
  oeuvre('stele-chretienne', 'Haut d’une stèle de pierre : deux dragons entourent neuf grands caractères.', 'Le haut d’une stèle chrétienne de 781. Le titre annonce que la « religion lumineuse » se répand en Chine. Xi’an, musée de la Forêt des stèles.', commons(''), WM + 'Nestorian_stele_1.jpg', DP)))
M.poser('2.1', 3, photo('Un être humain contre de la soie', oeuvre('contrat-esclave', 'Vieux papier jauni et déchiré, couvert de colonnes de caractères à l’encre.', 'Contrat de 661, trouvé à Tourfan, au Xinjiang : un esclave de quinze ans est acheté pour six rouleaux de soie et cinq pièces. Musée de la Soie, Hangzhou.', commons('Discott', True), WM + 'Chinese_Slave_trade.jpg', BYSA3)))
M.poser('2.2', 2, photo('Deux voix gravées dans la pierre', oeuvre('stele-lhassa', 'Haute stèle de pierre grise, coiffée d’un petit toit, devant des murs blancs.', 'La stèle du traité, devant le temple du Jokhang, à Lhassa. Elle a été dressée en 823.', commons('Inhorw', True), WM + 'Tang-Tibetan_alliance_stele.jpg', BYSA3),
  oeuvre('stele-turque', 'Grande stèle cassée, couverte de lignes d’écriture serrées.', 'La stèle turque de Kul Tegin, dans la vallée de l’Orkhon, en Mongolie.', commons('Betta27', True), WM + 'Kultegin_monument_Mongolia.JPG', DP)),
  photo('Nara, sur le plan de Chang’an', oeuvre('heijo-maquette', 'Maquette vue de haut : une très grande ville en damier, entourée de champs et de collines.', 'Maquette de l’ancienne Nara, au Japon. Hôtel de ville de Nara.', commons('名古屋太郎'), WM + '220325_One-thousandth_scale_model_of_Heijo_Kyo.jpg')))
M.poser('2.2', 0, photo('Ce qui reste de Gaochang', oeuvre('gaochang', 'De grands murs de terre usés, dans une plaine sèche, devant une montagne rose.', 'Les ruines de la ville, près de Tourfan, en 2005.', commons('Colegota'), WM + 'Turpan-gaochang-d03.jpg', BYSA25)))
M.poser('2.3', 1, photo('La rivière Talas', oeuvre('riviere-talas', 'Une rivière sombre entre des rives plates couvertes de neige.', 'La rivière aujourd’hui, près de Taraz, au Kazakhstan.', commons('Thermokarst'), WM + 'TALAS_RIVER.JPG', DP)))
M.poser('2.4', 0, photo('La falaise aux grottes', oeuvre('mogao', 'Une falaise de sable percée de dizaines de petites ouvertures, sous une montagne nue.', 'Les grottes de Mogao, à Dunhuang : ici, celles où vivaient des moines.', commons('eviltomthai', True), WM + 'Mogao_Caves_Exterior_And_Chambers.jpeg', BY2)),
  photo('1907 : les manuscrits sortent de la grotte', oeuvre('grotte-manuscrits', 'Photo ancienne : dans une grotte ornée de statues, des rouleaux de papier empilés par dizaines.', 'Les rouleaux empilés pour Aurel Stein, près de l’entrée de la grotte murée.', 'Photo Aurel Stein, Wikimedia Commons', WM + 'Dunhuang_Cave_16.jpg', DP),
  oeuvre('wang-yuanlu', 'Photo ancienne : un homme en longue robe, debout devant une porte décorée.', 'Le prêtre Wang Yuanlu.', 'Photo Aurel Stein, Wikimedia Commons (recadrée)', WM + 'Wang_Yuanlu.jpg', DP)))
M.poser('2.4', 3, photo('Le livre imprimé de 868', oeuvre('sutra-868', 'Page imprimée : à gauche, des colonnes de caractères ; à droite, un bouddha assis, entouré de disciples.', 'Le début du rouleau : le Bouddha parle à ses disciples. British Library, Londres.', commons(''), WM + 'Jingangjing.jpg', DP)))
M.poser('3.1', 1, photo('Yang Guifei', oeuvre('yang-guifei', 'Peinture : des servantes aident une femme à monter à cheval ; un homme à cheval la regarde.', 'Yang Guifei monte à cheval, l’empereur la regarde. Rouleau de Qian Xuan, peint au XIIIᵉ siècle.', commons(''), WM + 'Yang_Guifei_Mounting_a_Horse.jpg', DP)))
M.poser('3.1', 1, photo('La fuite vers le Sichuan', oeuvre('fuite-sichuan', 'Peinture : de hautes montagnes bleues et vertes ; en bas, de petits cavaliers sur un chemin étroit.', 'L’empereur et sa suite traversent les montagnes. Peinture du XIIᵉ siècle environ, d’après un peintre des Tang.', commons(''), WM + 'Li_Zhao_Dao_Tang_Ming_Huang_to_Shu.jpg', DP)))
M.poser('3.2', 1, photo('Li Bai se promène', oeuvre('li-bai', 'Peinture à l’encre en quelques traits : un homme en longue robe marche, la tête levée.', 'Li Bai, peint en quelques coups de pinceau par Liang Kai, au XIIIᵉ siècle.', commons('', True), WM + 'Liang_Kai_-_Li_Bai_Strolling.jpg', DP)))
M.poser('3.2', 2, photo('Du Fu, douze siècles plus tard', oeuvre('chaumiere-dufu', 'Une porte de bois sombre à toit de tuiles, avec une grande enseigne.', 'L’entrée de la « chaumière de Du Fu », à Chengdu : un parc qui garde sa mémoire.', commons('唐戈'), WM + 'Du_Fu_cao_tang.jpg', BYSA3)))
M.poser('3.3', 1, photo('Un temple des Tang encore debout', oeuvre('foguang', 'Une longue salle à portes rouges, sous un toit porté par d’énormes consoles de bois.', 'La grande salle du temple Foguang, au Shanxi.', commons('Angus Cepka'), WM + 'Foguang_Temple_8.JPG', BYSA3)))
M.poser('3.3', 2, photo('Le thé de la cour', oeuvre('panier-the', 'Boîte ronde en fils de métal tressés, décorée d’oies dorées en vol.', 'Une boîte à thé en argent, trouvée au temple Famen.', commons('G41rn8', True), WM + 'Famen_Si_May_2007_065.jpg', BYSA),
  oeuvre('moulin-the', 'Objet de métal long et bas ; une roue tourne dans une rainure.', 'Un moulin : on réduit le thé en poudre avec la roue.', commons('G41rn8'), WM + 'Famen_Si_May_2007_071.jpg', BYSA)))
M.poser('4.1', 0, photo('Une page du Qieyun', oeuvre('qieyun', 'Feuille de papier verdâtre avec des colonnes de caractères écrits à la main, de tailles différentes.', 'Une page copiée à la main, présentée au musée du Dictionnaire chinois.', commons('Underbar dk', True), WM + 'Qieyun_-_Chinese_Dictionary_Museum.JPG', BYSA)))
M.poser('4.1', 3, photo('Des images pour raconter', oeuvre('rouleau-conteur', 'Peinture : à gauche, un groupe d’hommes autour d’un juge assis ; à droite, trois hommes à moitié nus sous une tente.', 'Un rouleau de Dunhuang, vers 750 : le combat de magie entre un disciple du Bouddha et son rival. Bibliothèque nationale de France.', commons(''), WM + 'Pelliot_chinois_4524-06.jpg', DP)))
M.poser('5.1', 1, photo('Le nom des Tang, de Xi’an à Boston', oeuvre('xian-tang', 'Au crépuscule, de grands pavillons illuminés se reflètent dans un lac.', 'Un parc de Xi’an, construit dans le style des Tang.', commons('Charlie Fong'), WM + 'XiAn_qujiang.jpg', DP),
  oeuvre('chinatown-boston', 'Une porte chinoise à toit vert, au bout d’une rue américaine.', 'L’entrée du quartier chinois de Boston, aux États-Unis.', commons('Peacearth'), WM + 'Boston_Chinatown_gate_front_03.jpg', BYSA)))

M.poser('1.1', 1, {'type': 'frise', 't': 'Réunir le pays', 'pts': [['581', 'Yang Jian fonde les Sui, dans le Nord.'], ['589', 'Il conquiert le Sud.'], ['609', 'Les registres comptent 46 millions de personnes.']]})
C = plaine('Le Grand Canal des Sui', [
  lieu('pekin', 'Pékin', 0, -9, 'middle'),
  lieu('luoyang', 'Luoyang', 0, -13, 'middle', '洛阳', 'Le centre du canal. Une branche va vers le Yangtze et Hangzhou, une autre vers la région de l’actuelle Pékin.'),
  lieu('hangzhou', 'Hangzhou', 0, 23, 'middle', '杭州', 'Le bout de la branche du Sud. Par là montent les impôts du Sud.')],
  'Tracé schématique. Les villes portent leur nom d’aujourd’hui.', fleuves=False, noms=[['e', 166, 58, 'Fleuve Jaune'], ['e', 196, 222, 'Yangtze']])
C['trait'] = DY['canal']
M.poser('1.2', 1, C)
M.poser('1.3', 0, asie('Goguryeo, entre la Corée et le Nord-Est', [
  [*DA['luoyang'], 'Luoyang', -6, 4, 'end'],
  [*DA['pyongyang'], 'Pyongyang', 0, 23, 'middle', '平壤', 'En 612, un corps d’armée des Sui, épuisé, arrive jusque près de la ville. Il est écrasé pendant sa retraite.']],
  'Pas de frontières ici : le nom du royaume est posé au milieu de ses terres.', [['l', 277, 104, 'Goguryeo'], ['l', 213, 188, 'Empire des Sui'], ['l', 180, 92, 'Désert de Gobi'], ['e', 178, 137, 'Fleuve Jaune'], ['e', 214, 212, 'Yangtze']]))
M.poser('1.3', 3, {'type': 'frise', 't': 'Sept ans pour tout perdre', 'pts': [['611', 'Des paysans se soulèvent au Shandong.'], ['612', 'L’armée attaque Goguryeo et perd.'], ['613 et 614', 'Yangdi recommence.'], ['617', 'Li Yuan prend la capitale.'], ['618', 'Yangdi est assassiné. Li Yuan fonde les Tang.']]})

M.poser('2.2', 1, glisse(asie('Les Tang et l’Empire tibétain', [
  [*DA['xian'], 'Chang’an', 0, 23, 'middle', '长安', 'La capitale des Tang. L’armée tibétaine y entre en 763.'],
  [*DA['gaochang'], 'Gaochang', 0, -13, 'middle', '高昌', 'Une oasis avec son roi. En 640, les Tang la prennent : elle perd son roi et son indépendance.'],
  [*DA['koutcha'], 'Kucha', -7, 14, 'middle'], [*DA['dunhuang'], 'Dunhuang', 0, 15, 'middle'],
  [*DA['lhassa'], 'Lhassa', 0, 23, 'middle', '拉萨', 'Un traité gravé en deux langues y met les deux souverains sur le même plan, en 822.']],
  'Chaque trait entoure un État. Contours approximatifs, connus seulement à ces six dates. Dans la steppe, l’autorité des Tang est bien moins directe que le trait ne le laisse croire. Gaochang, prise en 640, n’entre dans le tracé que plus tard.',
  [['l', 96, 172, 'Plateau tibétain'], ['l', 180, 92, 'Désert de Gobi'], ['e', 226, 139, 'Fleuve Jaune'], ['e', 214, 212, 'Yangtze']]), 'tang',
  ['Avant les conquêtes. Les Turcs de l’Est sont au nord ; l’Empire tibétain, autour de Lhassa, est encore petit.', 'Les Turcs de l’Est sont battus depuis 630. Le royaume de Gaochang sera pris en 640.', 'Gaochang est prise, puis Kucha. Sur cette carte, c’est la plus grande étendue des Tang.',
   'Des garnisons tiennent les oasis du Tarim. La même année, les Tang sont battus à Talas.', 'La guerre civile vient de finir. L’Empire tibétain a pris le Tarim et entre dans Chang’an.', 'Un traité met les deux souverains sur le même plan.'],
  jouer='Voir la carte changer'))
M.poser('2.3', 0, ouest('Loin à l’ouest de Chang’an', [
  [*DO['xian'], 'Chang’an', -6, 4, 'end'], [*DO['koutcha'], 'Kucha', 0, -7, 'middle'], [*DO['dunhuang'], 'Dunhuang', 0, 14, 'middle'],
  [*DO['talas'], 'Talas', 6, -10, 'start', '怛罗斯', 'En 751, une armée des Tang y est battue par une armée arabe des Abbassides. Les Karlouks, alliés des Tang, ont changé de camp.'],
  [*DO['tachkent'], 'Tachkent', 2, 23, 'middle', '石国', 'En 750, le général des Tang l’attaque et maltraite ses habitants. Les cités de la région appellent alors les Arabes.']],
  'Le lieu exact de la bataille n’est pas connu : le point est posé près de la rivière.', [['l', 200, 130, 'Plateau tibétain'], ['l', 142, 68, 'Bassin du Tarim']]))
M.poser('2.3', 1, {'type': 'frise', 't': 'Avant et après Talas', 'pts': [['750', 'Le général des Tang attaque Tachkent.'], ['751', 'Les Tang sont battus à Talas.'], ['753', 'Ils font encore campagne dans les montagnes voisines.'], ['755', 'La guerre civile éclate chez eux. Ils quittent l’Asie centrale.']]})

M.poser('3.1', 1, plaine('La route de la guerre', [
  lieu('luoyang', 'Luoyang', 4, -13, 'start', '洛阳', 'Les rebelles prennent la ville en un mois.'),
  lieu('tongguan', 'Tongguan', 0, 23, 'middle', '潼关', 'La passe arrête les rebelles pendant six mois. Puis la cour ordonne à l’armée de sortir combattre : c’est un désastre.'),
  lieu('xian', 'Chang’an', -4, -13, 'end', '长安', 'L’empereur s’enfuit de sa capitale vers le Sichuan.')],
  '', fleuves=False, noms=[['l', 85, 196, 'Sichuan'], ['e', 166, 58, 'Fleuve Jaune'], ['e', 236, 226, 'Yangtze']]))
M.poser('3.1', 3, {'type': 'barres', 't': 'Les personnes inscrites, pas les vivants', 'l': [['En 755', '53 millions', 53], ['En 760', '17 millions', 17]], 'max': 54, 'n': 'En 760, la moitié des préfectures ne répond plus. L’écart n’est pas un nombre de morts.'})
M.poser('3.2', 1, {'type': 'durees', 't': 'Deux vies prises dans la guerre', 'l': [['Li Bai', '701-762', 701, 762], ['Du Fu', '712-770', 712, 770], ['La guerre', '755-763', 755, 763]], 'de': 700, 'a': 772, 'bornes': ['700', '772']})
M.poser('3.3', 3, {'type': 'frise', 't': 'De la paix à la chute', 'pts': [['Vers 780', 'Un nouvel impôt, payé en deux fois.'], ['845', 'Des milliers de monastères sont fermés.'], ['874 à 884', 'La révolte de Huang Chao.'], ['907', 'Le dernier empereur est déposé.']]})
habiller(M, {'胡': [['⺼', 'ròu', 'le sens', 'la chair'], ['古', 'gǔ', 'le son', 'gǔ, proche de hú']], '番': [], '洋': []},
 {'1.1': '隋', '1.2': '河', '1.3': '战', '2.1': '城', '2.2': '西', '2.3': '纸', '2.4': '女', '3.1': '乱', '3.2': '诗', '3.3': '茶', '4.1': '韵', '4.2': '胡', '5.1': '唐'})
M.emettre(figs_mots=('洛阳', '杭州', '平壤', '高昌', '拉萨', '怛罗斯', '石国'))
