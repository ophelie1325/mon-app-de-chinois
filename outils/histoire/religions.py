# -*- coding: utf-8 -*-
"""Religions (série Société). Texte : textes/module-religions.md."""
from hist_lib import Module
from fonds import asie, lieua, habiller, photo, oeuvre, WM, CC0, BYSA, BYSA2, BYSA3, BY2, BY4, DP, commons
LEX = {
'宗教': ('zōngjiào', 'la religion', 'm'), '杨庆堃': ('Yáng Qìngkūn', 'C. K. Yang, sociologue.', 'n'),
'灶神': ('Zàoshén', 'Le dieu du Foyer, dans la cuisine.', 'n'), '清明': ('Qīngmíng', 'La fête du printemps où l’on balaie les tombes.', 'n'), '妈祖': ('Māzǔ', 'Mazu, déesse qui protège les marins.', 'n'),
'关羽': ('Guān Yǔ', 'Guan Yu, général devenu dieu de la loyauté.', 'n'), '土地公': ('Tǔdìgōng', 'Le dieu du Sol.', 'n'), '民间信仰': ('mínjiān xìnyǎng', 'La religion populaire.', 'n'),
'帝': ('Dì', 'Di, la plus haute puissance pour les Shang.', 'n'), '天': ('tiān', 'le ciel, le Ciel', 'm'), '鬼': ('guǐ', 'le fantôme', 'm'),
'儒家': ('Rújiā', 'L’école des lettrés, le confucianisme.', 'n'), '礼': ('lǐ', 'le rite, la politesse', 'm'), '仁': ('rén', 'L’attention que l’on doit aux autres.', 'n'), '孝': ('xiào', 'la piété filiale, le respect des parents', 'm'),
'道': ('dào', 'la voie, le chemin', 'm'), '阴阳': ('yīnyáng', 'Le yin et le yang.', 'n'), '张道陵': ('Zhāng Dàolíng', 'Zhang Daoling, fondateur du taoïsme organisé.', 'n'), '道教': ('Dàojiào', 'le taoïsme', 'm'),
'佛教': ('Fójiào', 'le bouddhisme', 'm'), '无为': ('wúwéi', 'Le « non-agir » du Laozi.', 'n'), '玄奘': ('Xuánzàng', 'Xuanzang, moine parti chercher des livres en Inde.', 'n'),
'净土': ('Jìngtǔ', 'La Terre pure, le paradis d’un bouddha.', 'n'), '阿弥陀佛': ('Ēmítuófó', 'Le nom du bouddha de la Terre pure ; aussi « Dieu merci ».', 'n'), '禅': ('chán', 'Le Chan, que les Japonais appellent zen.', 'n'), '观音': ('Guānyīn', 'Guanyin, « qui entend les plaintes du monde ».', 'n'), '于君方': ('Yú Jūnfāng', 'Yü Chün-fang, historienne.', 'n'),
'三教合一': ('sān jiào hé yī', '« Les trois enseignements ne font qu’un. »', 'n'),
'伊斯兰教': ('Yīsīlánjiào', 'l’islam', 'm'), '清真寺': ('qīngzhēnsì', 'la mosquée', 'm'), '清真': ('qīngzhēn', 'halal', 'm'), '景教': ('Jǐngjiào', 'Le christianisme d’Orient, « l’enseignement lumineux ».', 'n'),
'利玛窦': ('Lì Mǎdòu', 'Matteo Ricci, jésuite italien.', 'n'), '基督教': ('Jīdūjiào', 'le protestantisme', 'm'), '天主教': ('Tiānzhǔjiào', 'le catholicisme', 'm'),
'庙产兴学': ('miàochǎn xīngxué', '« Avec les biens des temples, ouvrir des écoles. »', 'n'), '迷信': ('míxìn', 'la superstition', 'm'), '太虚': ('Tàixū', 'Taixu, moine réformateur.', 'n'),
'在上班和上进之间，选择上香': ('zài shàngbān hé shàngjìn zhījiān, xuǎnzé shàng xiāng', '« Entre travailler et progresser, je choisis de brûler de l’encens. »', 'n'), '上': ('shàng', 'monter', 'm'),
'中国化': ('Zhōngguóhuà', 'Siniser, rendre chinois.', 'n'),
'神': ('shén', 'l’esprit, le dieu', 'm'), '礻': ('shì', 'L’autel, sous sa forme de gauche.', 'n'), '申': ('shēn', 'Donne le son de 神.', 'n'), '精神': ('jīngshen', 'l’énergie', 'm'), '神经病': ('shénjīngbìng', '« Malade des nerfs », une insulte courante.', 'n'),
'辶': ('chuò', 'Le pas, l’élément de la marche.', 'n'), '首': ('shǒu', 'la tête', 'm'), '知道': ('zhīdao', 'savoir', 'm'), '味道': ('wèidao', 'le goût', 'm'), '道歉': ('dàoqiàn', 's’excuser', 'm'),
'教': ('jiào', 'l’enseignement', 'm'), '子': ('zǐ', 'L’enfant.', 'n'), '灵': ('líng', 'efficace ; l’âme', 'm'), '靈': ('líng', 'Forme traditionnelle de 灵.', 'n'), '巫': ('wū', 'L’officiante, la chamane.', 'n'),
'缘分': ('yuánfèn', 'le lien qui fait que l’on se rencontre', 'm'), '世界': ('shìjiè', 'le monde', 'm'), '刹那': ('chànà', 'un instant', 'm'), '临时抱佛脚': ('línshí bào fó jiǎo', '« Serrer les pieds du Bouddha au dernier moment. »', 'n'),
# lieux des cartes
'湄洲': ('Méizhōu', 'L’île de Meizhou, au Fujian.', 'n'), '天津': ('Tiānjīn', 'Tianjin.', 'n'), '台湾': ('Táiwān', 'Taïwan.', 'n'),
'喀什': ('Kāshí', 'Kashgar.', 'n'), '吐鲁番': ('Tǔlǔfān', 'Turfan.', 'n'), '开封': ('Kāifēng', 'Kaifeng.', 'n'), '草庵': ('Cǎo’ān', 'Le petit temple de Mani, au Fujian.', 'n'),
}
M = Module('religions', 'module-religions.md', LEX, montre='5', titre='Religions', sous='Ce que les gens font, ce que l’on croit, ce que l’État en dit')
B = lambda t, v, n: [t, v, n]

