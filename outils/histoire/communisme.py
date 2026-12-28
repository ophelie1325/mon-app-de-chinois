# -*- coding: utf-8 -*-
"""Communisme (série Société). Texte : textes/module-communisme.md."""
from hist_lib import Module
from fonds import asie, lieua, habiller, photo, oeuvre, WM, CC0, BYSA, BYSA2, BYSA25, BYSA3, BY3, DP, commons
LEX = {
'封建': ('fēngjiàn', 'féodal ; dans la vie courante : vieux jeu', 'm'), '社会主义': ('shèhuìzhǔyì', 'le socialisme', 'm'), '共产主义': ('gòngchǎnzhǔyì', 'le communisme', 'm'),
'何殷震': ('Hé-Yīn Zhèn', 'He-Yin Zhen, écrivaine féministe et anarchiste.', 'n'), '李大钊': ('Lǐ Dàzhāo', 'Li Dazhao, bibliothécaire de l’université de Pékin.', 'n'),
'均贫富': ('jūn pínfù', '« Rendre égaux les pauvres et les riches », mot d’ordre de 993.', 'n'), '彭湃': ('Péng Pài', 'Peng Pai, organisateur des paysans du Guangdong.', 'n'), '向警予': ('Xiàng Jǐngyǔ', 'Xiang Jingyu, responsable du travail auprès des femmes.', 'n'),
'延安': ('Yán’ān', 'Yan’an, dans le nord du Shaanxi.', 'n'), '群众路线': ('qúnzhòng lùxiàn', 'La « ligne de masse ».', 'n'), '整风': ('zhěngfēng', 'La campagne de « rectification ».', 'n'), '王实味': ('Wáng Shíwèi', 'Wang Shiwei, écrivain, exécuté en 1947.', 'n'),
'大同': ('dàtóng', 'La « Grande Unité », vieux rêve d’un monde juste.', 'n'), '干部': ('gànbù', 'le cadre, le responsable', 'm'),
'中国共产党': ('Zhōngguó Gòngchǎndǎng', 'Le Parti communiste chinois.', 'n'), '党支部': ('dǎngzhībù', 'la cellule du Parti', 'm'), '上有政策，下有对策': ('shàng yǒu zhèngcè, xià yǒu duìcè', '« En haut, il y a des politiques ; en bas, il y a des parades. »', 'n'),
'孙冶方': ('Sūn Yěfāng', 'Sun Yefang, économiste.', 'n'), '中国特色社会主义': ('Zhōngguó tèsè shèhuìzhǔyì', 'Le « socialisme à la chinoise ».', 'n'),
'愛': ('ài', 'Forme traditionnelle de 爱.', 'n'), '心': ('xīn', 'le cœur', 'm'), '爱': ('ài', 'aimer', 'm'), '普通话': ('pǔtōnghuà', 'le mandarin commun', 'm'), '拼音': ('pīnyīn', 'le pinyin', 'm'), '周有光': ('Zhōu Yǒuguāng', 'Zhou Youguang, l’un des pères du pinyin.', 'n'),
'社': ('shè', 'Le groupe, l’association.', 'n'), '示': ('shì', 'L’autel : l’élément de sens de 社.', 'n'), '土': ('tǔ', 'la terre', 'm'), '社会': ('shèhuì', 'la société', 'm'), '旅行社': ('lǚxíngshè', 'l’agence de voyages', 'm'),
'产': ('chǎn', 'produire', 'm'), '產': ('chǎn', 'Forme traditionnelle de 产.', 'n'), '生': ('shēng', 'naître', 'm'), '产品': ('chǎnpǐn', 'le produit', 'm'), '产假': ('chǎnjià', 'le congé de maternité', 'm'),
'党': ('dǎng', 'le parti', 'm'), '同志': ('tóngzhì', 'camarade ; aujourd’hui, souvent : homosexuel', 'm'), '人民': ('rénmín', 'le peuple', 'm'), '公民': ('gōngmín', 'le citoyen', 'm'), '为人民服务': ('wèi rénmín fúwù', '« Servir le peuple », formule de Mao.', 'n'),
# lieux des cartes
'上海': ('Shànghǎi', 'Shanghai.', 'n'), '广州': ('Guǎngzhōu', 'Canton.', 'n'),
}
M = Module('communisme', 'module-communisme.md', LEX, montre='4', titre='Communisme', sous='D’où il vient, comment il fonctionne, ce que des Chinois en disent')
B = lambda t, v, n: [t, v, n]

