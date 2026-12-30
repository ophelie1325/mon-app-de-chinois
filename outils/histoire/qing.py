# -*- coding: utf-8 -*-
"""Les Qing (module 10). Texte : textes/module-10-qing.md.
Figures : uniquement des chiffres et des dates présents dans le texte."""
import json, os
from hist_lib import Module, RACINE
from fonds import photo, oeuvre, WM, BYSA, BYSA3, DP, commons
# hanzi : (pinyin, sens, 'n' nom propre | 'm' mot qui peut se garder)
LEX = {
'东北': ('Dōngběi', 'Le Nord-Est de la Chine : Heilongjiang, Jilin et Liaoning.', 'n'),
'黑龙江': ('Hēilóngjiāng', 'Le fleuve Amour, « fleuve du dragon noir ». C’est aussi le nom d’une province.', 'n'),
'努尔哈赤': ('Nǔ’ěrhāchì', 'Nurhaci, chef jurchen, fondateur des bannières.', 'n'),
'旗': ('qí', 'drapeau, bannière', 'm'),
'汉族': ('Hànzú', 'Les Han, le peuple le plus nombreux de Chine. Leur nom vient de la dynastie Han.', 'n'),
'部首': ('bùshǒu', 'clé : la partie d’un caractère qui sert à le classer dans un dictionnaire, comme 氵 (l’eau) dans 河 (hé, la rivière)', 'm'),
'包衣': ('bāoyī', 'Serviteurs attachés de père en fils à un maître des bannières. Au service de l’empereur, certains occupaient de hauts postes et devenaient riches, comme la famille Cao.', 'n'),
'皇太极': ('Huáng Tàijí', 'Hong Taiji, fils de Nurhaci. Il donne à l’État le nom de Qing.', 'n'),
'满洲': ('Mǎnzhōu', 'Mandchou : le nom choisi en 1635.', 'n'),
'清': ('Qīng', 'Les Qing, la dernière dynastie. Le mot veut dire « clair, limpide ».', 'n'),
'八旗': ('Bāqí', 'Les Huit Bannières.', 'n'),
'满族': ('Mǎnzú', 'Le peuple mandchou.', 'n'),
'李自成': ('Lǐ Zìchéng', 'Li Zicheng, chef des paysans révoltés qui prennent Pékin en avril 1644.', 'n'),
'吴三桂': ('Wú Sānguì', 'Wu Sangui, général des Ming, allié aux Mandchous en 1644.', 'n'),
'剃发令': ('tìfà lìng', 'L’ordre de se raser le devant du crâne et de porter la natte (1645).', 'n'),
'郑成功': ('Zhèng Chénggōng', 'Zheng Chenggong, partisan des Ming. Il chasse les Hollandais de Taïwan en 1662.', 'n'),
'新疆': ('Xīnjiāng', '« Nouveau territoire ». Le nom vient après la conquête ; la province date de 1884.', 'n'),
'统一': ('tǒngyī', 'unifier ; unification', 'm'),
'姚大力': ('Yáo Dàlì', 'Yao Dali, historien chinois.', 'n'),
'摊丁入亩': ('tān dīng rù mǔ', 'Fondre l’impôt sur les personnes dans l’impôt sur la terre.', 'n'),
'玉米': ('yùmǐ', 'maïs', 'm'),
'番薯': ('fānshǔ', 'patate douce', 'm'),
'棚民': ('péngmín', 'Les « gens des cabanes », familles pauvres montées défricher les pentes.', 'n'),
'康熙字典': ('Kāngxī zìdiǎn', 'Le dictionnaire de Kangxi, paru en 1716.', 'n'),
'四库全书': ('Sìkù quánshū', 'Les *Quatre Trésors*, immense collection de livres copiés à la main.'.replace('*', ''), 'n'),
'文字狱': ('wénzìyù', 'La « prison des mots » : punir un auteur pour ses écrits.', 'n'),
'曹雪芹': ('Cáo Xuěqín', 'Cao Xueqin, auteur du Rêve dans le pavillon rouge.', 'n'),
'红楼梦': ('Hónglóu mèng', 'Le Rêve dans le pavillon rouge.', 'n'),
'广州': ('Guǎngzhōu', 'Canton, grande ville du Sud.', 'n'),
'公行': ('gōngháng', 'La guilde des marchands agréés de Canton.', 'n'),
'林满红': ('Lín Mǎnhóng', 'Lin Man-houng, historienne taïwanaise.', 'n'),
'林则徐': ('Lín Zéxú', 'Lin Zexu, commissaire impérial. Il fait détruire l’opium à Humen en 1839.', 'n'),
'虎门销烟': ('Hǔmén xiāoyān', 'La destruction de l’opium à Humen, en 1839.', 'n'),
'茅海建': ('Máo Hǎijiàn', 'Mao Haijian, historien chinois.', 'n'),
'罗志田': ('Luó Zhìtián', 'Luo Zhitian, historien chinois.', 'n'),
'不平等条约': ('bù píngděng tiáoyuē', 'Les traités inégaux.', 'n'),
'领事裁判权': ('lǐngshì cáipànquán', 'Le droit d’être jugé par son propre consul.', 'n'),
'圆明园': ('Yuánmíngyuán', 'L’ancien Palais d’été, au nord-ouest de Pékin.', 'n'),
'下南洋': ('xià Nányáng', '« Descendre vers les mers du Sud » : partir vivre en Asie du Sud-Est.', 'n'),
'卖猪仔': ('mài zhūzǎi', 'La « vente des porcelets » : le trafic de travailleurs.', 'n'),
'陈兰彬': ('Chén Lánbīn', 'Chen Lanbin, chef de la commission d’enquête envoyée à Cuba en 1874.', 'n'),
'洪秀全': ('Hóng Xiùquán', 'Hong Xiuquan, chef des Taiping.', 'n'),
'太平天国': ('Tàipíng Tiānguó', 'Le « Royaume céleste de la Grande Paix ».', 'n'),
'曾国藩': ('Zēng Guófān', 'Zeng Guofan, lettré et chef d’armée contre les Taiping.', 'n'),
'丁戊奇荒': ('Dīng-Wù qíhuāng', 'La grande famine de 1876-1879. Dans l’ancien calendrier, chaque année porte un nom de deux caractères : 1877 est une année ding, 1878 une année wu. Ce sont les deux pires.', 'n'),
'白莲教': ('Báiliánjiào', 'Le Lotus blanc : un courant religieux populaire, souvent interdit. Sous ce nom, des révoltés se soulèvent dans le centre de la Chine à la fin du XVIIIᵉ siècle.', 'n'),
'一九零五年': ('yī jiǔ líng wǔ nián', '1905 : une année se lit chiffre par chiffre.', 'n'), '科举取消了': ('kējǔ qǔxiāo le', 'Les examens impériaux ont été supprimés.', 'n'), '取消': ('qǔxiāo', 'annuler, supprimer', 'm'),
'客家': ('Kèjiā', 'Les Hakkas, « familles invitées » : des Han venus du Nord par vagues, au fil des siècles, et installés dans le Sud. Ils ont leur propre langue.', 'n'),
'两': ('liǎng', 'Le tael : un poids d’argent métal, environ 37 grammes. Il sert à compter les impôts et les indemnités. C’est aussi le 两 qui veut dire « deux ».', 'n'),
'教民': ('jiàomín', 'Les convertis : à l’époque, le nom des Chinois devenus chrétiens.', 'n'),
'使馆': ('shǐguǎn', 'Ici, les légations : les représentations des pays étrangers à Pékin, réunies dans un même quartier. Aujourd’hui, le mot veut dire « ambassade ».', 'n'),
'太后': ('tàihòu', 'Impératrice douairière : le titre de la mère de l’empereur, ou de la veuve de l’empereur précédent. Cixi est la mère de l’empereur Tongzhi, puis elle choisit son neveu Guangxu pour lui succéder.', 'n'),
'辛丑条约': ('Xīnchǒu tiáoyuē', 'Un protocole est un accord signé entre États. Celui-ci est signé le 7 septembre 1901 avec onze pays. 辛丑 est le nom de l’année 1901 dans l’ancien calendrier.', 'n'),
'洋务运动': ('Yángwù yùndòng', 'Le « mouvement des affaires occidentales », lancé en 1861.', 'n'),
'中学为体，西学为用': ('Zhōngxué wéi tǐ, Xīxué wéi yòng', '« Le savoir chinois comme base, le savoir occidental comme outil ».', 'n'),
'旅顺': ('Lǚshùn', 'Port-Arthur, port du Nord-Est.', 'n'),
'丁汝昌': ('Dīng Rǔchāng', 'Ding Ruchang, amiral de la flotte du Nord.', 'n'),
'马关条约': ('Mǎguān tiáoyuē', 'Le traité de Shimonoseki, en 1895.', 'n'),
'义和团': ('Yìhétuán', 'Les « milices de la justice et de la concorde », dites Boxers.', 'n'),
'慈禧': ('Cíxǐ', 'Cixi, impératrice douairière.', 'n'),
'袁伟时': ('Yuán Wěishí', 'Yuan Weishi, historien chinois.', 'n'),
'光绪': ('Guāngxù', 'L’empereur Guangxu.', 'n'),
'戊戌变法': ('Wùxū biànfǎ', 'Les réformes des Cent Jours, en 1898.', 'n'),
'谭嗣同': ('Tán Sìtóng', 'Tan Sitong, réformateur exécuté en 1898.', 'n'),
'新政': ('xīnzhèng', 'Les « nouvelles politiques », à partir de 1901.', 'n'),
'科举': ('kējǔ', 'Les examens impériaux, abolis en 1905.', 'n'),
'锡伯': ('Xībó', 'Les Sibe, peuple dont la langue est très proche du mandchou.', 'n'),
'经济': ('jīngjì', 'économie', 'm'), '社会': ('shèhuì', 'société', 'm'), '民主': ('mínzhǔ', 'démocratie ; démocratique', 'm'),
'洋': ('yáng', 'océan ; venu d’outre-mer, occidental', 'm'), '洋葱': ('yángcōng', 'oignon', 'm'),
'洋气': ('yángqì', 'chic, à la mode', 'm'), '土气': ('tǔqì', 'plouc, démodé', 'm'),
'㫃': ('yǎn', 'Un drapeau au vent : l’élément de sens de 旗.', 'n'), '其': ('qí', 'son, sa, ses, leur (langue écrite) ; ici, l’élément de son de 旗', 'n'),
'旗袍': ('qípáo', 'robe qipao', 'm'), '国旗': ('guóqí', 'drapeau national', 'm'),
'禁': ('jìn', 'Interdire. Aujourd’hui, on dit plutôt 禁止.', 'n'), '示': ('shì', 'L’autel : l’élément de sens de 禁.', 'n'), '林': ('lín', 'Le bois ; ici, l’élément de son de 禁.', 'n'),
'禁烟': ('jìnyān', 'interdiction de fumer', 'm'), '紫禁城': ('Zǐjìnchéng', 'La Cité interdite.', 'n'), '禁止': ('jìnzhǐ', 'interdire', 'm'),
'国': ('guó', 'Le pays, l’État.', 'n'), '國': ('guó', 'Forme traditionnelle de 国.', 'n'), '囗': ('wéi', 'L’enceinte, un caractère employé seulement comme élément.', 'n'),
'或': ('huò', 'À l’origine « territoire » ; aujourd’hui « ou, peut-être ».', 'n'), '戈': ('gē', 'Une hallebarde, une arme ancienne.', 'n'),
'玉': ('yù', 'jade', 'm'), '囯': ('guó', 'Autre forme de 国, avec le roi 王. Les Taiping l’employaient.', 'n'), '王': ('wáng', 'roi', 'm'),
'国家': ('guójiā', 'pays, État', 'm'),
'百年国耻': ('bǎinián guóchǐ', '« Cent ans de honte nationale », de 1839 à 1949.', 'n'),
'民族复兴': ('mínzú fùxīng', 'Le « renouveau national ».', 'n'),
# villes des cartes
'北京': ('Běijīng', 'Pékin.', 'n'), '拉萨': ('Lāsà', 'Lhassa.', 'n'), '台湾': ('Táiwān', 'Taïwan.', 'n'), '香港': ('Xiānggǎng', 'Hong Kong.', 'n'),
'广西': ('Guǎngxī', 'Le Guangxi, dans le Sud.', 'n'), '南京': ('Nánjīng', 'Nankin.', 'n'), '山西': ('Shānxī', 'Le Shanxi, « à l’ouest des monts ».', 'n'), '山东': ('Shāndōng', 'Le Shandong, « à l’est des monts ».', 'n'), '四川': ('Sìchuān', 'Le Sichuan.', 'n'),
'汉城': ('Hànchéng', 'Séoul, sous son ancien nom chinois. Aujourd’hui, on dit 首尔 (Shǒu’ěr).', 'n'), '威海卫': ('Wēihǎiwèi', 'Weihaiwei, base de la flotte du Nord. Aujourd’hui, la ville s’appelle Weihai.', 'n'),
}
M = Module('qing', 'module-10-qing.md', LEX, montre='4')
G = json.load(open(os.path.join(RACINE, 'outils/histoire/cartes/qing.json'), encoding='utf-8'))
NE = 'Relief, côtes et fleuves : Natural Earth.'
B = lambda t, v, n: [t, v, n]