# photos : fiches lues, images regardées
F = lambda n: WM + n.replace(' ', '_').replace("'", '%27').replace('"', '%22').replace('?', '%3F').replace('&', '%26')
V = lambda i, alt, leg, titre, lic=DP, auteur='', coupe=False: oeuvre(i, alt, leg, commons(auteur, coupe), F(titre), lic)
ATT = ('CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0/deed.fr')
M.poser('1.1', 1, photo('Près de la moitié croient au fengshui', V('boussole-fengshui', 'Une planchette de bois couverte de signes, avec une petite boussole ronde en haut.', 'Une petite boussole de fengshui en bois, du XIXᵉ siècle.', 'Small Feng Shui Compass, c. 1800-1894.jpg', BYSA2, 'Emory University')))
M.poser('1.2', 0, photo('Celui qui a tout vu', V('dieu-foyer', 'Un dieu barbu en robe colorée, avec cinq petits personnages devant lui.', 'Le dieu du Foyer, dans un livre anglais de 1922.', 'Zao Jun - The Kitchen God - - Project Gutenberg eText 15250.jpg')))
M.poser('1.2', 1, photo('Envoyer aux morts ce dont ils ont besoin', V('argent-morts', 'Un cimetière : des tombes de pierre alignées, et une fumée grise entre elles.', 'On brûle de l’argent de papier sur des tombes, au Jiangsu, en août 2008, vers la fête des fantômes.', 'Burning-money-and-yuanbao-at-the-cemetery-3249.JPG', BYSA3, 'Vmenkov'),
  V('tablette-papier', 'Une main tient une boîte avec une tablette et deux téléphones en papier.', 'Une tablette et des téléphones en papier, à brûler pour un mort. Mars 2016.', 'Zhizhaipad01.jpg', BYSA, 'Wingyiho')),
  photo('Le septième mois', V('fete-fantomes', 'Une grande maison de papier aux toits relevés, avec des fruits et des plats posés devant.', 'Des maisons en papier et des plats pour les morts, au temple Longshan de Taipei, en août 2024.', '2024 Ghost Festival of Bangka Lungshan Temple-11.2024-08-18.jpg', BYSA, '阿道')))
