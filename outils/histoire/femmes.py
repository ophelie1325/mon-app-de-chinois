# -*- coding: utf-8 -*-
"""Femmes (série Société). Texte : textes/module-femmes.md."""
from hist_lib import Module
from fonds import asie, plaine, lieu, lieua, habiller, photo, oeuvre, WM, CC0, BYSA, BYSA3, BY2, DP, commons
LEX = {
'高彦颐': ('Gāo Yànyí', 'Dorothy Ko, historienne née à Hong Kong.', 'n'), '宋少鹏': ('Sòng Shàopéng', 'Song Shaopeng, chercheuse.', 'n'),
'女娲': ('Nǚwā', 'Nüwa, déesse qui façonne les humains.', 'n'), '妇好': ('Fù Hǎo', 'Fu Hao, épouse d’un roi des Shang et cheffe de guerre.', 'n'),
'男耕女织': ('nán gēng nǚ zhī', '« L’homme laboure, la femme tisse. »', 'n'), '黄道婆': ('Huáng Dàopó', 'Huang Daopo, qui a enseigné le tissage du coton.', 'n'), '班昭': ('Bān Zhāo', 'Ban Zhao, savante de l’époque des Han.', 'n'),
'武则天': ('Wǔ Zétiān', 'Wu Zetian, seule femme à prendre le titre d’empereur.', 'n'), '皇帝': ('huángdì', 'l’empereur', 'm'), '垂帘听政': ('chuílián tīngzhèng', '« Gouverner derrière un rideau. »', 'n'),
'彩礼': ('cǎilǐ', 'les cadeaux du côté du mari', 'm'), '嫁妆': ('jiàzhuang', 'la dot', 'm'), '妾': ('qiè', 'La concubine.', 'n'), '童养媳': ('tóngyǎngxí', 'La « petite fiancée », élevée chez son futur mari.', 'n'),
'缠足': ('chánzú', 'Bander les pieds.', 'n'), '女子无才便是德': ('nǚzǐ wú cái biàn shì dé', '« Pour une femme, ne pas avoir de talent est une vertu. »', 'n'), '谈允贤': ('Tán Yǔnxián', 'Tan Yunxian, femme médecin.', 'n'), '女书': ('nǚshū', 'Le nüshu, l’écriture des femmes de Jiangyong.', 'n'),
'秋瑾': ('Qiū Jǐn', 'Qiu Jin, révolutionnaire.', 'n'), '何殷震': ('Hé-Yīn Zhèn', 'He-Yin Zhen, écrivaine féministe et anarchiste.', 'n'), '刘半农': ('Liú Bànnóng', 'Liu Bannong, poète.', 'n'), '她': ('tā', 'elle', 'm'), '亻': ('rén', 'La clé de l’être humain.', 'n'), '女': ('nǚ', 'la femme, féminin', 'm'),
'自梳女': ('zìshūnǚ', '« Celles qui se coiffent elles-mêmes ».', 'n'), '向警予': ('Xiàng Jǐngyǔ', 'Xiang Jingyu, qui organise les ouvrières.', 'n'),
'慰安妇': ('wèi’ānfù', '« Femmes de réconfort » : le mot des bourreaux.', 'n'), '苏智良': ('Sū Zhìliáng', 'Su Zhiliang, historien de Shanghai.', 'n'), '万爱花': ('Wàn Àihuā', 'Wan Aihua, survivante du Shanxi.', 'n'), '赵一曼': ('Zhào Yīmàn', 'Zhao Yiman, cheffe de partisans.', 'n'),
'妇女能顶半边天': ('fùnǚ néng dǐng bànbiāntiān', '« Les femmes peuvent porter la moitié du ciel. »', 'n'), '铁姑娘': ('tiě gūniang', 'Les « filles de fer ».', 'n'),
'打工妹': ('dǎgōngmèi', 'Les « petites sœurs ouvrières ».', 'n'), '潘毅': ('Pān Yì', 'Pun Ngai, sociologue.', 'n'), '范雨素': ('Fàn Yǔsù', 'Fan Yusu, employée de maison et autrice.', 'n'),
'米兔': ('mǐtù', '« Riz » et « lapin » : #MeToo pour passer la censure.', 'n'), '黄雪琴': ('Huáng Xuěqín', 'Huang Xueqin, journaliste.', 'n'), '好东西': ('Hǎo dōngxi', 'Le film « Her Story », de 2024.', 'n'), '剩女': ('shèngnǚ', 'Les « femmes restantes ».', 'n'), '胜女': ('shèngnǚ', '« Les victorieuses » : même son, autre caractère.', 'n'),
'好': ('hǎo', 'bon, bien', 'm'), '子': ('zǐ', 'L’enfant.', 'n'), '安': ('ān', 'la paix, le calme', 'm'), '安全': ('ānquán', 'la sécurité', 'm'), '姓': ('xìng', 'le nom de famille', 'm'), '生': ('shēng', 'naître', 'm'),
'奴': ('nú', 'l’esclave', 'm'), '妒': ('dù', 'La jalousie.', 'n'), '奸': ('jiān', 'traître, rusé', 'm'),
'妻子': ('qīzi', 'l’épouse', 'm'), '太太': ('tàitai', 'l’épouse, madame', 'm'), '爱人': ('àiren', 'le conjoint, la conjointe', 'm'), '老婆': ('lǎopo', 'ma femme, familier', 'm'), '我爱人': ('wǒ àiren', '« Mon mari » ou « ma femme », à l’ancienne.', 'n'),
# lieux des cartes
'石峁': ('Shímǎo', 'Shimao, au Shaanxi.', 'n'), '山东': ('Shāndōng', 'Le Shandong.', 'n'), '海南': ('Hǎinán', 'L’île de Hainan.', 'n'), '上海': ('Shànghǎi', 'Shanghai.', 'n'),
'江永': ('Jiāngyǒng', 'Jiangyong, au Hunan.', 'n'), '苏州': ('Sūzhōu', 'Suzhou.', 'n'), '杭州': ('Hángzhōu', 'Hangzhou.', 'n'),
}
M = Module('femmes', 'module-femmes.md', LEX, montre='5', titre='Femmes', sous='Travailler, écrire, gouverner, se battre')
B = lambda t, v, n: [t, v, n]