# photos : musées et Wikimedia Commons, fiches lues, images regardées
M.poser('1.1', 1, photo('Des soldats de la bannière bleue', oeuvre('banniere-bleue', 'Peinture : des rangs serrés de soldats en armure bleue et casque pointu, avec des drapeaux rouges.', 'Défilé devant l’empereur Qianlong, au XVIIIᵉ siècle.', commons(''), WM + 'Emperor_qianlong_blue_banner.jpg', DP)))
M.poser('1.3', 3, photo('Lhassa, au Tibet', oeuvre('potala', 'Grand palais blanc et rouge, bâti en haut d’une colline.', 'Le Potala, palais des dalaï-lamas, aujourd’hui.', commons('Antoine Taveneaux'), WM + 'Potala_Palace,_August_2009.jpg', BYSA3)))
M.poser('1.5', 0, photo('Le dictionnaire de Kangxi', oeuvre('kangxi', 'Trois piles de livres anciens à couverture de papier brun.', 'Des éditions anciennes, au musée du Dictionnaire chinois.', commons('Underbar dk', True), WM + 'Kangxi_Dictionary_-_Chinese_Dictionary_Museum_2.JPG', BYSA)))
M.poser('2.1', 1, photo('Les comptoirs étrangers de Canton', oeuvre('canton', 'Peinture : une rangée de maisons blanches à l’occidentale au bord du fleuve, avec des drapeaux.', 'Peinture attribuée à Lam Qua, un peintre de Canton, entre 1825 et 1835.', commons(''), WM + 'Foreign_factories,_Canton.jpg', DP)))
M.poser('2.2', 0, photo('Humen, 1839', oeuvre('humen', 'Maquette : de grands bassins au bord de l’eau, entourés d’ouvriers, de soldats et de drapeaux.', 'La destruction de l’opium, en maquette. Musée d’Histoire de Hong Kong.', commons('Gary Todd'), WM + 'Model_Showing_Destruction_of_Opium,_1839_(10097957635).jpg')))
M.poser('2.3', 2, photo('Ce qui reste du Yuanmingyuan', oeuvre('yuanmingyuan', 'Blocs de pierre sculptés, tombés dans l’herbe, près d’un ancien bassin.', 'Les ruines aujourd’hui, dans la partie de style européen.', commons('我乃野云鹤'), WM + 'Haiyantang_ruins_in_Yuanmingyuan.jpg', BYSA)))
M.poser('2.4', 3, photo('Sur le chantier, en Californie', oeuvre('rail-californie', 'Photo ancienne : des hommes à chapeau travaillent au milieu de gros rochers.', 'Des ouvriers chinois près du tunnel du Sommet, entre 1865 et 1867.', 'Photo Alfred A. Hart, Wikimedia Commons (recadrée)', WM + 'Chinese_railroad_workers_near_Summit_Tunnel,_California,_1865–1867.jpg', DP)))
M.poser('3.3', 0, photo('Un cuirassé de la flotte du Nord', oeuvre('dingyuan', 'Photo ancienne d’un grand navire de guerre à deux mâts et deux cheminées.', 'Le Dingyuan, fabriqué en Allemagne.', commons(''), WM + 'Dingyuan_(ship,_1884)_-_NH_1926_-_cropped.jpg', DP)))
M.poser('3.4', 1, photo('Après le siège', oeuvre('legation', 'Photo ancienne : l’entrée d’une légation derrière un mur abîmé, des gravats et des charrettes.', 'L’entrée barricadée de la légation britannique, à Pékin, en août 1900.', 'Photo C. A. Killie, Wikimedia Commons', WM + 'Sikh_troops_in_front_of_the_barricaded_entrance_to_the_British_Legation_during_the_Boxer_Rebellion,_Peking,_August_1900.jpg', DP)))
M.poser('3.5', 1, photo('Un lieu d’examen, à Canton', oeuvre('cellules', 'Photo ancienne : une longue allée de pierre et, de chaque côté, des rangées de petites cellules.', 'Des milliers de cellules, une par candidat. Photo de 1873.', commons(''), WM + 'Exam_cells-large.jpg', DP)))
M.poser('4.1', 0, photo('Deux langues sur la même enseigne', oeuvre('enseigne', 'Panneau bleu à cadre rouge : à gauche trois caractères chinois, à droite des lettres mandchoues, écrites de haut en bas.', 'Une porte de la Cité interdite : le chinois à gauche, le mandchou à droite.', commons('', True), WM + 'Publicdomainpictures-plaque-19570.jpg')))
M.poser('4.2', 2, photo('Le « pays » des Taiping', oeuvre('monnaie-taiping', 'Les deux faces d’une pièce ronde à trou carré, avec deux caractères sur chaque face.', 'Une pièce des Taiping. À gauche, en bas, le caractère s’écrit avec le roi au centre.', commons('Gohyuloong'), WM + 'Tian_Guo_Tong_Bao.jpg', BYSA)))
M.poser('1.2', 1, photo('Le front rasé et la natte', oeuvre('barbier-natte', 'Photo ancienne : dans la rue, un barbier rase la tête d’un homme assis, qui porte une longue natte.', 'Un barbier dans une rue de Hankou, dans le Hubei, en 1874 : la coiffure imposée en 1645 est toujours là.', 'Photo Adolf Boyarsky, Wikimedia Commons (recadrée)', WM + 'Barber_on_the_Street_Shaving_Male_Customer._Hankou,_Hubei_Province,_China,_1874_WDL1944.png', DP)))
M.poser('3.1', 0, {'type': 'carte', 't': 'Où cela se passe-t-il ?', 'img': 'img/histoire/qing-etendue.webp', 'vb': '142 100 192 160', 'im': [0, 0, 358, 290], 'z': 0.6, 'cote': G['A']['land'], 'eau': G['A']['riv'], 'aide': 'Les lieux entourés se touchent.',
  'noms': [['l', 296, 122, 'Corée'], ['e', 220, 186, 'Yangtze']],
  'villes': [[203, 241.3, 'Guangxi', 0, 9, 'middle', '广西', 'Les Taiping partent d’ici, en 1851.'], [257.9, 179.4, 'Nankin', 0, 8, 'middle', '南京', 'La capitale des Taiping, de 1853 à 1864.'], [218.1, 145.5, 'Shanxi', 0, 9, 'middle', '山西', 'La province la plus touchée par la grande famine de 1876-1879.'],
             [251.2, 150.5, 'Shandong', 0, 9, 'middle', '山东', 'Les Boxers y apparaissent à la fin du XIXᵉ siècle.'], [238, 126.8, 'Pékin', -6, 1, 'end', '北京', 'Le quartier des légations y est assiégé en 1900, puis la ville est prise par huit armées.'], [172, 194.2, 'Sichuan', 0, 9, 'middle', '四川', 'La province se révolte en 1911 pour ses chemins de fer.'],
             [295.7, 133.5, 'Séoul', 5, 2, 'start', '汉城', 'L’armée japonaise occupe le palais royal en juillet 1894.'], [264.1, 130.7, 'Port-Arthur', 0, -5, 'middle', '旅顺', 'Les soldats japonais y massacrent les habitants en novembre 1894.'], [270.3, 139, 'Weihaiwei', 2, 9, 'middle', '威海卫', 'La flotte du Nord y disparaît en février 1895.']],
  'n': 'Pour les provinces, le point est placé au milieu. ' + NE})
