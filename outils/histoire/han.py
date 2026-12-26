# -*- coding: utf-8 -*-
"""Qin et Han (module 4). Texte : textes/module-04-qin-han.md."""
from hist_lib import Module
from fonds import plaine, asie, ouest, glisse, lieu, habiller, EM, photo, oeuvre, WM, BYSA, BYSA3, BY3, DP, commons
LEX = {
'皇帝': ('huángdì', 'empereur', 'm'), '秦始皇': ('Qín Shǐhuáng', 'Qin Shi Huang, le premier empereur.', 'n'), '李斯': ('Lǐ Sī', 'Li Si, ministre de Qin.', 'n'),
'郡': ('jùn', 'La commanderie : une grande division de l’empire.', 'n'), '县': ('xiàn', 'district', 'm'), '灵渠': ('Língqú', 'Le canal Lingqu, creusé entre 219 et 214 av. J.-C.', 'n'),
'里耶': ('Lǐyē', 'Liye, site du Hunan. Un puits y a livré les archives d’un district de Qin.', 'n'), '睡虎地': ('Shuìhǔdì', 'Shuihudi, où un fonctionnaire de Qin est enterré avec ses lois.', 'n'),
'兵马俑': ('bīngmǎyǒng', 'L’armée de terre cuite du premier empereur.', 'n'), '焚书坑儒': ('fén shū kēng rú', '« Brûler les livres et enterrer les lettrés ».', 'n'),
'项羽': ('Xiàng Yǔ', 'Xiang Yu, général noble, rival de Liu Bang.', 'n'), '刘邦': ('Liú Bāng', 'Liu Bang, fondateur des Han.', 'n'), '汉': ('Hàn', 'Les Han. À l’origine, le nom d’une rivière.', 'n'), '漢': ('hàn', 'Forme traditionnelle de 汉.', 'n'),
'吕后': ('Lǚ hòu', 'L’impératrice Lü, veuve de Liu Bang.', 'n'), '司马迁': ('Sīmǎ Qiān', 'Sima Qian, historien des Han.', 'n'), '史记': ('Shǐjì', 'Les Mémoires historiques de Sima Qian.', 'n'),
'汉武帝': ('Hàn Wǔdì', 'L’empereur Wu des Han (141-87 av. J.-C.).', 'n'), '盐铁论': ('Yántiě lùn', 'La Dispute sur le sel et le fer.', 'n'),
'匈奴': ('Xiōngnú', 'Les Xiongnu, un empire de la steppe.', 'n'), '冒顿': ('Mòdú', 'Modu, chef qui réunit les peuples de la steppe.', 'n'), '单于': ('chányú', 'Le chanyu, souverain des Xiongnu.', 'n'),
'张骞': ('Zhāng Qiān', 'Zhang Qian, envoyé vers l’ouest par l’empereur Wu.', 'n'), '丝绸之路': ('sīchóu zhī lù', 'La « route de la soie ».', 'n'),
'王莽': ('Wáng Mǎng', 'Wang Mang, ministre qui prend le trône en l’an 9.', 'n'), '蔡伦': ('Cài Lún', 'Cai Lun, responsable des ateliers du palais.', 'n'), '张衡': ('Zhāng Héng', 'Zhang Heng, inventeur d’un appareil qui signale les tremblements de terre.', 'n'),
'班昭': ('Bān Zhāo', 'Ban Zhao, historienne des Han.', 'n'), '黄巾': ('Huángjīn', 'Les Turbans jaunes, révoltés en 184.', 'n'),
'小篆': ('xiǎozhuàn', 'Le petit sceau, écriture de Qin aux lignes courbes.', 'n'), '隶书': ('lìshū', 'L’écriture des clercs.', 'n'), '说文解字': ('Shuōwén jiězì', 'Le Shuowen jiezi, premier grand dictionnaire de caractères.', 'n'), '许慎': ('Xǔ Shèn', 'Xu Shen, auteur du Shuowen.', 'n'),
'氵': ('shuǐ', 'L’eau, élément de sens.', 'n'), '汉人': ('Hànrén', 'Les gens des Han ; aujourd’hui, les Han.', 'n'), '汉语': ('Hànyǔ', 'la langue chinoise', 'm'), '汉字': ('Hànzì', 'caractère chinois', 'm'),
'皇': ('huáng', 'Auguste ; dans 皇帝, l’empereur.', 'n'), '王': ('wáng', 'roi', 'm'), '白': ('bái', 'blanc', 'm'), '爵': ('jué', 'Une coupe à trois pieds, puis un rang.', 'n'), '爵士': ('juéshì', '« sir » ; jazz', 'm'),
'破釜沉舟': ('pò fǔ chén zhōu', '« Briser les marmites, couler les bateaux » : s’engager sans retour possible.', 'n'), '四面楚歌': ('sìmiàn Chǔ gē', '« Des chants de Chu de tous côtés » : être cerné, seul contre tous.', 'n'),
'楚河汉界': ('Chǔ hé Hàn jiè', '« Rivière de Chu, frontière des Han » : la ligne au milieu de l’échiquier chinois.', 'n'),
'汉族': ('Hànzú', 'Les Han, le groupe le plus nombreux de Chine.', 'n'), '王明珂': ('Wáng Míngkē', 'Wang Mingke, anthropologue taïwanais.', 'n'),
'楼兰': ('Lóulán', 'Loulan, une oasis de l’Ouest.', 'n'),
}
M = Module('han', 'module-04-qin-han.md', LEX, montre='3', titre='Qin et Han', sous='Unifier, administrer, rencontrer les autres')
AV = 'Dates av. J.-C.'
M.poser('1.1', 2, {'type': 'chiffres', 't': 'Gouverner sans princes', 'l': [['36', 'commanderies en 221 av. J.-C., davantage ensuite'], ['3', 'responsables dans chacune : un civil, un militaire, un inspecteur'], ['120 000', 'foyers riches installés de force à la capitale, selon Sima Qian']]})
M.poser('1.2', 1, photo('Le même poids partout', oeuvre('poids-qin', 'Petit poids de bronze en forme de cloche, avec un anneau, couvert de colonnes de caractères gravés.', 'Poids de bronze de Qin. Les ordres de l’empereur sont gravés dessus. Musée de Qin Shi Huang, près de Xi’an.', commons('Gary Todd', True), WM + 'Qin_Bronze_Weight_with_Inscribed_Edicts_(14183835520).jpg')))
C = plaine('Un canal entre deux bassins', [
  lieu('xianyang', 'Xianyang', 0, -13, 'middle'),
  lieu('lingqu', 'Canal Lingqu', 0, -13, 'middle', '灵渠', 'Creusé entre 219 et 214 av. J.-C. pour ravitailler l’armée. Il ne fait que 36 kilomètres, mais il relie deux fleuves qui coulent dans des directions opposées.')],
  '', [['e', 218, 316, 'Rivière des Perles']])