# photos : fiches lues, images regardées
F = lambda n: WM + n.replace(' ', '_').replace("'", '%27').replace('"', '%22').replace('?', '%3F').replace('&', '%26')
V = lambda i, alt, leg, titre, lic=DP, auteur='', coupe=False: oeuvre(i, alt, leg, commons(auteur, coupe), F(titre), lic)
BM = ('sans restriction connue', '')
M.poser('1.1', 2, photo('Une voix de la fin des Ming', V('liu-rushi', 'Dessin à l’encre : une femme assise, en robe de lettré, avec une coiffe noire.', 'Liu Rushi, courtisane et poète. Portrait dessiné longtemps après elle, sous les Qing.', 'Portrait of Liu Rushi.jpg')))
M.poser('1.2', 3, photo('Nüwa, mi-femme, mi-serpent', V('nuwa-astana', 'Peinture : une femme et un homme, au corps de serpent, enroulés l’un autour de l’autre.', 'Nüwa et Fuxi, un autre être de légende. Peinture d’une tombe, VIIIᵉ siècle.', 'Anonymous-Fuxi and Nüwa.jpg')))
M.poser('1.2', 4, photo('Fu Hao', V('fu-hao-statue', 'Une statue blanche : une femme en armure tient une grande hache.', 'Une statue moderne, près de sa tombe, à Anyang.', 'Fu Hao Tomb and Statue, c. 1200 BC, Reign of King Wu Ding, Shang Dynasty (10197821303).jpg', CC0, 'Gary Todd', True),
  V('fu-hao-tombe', 'Une fosse vue de haut : des vases de bronze le long des murs, des objets au milieu.', 'Sa tombe reconstituée. Les objets montrés ici ne sont pas les vrais : ils sont dans des musées.', 'Tomb Fu Hao YinXu.jpg', BYSA3, 'Chris Gyford')),
  photo('Un objet de sa tombe', V('fu-hao-ivoire', 'Un haut gobelet d’ivoire sculpté, avec une anse et des pierres bleu-vert.', 'Un gobelet d’ivoire incrusté de turquoise.', '嵌绿松石象牙杯.jpg', BYSA, '僧盐')))