# photos : fiches lues, images regardées
F = lambda n: WM + n.replace(' ', '_').replace("'", '%27').replace('"', '%22').replace('?', '%3F').replace('&', '%26')
V = lambda i, alt, leg, titre, lic=DP, auteur='', coupe=False: oeuvre(i, alt, leg, commons(auteur, coupe), F(titre), lic)
OMS = ('usage libre avec mention de l’OMS', '')
M.poser('1.1', 0, photo('Les machines et les bras', V('tissage-1835', 'Gravure : une longue salle pleine de métiers à tisser reliés au plafond par des courroies ; deux femmes et un homme au travail.', 'Une salle de tissage du coton, en Grande-Bretagne. Gravure publiée en 1835.', 'Baines 1835-Weaving Shed.png')))
M.poser('1.1', 1, photo('Les deux théoriciens', V('marx-1875', 'Photo ancienne : un homme assis, grande barbe blanche et cheveux longs.', 'Karl Marx, avant l’été 1875. Photo de John Mayall.', 'Karl Marx 001.jpg', coupe=True),
  V('lenine-1920', 'Photo ancienne : un homme chauve, avec une moustache et une petite barbe, en costume.', 'Lénine, en avril 1920.', 'Lenin in 1920.jpg', coupe=True)))
M.poser('1.1', 4, photo('Ce que Marx dénonce', V('canton-1857', 'Image en couleurs : des soldats européens montent à l’échelle sur un mur et se battent contre des soldats chinois.', 'La prise de Canton par les alliés, pendant la seconde guerre de l’opium.', 'Second Opium War-guangzhou.jpg'),
  V('tribune-1857', 'Le haut d’une page de journal ancien, avec un grand titre en anglais et des colonnes serrées.', 'Le journal de New York où Marx écrivait : la première page du 16 mars 1857.', '1857-03-16 New-York Daily Tribune p1.jpg', coupe=True)))
M.poser('1.2', 1, photo('Deux passeurs d’idées', V('he-yin-zhen', 'Photo ancienne et sombre : une jeune femme assise, les mains croisées.', 'He-Yin Zhen, avant 1920.', 'He Zhen.png', coupe=True),
  V('li-dazhao', 'Photo ancienne : un homme aux cheveux courts, avec une moustache et des lunettes fines.', 'Li Dazhao, à la fin de 1920. Il réunit un cercle de lecture à Pékin.', '李大钊.png', coupe=True)))
M.poser('1.3', 0, photo('Finir la réunion sur l’eau', V('bateau-nanhu', 'Un bateau couvert, en bois sombre, attaché à un quai.', 'Le « bateau rouge » de Jiaxing. C’est une reconstitution.', '南湖红船.jpg', BYSA, 'Njzjz')))
M.poser('1.3', 1, photo('Un Vietnamien dans le parti français', V('ho-marseille', 'Photo ancienne : un jeune homme mince en costume sombre, cravate noire et col blanc.', 'Ho Chi Minh à Marseille, en décembre 1921, délégué à un congrès communiste. Il porte alors le nom de Nguyen Ai Quoc.', 'Congrès communiste de Marseille (...)Agence de btv1b9054078w.jpg', auteur='agence Meurisse, BnF', coupe=True)))
M.poser('1.3', 3, photo('Se retrouver en Russie', V('lenine-delegues', 'Photo ancienne : une dizaine d’hommes en costume, assis en cercle ou debout ; Lénine est au milieu.', 'Été 1920 : Lénine avec des délégués étrangers, pendant un congrès de l’Internationale communiste.', 'SneevlietLenin1920.jpg')))
M.poser('2.1', 2, photo('Li Zicheng, le révolté', V('li-zicheng-mizhi', 'Une statue de cavalier sur un haut socle, devant des pavillons rouges à toits relevés.', 'À Mizhi, au Shaanxi : le « palais de Li Zicheng », aujourd’hui un lieu protégé.', '李自成行宫.png', BYSA3, 'Sunatnight')),
  photo('La monnaie des Taiping', V('monnaie-taiping', 'Les deux faces d’une pièce ronde à trou carré, avec deux caractères sur chaque face.', 'Une pièce des Taiping. Ils avaient leur État, leur armée et leur monnaie.', 'Tian Guo Tong Bao.jpg', BYSA, 'Gohyuloong')))