M.poser('3.1', 2, photo('La reprise de Nankin, vue par les vainqueurs', oeuvre('reprise-nankin', 'Peinture : une armée entoure une grande ville fermée par une longue muraille ; des drapeaux partout.', 'Les armées des Qing reprennent la ville. Peinture de Wu Youru, 1886.', commons('', True), WM + 'Regaining_Jinling.jpg', DP)))
M.poser('3.2', 2, photo('Une gravure de 1878', oeuvre('famine-1878', 'Gravure : devant une porte, un petit enfant est tiré entre deux adultes. Une famille en habits rapiécés, un homme bien habillé qui regarde.', 'Des familles affamées vendent leurs enfants. Un dessinateur chinois a fait cette image, publiée par un comité de secours.', commons(''), WM + 'Famine_Victims_Selling_Their_Children_from_The_Famine_in_China,_Illustrations_by_a_Native_Artist_(1878).jpg', DP)))
M.poser('1.1', 3, {'type': 'foule', 't': 'Combien sont-ils ?', 'l': [['Huit Bannières, vers 1648', '1,3 à 2,4 millions', 2, 0], ['La Chine des Ming', 'plus de 100 millions', 100, 0]], 'n': 'Un carré représente environ 1 million de personnes.'})
M.poser('1.2', 2, {'type': 'frise', 't': 'Quarante ans de conquête', 'pts': [['Avril 1644', 'Li Zicheng et ses paysans révoltés entrent dans Pékin.'], ['Juin 1644', 'Les Mandchous entrent dans Pékin.'], ['1645', 'La natte est imposée à tous les hommes.'], ['1662', 'Zheng Chenggong chasse les Hollandais de Taïwan.'], ['1683', 'Les Qing prennent Taïwan.']]})
M.poser('1.3', 1, {'type': 'glisse', 't': 'L’empire s’agrandit, date par date', 'img': 'img/histoire/qing-etendue.webp', 'vb': '0 0 358 290', 'cote': G['A']['land'], 'eau': G['A']['riv'],
  'ans': [1637, 1645, 1683, 1697, 1760, 1800], 'tr': list(G['A']['steps'].values()),
  'leg': ['Mandchous et Mongols du Sud, avant la prise de Pékin.', 'Pékin est prise en juin 1644. Le Sud résiste encore.', 'Le Sud est conquis, puis Taïwan en 1683.', 'La Mongolie du Nord se place sous leur autorité en 1691.', 'La Djoungarie et le bassin du Tarim sont conquis entre 1755 et 1759.', 'Le Tibet apparaît sur cette carte. Une armée y entre pourtant dès 1720, et les représentants de l’empereur s’installent vers 1728.'],
  'noms': [['l', 84, 163, 'Plateau tibétain'], ['l', 180, 92, 'Désert de Gobi'], ['l', 62, 127, 'Bassin du Tarim'], ['e', 178, 137, 'Fleuve Jaune'], ['e', 214, 212, 'Yangtze'], ['e', 232, 28, 'Amour']],
  'villes': [[238, 126.8, 'Pékin', 6, 4, 'start', '北京', 'Prise par les paysans de Li Zicheng en avril 1644, puis par les Mandchous en juin.'], [271.7, 108.3, 'Shenyang', 6, 4, 'start'], [231.5, 244.1, 'Canton', -6, 11, 'end'],
             [97.1, 195.8, 'Lhassa', -2, 14, 'middle', '拉萨', 'Une armée des Qing arrive au Tibet en 1720. Vers 1728, des représentants de l’empereur, les ambans, s’installent à Lhassa.'], [279.7, 234.3, 'Taïwan', 2, 15, 'start', '台湾', 'Les Hollandais en sont chassés en 1662. Les Qing prennent l’île en 1683.']],
  'n': 'Contours approximatifs, connus seulement aux six dates. Données : Cliopatria (Bennett et al., 2025, CC BY 4.0), simplifiées. ' + NE, 'lien': ['Cliopatria', 'https://github.com/Seshat-Global-History-Databank/cliopatria', 'Licence CC BY 4.0', 'https://creativecommons.org/licenses/by/4.0/']})