C['eau'] += EM['sud']
M.poser('1.2', 3, photo('Le canal Lingqu aujourd’hui', oeuvre('lingqu', 'Large cours d’eau bordé d’arbres. Un long barrage très bas, au ras de l’eau, le traverse.', 'Le canal Lingqu, dans le Guangxi.', commons('Farm'), WM + 'Lingqu_Canal.jpg', BY3)))
M.poser('1.2', 3, C)
M.poser('1.3', 1, photo('Les papiers d’un petit district', oeuvre('liye', 'Trois lattes de bois anciennes, couvertes de fines colonnes d’écriture à l’encre.', 'Lattes de Qin trouvées à Liye.', commons('Urga', True), WM + '里耶秦簡.jpg', BYSA)))
M.poser('1.3', 1, plaine('Des écrits sortis de terre', [
  lieu('xianyang', 'Xianyang, la capitale', 0, -9, 'middle'),
  lieu('liye', 'Liye', 0, -13, 'middle', '里耶', 'En 2002, un puits y livre des dizaines de milliers de lattes de bois et de bambou : les dossiers d’un petit district.'),
  lieu('shuihudi', 'Shuihudi', 12, -5, 'start', '睡虎地', 'Vers 217 av. J.-C., un certain Xi y est enterré avec les textes de loi qu’il appliquait. Dans une tombe voisine, on a trouvé les lettres de deux soldats.')]))