M.poser('1.3', 1, photo('Des vers à l’étoffe', V('vers-a-soie', 'Peinture : des femmes et des hommes autour de tables couvertes de feuilles, sous un toit de chaume.', 'On pose les vers à soie sur des plateaux, avec des feuilles de mûrier.', 'Women placing silkworms on trays together with mulberry leaves (Sericulture by Liang Kai, 1200s).jpg'),
  V('tisser-soie', 'Peinture : une femme assise devant un grand métier à tisser.', 'On tisse. Deux scènes d’une même peinture, attribuée à Liang Kai, XIIIᵉ siècle.', 'Weaving the silk (Sericulture by Liang Kai, 1200s).jpg')))
M.poser('1.3', 2, photo('La tombe de Huang Daopo', V('huang-daopo', 'Un portique de pierre avec quatre caractères, devant un jardin.', 'L’entrée, à Shanghai, en août 2012. On lit de droite à gauche : « Tombe de Huang Daopo ».', '黃道婆墓.jpg', BYSA3, 'Michele')))
M.poser('1.3', 3, photo('Une leçon de conduite', V('admonitions', 'Peinture sur soie : une femme écrit ; deux autres se tiennent devant elle.', 'Une institutrice écrit des conseils pour les dames de la cour. Copie ancienne d’une peinture attribuée à Gu Kaizhi. British Museum.', 'Admonitions Scroll Scene 12.jpg')))
M.poser('2.1', 0, photo('Wu Zetian, mille ans après', V('wu-zetian', 'Dessin en couleurs : une femme avec une haute coiffe ornée et une robe fleurie.', 'Aucun portrait ne la montre vraiment. Celui-ci vient d’un album du XVIIIᵉ siècle.', 'Wuhou (2).jpg')))
M.poser('2.1', 3, photo('Deux régentes', V('imperatrice-liu', 'Peinture : une femme âgée en robe bleue, assise sur un trône, avec une coiffe de perles.', 'L’impératrice Liu, sous les Song. Peinture de l’époque.', '宋真宗后坐像 軸.jpg', coupe=True),
  V('cixi-1890', 'Photo ancienne colorée à la main : une femme en robe brodée, avec une large coiffe.', 'Cixi, sous les Qing. Photo colorée à la main.', 'Empress Dowager Cixi (c. 1890).jpg', coupe=True)))
M.poser('2.1', 4, photo('Une dame au polo', V('polo', 'Statuette : une femme penchée sur un cheval au galop, le bras levé.', 'Terre cuite des Tang, première moitié du VIIIᵉ siècle. Musée Guimet, Paris.', 'Joueuse de polo Tang Guimet 29101.jpg', DP, 'Vassil')))
M.poser('2.2', 0, photo('Un jour de noces', V('noce-suzhou', 'Peinture : vue de haut, une maison pleine d’invités ; deux mariés en rouge dans la salle.', 'Une noce à Suzhou. Détail d’un rouleau de Xu Yang, XVIIIᵉ siècle.', 'Xu Yang - Marriage.jpg'),
  V('palanquin', 'Peinture : un cortège accompagne une chaise à porteurs rouge et fermée.', 'La mariée change de maison dans une chaise à porteurs. Rouleau de l’époque des Qing.', 'QingMingShangHeTu wedding.jpg')))
M.poser('2.2', 3, photo('Des arcs de pierre', V('tangyue', 'Un haut portique de pierre à quatre piliers, dans la campagne ; deux autres derrière.', 'Tangyue, dans l’Anhui, en septembre 2021. Sur les sept arcs du village, deux honorent des veuves fidèles.', 'Tangyue Village, 2021-09-26 13.jpg', BYSA, 'Siyuwj')))
M.poser('2.3', 1, photo('Ce que la bande fait au pied', V('souliers-lotus', 'Une petite chaussure rouge brodée, vue de côté et de face ; le talon est haut.', 'Des souliers du XIXᵉ siècle : 10 centimètres de long. Brooklyn Museum.', 'Pair of Shoes for Women’s Bound Feet, 19th century.jpg', BM),
  V('pieds-radio', 'Radiographie : deux pieds, les os pliés, le talon rapproché des orteils.', 'Des pieds bandés, à la radio, entre 1890 et 1923.', 'Bound feet (X-ray).jpg')))
