# -*- coding: utf-8 -*-
"""Trois Royaumes, Jin, dynasties du Nord et du Sud (module 5). Texte : textes/module-05-trois-royaumes-nord-sud.md."""
from hist_lib import Module
from fonds import plaine, glisse, lieu, habiller, photo, oeuvre, WM, BYSA, DP, commons
LEX = {
'曹操': ('Cáo Cāo', 'Cao Cao, maître du Nord.', 'n'), '魏': ('Wèi', 'Wei, le royaume du Nord.', 'n'), '刘备': ('Liú Bèi', 'Liu Bei, maître du Sichuan.', 'n'), '蜀': ('Shǔ', 'Shu, le royaume de l’Ouest. Aussi un nom du Sichuan.', 'n'),
'诸葛亮': ('Zhūgě Liàng', 'Zhuge Liang, conseiller de Liu Bei, modèle d’intelligence et de loyauté.', 'n'), '孙权': ('Sūn Quán', 'Sun Quan, maître du Sud-Est.', 'n'), '吴': ('Wú', 'Wu, le royaume du Sud-Est.', 'n'),
'赤壁': ('Chìbì', 'Les Falaises rouges, bataille de 208.', 'n'), '晋': ('Jìn', 'La dynastie Jin.', 'n'), '三国演义': ('Sānguó yǎnyì', 'Les Trois Royaumes, le roman.', 'n'),
'刘渊': ('Liú Yuān', 'Liu Yuan, chef xiongnu qui se proclame roi de Han en 304.', 'n'), '五胡': ('Wǔ Hú', 'Les « cinq Hu », peuples du Nord et de l’Ouest.', 'n'), '石勒': ('Shí Lè', 'Shi Le, ancien esclave devenu souverain.', 'n'),
'衣冠南渡': ('yīguān nándù', '« Les robes et les bonnets traversent vers le sud » : l’exode des grandes familles.', 'n'), '伧': ('cāng', 'Rustre : moquerie des gens du Sud envers ceux du Nord.', 'n'),
'竹林七贤': ('Zhúlín qī xián', 'Les Sept Sages du bosquet de bambous.', 'n'), '嵇康': ('Jī Kāng', 'Ji Kang, l’un des Sept Sages, musicien.', 'n'), '王羲之': ('Wáng Xīzhī', 'Wang Xizhi, calligraphe.', 'n'),
'陶渊明': ('Táo Yuānmíng', 'Tao Yuanming, poète qui quitte son poste pour son champ.', 'n'), '世外桃源': ('shì wài táoyuán', 'Un paradis loin du monde.', 'n'),
'拓跋': ('Tuòbá', 'Les Tuoba, un peuple xianbei.', 'n'), '北魏': ('Běi Wèi', 'Les Wei du Nord.', 'n'), '冯太后': ('Féng tàihòu', 'L’impératrice douairière Feng.', 'n'), '均田': ('jūntián', 'Le partage des terres selon le nombre de bras de chaque foyer.', 'n'),
'孝文帝': ('Xiàowéndì', 'L’empereur Xiaowen des Wei du Nord.', 'n'), '汉化': ('Hànhuà', 'La « sinisation ».', 'n'), '罗新': ('Luó Xīn', 'Luo Xin, historien chinois.', 'n'),
'木兰诗': ('Mùlán shī', 'La Ballade de Mulan.', 'n'), '陈寅恪': ('Chén Yínkè', 'Chen Yinke, historien chinois.', 'n'),
'佛教': ('Fójiào', 'le bouddhisme', 'm'), '云冈': ('Yúngāng', 'Yungang, grottes et statues du Bouddha.', 'n'), '龙门': ('Lóngmén', 'Longmen, grottes près de Luoyang.', 'n'), '法显': ('Fǎxiǎn', 'Faxian, moine parti en Inde en 399.', 'n'), '鸠摩罗什': ('Jiūmóluóshí', 'Kumarajiva, moine traducteur né à Kucha.', 'n'),
'颜之推': ('Yán Zhītuī', 'Yan Zhitui, lettré qui compare les accents.', 'n'), '四声': ('sìshēng', 'Les quatre tons.', 'n'), '反切': ('fǎnqiè', 'Noter le son d’un caractère avec deux autres.', 'n'),
'佛': ('fó', 'Le Bouddha.', 'n'), '亻': ('rén', 'La personne, élément de sens.', 'n'), '弗': ('fú', 'Ici, l’élément de son de 佛.', 'n'),
'华': ('huá', 'L’éclat ; la Chine, dans des mots composés.', 'n'), '華': ('huá', 'Forme traditionnelle de 华.', 'n'), '花': ('huā', 'fleur', 'm'), '中华': ('Zhōnghuá', 'La Chine, comme civilisation.', 'n'),
'蛮': ('mán', 'Ancien nom méprisant des gens du Sud.', 'n'), '蠻': ('mán', 'Forme traditionnelle de 蛮.', 'n'), '虫': ('chóng', 'insecte', 'm'), '猺': ('yáo', 'Ancienne écriture du nom des Yao, avec une clé d’animal.', 'n'), '瑶': ('Yáo', 'Les Yao, un peuple du Sud.', 'n'), '野蛮': ('yěmán', 'brutal, barbare', 'm'),
'洛阳纸贵': ('Luòyáng zhǐ guì', '« Le papier est cher à Luoyang » : se dit d’un livre à succès.', 'n'), '草木皆兵': ('cǎo mù jiē bīng', '« Herbes et arbres, tout est soldat » : voir des ennemis partout.', 'n'),
'说曹操，曹操到': ('shuō Cáo Cāo, Cáo Cāo dào', '« On parle de Cao Cao, Cao Cao arrive » : quand on parle du loup…', 'n'),
'民族大融合': ('mínzú dà rónghé', 'La « grande fusion des peuples ».', 'n'), '多元一体': ('duōyuán yītǐ', 'L’« unité dans la pluralité », idée de Fei Xiaotong.', 'n'), '黄朴民': ('Huáng Pǔmín', 'Huang Pumin, historien chinois.', 'n'),
'洛阳': ('Luòyáng', 'Luoyang, au Henan.', 'n'), '建康': ('Jiànkāng', 'Jiankang, l’actuelle Nankin.', 'n'), '长安': ('Cháng’ān', 'Chang’an, l’actuelle Xi’an.', 'n'),
}
M = Module('troisroyaumes', 'module-05-trois-royaumes-nord-sud.md', LEX, montre='3', titre='Trois Royaumes, Nord et Sud', sous='Trois Royaumes, Jin, dynasties du Nord et du Sud')
M.poser('1.1', 2, plaine('Trois royaumes', [
  lieu('luoyang', 'Wei', 0, -13, 'middle', '魏', 'Au nord, dans la plaine du fleuve Jaune. Le fils de Cao Cao fonde le royaume en 220. Plus de la moitié de la population enregistrée y vit.'),
  lieu('chengdu', 'Shu', 0, -13, 'middle', '蜀', 'À l’ouest, au Sichuan. Liu Bei s’y installe, protégé par les montagnes.'),
  lieu('nankin', 'Wu', 0, -13, 'middle', '吴', 'Au sud-est. Sun Quan y tient le Yangtze et le Sud.'),
  lieu('falaises', 'Falaises rouges', 0, 23, 'middle', '赤壁', 'En 208, une flotte incendiée y arrête Cao Cao, qui voulait prendre le Sud.')],
  'Le nom de chaque royaume est posé sur sa capitale. Le lieu exact de la bataille est discuté.', fleuves=False, noms=[['e', 166, 58, 'Fleuve Jaune'], ['e', 160, 196, 'Yangtze']]))