M.poser('1.4', 0, photo('Une armée pour un tombeau', oeuvre('armee-terre-cuite', 'Immense hall couvert. Dans de longues tranchées, des centaines de soldats de terre cuite alignés.', 'L’armée de terre cuite, fosse nᵒ 1, en 2024.', commons('沈澄心'), WM + 'Terracotta_Army_-_Pit_1_20240806_05.jpg')))
M.poser('1.4', 2, {'type': 'frise', 't': 'La fin de Qin en sept ans', 'pts': [['213', 'Li Si fait interdire de posséder chez soi certains livres.'], ['212', 'Plus de 460 personnes sont exécutées, selon Sima Qian.'], ['210', 'L’empereur meurt.'], ['209', 'Neuf cents conscrits se révoltent.'], ['206', 'Tout est fini.']], 'n': AV})
M.poser('2.1', 1, {'type': 'foule', 't': 'L’impôt sur la récolte', 'l': [['D’abord', 'un quinzième', 30, 2], ['À partir de 156 av. J.-C.', 'un trentième', 30, 1]], 'n': 'Trente carrés représentent la récolte. En foncé : l’impôt.'})
M.poser('2.2', 0, glisse(asie('De Qin à l’empereur Wu', [[*EM['pA']['xian'], 'Xi’an', -6, 4, 'end'], [*EM['pA']['luoyang'], 'Luoyang', 6, 4, 'start'], [*EM['pA']['canton'], 'Canton', 0, 15, 'middle']],
  'Contours approximatifs, connus seulement à ces six dates, av. J.-C. Les villes portent leur nom d’aujourd’hui. Les pâturages pris aux Xiongnu en 215 et en 127 n’y apparaissent pas à ces dates.',
  [['l', 84, 163, 'Plateau tibétain'], ['l', 180, 92, 'Désert de Gobi'], ['e', 178, 137, 'Fleuve Jaune'], ['e', 214, 212, 'Yangtze']]), 'han',
  ['Qin a vaincu les six autres royaumes en 221. Le Sud n’est pas encore pris.', 'L’empereur meurt cette année-là. L’armée a avancé jusqu’à l’actuel Guangdong.', 'Liu Bang est encerclé par les Xiongnu. Au sud de la Muraille, l’empereur ; au nord, le chanyu. L’extrême Sud n’est plus dans l’empire.',
   'L’empereur Wu fait la guerre aux Xiongnu : 127, 121, 119.', 'L’empire s’étend vers le nord-ouest et vers l’actuel Vietnam.', 'L’empereur Wu meurt. La Corée et le Sud-Ouest se sont ajoutés : il a presque doublé l’étendue de l’empire.'],
  ['218 av.', '210 av.', '200 av.', '120 av.', '100 av.', '87 av.']))