M.poser('1.2', 3, photo('Deux « voisins »', V('mazu-meizhou', 'Une immense statue de pierre : une femme avec une haute coiffe, sur fond de ciel.', 'La statue de Mazu, sur l’île de Meizhou, au Fujian.', 'Mazu.jpg', BYSA3, 'Jet.Xu', True),
  V('guanyu-restaurant', 'Dans un restaurant, une statue de guerrier barbu en robe verte, entre deux plantes.', 'Un autel de Guan Yu dans un restaurant de Pékin, en août 2007.', 'Altar to Guandi in a restaurant of Beijing.png', BY2, 'kanegen')))
M.poser('1.2', 4, photo('Quand les dieux sortent', V('dieux-fujian', 'De grandes statues colorées aux coiffes très hautes, derrière des tables rouges.', 'Au Fujian, au Nouvel An 2023. Ces statues sortent en procession : on les porte hors du temple.', 'Numerous deities of Fujian wandering gods during the Chinese New Year.jpg', BYSA, 'Jackma01')))
M.poser('1.2', 5, photo('Ni pape ni livre', V('sol-tai-wai', 'Un petit autel noirci par la fumée : une niche rouge, des fleurs, des bâtons d’encens.', 'L’autel du dieu du Sol dans un village de Hong Kong, en janvier 2010.', 'HK Shatin 大圍村 Tai Wai Village land god Tu Di Gong.JPG', BYSA3, 'Daweich17')))
M.poser('2.1', 0, photo('Des jades de Liangzhu', oeuvre('bi', 'Disque de jade vert sombre, percé d’un trou rond au centre.', 'Un disque. Il mesure 32 centimètres.', 'Musée de Cleveland', 'https://clevelandart.org/art/1917.974'),
  oeuvre('cong', 'Haut tube de jade noir, carré à l’extérieur, avec des bandes gravées aux angles.', 'Un tube. Des visages simples ornent les angles.', 'Metropolitan Museum, New York', 'https://www.metmuseum.org/art/collection/search/72376')))
M.poser('2.1', 1, photo('Brûler, lire, graver', V('os-brules', 'Un os plat et brun, percé de petites marques noires en rangées.', 'Un os de l’époque des Shang : les marques noires viennent de la brûlure. British Library.', 'Chinese oracle bone (16th-10th C BC) - BL Or. 7694.jpg', CC0, '', True),
  V('os-questions', 'Un os clair, cassé, couvert de signes gravés et colorés en rouge.', 'Un autre os, vers 1200 av. J.-C. : les questions du roi y sont gravées.', 'Shang dynasty inscribed scapula.jpg', BYSA3, 'BabelStone', True)))
M.poser('2.1', 4, photo('Nourrir ses ancêtres', V('autel-ancetres', 'Une salle sombre : de grandes bougies rouges, des plats, et quatre portraits au mur.', 'Des offrandes dans le temple des ancêtres de la famille Tong, à la fête des Lanternes, en février 2017.', '童氏宗祠 供品.jpg', BYSA, '三猎')),
  photo('Ceux que l’on plaint', V('fantomes-baoning', 'Peinture ancienne : des démons maigres, rouges et verts, autour d’un homme en robe.', 'Des fantômes et des esprits. Peinture du temple Baoning, époque des Ming.', 'Paintings from Baoning Temple, No.R31.jpg')))