M.poser('1.1', 3, {'type': 'frise', 't': 'D’un empire à l’autre', 'pts': [['208', 'Cao Cao est arrêté aux Falaises rouges.'], ['220', 'Son fils fonde le royaume de Wei.'], ['280', 'Les Jin prennent Wu.']]})
M.poser('1.1', 4, photo('Un roman jamais oublié', oeuvre('trois-royaumes-1591', 'Double page d’un livre ancien, gravée : un homme prie devant un autel, des soldats portent des drapeaux.', 'Page des Trois Royaumes, édition de 1591. Zhuge Liang appelle le vent avant la bataille des Falaises rouges.', commons('', True), WM + '新刊校正古本大字音释三国志通俗演义_明万历十九年书林周曰校刊本_099.jpg', DP)))
M.poser('1.2', 3, {'type': 'frise', 't': 'Vingt-cinq ans de crise', 'pts': [['291', 'Les princes Jin commencent à s’entretuer.'], ['304', 'Liu Yuan, un chef xiongnu, se proclame roi de Han.'], ['306', 'Fin de la guerre des princes.'], ['311', 'Luoyang est prise et saccagée.'], ['316', 'Chang’an tombe à son tour.']]})
LUO = 'Capitale prise et saccagée en 311. Bien plus tard, l’empereur Xiaowen y installe la cour des Wei du Nord.'
JIAN = 'L’actuelle Nankin. La cour des Jin s’y installe en 317, puis quatre courtes dynasties du Sud.'
M.poser('2.1', 1, plaine('Du Nord vers le Yangtze', [
  lieu('luoyang', 'Luoyang', 0, -13, 'middle', '洛阳', LUO), lieu('nankin', 'Jiankang', 0, -13, 'middle', '建康', JIAN)]))
