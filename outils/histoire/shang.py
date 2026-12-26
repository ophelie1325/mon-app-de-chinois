# -*- coding: utf-8 -*-
"""Xia, Shang et Zhou (module 2). Texte : textes/module-02-shang-zhou.md."""
from hist_lib import Module
from fonds import plaine, photo, oeuvre, WM, lieu, habiller
LEX = {
'夏': ('Xià', 'Les Xia, première dynastie de la tradition. Seul, le caractère veut aussi dire « été ».', 'n'), '商': ('Shāng', 'Les Shang, deuxième dynastie de la tradition.', 'n'), '周': ('Zhōu', 'Les Zhou, troisième dynastie de la tradition.', 'n'),
'二里头': ('Èrlǐtou', 'Erlitou, grande cité du bronze, au Henan.', 'n'), '许宏': ('Xǔ Hóng', 'Xu Hong, archéologue chinois.', 'n'),
'青铜器': ('qīngtóngqì', 'objet, vase de bronze', 'm'), '甲骨文': ('jiǎgǔwén', 'L’écriture sur os et sur carapaces.', 'n'),
'殷墟': ('Yīnxū', '« Les ruines de Yin », la dernière capitale des Shang.', 'n'), '郑振香': ('Zhèng Zhènxiāng', 'Zheng Zhenxiang, archéologue chinoise.', 'n'),
'妇好': ('Fù Hǎo', 'Fu Hao, épouse du roi Wu Ding et cheffe de guerre.', 'n'), '羌': ('Qiāng', 'Les Qiang, nom donné par les Shang à des peuples de l’ouest.', 'n'),
'帝': ('Dì', 'Le dieu le plus haut des Shang, maître de la pluie et des récoltes.', 'n'), '三星堆': ('Sānxīngduī', 'Sanxingdui, site du Sichuan, célèbre pour ses bronzes.', 'n'),
'牧野': ('Mùyě', 'Muye, où les Zhou battent les Shang.', 'n'), '天': ('tiān', 'le ciel ; le jour', 'm'), '天命': ('Tiānmìng', 'Le mandat du Ciel.', 'n'),
'陈来': ('Chén Lái', 'Chen Lai, philosophe chinois.', 'n'), '封建': ('fēngjiàn', 'féodal ; dans la vie courante : vieux jeu', 'm'),
'鲁': ('Lǔ', 'L’État de Lu. Aujourd’hui, l’abréviation du Shandong.', 'n'), '晋': ('Jìn', 'L’État de Jin. Aujourd’hui, l’abréviation du Shanxi.', 'n'),
'冯天瑜': ('Féng Tiānyú', 'Feng Tianyu, historien chinois.', 'n'), '他太封建了': ('tā tài fēngjiàn le', '« Il est vraiment vieux jeu. »', 'n'), '诗经': ('Shījīng', 'Le Livre des Odes.', 'n'),
'犬戎': ('Quǎnróng', 'Les Quanrong, un peuple de l’ouest.', 'n'), '洛阳': ('Luòyáng', 'Luoyang, capitale de l’Est des Zhou.', 'n'),
'大': ('dà', 'grand', 'm'), '一': ('yī', 'un ; ici, un simple trait', 'n'), '今天': ('jīntiān', 'aujourd’hui', 'm'), '天气': ('tiānqì', 'le temps qu’il fait', 'm'),
'命': ('mìng', 'l’ordre ; le destin ; la vie', 'm'), '口': ('kǒu', 'la bouche', 'm'), '令': ('lìng', 'Ordonner ; ici, il donne aussi le son.', 'n'), '生命': ('shēngmìng', 'la vie', 'm'), '革命': ('gémìng', 'révolution', 'm'),
'封': ('fēng', 'fermer, sceller ; mot pour compter les lettres', 'm'), '丰': ('fēng', 'Abondant ; ici, l’élément de son ancien de 封.', 'n'), '信封': ('xìnfēng', 'enveloppe', 'm'),
'中国': ('Zhōngguó', 'la Chine', 'm'), '何尊': ('Hé zūn', 'Le He zun, vase de bronze des Zhou.', 'n'), '问鼎': ('wèn dǐng', '« Demander le poids des trépieds » : viser le titre.', 'n'),
'赵鼎新': ('Zhào Dǐngxīn', 'Zhao Dingxin, sociologue chinois.', 'n'), '葛剑雄': ('Gě Jiànxióng', 'Ge Jianxiong, historien chinois.', 'n'),
}
M = Module('shang', 'module-02-shang-zhou.md', LEX, montre='4', titre='Shang et Zhou', sous='Des vases, des os inscrits et une idée qui dure : le mandat du Ciel')
M.poser('1.1', 2, plaine('Erlitou, au cœur de la Plaine centrale', [
  lieu('erlitou', 'Erlitou', 0, -13, 'middle', '二里头', 'Une grande cité, d’environ 1750 à 1530 av. J.-C., avec un quartier de palais, des rues qui se croisent et un atelier de bronze.')]))