M.poser('2.2', 1, photo('Le temple de Confucius à Qufu', V('qufu', 'Un grand bâtiment à double toit jaune, avec des colonnes et un brûle-encens rouge.', 'La salle principale, en octobre 2008.', '曲阜孔廟大成殿.jpg', BY2, 'kanegen')))
M.poser('2.2', 2, photo('Servir ses parents', V('piete-filiale', 'Peinture sur soie : un homme à genoux devant deux personnes âgées assises sur une estrade.', 'Une scène du « Classique de la piété filiale ». Peinture de l’époque des Song.', 'The Classic of Filial Piety (士章 畫).jpg')))
M.poser('2.2', 4, photo('Le maître et l’élève', V('kang-youwei', 'Photo ancienne : un homme avec une petite calotte noire, une moustache et une veste de soie.', 'Kang Youwei, en 1905.', 'Kang Yu-wei cph.3a45114.jpg', coupe=True),
  V('liang-qichao', 'Photo ancienne : un homme en costume européen, col blanc et cravate.', 'Liang Qichao, vers 1910.', 'Liang Qichao portrait.jpg', coupe=True)))
M.poser('2.3', 0, photo('Laozi s’en va', V('laozi-buffle', 'Peinture : un vieil homme à barbe blanche, assis sur un buffle.', 'Laozi part vers l’ouest sur un buffle, dit la légende. Peinture de Zhang Lu, époque des Ming.', 'Zhang Lu-Laozi Riding an Ox.jpg')))
M.poser('2.3', 2, photo('Zhang Daoling', V('zhang-daoling', 'Dessin en couleurs : un homme barbu en robe rouge, assis sur un tigre.', 'Le fondateur, vu par un livre de 1922 : il monte un tigre.', 'Zhang Daoling.jpg')))
M.poser('2.3', 3, photo('Un panthéon qui grandit', V('empereur-jade', 'Peinture : un personnage barbu en robe blanche et bleue, assis, entouré de nuages.', 'L’Empereur de Jade. Peinture du XVIᵉ siècle.', 'Jade Emperor. Ming Dynasty.jpg', coupe=True),
  V('huit-immortels', 'Dessin en couleurs : huit personnages traversent la mer sur un tronc d’arbre.', 'Les Huit Immortels traversent la mer. Livre de 1922.', 'Eight Immortals Crossing the Sea - Project Gutenberg eText 15250.jpg', coupe=True)))
M.poser('2.3', 4, photo('Des prêtres au travail', V('rite-taoiste', 'Dans un temple, des prêtres en rouge et noir autour d’un autel ; deux femmes assises, de dos.', 'Un rite au temple taoïste Qingyang, à Chengdu, au Sichuan, en juin 2011.', '青羊宫法事.jpg', BYSA3, 'Shizhao')))
M.poser('3.1', 1, photo('Traduire, voyager', V('kumarajiva', 'Une statue de bronze sombre : un moine mince, assis, la tête penchée.', 'Kumarajiva. Statue à Kucha, au Xinjiang, devant les grottes de Kizil.', 'Kumarajiva at Kizil Caves, Kuqa (cropped).jpg', BYSA3, 'Yoshi Canopus', True),
  V('xuanzang', 'Peinture : un moine marche avec une grande hotte pleine de rouleaux sur le dos.', 'Xuanzang et ses livres. Peinture japonaise du XIVᵉ siècle.', 'Xuanzang w.jpg', coupe=True)))
