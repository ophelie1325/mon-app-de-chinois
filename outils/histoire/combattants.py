# -*- coding: utf-8 -*-
"""Printemps et Automnes, Royaumes combattants (module 3). Texte : textes/module-03-royaumes-combattants.md."""
from hist_lib import Module
from fonds import plaine, photo, oeuvre, WM, lieu, habiller
LEX = {
'晋': ('Jìn', 'L’État de Jin, dans les vallées du Shanxi.', 'n'), '齐': ('Qí', 'L’État de Qi, près de la mer.', 'n'), '楚': ('Chǔ', 'L’État de Chu, au sud.', 'n'), '秦': ('Qín', 'L’État de Qin, à l’ouest.', 'n'),
'华夏': ('Huáxià', 'Huaxia, le nom que se donnent les États du centre.', 'n'), '春秋': ('Chūnqiū', 'Les Printemps et Automnes : une chronique, puis une époque.', 'n'),
'霸': ('bà', 'L’hégémon ; aujourd’hui, l’idée de domination.', 'n'), '齐桓公': ('Qí Huángōng', 'Le duc Huan de Qi, premier hégémon.', 'n'), '管仲': ('Guǎn Zhòng', 'Guan Zhong, ministre de Qi.', 'n'),
'战国': ('Zhànguó', 'Les Royaumes combattants.', 'n'), '户籍': ('hùjí', 'registre des foyers ; état civil', 'm'), '长平': ('Chángpíng', 'Changping, bataille de 260 av. J.-C.', 'n'),
'李冰': ('Lǐ Bīng', 'Li Bing, gouverneur envoyé par Qin au Sichuan.', 'n'), '都江堰': ('Dūjiāngyàn', 'Dujiangyan, grand ouvrage d’eau du Sichuan.', 'n'), '李悝': ('Lǐ Kuī', 'Li Kui, ministre de Wei.', 'n'),
'士': ('shì', 'Les shi : petits nobles sans terre ou gens instruits.', 'n'), '稷下': ('Jìxià', 'L’académie Jixia, à Qi.', 'n'),
'孔子': ('Kǒngzǐ', 'Confucius.', 'n'), '孟子': ('Mèngzǐ', 'Mencius.', 'n'), '荀子': ('Xúnzǐ', 'Xunzi.', 'n'), '老子': ('Lǎozǐ', 'Laozi : un auteur et un livre.', 'n'), '道': ('dào', 'La voie, le cours des choses.', 'n'), '无为': ('wúwéi', 'Ne pas forcer.', 'n'),
'庄子': ('Zhuāngzǐ', 'Zhuangzi.', 'n'), '墨子': ('Mòzǐ', 'Mozi.', 'n'), '兼爱': ('jiān’ài', 'Un souci égal pour tous, idée de Mozi.', 'n'), '孙子': ('Sūnzǐ', 'Sunzi, auteur de L’Art de la guerre.', 'n'),
'商鞅': ('Shāng Yāng', 'Shang Yang, réformateur de Qin.', 'n'), '什伍': ('shíwǔ', 'Les groupes de cinq et de dix foyers.', 'n'), '雅言': ('yǎyán', 'La « langue correcte » de Confucius.', 'n'),
'册': ('cè', 'cahier, volume ; mot pour compter les livres', 'm'), '月': ('yuè', 'la lune ; le mois', 'm'), '霸道': ('bàdào', 'autoritaire, tyrannique', 'm'), '霸权': ('bàquán', 'hégémonie', 'm'),
'法': ('fǎ', 'La norme, la loi.', 'n'), '灋': ('fǎ', 'Forme ancienne de 法.', 'n'), '去': ('qù', 'aller ; à l’origine, s’en aller', 'm'), '办法': ('bànfǎ', 'solution, moyen', 'm'), '法国': ('Fǎguó', 'la France', 'm'),
'兵': ('bīng', 'soldat ; à l’origine, l’arme', 'm'), '斤': ('jīn', 'Une hache, à l’origine ; aujourd’hui, une livre de 500 grammes.', 'n'), '士兵': ('shìbīng', 'soldat', 'm'), '矛盾': ('máodùn', 'contradiction ; contradictoire', 'm'),
'退避三舍': ('tuì bì sān shè', '« Reculer de trois étapes » : céder du terrain pour éviter un conflit.', 'n'), '纸上谈兵': ('zhǐ shàng tán bīng', '« Parler de guerre sur le papier » : de la théorie sans expérience.', 'n'),
'百家争鸣': ('bǎijiā zhēngmíng', '« Que cent écoles rivalisent ».', 'n'), '永不称霸': ('yǒng bù chēng bà', '« Ne jamais chercher l’hégémonie ».', 'n'),
}
M = Module('combattants', 'module-03-royaumes-combattants.md', LEX, montre='4', titre='Royaumes combattants', sous='De nombreuses principautés aux sept royaumes : rivalités, réformes et idées')
SANS = 'Pas de frontières : pour cette époque, on ne les connaît pas assez bien.'
M.poser('1.1', 3, plaine('Ceux des bords ont de la place', [
  lieu('luoyang', 'Luoyang, le roi', 2, 17, 'middle'),
  lieu('xintian', 'Jin', 0, -13, 'middle', '晋', 'Dans les vallées du Shanxi. Au Vᵉ siècle, ce grand État éclate en trois.'), lieu('linzi', 'Qi', 0, -13, 'middle', '齐', 'Dans la plaine au nord du mont Tai, près de la mer.'),
  lieu('ying', 'Chu', 0, 22, 'middle', '楚', 'Au sud, entre la rivière Han et le Yangtze.'), lieu('yong', 'Qin', 0, -13, 'middle', '秦', 'À l’ouest, dans un bassin protégé au sud par les monts Qinling et à l’est par la passe de Hangu.')],
  'Chaque nom est posé sur la capitale de l’État, vers 600 av. J.-C. ' + SANS))