M.poser('1.2', 1, {'type': 'chaine', 't': 'Couler un vase', 'l': ['On réunit du cuivre, de l’étain et beaucoup de bois.', 'On prépare un moule d’argile en plusieurs pièces.', 'On coule le métal dans le moule.']})
M.poser('2.1', 1, {'type': 'chaine', 't': 'Interroger les ancêtres', 'l': ['Le roi pose une question.', 'On chauffe l’os : il se fend.', 'Le roi lit la craquelure.', 'On grave la question, parfois la réponse et la suite.']})
M.poser('2.1', 4, {'type': 'foule', 't': 'Lire les os aujourd’hui', 'l': [['Signes connus', 'environ 4 500', 45, 15]], 'n': 'Un carré représente environ 100 signes. En foncé : le tiers qui se lit avec certitude.'})
M.poser('2.2', 1, {'type': 'foule', 't': 'La tombe de Fu Hao', 'l': [['Objets de bronze', '468, dont 134 armes', 47, 13]], 'n': 'Un carré représente environ 10 bronzes. En foncé : les armes.'})
M.poser('2.3', 1, plaine('Deux mondes du bronze', [
  lieu('anyang', 'Anyang', 0, -13, 'middle', '殷墟', 'Yinxu, près d’Anyang : la dernière capitale des Shang.'),
  lieu('sanxingdui', 'Sanxingdui', 0, -13, 'middle', '三星堆', 'Des fosses remplies d’objets brisés et brûlés, enterrés vers 1200-1000 av. J.-C.')]),
 {'type': 'barres', 't': 'Des bronzes géants', 'l': [['L’arbre aux oiseaux', 'presque 4 mètres', 4], ['L’homme debout', '2,60 mètres', 2.6]], 'max': 4})
M.poser('3.1', 0, {'type': 'frise', 't': 'Des Shang aux Zhou', 'pts': [['Vers 1600', 'Les Shang prennent le pouvoir, selon la chronologie courante.'], ['Vers 1250', 'Premiers écrits connus, sur des os et des carapaces.'], ['Vers 1046', 'Les Zhou battent les Shang à Muye.'], ['771', 'Le roi des Zhou est tué.'], ['770', 'La cour part vers l’est, à Luoyang, selon la tradition.']], 'n': 'Dates av. J.-C.'})
M.poser('3.2', 0, plaine('Des terres confiées à la famille', [
  lieu('hao', 'Capitale de l’Ouest', -7, 5, 'end'), lieu('luoyang', 'Luoyang', 2, 21, 'middle'),
  lieu('jin', 'Jin', -11, 0, 'end', '晋', 'Un des États fondés sous les Zhou. Son caractère sert encore d’abréviation pour le Shanxi.'),
  lieu('lu', 'Lu', 12, 4, 'start', '鲁', 'Un des États fondés sous les Zhou. Son caractère sert encore d’abréviation pour le Shandong.')], 'Pas de frontières sur cette carte : pour cette époque, on ne les connaît pas assez bien.'))
M.poser('3.3', 1, {'type': 'chaine', 't': 'Une querelle de famille', 'l': ['Le roi You écarte son fils héritier.', 'La famille maternelle du prince s’allie aux Quanrong.', 'Le roi est tué.', 'La cour s’installe à Luoyang.']})
M.poser('2.1', 3, photo('Un calendrier sur un os', oeuvre('os-inscrit', 'Omoplate de bœuf blanchie, couverte de colonnes de petits signes gravés.', 'Omoplate de bœuf trouvée à Yinxu, sous les deux derniers rois Shang. On y a gravé la table complète des soixante jours.', 'Photo Gary Todd, Wikimedia Commons', WM + 'Shang_Ox_Scapula_Oracle_Bones_1.jpg')))
M.poser('2.3', 1, photo('Des yeux qui sortent du visage', oeuvre('masque', 'Grand masque de bronze aux pupilles en forme de cylindres et aux larges oreilles.', 'Un des plus grands masques du site, musée de Sanxingdui.', 'Photo Gary Todd, Wikimedia Commons', WM + 'Ancient_Bronze_Mask_from_Sanxingdui_with_Protruding_Eyes_%26_Ears_c.jpg')))
M.poser('4.1', 3, photo('L’inscription du He zun', oeuvre('he-zun', 'Estampage noir et blanc de l’inscription, en colonnes de caractères anciens.', 'Estampage de l’inscription, début des Zhou. C’est le plus ancien objet connu où l’on lit les deux caractères de « Chine ».', 'Wikimedia Commons', WM + 'He_zun_inscription.jpg', ('domaine public', ''))))
M.poser('4.1', 4, photo('Un trépied ding', oeuvre('ding', 'Vase de bronze verdi, à trois pieds et deux anses, décoré de motifs en relief.', 'Trépied des Shang, 1200-1100 av. J.-C. Le mot 鼎 (dǐng) désigne ce type de vase.', 'Musée de Cleveland', 'https://clevelandart.org/art/1960.288')))
habiller(M, {'天': [['大', 'dà', 'le dessin', 'une personne debout'], ['一', 'yī', 'selon le Shuowen', 'un trait au-dessus']], '命': [['口', 'kǒu', 'le sens', 'la bouche'], ['令', 'lìng', 'le sens et le son', 'ordonner']], '封': [['丰', 'fēng', 'le son', 'dans une forme ancienne']]},
 {'1.1': '夏', '1.2': '铜', '2.1': '甲', '2.2': '后', '2.3': '星', '3.1': '天', '3.2': '封', '3.3': '东', '4.1': '字', '5.1': '命'})
M.emettre()