M.poser('2.2', 0, photo('Mao parle', V('mao-1944', 'Photo ancienne : un homme en manteau et casquette, de profil, face à une foule en uniforme.', 'Mao devant des partisans. Les archives américaines datent la photo de décembre 1944.', "Mao Tse-Tung, leader of China's Communists, addresses some of his followers. - NARA - 196235.jpg", coupe=True)))
M.poser('2.2', 1, photo('Exécutés avant 1930', V('peng-pai', 'Photo ancienne : un jeune homme en chemise blanche.', 'Peng Pai.', 'Peng Pai.jpg', coupe=True),
  V('xiang-jingyu', 'Photo ancienne : une jeune femme aux cheveux courts, en veste à col haut.', 'Xiang Jingyu.', '向警予.jpg', coupe=True)))
M.poser('2.2', 2, photo('Dormir dans la falaise', V('dortoirs-yanan', 'Photo ancienne, bleue : une falaise de terre avec cinq grandes portes arrondies ; deux personnes devant.', 'Yan’an, 1938 : les dortoirs de l’université militaire communiste, creusés dans le lœss.', '延安抗日军政大学的窑洞式寄宿舍.jpg')))
M.poser('2.2', 4, photo('Mai 1942 : les artistes et les chefs', V('forum-yanan', 'Photo ancienne : une centaine de personnes sur cinq rangs devant un bâtiment de pierre.', 'Au début de la « rectification », des écrivains et des artistes sont réunis à Yan’an. Mao est assis au premier rang.', "Group photo of representatives of the Yan'an Forum on Literature and Art.png")),
  photo('Le chef et celui qui critique', V('yanan-mao', 'Photo ancienne : un homme écrit à une table, près d’une fenêtre arrondie à petits carreaux.', 'Mao à Yan’an, en 1938.', 'Mao1938a.jpg'),
  V('wang-shiwei', 'Photo ancienne : le visage d’un jeune homme aux cheveux noirs et épais.', 'Wang Shiwei, en 1933. C’est la seule photo connue de lui.', 'Wang shiwei.jpg', coupe=True)))
M.poser('2.3', 1, photo('Un livre étonnant', V('kang-youwei', 'Photo ancienne : un homme avec une petite calotte noire, une moustache et une veste de soie.', 'Kang Youwei, en 1905.', 'Kang Yu-wei cph.3a45114.jpg', coupe=True),
  V('datongshu', 'Un papier jauni couvert de colonnes de caractères à l’encre noire.', 'Une page de son livre sur la Grande Unité, écrite de sa main. Musée de Shanghai.', '康有为《大同书》手稿.jpg', coupe=True)))
M.poser('2.3', 4, photo('Confucius à l’honneur', V('ceremonie-confucius', 'Des danseurs en longues robes rouges, devant un grand temple aux colonnes sculptées.', 'Une cérémonie dans un temple de Confucius, en mars 2017.', '孔庙 祭孔大典 1.jpg', BYSA, 'Huanokinhejo')))
M.poser('3.1', 1, photo('Une demande, un serment', V('demande-leifeng', 'Un cahier de papier jauni dans une vitrine, avec une ligne de caractères imprimés.', 'Une « demande d’entrée au Parti », celle du soldat Lei Feng, dans un musée.', '雷锋入党志愿.jpg', BYSA, 'Huanokinhejo', True),
  V('serment-parti', 'Un panneau jaune avec un texte en caractères rouges.', 'Le serment des nouveaux membres, sur un panneau, dans un parc du Fujian, en 2021.', 'Admission Oath of the Communist Party of China in Fuding Longshanxi Park.jpg', BYSA3, '彩色琪子', True)))