M.poser('3.1', 4, photo('L’empereur de 845', V('wuzong', 'Dessin au trait : un homme barbu avec une coiffe à rubans.', 'L’empereur Wuzong des Tang. Dessin d’un livre fait vers 1605, plus de sept siècles après lui.', 'Tang Wuzong.jpg')))
M.poser('3.2', 0, photo('Amituofo', V('amitabha', 'Trois grandes statues dorées assises, avec des fleurs de lotus et des brûle-parfums devant.', 'Le bouddha de la Terre pure, au milieu ; Guanyin est à ses côtés. Musée de Hangzhou, en mai 2011.', 'Amitabha Buddha and Bodhisattvas.jpeg', CC0, 'Tengu800')))
M.poser('3.2', 1, photo('Couper du bambou, est-ce prier ?', V('huineng-bambou', 'Peinture à l’encre, en quelques traits : un homme accroupi coupe un bambou.', 'Un maître du Chan, Huineng, coupe un bambou. Peinture de Liang Kai, XIIIᵉ siècle.', 'Huineng Cut Bamboo.jpg')))
M.poser('3.2', 2, photo('D’un homme à une femme', V('avalokita-nepal', 'Une statue dorée : un homme mince, torse nu, avec des bijoux.', 'Le même personnage au Népal, au XVIᵉ siècle : un homme. British Museum.', 'British Museum Asia 41-2.jpg', BYSA3, '', True),
  V('guanyin-dehua', 'Une statue de porcelaine blanche : une femme assise, en robe à longs plis.', 'Guanyin en porcelaine de Dehua, au Fujian, fin du XVIIᵉ siècle. Musée d’art de Hong Kong.', 'Seated Guanyin in white glaze, Dehua ware.JPG', BYSA3, 'Mk2010', True)))
M.poser('3.3', 0, photo('Trois maîtres sur une même image', V('trois-sages', 'Peinture : trois hommes debout sous un arbre, l’un en robe brune, deux en robe claire.', 'Le Bouddha, Laozi et Confucius ensemble. Peinture de l’époque des Ming.', 'Sakyamuni, Lao Tzu, and Confucius - Google Art ProjectFXD.jpg')))
M.poser('3.3', 1, photo('L’empereur qui partage les rôles', V('xiaozong', 'Peinture : un homme en longue robe rouge, avec une coiffe noire à longues ailes droites.', 'L’empereur Xiaozong des Song. Peinture de l’époque des Song du Sud.', 'Xiaozong.jpg')))
M.poser('3.4', 1, photo('Une mosquée aux toits chinois', V('mosquee-xian', 'Un pavillon de bois à trois toits relevés, au milieu d’un jardin.', 'La Grande Mosquée de Xi’an, en juin 2010.', 'Xian Great Mosque 07 (5458567815).jpg', BY2, 'Ronnie Macdonald')),
  photo('« Halal », sur une enseigne', V('halal-qufu', 'Un marché de rue : deux stands avec des enseignes rouges et blanches en chinois.', 'Un marché de Qufu, au Shandong, en janvier 2011. On lit 清真 en haut des enseignes.', 'Qufu - Xiguan Ave - street market - halal snack vendors - P1060017.JPG', BYSA3, 'Vmenkov', True)))
M.poser('3.4', 3, photo('L’autel du feu', V('an-jia-feu', 'En haut, une pierre peinte en rouge, abîmée ; en bas, le dessin de la même scène, avec un feu au centre.', 'Le fronton de la tombe du Sogdien An Jia, VIᵉ siècle, et son dessin. Au centre, le feu est porté par des chameaux.', 'Gable of the stone gate of the Tomb of An Jia with reproduction.jpg')),
  photo('Le temple de Mani', V('caoan', 'Un petit bâtiment de pierre au toit rouge, sur une colline, au milieu des arbres.', 'Cao’an, à Jinjiang, au Fujian, en février 2012.', "Jinjiang Cao'an 20120229-12.jpg", BYSA, 'Zhangzhugang')))