M.poser('1.4', 0, {'type': 'barres', 't': 'La population triple en deux siècles', 'l': [B('Vers 1650', '140 millions', 140), B('Fin du XVIIIᵉ siècle', 'plus de 300 millions', 300), B('Vers 1850', '430 à 450 millions', 440)], 'max': 450, 'n': 'Estimations.'})
M.poser('1.4', 3, {'type': 'chaine', 't': 'Quand on défriche les pentes', 'l': ['On coupe les arbres.', 'La terre glisse.', 'Les rivières s’ensablent.', 'Les champs d’en bas sont recouverts.']})
M.poser('1.5', 2, {'type': 'chiffres', 't': 'Des livres par milliers', 'l': [['47 000', 'caractères et plus dans le dictionnaire de Kangxi'], ['3 500', 'ouvrages environ recopiés à la main'], ['Des milliers', 'de titres interdits, détruits ou retouchés']]})
M.poser('2.1', 3, {'type': 'carte', 't': 'La route de l’opium', 'img': 'img/histoire/route-opium.webp', 'vb': '0 60 358 302', 'cote': G['B']['land'], 'eau': G['B']['riv'], 'route': G['B']['sea'],
  'noms': [['l', 34, 134, 'Bengale'], ['l', 212, 128, 'Empire des Qing'], ['e', 214, 88, 'Yangtze']],
  'villes': [[36, 162.1, 'Calcutta', 2, -9, 'start'], [234.6, 160.6, 'Canton', 7, -3, 'start', '广州', 'À partir de 1757, c’est le seul port où les navires européens peuvent acheter et vendre.'], [159.5, 357, 'Singapour', 8, -4, 'start']],
  'n': 'Trajet schématique. ' + NE}, {'type': 'foule', 't': 'L’opium qui entre en Chine, par an', 'l': [['Vers 1790', '4 000 caisses', 4, 0], ['Vers 1839', '40 000 caisses', 40, 0]], 'n': 'Une case représente environ 1 000 caisses.', 'gros': 1})