M.poser('2.3', 2, photo('Ressembler aux dames', V('dames-1900', 'Photo ancienne : trois femmes assises en vestes brodées, avec de tout petits souliers ; d’autres derrière elles.', 'Dans une riche maison de Pékin, en 1900.', 'Foot binding- wealthy Chinese women.jpg', auteur='James Ricalton', coupe=True)))
M.poser('2.3', 3, photo('Les souliers des Mandchoues', V('souliers-mandchous', 'Des chaussures brodées, montées sur un haut bloc de bois au milieu.', 'Des chaussures de dame mandchoue, XIXᵉ siècle. Le pied n’est pas bandé : il est posé sur un bloc de bois.', 'Shoes for a Manchu noblewoman, China, Qing dynasty, mid 1800s AD, silk, wood - Textile Museum, George Washington University - DSC09970.JPG', CC0, 'Daderot')))
M.poser('2.4', 1, photo('Une autrice des Qing', V('gu-taiqing', 'Peinture en couleurs : une femme avec une fleur blanche dans les cheveux et une robe brodée.', 'Gu Taiqing, poète, 1799-1877.', 'Gu Taiqing.jpg')))
M.poser('2.4', 3, photo('Du nüshu', V('nushu', 'Des colonnes de signes fins et penchés, à l’encre noire.', 'Une page écrite en 2014. Les signes sont fins et penchés.', 'NüshuScript.jpg', DP, 'Tao Kai')))
M.poser('3.1', 1, photo('Deux révoltées de 1907', V('qiu-jin', 'Photo ancienne : une jeune femme en kimono, avec un grand col sombre.', 'Qiu Jin, en kimono japonais.', 'Qiu Jin2.jpg', coupe=True),
  V('he-yin-zhen', 'Photo ancienne et sombre : une jeune femme assise, les mains croisées.', 'He-Yin Zhen, avant 1920.', 'He Zhen.png', coupe=True)))
M.poser('3.1', 2, photo('Dans la rue, en 1919', V('etudiantes-1919', 'Photo ancienne : des jeunes femmes en longue robe marchent en tenant des banderoles.', 'Des étudiantes manifestent.', 'Female students participate in demonstration as part of the May Fourth Movement, in 1919.jpg')))
M.poser('3.1', 3, photo('Deux écrivains', V('lu-xun', 'Photo ancienne : un homme à moustache, en robe chinoise claire ; une dédicace écrite à la main.', 'Lu Xun, en 1930 : que devient Nora ?', 'LuXun1930.jpg', coupe=True),
  V('liu-bannong', 'Photo ancienne : un homme aux cheveux courts, de profil.', 'Liu Bannong, qui propose le caractère 她.', 'Liu Bannong.jpg', coupe=True)))
M.poser('3.2', 0, photo('Au travail de la soie', V('soie-canton-1899', 'Photo ancienne : des femmes et des hommes assis devant des établis et des bobines.', 'Un atelier de tissage de la soie à Canton, vers 1899.', 'Archivo General de la Nación Argentina 1899 viaje inaugural fragata Sarmiento, Cantón, tejedoras de seda.jpg')))
M.poser('3.2', 3, photo('Xiang Jingyu', V('xiang-jingyu', 'Photo ancienne : une jeune femme aux cheveux courts, en veste à col haut.', 'Elle organise les ouvrières pour le Parti communiste.', '向警予.jpg', coupe=True)))
M.poser('3.3', 1, photo('Une victime, à la fin de la guerre', V('rangoon-1945', 'Photo ancienne : une très jeune femme, pieds nus, assise sur un brancard ; un officier lui parle.', 'Rangoun, en Birmanie, le 8 août 1945. Cette Chinoise vient d’un « bataillon de réconfort » de l’armée japonaise. Un officier britannique va l’interroger.', "Chinese girl from one of the Japanese Army's 'comfort battalions'.jpg", auteur='A. D. Titmuss, armée britannique')))
M.poser('3.3', 3, photo('Une mère et une combattante', V('zhao-yiman-fils', 'Photo ancienne : une femme aux cheveux courts, assise, un petit enfant sur les genoux.', 'Zhao Yiman et son fils, vers 1930.', 'Zhao Yiman and her son.jpg', coupe=True)))
M.poser('3.4', 0, photo('Se marier avec la nouvelle loi', V('mariage-1951', 'Document ancien en caractères chinois, dans un cadre décoré ; les noms sont cachés.', 'Un certificat de mariage de Changzhou, en 1951. Il dit que les deux époux sont d’accord.', "Marriage certificate issued by Changzhou Municipal People's Government in 1951.jpg")))
M.poser('3.4', 3, photo('Des femmes à l’usine et sur un billet', V('ouvrieres-1953', 'Photo ancienne : quatre femmes en tablier blanc marchent en souriant devant une usine.', 'Des ouvrières du textile, à Shanghai, en 1953.', '1953年，上海，走在厂区的纺织女工.jpg'),
  V('billet-tractrice', 'Un billet rouge : une femme conduit un tracteur.', 'La conductrice de tracteur du billet d’un yuan, daté de 1960. C’est un modèle.', 'RMB3-1yuan-A.gif')))