M.poser('3.4', 4, photo('Expliquer sa foi en chinois', V('steles-kaifeng', 'Deux hautes stèles arrondies, noires, couvertes de caractères blancs.', 'Deux stèles des Juifs de Kaifeng, de 1489 et de 1512. Copies à l’encre du XVIIIᵉ siècle.', 'Composite kaifeng stone inscriptions-1-.JPG'),
  oeuvre('stele-chretienne', 'Haut d’une stèle de pierre : deux dragons entourent neuf grands caractères.', 'Le haut de la stèle chrétienne de 781.', commons(''), WM + 'Nestorian_stele_1.jpg', DP)))
M.poser('3.5', 0, photo('Un jésuite, un pape', oeuvre('ricci-xu', 'Gravure : deux hommes à longue barbe, en robe et chapeau chinois, de part et d’autre d’une croix.', 'À gauche, Matteo Ricci habillé en lettré. Gravure européenne de 1668.', commons('', True), F('Kircher - Toonneel van China - Ricci and Guangqi.jpg'), DP),
  V('clement-xi', 'Peinture : un homme assis en cape et bonnet rouges.', 'Clément XI, le pape du temps de Kangxi. Peinture faite vers 1708.', 'Pope Clement XI – Pier Leone Ghezzi (c. 1708).jpg', coupe=True)))
M.poser('3.5', 2, photo('Un médecin missionnaire', V('peter-parker', 'Peinture : un homme en costume noir, assis ; derrière lui, un Chinois examine l’œil d’une personne.', 'Peter Parker, médecin et missionnaire américain. Un Chinois soigne un patient derrière lui. Peinture de Lam Qua, vers 1840.', 'Dr. Peter Parker.jpg')))
M.poser('3.5', 3, photo('Le « frère cadet de Jésus »', V('hong-xiuquan', 'Gravure : un jeune homme avec une haute coiffe et une robe à motifs.', 'Un portrait supposé de Hong Xiuquan, publié en Europe en 1853. On ne sait pas s’il est ressemblant.', 'Hong Xiuquan.jpg')))
M.poser('3.5', 4, photo('Une église de style chinois', V('eglise-dali', 'Une façade de bois peint à trois toits relevés, avec une croix blanche au sommet.', 'L’église catholique de Dali, au Yunnan, en décembre 2023.', 'Chinese Christian church.jpg', BY2, 'Drozi Yarka')))
M.poser('4.1', 3, photo('Répondre par les œuvres', V('taixu', 'Photo ancienne : un moine à lunettes rondes, en longue robe, un éventail à la main.', 'Le moine Taixu, avant 1947.', 'Taixu Standing.jpeg', coupe=True),
  V('croix-rouge-svastika', 'Photo ancienne : un homme en veste chinoise tient un drapeau avec une croix aux bras coudés.', 'Un membre de la Société de la Svastika rouge, un mouvement de bienfaisance, entre 1920 et 1949. En Chine, ce signe est bouddhique ; il n’a rien à voir avec les nazis.', 'Red Swastika Society member.jpg', coupe=True)))