M.poser('2.2', 1, {'type': 'duo', 't': 'Avril 1840 : neuf voix d’écart à Londres', 'a': [262, 'contre la politique du gouvernement'], 'b': [271, 'pour la laisser continuer'], 'n': 'Vote d’une motion contre la politique du gouvernement britannique.'})
M.poser('2.3', 1, {'type': 'carte', 't': '1842 : cinq ports ouverts, une île cédée', 'img': 'img/histoire/ports-1842.webp', 'vb': '178 56 164 132', 'z': 0.55, 'cote': G['B']['land'], 'eau': G['B']['riv'],
  'noms': [['e', 222, 86, 'Yangtze'], ['e', 210, 152, 'Rivière des Perles']],
  'villes': [[234.6, 160.6, 'Canton', -4, 1, 'end', '广州', 'Seul port ouvert aux Européens depuis 1757. En 1842, quatre autres s’ouvrent.'], [272, 145.6, 'Xiamen', -4, 1, 'end', None, None, 'p'], [280.3, 130.2, 'Fuzhou', -4, 1, 'end', None, None, 'p'], [294.2, 94, 'Ningbo', -4, 3, 'end', None, None, 'p'], [292.4, 81.7, 'Shanghai', 5, 0, 'start', None, None, 'p'], [242.3, 168, 'Hong Kong', 5, 3.5, 'start', '香港', 'L’île est cédée en 1842, par le traité de Nankin. Kowloon, en face, est cédé en 1860.', 'c']],
  'n': 'Ronds rouges : ports ouverts. Carré bleu : île cédée. ' + NE})