M.poser('3.2', 0, photo('Deux plaques à l’entrée', V('village-comite', 'Une cour de village : deux piliers blancs, avec une plaque verticale dorée sur chacun.', 'Un village du Shandong, en avril 2020. À gauche, la plaque du comité du village ; à droite, celle du Parti.', '席桥村村委会和党支部.jpg', BYSA, 'Ngguls')))
M.poser('3.2', 1, photo('La salle des congrès', V('grande-salle-peuple', 'Une salle immense et vide, avec des rangées de fauteuils en bois et une grande scène à rideaux rouges.', 'La grande salle du Palais de l’Assemblée du peuple, à Pékin. Les congrès du Parti s’y tiennent.', 'GreatHall auditorium.jpg', BY3, 'AcidBomber')))
M.poser('3.3', 3, photo('Un village resté fidèle à Mao', V('nanjie-mao', 'Une grande place vide ; au milieu, une haute statue blanche sous une arche arc-en-ciel, et un panneau rouge.', 'Nanjie, au Henan, en août 2024. L’arche dit : « La pensée du président Mao brille toujours ». Le panneau : « Servir le peuple ».', '20240818 Nanjie Village, Linying 02.jpg', BYSA, 'Windmemories')))
M.poser('3.4', 1, photo('Une Bourse dans un pays communiste', V('bourse-shanghai', 'Un grand immeuble gris en forme d’arche, avec des poutres en croix.', 'La Bourse de Shanghai, en février 2008.', 'Shanghai Stock Exchange Building.jpg', BYSA25, 'Baycrest', True)))
M.poser('3.4', 4, photo('La Chine construit en Afrique', V('ua-addis', 'Un grand bâtiment rond, comme une coupole posée, derrière un bassin.', 'Addis-Abeba, en mai 2015 : le centre de conférences de l’Union africaine, offert par la Chine.', 'African Union Conference Centre building.jpg', BYSA2, 'Andrew Moore', True)))
M.poser('4.1', 0, photo('Une leçon au village', V('alphabet-dali', 'Photo ancienne : une jeune fille montre avec un bâton des caractères sur un tableau noir ; une femme âgée regarde.', 'Un cours pour apprendre à lire, à Dali, au Yunnan, en 1958 ou 1959. Au tableau, une phrase dit : « Le socialisme est le paradis ».', '大理州在农村开展扫盲，1958-1959年.jpg')))
M.poser('4.1', 1, photo('Deux pages d’une longue histoire', V('simplifies-1935', 'Une page imprimée : des caractères rangés en lignes, avec leur forme compliquée en petit à côté.', '1935 : la liste de caractères simplifiés du gouvernement nationaliste. En petit, la forme traditionnelle.', 'ROC24 SC1.jpg', coupe=True),
  V('pinyin-1956', 'Page imprimée : un alphabet latin, avec quelques lettres inconnues.', '1956 : un projet de pinyin, avec des lettres inventées.', 'Chinese pinyin scheme (draft) 1956, printed form.jpg')))
M.poser('4.1', 2, photo('« Parlez tous le mandarin commun »', V('maternelle-pinyin', 'Un mur de brique rouge avec de grands caractères ; sous chacun, le pinyin sans les tons.', 'Dans une école maternelle de Shanghai : les caractères, et le pinyin dessous.', 'Dajia-shuo-Putonghua-2817.jpg', BYSA3, 'Vmenkov')))
M.poser('4.1', 3, photo('Zhou Youguang, à plus de cent ans', V('zhou-youguang', 'Un homme très âgé, avec des lunettes, écrit à son bureau devant des étagères de livres.', 'Chez lui, en novembre 2012.', 'Zhouyouguang2012.JPG', BYSA3, 'Fong C')))
M.poser('4.2', 0, photo('Du dieu du sol à l’agence de voyages', V('sol-taipei', 'Un tout petit temple de pierre, avec un ruban rouge et un brûle-encens devant.', 'Un petit temple du dieu du sol, à Taipei, en mars 2016.', '林安泰古厝旁的土地祠.jpg', BYSA, '寺人孟子', True),
  V('agence-voyages', 'Une vitrine moderne avec une enseigne bleue.', 'Une agence de voyages à Shanghai, en juin 2025.', 'Shanghai Railway International Travel (Group) Co Ltd at 218 E Tianmu Rd (20250611111706).jpg', BYSA, 'N509FZ', True)))