M.poser('4.2', 1, photo('Des visages détruits', V('bouddhas-sans-visage', 'Dans une niche sombre, trois statues assises ; leurs visages ont été arrachés.', 'Des bouddhas du nord-ouest de la Chine, en juillet 2009. Leurs visages ont été détruits pendant la Révolution culturelle.', 'Trip to Ningxia and Gansu.jpg', BYSA2, 'Pat B')))
M.poser('4.2', 2, photo('Un petit temple de campagne', V('temple-yishui', 'Un abri de pierre et de tuiles roses, avec des statuettes et quatre drapeaux rouges.', 'Près d’un village de Yishui, au Shandong, en juin 2025.', '沂水县郭庄附近的小庙.jpg', BY4, 'WPTO')))
M.poser('4.2', 3, photo('De l’encens au temple Yonghe', V('encens-yonghe', 'Une jeune femme pose de l’encens dans un grand brûle-parfum de bronze plein de fumée.', 'À Pékin, en août 2007, bien avant la mode des bracelets.', 'Wierook branden in de Lama Tempel Beijing China augustus 2007.JPG', BYSA3, 'Ellywa')))
M.poser('4.3', 1, photo('Avant l’interdiction', V('qigong-canton', 'Une grande place pleine de gens debout, les bras levés, devant des tours.', 'Des adeptes du Falun Gong à Canton, avant 1999. La photo vient d’un site du mouvement ; elle était à l’envers, nous l’avons retournée.', 'Origins-GuangzhouPractice.jpg', ATT, 'ClearWisdom.net')))
M.poser('4.3', 2, photo('La même mosquée, dix-huit ans après', V('najiaying-2007', 'Une mosquée blanche avec un dôme vert et deux minarets pointus.', 'La mosquée de Najiaying, au Yunnan, en mars 2007.', 'Najieying.JPG', BYSA3, 'Iceway12', True),
  V('najiaying-2025', 'Le même bâtiment sous des filets verts, avec deux tours en forme de pagode.', 'En août 2025, en travaux : les minarets ont maintenant des toits de pagode.', '纳家营清真寺 2025-08-11 04.jpg', BYSA, 'Kcx36')))
M.poser('5.1', 3, photo('Des vœux au temple', V('voeux-confucius', 'Une grille couverte de petites plaques de bois écrites à la main.', 'Des vœux accrochés dans un temple de Confucius, en septembre 2010.', 'Prayer flairs at Temple of Confucius.jpg', BYSA3, 'Titoni Thomas')))

# figures : uniquement des chiffres et des dates du texte
M.poser('1.1', 1, {'type': 'foule', 't': 'Ce qu’ils disent, ce qu’ils font', 'l': [['Dit avoir une religion', 'un sur dix', 20, 2], ['Est allé sur la tombe des ancêtres', 'environ trois sur quatre', 20, 15], ['Croit au fengshui', 'près de la moitié', 20, 9], ['Brûle de l’encens plusieurs fois par an', 'un sur quatre', 20, 5]], 'n': 'Sur vingt adultes, en 2018. Nombres arrondis.'})
M.poser('1.2', 2, asie('Mazu, le long des côtes', [
  lieua('meizhou', 'Meizhou', -8, -2, 'end', '湄洲', 'Mazu était une jeune fille d’une île du Fujian. Une grande statue s’y dresse aujourd’hui.'),
  lieua('tianjin', 'Tianjin', -8, 4, 'end', '天津', 'Le culte de Mazu va jusqu’ici, au nord. Elle protège les marins.'),
  lieua('taiwan', 'Taïwan', 8, 6, 'start', '台湾', 'C’est surtout ici que Mazu est honorée.')], 'Vers le sud, son culte va jusqu’au Vietnam.', [['e', 160, 137, 'Fleuve Jaune'], ['e', 190, 184, 'Yangtze']]))