M.poser('2.2', 2, {'type': 'chaine', 't': 'La facture', 'l': ['Les guerres coûtent très cher.', 'L’État vend des titres, taxe les marchands et se réserve le commerce du sel et du fer.', 'À la fin du règne, les campagnes sont épuisées.']})
M.poser('2.3', 0, asie('Deux mondes face à face', [], '', [['l', *EM['pA']['steppe'], 'Xiongnu'], ['l', 180, 107, 'Désert de Gobi'], ['l', 138, 133, 'Monts Qilian'], ['l', 218, 183, 'Empire des Han'], ['l', 84, 163, 'Plateau tibétain'], ['e', 214, 212, 'Yangtze']]))
M.poser('2.3', 1, photo('L’or de la steppe', oeuvre('couronne-xiongnu', 'Couronne faite d’un bandeau d’or tressé orné d’animaux et d’une calotte d’or surmontée d’un oiseau à tête bleue.', 'Couronne d’or attribuée aux Xiongnu. Elle date des Royaumes combattants, un peu avant Modu.', commons('Gary Todd', True), WM + 'Warring_States_Xiongnu_Gold_Crown_-_a_(cropped).jpg')))
M.poser('2.3', 3, {'type': 'frise', 't': 'Un siècle face à face', 'pts': [['215', 'Qin chasse les Xiongnu de leurs pâturages. Peu après, Modu les reprend.'], ['200', 'Liu Bang est encerclé pendant sept jours. Il négocie.'], ['127, 121 et 119', 'Les armées de l’empereur Wu prennent les pâturages.']], 'n': AV})
O = EM['pO']
M.poser('2.4', 0, photo('Le départ de Zhang Qian', oeuvre('zhang-qian', 'Peinture murale : un homme à cheval et des compagnons à pied ; à gauche, un homme à genoux.', 'Peinture de la grotte 323 de Mogao, à Dunhuang. Elle a été faite sous les Tang, vers le VIIIᵉ siècle : plus de huit cents ans après le voyage.', commons(''), WM + 'Zhang_Qian.jpg', DP)))
M.poser('2.4', 0, ouest('Vers l’ouest avec Zhang Qian', [
  [*O['xian'], 'Xi’an', -6, 4, 'end'], [*O['koutcha'], 'Kucha', 0, -7, 'middle'], [*O['khotan'], 'Khotan', 0, 14, 'middle'],
  [*O['loulan'], 'Loulan', 0, -13, 'middle', '楼兰', 'Une oasis avec son roi. L’un d’eux aurait dit qu’un petit pays entre deux grands doit obéir aux deux, sinon il n’a pas la paix.']],
  'Pas de tracé pour le voyage : on n’en connaît que les étapes. Xi’an est un repère d’aujourd’hui.', [['l', O['ferghana'][0], O['ferghana'][1], 'Ferghana'], ['l', 32, O['bactres'][1] + 3, 'Bactriane'], ['l', 246, 24, 'Xiongnu'], ['l', 200, 130, 'Plateau tibétain']]),
 {'type': 'foule', 't': 'Treize ans plus tard', 'l': [['La mission de Zhang Qian', 'plus de cent personnes', 100, 2]], 'n': 'Un carré représente une personne. En foncé : Zhang Qian et le seul compagnon qui revient.'})
M.poser('2.5', 0, {'type': 'frise', 't': 'De Wang Mang à la fin des Han', 'pts': [['9', 'Wang Mang prend le trône.'], ['25', 'Les Han sont rétablis, à Luoyang.'], ['105', 'Cai Lun présente un papier meilleur et moins cher.'], ['132', 'Zhang Heng construit son appareil.'], ['Années 160', 'Les épidémies commencent.'], ['184', 'Les Turbans jaunes se soulèvent.'], ['220', 'La dynastie s’éteint.']]})
M.poser('2.5', 2, photo('Sentir un séisme de loin', oeuvre('sismoscope', 'Grande jarre de métal. Des dragons descendent sur ses côtés ; sous chacun, une grenouille ouvre la bouche.', 'Reconstitution moderne de l’appareil de Zhang Heng. L’original est perdu.', commons('deror_avi', True), WM + 'Seismograph_IMG_5401.JPG', BYSA3)))
M.poser('2.5', 3, photo('Une grande maison', oeuvre('maison-han', 'Modèle de maison en terre cuite, à deux étages, avec des toits de tuiles et de petits personnages aux balcons.', 'Modèle de maison en terre cuite, Han de l’Est, 93 centimètres de haut. Musée Aurora, Shanghai.', commons('Gary Todd', True), WM + 'Eastern_Han_Pottery_House,_93cm.jpg')))
M.poser('3.2', 2, photo('Le vase et le caractère', oeuvre('jue', 'Vase de bronze à trois pieds pointus, avec un long bec et deux petites colonnes.', 'Vase jue, Shang, vers 1200 av. J.-C.', 'Musée de Cleveland (recadrée)', 'https://clevelandart.org/art/1960.42')))
M.poser('3.1', 1, {'type': 'chiffres', 't': 'Le Shuowen', 'l': [['9 353', 'caractères expliqués'], ['540', 'clés pour les ranger']]})
habiller(M, {'汉': [['氵', 'shuǐ', 'le sens', 'l’eau']], '皇': [['王', 'wáng', 'le son', 'wáng, proche de huáng']], '爵': []},
 {'1.1': '帝', '1.2': '书', '1.3': '简', '1.4': '秦', '2.1': '汉', '2.2': '武', '2.3': '马', '2.4': '西', '2.5': '纸', '3.1': '文', '3.2': '字', '4.1': '族'})
M.emettre(figs_mots=('楼兰',))