M.poser('2.4', 2, {'type': 'chiffres', 't': 'Vers Cuba, de 1847 à 1874', 'l': [['140 000', 'travailleurs chinois et plus'], ['8 ans', 'de contrat, signé trompé ou forcé'], ['1 100', 'témoignages et plus recueillis en 1874']]})
M.poser('3.1', 3, {'type': 'barres', 't': 'Deux estimations des morts', 'l': [B('Étrangers de l’époque', '20 à 30 millions', 30), B('Démographes chinois', '70 millions ou plus', 70)], 'max': 72, 'n': 'La première n’a pas de vraie base. La seconde compare les registres.'})
M.poser('3.2', 0, {'type': 'foule', 't': 'Cinq provinces, 108 millions d’habitants', 'l': [['Morts en trois ans', '9,5 à 13 millions', 108, 13]], 'n': 'Un carré représente environ 1 million de personnes. En foncé : l’estimation haute des morts.'})
M.poser('3.2', 2, {'type': 'barres', 't': 'L’argent des secours, en millions de taels', 'l': [B('Impôts abandonnés', 'plus de 18', 18), B('Distribué par l’État', 'plus de 5', 5), B('Collecté par des particuliers', 'plus de 1', 1)], 'max': 18.5})
M.poser('3.3', 1, {'type': 'frise', 't': 'La guerre en neuf mois', 'pts': [['Juillet 1894', 'L’armée japonaise occupe le palais royal de Séoul.'], ['1ᵉʳ août 1894', 'La guerre est déclarée.'], ['Septembre 1894', 'Bataille de la mer Jaune : la Chine perd cinq navires.'], ['Novembre 1894', 'Massacre de Port-Arthur.'], ['Février 1895', 'La flotte du Nord disparaît à Weihaiwei.'], ['1895', 'Traité de Shimonoseki : Taïwan est cédée au Japon.']]})
M.poser('3.4', 3, {'type': 'barres', 't': 'Ce que la Chine doit payer', 'l': [B('Le montant fixé en 1901', '450 millions de taels', 450), B('Avec les intérêts, sur 39 ans', 'environ 982 millions', 982)], 'max': 1000})
M.poser('3.5', 2, {'type': 'frise', 't': 'Treize ans de réformes', 'pts': [['Été 1898', 'Les Cent Jours.'], ['21 septembre 1898', 'Cixi reprend le pouvoir.'], ['1901', 'Elle lance à son tour les « nouvelles politiques ».'], ['Septembre 1905', 'Les examens impériaux sont abolis.'], ['1909', 'Des assemblées sont élues dans les provinces.'], ['Mai 1911', 'Le Sichuan se révolte.'], ['Octobre 1911', 'Wuchang : la dynastie va tomber.']]})
M.poser('5.1', 1, {'type': 'frise', 't': 'Une mémoire qui se construit', 'pts': [['1839', 'Début de la période.'], ['1915', 'Des écoles et des associations font du 9 mai un jour de la honte nationale.'], ['1949', 'Fin de la période.'], ['Années 1990', 'L’« éducation patriotique » s’appuie sur elle.'], ['Août 2022', 'Une porte-parole y fait allusion à propos du G7.']]})
COMP = {'旗': [['㫃', 'yǎn', 'le sens', 'un drapeau au vent'], ['其', 'qí', 'le son', 'qí']], '禁': [['示', 'shì', 'le sens', 'l’autel'], ['林', 'lín', 'le son', 'lín, proche de jìn']], '国': [['囗', '', 'le sens', 'une enceinte'], ['玉', 'yù', 'la forme', 'le jade']]}
for P in M.parties:
    for e in P['ecrans']:
        for b in e['blocs']:
            if b['k'] == 'car': b['comp'] = COMP[b['c']]
FIL = {'1.1': '旗', '1.2': '征', '1.3': '统', '1.4': '山', '1.5': '书', '2.1': '茶', '2.2': '烟', '2.3': '约', '2.4': '海', '3.1': '乱', '3.2': '荒', '3.3': '船', '3.4': '拳', '3.5': '变', '4.1': '洋', '4.2': '字', '5.1': '忆'}
for P in M.parties:
    for e in P['ecrans']: e['fil'] = FIL[e['id']]
M.emettre(figs_mots=('北京', '拉萨', '台湾', '香港', '广西', '南京', '山西', '山东', '四川', '汉城', '威海卫'))