M.poser('4.1', 0, photo('« Chacun est responsable »', V('enfant-unique-xinhui', 'Un panneau de carreaux colorés : un père et une mère regardent une petite fille.', 'Un panneau à Xinhui, au Guangdong, photographié en 2013 : « Limiter les naissances : chacun est responsable ».', 'PlannedBirthCeramicPaintings-Xinhui.jpg', BYSA3, 'Clpro2')))
M.poser('4.1', 1, photo('Écrit sur un mur', V('slogan-sterilet', 'Une maison grise au bord d’une route, avec huit grands caractères bleus sur le mur.', 'Dans un bourg du Hubei, en septembre 2008 : « Un enfant : on pose le stérilet. Deux enfants : on stérilise. »', 'Futu-north-0057.jpg', BYSA3, 'Vmenkov', True)))
M.poser('4.1', 2, photo('« Il est interdit… »', V('slogan-filles', 'Un mur au bord d’un champ, avec une ligne de grands caractères rouges.', 'Dans un bourg du Sichuan, en septembre 2005 : « Il est interdit de discriminer, de maltraiter et d’abandonner les petites filles ».', "PRC family planning don't abandon girls.jpg", DP, 'David Cowhig', True)))
M.poser('4.2', 0, photo('À la chaîne', V('usine-shenzhen-2005', 'Une longue salle : des ouvrières et des ouvriers en blouse blanche, assis en ligne devant des machines.', 'Une usine d’électronique à Shenzhen, en 2005.', 'Electronics factory in Shenzhen.jpg', BY2, 'Steve Jurvetson')))
M.poser('4.3', 3, photo('Au marché du mariage', V('marche-mariage', 'Sous un tunnel de verre, des centaines de feuilles sont accrochées en lignes.', 'Dans un parc de Shanghai, en septembre 2013 : chaque feuille présente une personne à marier.', 'Notices at marriage market, Shanghai.JPG', BYSA, 'Jpbowen')))

# figures : uniquement des chiffres et des dates du texte
M.poser('1.1', 1, {'type': 'chiffres', 't': 'Qui raconte, et pourquoi ?', 'l': [['Des missionnaires', 'pour montrer qu’on avait besoin d’eux'], ['Des réformateurs', 'pour réveiller leur pays'], ['Le Parti communiste', 'pour montrer ce qu’il apportait']]})
M.poser('1.2', 1, plaine('Deux lieux, deux lignées', [
  lieu('shimao', 'Shimao', -8, 4, 'end', '石峁', 'Dans cette grande ville, c’est la lignée du père qui comptait.'),
  lieu('shandong', 'Shandong', 0, -8, 'middle', '山东', 'Il y a environ 4 700 ans, on y enterrait les gens avec le clan de leur mère.')]))
M.poser('1.3', 1, {'type': 'chaine', 't': 'Du ver à l’impôt', 'l': ['Nourrir les vers', 'Dévider', 'Filer', 'Tisser', 'Livrer l’étoffe']})
M.poser('1.3', 2, asie('Le voyage de Huang Daopo', [
  lieua('hainan', 'Hainan', -8, 2, 'end', '海南', 'Elle y a vécu chez les Li, grands maîtres du coton.'),
  lieua('shanghai', 'Shanghai', 8, 4, 'start', '上海', 'Elle revient près d’ici avec leurs outils et leurs gestes.')], '', [['e', 160, 137, 'Fleuve Jaune'], ['e', 206, 184, 'Yangtze']]))