M.poser('2.1', 1, {'type': 'barres', 't': 'Combien de réfugiés ?', 'l': [['Estimation basse', '900 000', 0.9], ['Estimation haute', 'plus de 2 millions', 2]], 'max': 2.1, 'n': 'Selon les historiens, en plusieurs vagues et sur plus d’un siècle.'})
M.poser('2.2', 1, photo('Les Sept Sages, sur le mur d’une tombe', oeuvre('sept-sages', 'Estampage en noir et blanc : des hommes en robe ample, assis sous des arbres, boivent ou jouent de la cithare.', 'Estampage d’un relief de briques trouvé dans une tombe à Nankin.', commons(''), WM + 'Seven_Sages_in_Bamboo_Glove_1.JPG', DP)))
M.poser('2.2', 2, photo('La préface de Wang Xizhi', oeuvre('lanting', 'Colonnes de caractères à l’encre noire, souples et réguliers, à côté de nombreux sceaux.', 'Le début du texte, dans une copie ancienne à la main. Musée du Palais, Pékin.', commons(''), WM + 'LangTingXu_3rd_1_before_Restration.JPG', DP)))
M.poser('2.3', 0, glisse(plaine('Le pays se divise, se réunit, se divise', [
  lieu('luoyang', 'Luoyang', 0, -13, 'middle', '洛阳', LUO), lieu('nankin', 'Jiankang', 0, -13, 'middle', '建康', JIAN), lieu('chengdu', 'Chengdu', 0, -9, 'middle')],
  'Chaque trait entoure un État. Contours approximatifs, connus seulement à ces six dates. L’extrême Sud et l’extrême Ouest sont hors du cadre.'), 'nordsud',
  ['Cao Cao a été arrêté aux Falaises rouges deux ans plus tôt. Sun Quan tient le Sud-Est.', 'Trois royaumes : Wei au nord, Shu à l’ouest, Wu au sud-est.', 'Un seul empire : les Jin, venus du Nord, ont pris Wu en 280.',
   'Le Nord est perdu depuis 316. Une vingtaine de royaumes s’y succèdent. La cour des Jin est à Jiankang.', 'Les Wei du Nord ont réuni le Nord en 439. Leur cour est maintenant à Luoyang.', 'Les garnisons de la frontière se sont révoltées en 523. L’empire des Wei du Nord s’est coupé en deux.'],
  jouer='Voir le pays changer'))