M.poser('4.2', 5, photo('« Servir le peuple »', V('xinhuamen-nuit', 'La nuit, une porte rouge et dorée très éclairée ; deux gardes devant un mur rouge avec cinq caractères dorés.', 'L’entrée du siège du pouvoir, à Pékin, en octobre 2016. Les cinq caractères sont au milieu, sur le mur rouge.', '中南海新华门为人民服务墙.jpg', BYSA, 'SuShi')))
M.poser('5.1', 0, photo('Le cliché', V('peril-jaune', 'Gravure : des femmes en armure, guidées par un ange, regardent un nuage d’orage où apparaît un bouddha.', '1895, « le péril jaune » : les nations d’Europe devant un bouddha dans un nuage de feu. L’idée du dessin vient de l’empereur d’Allemagne.', 'Voelker Europas.jpg')),
  photo('Les gens', V('dejeuner-1972', 'Des hommes en manteau bleu mangent et fument autour d’une table de pierre, sous des arbres.', 'Février 1972, pendant le voyage du président Nixon en Chine : un déjeuner dehors.', 'Chinese people having lunch outdoors - DPLA - 55ee2cd10c9635b73f59bfcdf13f837e.gif', auteur='Maison-Blanche, archives nationales américaines', coupe=True)))
M.poser('5.1', 2, photo('Un soin au village', V('medecin-1970', 'Photo ancienne : une femme penchée pique la jambe d’un homme assis, avec un chapeau de paille.', 'Une « médecin aux pieds nus », une soignante de village, traite un paysan avec des aiguilles.', 'Chinese barefoot doctor performing acupuncture.jpg', OMS, 'D. Henrioud, OMS', True)))

# figures : uniquement des chiffres et des dates du texte
M.poser('1.1', 2, {'type': 'chaine', 't': 'L’échelle enseignée par l’URSS', 'l': ['Esclavage', 'Féodalité', 'Capitalisme', 'Socialisme', 'Communisme'], 'n': 'Marx n’avait rien écrit d’aussi rigide.'})
M.poser('1.2', 3, {'type': 'frise', 't': 'Comment l’idée arrive', 'pts': [['1907', 'À Tokyo, la revue de He-Yin Zhen publie des extraits du Manifeste.'], ['1919', 'À Paris, les droits allemands au Shandong vont au Japon.'], ['1920', 'Le Manifeste paraît en entier en chinois.'], ['1921', 'Le Parti communiste chinois naît à Shanghai.']]})
M.poser('1.3', 1, asie('Des ports où l’on se croise', [
  lieua('shanghai', 'Shanghai', 8, 4, 'start', '上海', 'Le Parti y naît en juillet 1921. Des révolutionnaires d’Asie s’y croisent.'),
  lieua('canton', 'Canton', -8, 4, 'end', '广州', 'Un autre point de rencontre des révolutionnaires d’Asie, avec Shanghai et Moscou.')], 'Moscou est hors de la carte.', [['e', 160, 137, 'Fleuve Jaune'], ['e', 206, 184, 'Yangtze']]))
M.poser('2.1', 2, {'type': 'frise', 't': 'Un vieux rêve d’égalité', 'pts': [['993', 'Un chef du Sichuan promet de « rendre égaux les pauvres et les riches ».'], ['XVIIᵉ siècle', 'Li Zicheng annonce la terre partagée et la fin de l’impôt.'], ['1853', 'Les Taiping veulent mettre en commun champs, riz et vêtements.']]})
M.poser('2.2', 2, asie('Yan’an, loin des grandes villes', [
  lieua('yanan', 'Yan’an', -7, 4, 'end', '延安', 'La capitale communiste à partir de 1937. Des jeunes y arrivent de tout le pays.'),
  lieua('pekin', 'Pékin', 7, -3), lieua('shanghai', 'Shanghai', 8, 4), lieua('canton', 'Canton', 8, 8)], '', [['e', 206, 184, 'Yangtze']]))