M.poser('2.1', 3, {'type': 'frise', 't': 'Derrière le rideau', 'pts': [['Han', 'L’impératrice Lü.'], ['Wei du Nord', 'L’impératrice Feng.'], ['Song', 'L’impératrice Liu.'], ['Qing', 'Cixi.']]})
M.poser('2.3', 4, {'type': 'frise', 't': 'Une coutume de mille ans', 'pts': [['Xᵉ siècle', 'Des danseuses et des familles riches.'], ['Song', 'La coutume reste limitée.'], ['Ming et Qing', 'Elle se répand.'], ['XIXᵉ siècle', 'Près d’une femme sur deux, peut-être.'], ['1912', 'La République l’interdit.']]})
M.poser('2.4', 4, plaine('Où écrivent-elles ?', [
  lieu('suzhou', 'Suzhou', -8, 0, 'end', '苏州', 'La région de Suzhou et de Hangzhou : des cercles de poésie, dans des familles aisées.'),
  lieu('hangzhou', 'Hangzhou', -8, 6, 'end', '杭州', 'La région de Suzhou et de Hangzhou : des cercles de poésie, dans des familles aisées.'),
  lieu('jiangyong', 'Jiangyong', 8, 4, 'start', '江永', 'Dans ce district du Hunan, des paysannes utilisent le nüshu.')]))
M.poser('3.3', 1, {'type': 'chiffres', 't': 'Le travail de Su Zhiliang et de son équipe', 'l': [['2 200', 'lieux et plus, localisés en Chine'], ['358', 'survivantes retrouvées'], ['6', 'encore en vie à l’automne 2026'], ['200 000', 'Chinoises victimes, environ : une estimation']]})
M.poser('3.4', 0, {'type': 'duo', 't': 'Henan, mai 1950 à juillet 1951 : 2 042 femmes mortes', 'a': [1192, 'suicides'], 'b': [850, 'meurtres'], 'n': 'Statistiques locales, dans une seule province.'})
M.poser('3.4', 2, {'type': 'barres', 't': 'Une journée au village, en points', 'l': [B('Un homme', 'dix', 10), B('Une femme', 'sept ou huit', 7.5)], 'max': 10.1, 'n': 'Le travail du soir, à la maison, ne rapporte aucun point.'})
M.poser('4.1', 2, {'type': 'barres', 't': 'Naissances en 2004', 'l': [B('Garçons', '121', 121), B('Filles', '100', 100)], 'max': 122, 'n': 'Pour 100 filles.'})
M.poser('4.1', 4, {'type': 'frise', 't': 'La règle change', 'pts': [['1980', 'L’État limite les naissances.'], ['1983', 'On stérilise en masse.'], ['2016', 'La règle de l’enfant unique prend fin.'], ['2021', 'On peut avoir trois enfants.']]})
M.poser('4.3', 1, {'type': 'frise', 't': 'Loi et parole', 'pts': [['2015', 'Cinq militantes sont enfermées 37 jours.'], ['2016', 'Une loi punit les violences dans la famille.'], ['2018', '#MeToo arrive.'], ['2021', 'Trente jours d’attente avant un divorce d’un commun accord.'], ['2024', 'Huang Xueqin est condamnée à cinq ans de prison.']]})
M.poser('5.2', 1, {'type': 'barres', 't': 'La part des femmes, en 2025', 'l': [B('Parmi les étudiants', '49 %', 49), B('Parmi les personnes qui travaillent', '43 %', 43), B('Parmi les députés', '26,5 %', 26.5)], 'max': 100, 'n': 'La barre entière vaut 100 %. Au Bureau politique, il n’y a aucune femme.'},
  {'type': 'chiffres', 't': 'Mourir en donnant naissance', 'l': [['1 sur 70', 'environ, vers 1949'], ['1 sur 7 000', 'moins que cela, en 2025']]})
habiller(M, {'女': [], '好': [['女', 'nǚ', 'le sens', 'la femme'], ['子', 'zǐ', 'le sens', 'l’enfant']], '安': [], '姓': [['女', 'nǚ', 'le sens', 'la femme'], ['生', 'shēng', 'le son et le sens', 'naître']]},
  {'1.1': '声', '1.2': '母', '1.3': '织', '2.1': '武', '2.2': '婚', '2.3': '足', '2.4': '书', '3.1': '她', '3.2': '丝', '3.3': '战', '3.4': '天', '4.1': '生', '4.2': '工', '4.3': '言', '5.1': '女', '5.2': '问'})
if __name__ == '__main__':
    import sys, re
    if 'blocs' in sys.argv:
        for P in M.parties:
            for e in P['ecrans']:
                print(e['id'], [(i, b['k'], re.sub('<[^>]+>', '', b.get('t', '') or b.get('h', '') or b.get('c', ''))[:28], len(b.get('_', []))) for i, b in enumerate(e['blocs'])])
        sys.exit()
    M.emettre(figs_mots=('石峁', '山东', '海南', '上海', '江永', '苏州', '杭州'))