M.poser('2.3', 3, {'type': 'frise', 't': 'Les Wei du Nord', 'pts': [['386', 'Les Tuoba fondent la dynastie.'], ['439', 'Ils réunissent le Nord.'], ['485', 'L’État distribue la terre.'], ['495', 'Le xianbei est interdit à la cour.'], ['523', 'Les garnisons de la frontière se révoltent.']]})
M.poser('2.4', 1, {'type': 'chaine', 't': 'L’histoire de Mulan', 'l': ['Elle part à la guerre à la place de son père.', 'Dix ans plus tard, elle rentre et refuse les honneurs.', 'Elle remet sa robe.', 'Ses compagnons découvrent qu’elle est une femme.']})
M.poser('2.4', 3, photo('Un cheval et ses étriers', oeuvre('cheval-etriers', 'Cheval de terre cuite rouge, avec une selle ; un étrier est modelé sur le côté.', 'Cheval de terre cuite des Wei du Nord. L’étrier est sur le côté de la selle. Musée de l’Histoire du Shaanxi, Xi’an.', commons('Gary Todd', True), WM + 'Northern_Wei_Pottery_Horse_with_Stirrups_(9947983364).jpg')))
M.poser('2.5', 1, photo('Yungang, taillé dans la falaise', oeuvre('yungang-falaise', 'Falaise percée de grottes et de niches. Un visiteur, tout petit, donne l’échelle.', 'Les grottes, vues du pied de la falaise.', commons('Charlotte Marillet'), WM + "CHINA_-_Shanxi_-_Vue_d'ensemble_de_plusieurs_grottes_(2179013875).jpg", ('CC BY-SA 2.0', 'https://creativecommons.org/licenses/by-sa/2.0/deed.fr')),
  oeuvre('yungang-bouddha', 'Immense bouddha assis, sculpté dans la roche.', 'Un des grands bouddhas : 16 mètres.', commons('Mario Biondi'), WM + 'Great.Buddha.Datong.jpg', ('CC BY-SA 2.5', 'https://creativecommons.org/licenses/by-sa/2.5/deed.fr'))))
M.poser('2.5', 1, plaine('Des falaises sculptées, des textes traduits', [
  lieu('yungang', 'Yungang', 0, -13, 'middle', '云冈', 'Après 460, on y taille dans la falaise des statues géantes du Bouddha.'),
  lieu('longmen', 'Longmen', 6, 20, 'start', '龙门', 'Près de Luoyang. On y taille des statues dans la falaise, après celles de Yungang.'),
  lieu('xian', 'Chang’an', 0, -13, 'middle', '长安', 'Kumarajiva, né dans l’oasis de Kucha, y dirige une équipe de traducteurs.')], fleuves=False, noms=[['e', 146, 58, 'Fleuve Jaune'], ['e', 236, 226, 'Yangtze']]))
M.poser('2.5', 2, photo('Une stèle offerte', oeuvre('stele-500', 'Stèle de pierre : un bouddha debout, la main levée, entre deux petits personnages.', 'Stèle de l’an 500. Au dos, une inscription : un moine l’a commandée pour ses parents, sa famille et ses maîtres.', 'Musée de Cleveland (recadrée)', 'https://clevelandart.org/art/1959.130')))
M.poser('3.1', 3, {'type': 'chaine', 't': 'Un son avec deux caractères', 'l': ['On garde le début du premier caractère.', 'On garde la fin du second.', 'Ensemble, ils donnent la prononciation.']})
habiller(M, {'佛': [['亻', 'rén', 'le sens', 'la personne'], ['弗', 'fú', 'le son', 'fú, proche de fó']], '华': [['華', 'huá', 'la forme traditionnelle', 'une plante en fleur']], '蛮': [['虫', 'chóng', 'le sens', 'serpents et insectes']]},
 {'1.1': '魏', '1.2': '乱', '2.1': '南', '2.2': '竹', '2.3': '北', '2.4': '木', '2.5': '佛', '3.1': '声', '3.2': '字', '4.1': '合'})
M.emettre(figs_mots=('洛阳', '建康', '长安'))