M.poser('2.3', 3, {'type': 'frise', 't': 'Une religion se construit', 'pts': [['142', 'Zhang Daoling dit avoir reçu une révélation.'], ['Sous les Song', 'L’Empereur de Jade prend la tête du panthéon.'], ['Plus tard', 'Les Huit Immortels.']]})
M.poser('3.1', 4, {'type': 'frise', 't': 'Huit siècles en quatre dates', 'pts': [['Iᵉʳ siècle', 'Le bouddhisme arrive par l’Asie centrale.'], ['Vers 401', 'Kumarajiva arrive à Chang’an et retraduit.'], ['VIIᵉ siècle', 'Xuanzang passe seize ans sur les routes de l’Inde.'], ['845', 'Un empereur ferme plus de quatre mille monastères.']]})
M.poser('3.3', 1, {'type': 'chiffres', 't': 'À chacun son rôle, selon l’empereur', 'l': [['Bouddhisme', 'pour soigner l’esprit'], ['Taoïsme', 'pour soigner le corps'], ['Confucianisme', 'pour gouverner']]})
M.poser('3.4', 0, asie('Venues de l’ouest ou de la mer', [
  lieua('kashgar', 'Kashgar', 0, -8, 'start', '喀什', 'L’islam gagne la ville au Xᵉ siècle.'),
  lieua('turfan', 'Turfan', 8, 3, 'start', '吐鲁番', 'L’islam n’y arrive qu’au XVᵉ siècle.'),
  lieua('kaifeng', 'Kaifeng', -8, 4, 'end', '开封', 'Une communauté juive y a vécu depuis les Song.'),
  lieua('caoan', 'Cao’an', -8, 3, 'end', '草庵', 'Le petit temple du Fujian qui garde la statue de Mani.')], '', [['e', 160, 137, 'Fleuve Jaune'], ['e', 190, 184, 'Yangtze']]),
  photo('La mosquée de Kashgar', V('mosquee-kashgar', 'Une façade jaune avec une grande porte et deux minarets, sur une place.', 'La mosquée Id Kah, au Xinjiang, en septembre 2023.', 'Hëytgah Mosque, Kashi (20230923100109).jpg', BYSA, 'N509FZ')))
M.poser('3.5', 4, {'type': 'barres', 't': 'Les chrétiens aujourd’hui', 'l': [B('Protestants', '38 millions selon l’État', 38), B('Catholiques', 'une dizaine de millions', 10)], 'max': 38.5, 'n': 'Des organisations évangéliques comptent bien plus de protestants.'})
M.poser('4.1', 3, {'type': 'frise', 't': 'Cinquante ans avant 1949', 'pts': [['1898', 'Un haut fonctionnaire propose de prendre les biens des temples pour ouvrir des écoles.'], ['1928', 'Le gouvernement nationaliste trie les dieux : ceux que l’on garde, ceux que l’on condamne.'], ['1937', 'À Nankin, des sociétés de bienfaisance enterrent les morts.']]})
M.poser('4.2', 4, {'type': 'chiffres', 't': 'Trois mots avec « monter »', 'l': [['上班', 'aller travailler'], ['上进', 'progresser'], ['上香', 'brûler de l’encens']]})
M.poser('4.3', 3, {'type': 'frise', 't': 'Quatre dates', 'pts': [['1999', 'Le Falun Gong est interdit.'], ['Vers 2015', 'L’État demande aux religions de se « siniser ».'], ['2018', 'Un accord avec Rome sur la nomination des évêques.'], ['2019', 'Le pasteur Wang Yi est condamné à neuf ans de prison.']]})
habiller(M, {'神': [['礻', 'shì', 'le sens', 'l’autel'], ['申', 'shēn', 'le son', 'l’éclair']], '道': [['辶', 'chuò', 'le sens', 'le pas'], ['首', 'shǒu', 'le son ou le sens', 'la tête']], '教': [], '灵': []},
  {'1.1': '信', '1.2': '香', '2.1': '祖', '2.2': '儒', '2.3': '道', '3.1': '佛', '3.2': '禅', '3.3': '合', '3.4': '寺', '3.5': '主', '4.1': '庙', '4.2': '香', '4.3': '法', '5.1': '灵'})
if __name__ == '__main__':
    import sys, re
    if 'blocs' in sys.argv:
        for P in M.parties:
            for e in P['ecrans']:
                print(e['id'], [(i, b['k'], re.sub('<[^>]+>', '', b.get('t', '') or b.get('h', '') or b.get('c', ''))[:28], len(b.get('_', []))) for i, b in enumerate(e['blocs'])])
        sys.exit()
    M.emettre(figs_mots=('湄洲', '天津', '台湾', '喀什', '吐鲁番', '开封', '草庵'))