M.poser('1.2', 2, {'type': 'chaine', 't': 'Le sel de Qi', 'l': ['On puise de l’eau très salée, sur la côte.', 'On la fait bouillir dans des pots de terre cuite.', 'On recueille le sel.']})
R = lambda c, n, dx, dy, a: lieu(c, n, dx, dy, a, None, None, 'p')
M.poser('2.1', 1, plaine('Les sept royaumes, vers 300 av. J.-C.', [
  R('linzi', 'Qi', 7, 2, 'start'), R('ying', 'Chu', 0, 17, 'middle'), R('ji', 'Yan', 7, 2, 'start'), R('xinzheng', 'Han', 0, 16, 'middle'), R('handan', 'Zhao', 0, -8, 'middle'), R('daliang', 'Wei', 7, 2, 'start'), R('xianyang', 'Qin', 0, -8, 'middle')],
  'Chaque nom est posé sur la capitale du royaume. ' + SANS))
M.poser('2.2', 3, plaine('Une bataille, un ouvrage d’eau', [
  lieu('changping', 'Changping', 0, -13, 'middle', '长平', 'En 260 av. J.-C., Qin y aurait fait tuer 400 000 prisonniers. Le chiffre est jugé exagéré, mais des fosses pleines de squelettes ont été retrouvées.'),
  lieu('dujiangyan', 'Dujiangyan', 6, -13, 'middle', '都江堰', 'Vers 256 av. J.-C., Li Bing y divise la rivière, sans barrage. L’ouvrage fonctionne toujours.')], '', [['l', 84, 226, 'Shu'], ['l', 126, 238, 'Ba']]),
 {'type': 'frise', 't': 'Qin se renforce', 'pts': [['375', 'Il inscrit les foyers dans des registres.'], ['356 et 350', 'Réformes de Shang Yang.'], ['316', 'Il conquiert Shu et Ba, au Sichuan.'], ['260', 'Bataille de Changping.'], ['Vers 256', 'Li Bing construit Dujiangyan.']], 'n': 'Dates av. J.-C.'})
M.poser('2.3', 1, {'type': 'barres', 't': 'Le grain, en mesures de millet', 'l': [['Récolte', '150', 150], ['Nourriture', '90', 90], ['Impôt', '15', 15], ['Reste à vendre', '45', 45]], 'max': 150},
 {'type': 'barres', 't': 'L’argent, en pièces', 'l': [['Vente du grain', '1 350', 1350], ['Vêtements', '1 500', 1500], ['Fêtes et sacrifices', '300', 300], ['Ce qui manque', '450', 450]], 'max': 1500})
M.poser('2.1', 2, photo('Une monnaie de Qi', oeuvre('couteau', 'Pièce de bronze en forme de couteau, terminée par un anneau.', 'Monnaie en forme de couteau, royaume de Qi.', 'Photo Windmemories, Wikimedia Commons (recadrée)', WM + '20241025_Knife_Coin_of_Qi_State,_Warring_States_Period.jpg', ('CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/deed.fr'))))
M.poser('2.2', 1, photo('Une pièce d’arbalète', oeuvre('arbalete', 'Support de bronze incrusté d’argent, terminé par une tête d’animal.', 'Support d’arbalète incrusté d’argent, 300-200 av. J.-C. Une pièce de luxe, pas l’arme d’un paysan.', 'Musée de Cleveland', 'https://clevelandart.org/art/1947.3')))
M.poser('4.1', 2, photo('Écrire sur du bambou', oeuvre('bambou', 'De longues lamelles de bambou, alignées et couvertes d’écriture.', 'Détail de lamelles du royaume de Chu, musée provincial du Hubei.', 'Photo Gary Todd, Wikimedia Commons (recadrée)', WM + 'Warring_States_Bamboo_Slips,_Chu_State_(10162428194).jpg')))
habiller(M, {'霸': [['月', 'yuè', 'le sens', 'la lune']], '法': [['灋', 'fǎ', 'la forme ancienne', 'eau, animal, 去']], '兵': [['斤', 'jīn', 'le sens', 'une hache']]},
 {'1.1': '春', '1.2': '霸', '2.1': '国', '2.2': '战', '2.3': '家', '3.1': '士', '3.2': '道', '3.3': '法', '4.1': '册', '4.2': '兵', '5.1': '忆'})
M.emettre()