M.poser('2.2', 3, {'type': 'chaine', 't': 'La ligne de masse', 'l': ['Écouter les gens.', 'En tirer une politique.', 'La leur rapporter.']})
M.poser('2.3', 3, {'type': 'chaine', 't': 'Le voyage d’un mot', 'l': ['En français : cadre', 'En japonais : kanbu', 'En chinois : 干部, gànbù']})
M.poser('3.1', 0, {'type': 'foule', 't': 'Un adulte sur onze', 'l': [['Sur onze adultes', 'environ un membre', 11, 1]], 'n': 'En foncé : le membre du Parti.'},
  {'type': 'barres', 't': 'Trois groupes de membres, fin 2025', 'l': [B('Paysans et éleveurs', '26 millions', 26), B('Retraités', '22 millions', 22), B('Ouvriers', '6,7 millions', 6.7)], 'max': 26.3, 'n': 'Sur 101,3 millions de membres. Les autres métiers ne sont pas dans la figure.'})
M.poser('3.1', 1, {'type': 'chaine', 't': 'Entrer au Parti', 'l': ['Une lettre', 'Deux parrains', 'Un stage', 'Une enquête sur la famille', 'Un vote', 'Un an d’essai']})
M.poser('3.2', 1, {'type': 'chiffres', 't': 'Plus on monte, moins ils sont', 'l': [['200', 'membres environ au Comité central'], ['24', 'élus au Bureau politique en 2022 ; moins aujourd’hui'], ['7', 'hommes au Comité permanent']]})
M.poser('3.4', 4, {'type': 'chiffres', 't': 'Deux nombres à garder', 'l': [['100 ans', 'au moins : la première étape du socialisme, selon le Parti'], ['1,4 milliard', 'de personnes : un marché que peu de pays ont']]})
M.poser('4.1', 0, {'type': 'foule', 't': 'Savoir lire en 1949', 'l': [['Sur cinq Chinois', 'environ quatre ne savent pas lire', 5, 4]], 'n': 'En foncé : ceux qui ne savent pas lire.'})
M.poser('4.1', 1, {'type': 'chiffres', 't': 'Un indice en moins', 'l': [['愛', 'forme traditionnelle : le cœur 心 est au milieu'], ['爱', 'forme simplifiée : il a disparu']]})
M.poser('4.1', 3, {'type': 'frise', 't': 'Trois dates', 'pts': [['1935', 'Une première liste de 324 caractères simplifiés, vite abandonnée.'], ['1956', 'La simplification commence. La langue commune est définie.'], ['1958', 'Le pinyin est adopté.']]})
M.poser('5.1', 2, {'type': 'barres', 't': 'Vivre plus longtemps', 'l': [B('Vers 1949', 'environ 35 ans', 35), B('À la fin des années 1970', 'plus de 60 ans', 60)], 'max': 60.5, 'n': 'Espérance de vie à la naissance.'},
  {'type': 'barres', 't': 'Les morts de la famine', 'l': [B('Études, au moins', '17 millions', 17), B('Études, au plus', '33 millions', 33)], 'max': 33.3, 'n': 'La plupart des études de population se placent entre ces deux nombres.'})
habiller(M, {'社': [['示', 'shì', 'le sens', 'l’autel'], ['土', 'tǔ', 'le sens', 'la terre']], '产': [], '党': []},
  {'1.1': '工', '1.2': '书', '1.3': '船', '2.1': '农', '2.2': '窑', '2.3': '同', '3.1': '党', '3.2': '会', '3.3': '争', '3.4': '市', '4.1': '字', '4.2': '词', '5.1': '问'})
if __name__ == '__main__':
    import sys, re
    if 'blocs' in sys.argv:
        for P in M.parties:
            for e in P['ecrans']:
                print(e['id'], [(i, b['k'], re.sub('<[^>]+>', '', b.get('t', '') or b.get('h', '') or b.get('c', ''))[:28], len(b.get('_', []))) for i, b in enumerate(e['blocs'])])
        sys.exit()
    M.emettre(figs_mots=('上海', '广州'))
