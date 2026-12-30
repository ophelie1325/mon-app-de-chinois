# -*- coding: utf-8 -*-
"""Les Qing (module 10), cours réécrit le 30 décembre 2026. Texte : textes/module-10-qing.md.
Les figures suivent un bloc désigné par ses premiers mots. Cartes : cartes/qing.json et cartes/qing2.json.
Figures : uniquement des chiffres et des dates présents dans le texte."""
import json, os
from hist_lib import Module, RACINE
from fonds import photo, oeuvre, WM, BYSA, BYSA3, BY2, DP, commons
# hanzi : (pinyin, sens, 'n' nom propre | 'm' mot qui peut se garder)
LEX = {
'东北': ('Dōngběi', 'Le Nord-Est de la Chine : Heilongjiang, Jilin et Liaoning.', 'n'),
'黑龙江': ('Hēilóngjiāng', 'Le fleuve Amour, « fleuve du dragon noir ». C’est aussi le nom d’une province.', 'n'),
'女真': ('Nǚzhēn', 'Les Jurchens, peuple du Nord-Est. En 1635, leur chef leur donne le nom de Mandchous.', 'n'),
'崇祯': ('Chóngzhēn', 'L’empereur Chongzhen, dernier empereur des Ming à Pékin.', 'n'),
'康熙': ('Kāngxī', 'L’empereur Kangxi, qui règne de 1661 à 1722.', 'n'),
'乾隆': ('Qiánlóng', 'L’empereur Qianlong, petit-fils de Kangxi. Il règne de 1735 à 1796.', 'n'),
'准噶尔': ('Zhǔngá’ěr', 'Les Dzoungars, des Mongols de l’Ouest. Aux XVIIᵉ et XVIIIᵉ siècles, ils ont leur propre État, puissant, dans le nord du Xinjiang d’aujourd’hui. On appelle ce pays la Dzoungarie.', 'n'),
'伯克': ('bókè', 'Les begs : des chefs musulmans des oasis du Xinjiang. Les Qing gouvernent avec eux.', 'n'),
'东印度公司': ('Dōng Yìndù gōngsī', 'La Compagnie britannique des Indes orientales : une société privée, soutenue par l’État britannique. Elle commerce avec l’Asie et gouverne une grande partie de l’Inde.', 'n'),
'马加尔尼': ('Mǎjiā’ěrní', 'Macartney, ambassadeur du roi d’Angleterre auprès de Qianlong, en 1793.', 'n'),
'道光': ('Dàoguāng', 'L’empereur Daoguang. Il règne de 1820 à 1850.', 'n'),
'义律': ('Yìlǜ', 'Charles Elliot, représentant britannique en Chine de 1836 à 1841.', 'n'),
'格莱斯顿': ('Géláisīdùn', 'Gladstone, jeune député en 1840, plus tard Premier ministre britannique.', 'n'),
'琦善': ('Qíshàn', 'Qishan, haut fonctionnaire envoyé à Canton à la place de Lin Zexu. Il négocie avec les Britanniques en 1841, puis il est arrêté.', 'n'),
'镇江': ('Zhènjiāng', 'Zhenjiang, là où le Yangtze croise le Grand Canal.', 'n'),
'南京条约': ('Nánjīng tiáoyuē', 'Le traité de Nankin, en 1842.', 'n'),
'耆英': ('Qíyīng', 'Qiying, membre de la famille impériale. Il signe le traité de Nankin au nom de l’empereur.', 'n'),
'天津条约': ('Tiānjīn tiáoyuē', 'Les traités de Tianjin, en 1858.', 'n'),
'咸丰': ('Xiánfēng', 'L’empereur Xianfeng. Il règne de 1850 à 1861.', 'n'),
'额尔金': ('É’ěrjīn', 'Lord Elgin, chef de l’expédition britannique. Il fait brûler le Yuanmingyuan en 1860.', 'n'),
'北京条约': ('Běijīng tiáoyuē', 'La convention de Pékin, en 1860.', 'n'),
'李鸿章': ('Lǐ Hóngzhāng', 'Li Hongzhang, haut fonctionnaire. Il a créé la flotte du Nord et signe le traité de Shimonoseki.', 'n'),
'康有为': ('Kāng Yǒuwéi', 'Kang Youwei, le lettré qui inspire les Cent Jours.', 'n'),
'溥仪': ('Pǔyí', 'Puyi, le dernier empereur. Il a deux ans en 1908.', 'n'),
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
'李自成': ('Lǐ Zìchéng', 'Li Zicheng, ancien employé des relais de poste, chef des paysans révoltés qui prennent Pékin en avril 1644.', 'n'),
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
'公行': ('gōngháng', 'Une guilde est une association de marchands. Celle de Canton a seule le droit de commercer avec les Européens.', 'n'),
'林满红': ('Lín Mǎnhóng', 'Lin Man-houng, historienne taïwanaise.', 'n'),
'林则徐': ('Lín Zéxú', 'Lin Zexu, commissaire impérial. Il fait détruire l’opium à Humen en 1839.', 'n'),
'虎门销烟': ('Hǔmén xiāoyān', 'La destruction de l’opium à Humen, en 1839.', 'n'),
'茅海建': ('Máo Hǎijiàn', 'Mao Haijian, historien chinois.', 'n'),
'罗志田': ('Luó Zhìtián', 'Luo Zhitian, historien chinois.', 'n'),
'不平等条约': ('bù píngděng tiáoyuē', 'Les traités inégaux.', 'n'),
'领事裁判权': ('lǐngshì cáipànquán', 'Le droit d’être jugé par son propre consul, le représentant de son pays dans un port.', 'n'),
'圆明园': ('Yuánmíngyuán', 'L’ancien Palais d’été, au nord-ouest de Pékin.', 'n'),
'下南洋': ('xià Nányáng', '« Descendre vers les mers du Sud » : partir vivre en Asie du Sud-Est.', 'n'),
'卖猪仔': ('mài zhūzǎi', 'La « vente des porcelets » : le trafic de travailleurs.', 'n'),
'陈兰彬': ('Chén Lánbīn', 'Chen Lanbin, chef de la commission d’enquête envoyée à Cuba en 1874.', 'n'),
'洪秀全': ('Hóng Xiùquán', 'Hong Xiuquan, chef des Taiping.', 'n'),
'太平天国': ('Tàipíng Tiānguó', 'Le « Royaume céleste de la Grande Paix ».', 'n'),
'曾国藩': ('Zēng Guófān', 'Zeng Guofan, lettré et chef d’armée contre les Taiping.', 'n'),
'丁戊奇荒': ('Dīng-Wù qíhuāng', 'La grande famine de 1876-1879. Dans l’ancien calendrier, chaque année porte un nom de deux caractères : 1877 est une année ding, 1878 une année wu. Ce sont les deux pires.', 'n'),
'白莲教': ('Báiliánjiào', 'Le Lotus blanc : un mouvement religieux populaire, souvent interdit. Sous ce nom, des révoltés se soulèvent dans les montagnes du centre de la Chine à la fin du XVIIIᵉ siècle.', 'n'),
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

'光绪': ('Guāngxù', 'L’empereur Guangxu.', 'n'),
'戊戌变法': ('Wùxū biànfǎ', 'Les réformes des Cent Jours, en 1898.', 'n'),
'谭嗣同': ('Tán Sìtóng', 'Tan Sitong, réformateur exécuté en 1898.', 'n'),
'新政': ('xīnzhèng', 'Les « nouvelles politiques », à partir de 1901.', 'n'),
'科举': ('kējǔ', 'Les examens impériaux : pendant 1 300 ans, la grande porte pour devenir fonctionnaire. Il fallait connaître par cœur les textes classiques. Abolis en 1905.', 'n'),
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
'烟': ('yān', 'fumée ; tabac, cigarette', 'm'), '锡伯': ('Xībó', 'Les Sibe, un peuple du Nord-Est.', 'n'),
'袁伟时': ('Yuán Wěishí', 'Yuan Weishi, historien chinois. En janvier 2006, son article critique les manuels scolaires.', 'n'), '张海鹏': ('Zhāng Hǎipéng', 'Zhang Haipeng, historien chinois. En 2006, il répond à Yuan Weishi.', 'n'),
'国家': ('guójiā', 'pays, État', 'm'),
'百年国耻': ('bǎinián guóchǐ', '« Cent ans de honte nationale », de 1839 à 1949.', 'n'),
'民族复兴': ('mínzú fùxīng', 'Le « renouveau national ».', 'n'),
# villes des cartes
'北京': ('Běijīng', 'Pékin.', 'n'), '拉萨': ('Lāsà', 'Lhassa.', 'n'), '台湾': ('Táiwān', 'Taïwan.', 'n'), '香港': ('Xiānggǎng', 'Hong Kong.', 'n'),
'广西': ('Guǎngxī', 'Le Guangxi, dans le Sud.', 'n'), '南京': ('Nánjīng', 'Nankin.', 'n'), '山西': ('Shānxī', 'Le Shanxi, « à l’ouest des monts ».', 'n'), '山东': ('Shāndōng', 'Le Shandong, « à l’est des monts ».', 'n'),
'汉城': ('Hànchéng', 'Séoul, sous son ancien nom chinois. Aujourd’hui, on dit 首尔 (Shǒu’ěr).', 'n'), '威海卫': ('Wēihǎiwèi', 'Weihaiwei, base de la flotte du Nord. Aujourd’hui, la ville s’appelle Weihai.', 'n'),
}
M = Module('qing', 'module-10-qing.md', LEX, montre='4', ordre=True)
_c = lambda n: json.load(open(os.path.join(RACINE, 'outils/histoire/cartes', n), encoding='utf-8'))
G, N = _c('qing.json'), _c('qing2.json')
NE = 'Relief, côtes et fleuves : Natural Earth.'
CLIO = 'Données : Cliopatria (Bennett et al., 2025, CC BY 4.0), simplifiées. '
LIEN = ['Cliopatria', 'https://github.com/Seshat-Global-History-Databank/cliopatria', 'Licence CC BY 4.0', 'https://creativecommons.org/licenses/by/4.0/']
TOUCHE = 'Les lieux entourés se touchent.'
B = lambda t, v, n: [t, v, n]
def asie(t, vb, z, villes, noms=(), n='', type='carte', **plus):
    """La carte d’Asie, recadrée sur vb."""
    return {'type': type, 't': t, 'img': 'img/histoire/qing-etendue.webp', 'vb': vb, 'im': [0, 0, 358, 290], 'z': z, 'cote': G['A']['land'], 'eau': G['A']['riv'], 'aide': TOUCHE, 'noms': [list(x) for x in noms], 'villes': villes, 'n': (n + ' ' + NE).strip(), **plus}
def neuf(quoi, img, t, villes, noms=(), n='', type='carte', **plus):
    """Un fond de qing2.json. Les noms se placent par la clé de leur point."""
    F = N[quoi]
    return {'type': type, 't': t, 'img': f'img/histoire/{img}.webp', 'vb': F['vb'], 'cote': F['land'], 'eau': F['riv'], 'aide': TOUCHE, 'noms': [list(x) for x in noms], 'villes': villes, 'n': (n + ' ' + NE).strip(), **plus}
def pa(cle, nom, dx, dy, a='start', *reste): return [*N['A']['pts'][cle], nom, dx, dy, a, *reste]
def pt(fond, cle, nom, dx, dy, a='start', *reste): return [*N[fond]['pts'][cle], nom, dx, dy, a, *reste]
def nm(fond, cle, nom, k='l', dx=0, dy=0):
    x, y = N[fond]['pts'][cle]; return [k, round(x + dx, 1), round(y + dy, 1), nom]

# ---- Partie 1
M.poser('1.1', 'Un peuple voisin des Ming.', neuf('nordest', 'qing-nordest', 'Le pays des Jurchens', [
  pt('nordest', 'jurchens', 'Les Jurchens', -9, 14, 'middle', '女真', 'Ils cultivent la terre, chassent et élèvent des chevaux. Ils vendent aux Ming des fourrures et du ginseng.'), pt('nordest', 'pekin', 'Pékin', -7, 4, 'end', '北京', 'La capitale des Ming. Les Mandchous y entrent en juin 1644.'), pt('nordest', 'shanhai', 'Passe de Shanhai', 5, 13)],
  [nm('nordest', 'khingan', 'Grand Khingan', 'l', -24, -6), nm('nordest', 'changbai', 'Monts Changbai', 'l', 26, -26), nm('nordest', 'amour', 'Amour', 'e', 50, 30), nm('nordest', 'plaine', 'Plaine du Nord-Est', 'l', -2, -4), nm('nordest', 'ming', 'Les Ming', 'l', 14, 2), nm('nordest', 'coree', 'Corée')],
  'Zones approximatives, d’après les montagnes et la plaine d’aujourd’hui.', zones=[['foret', N['nordest']['foret']], ['plaine', N['nordest']['plaine']]], cle=[['foret', 'Montagnes et forêts'], ['plaine', 'Plaine fertile']]))
M.poser('1.1', 'Ainsi, ce n’est pas seulement', photo('Des soldats de la bannière bleue', oeuvre('banniere-bleue', 'Peinture : des rangs serrés de soldats en armure bleue et casque pointu, avec des drapeaux rouges.', 'Ce sont les soldats d’une seule des huit bannières. Ils défilent devant l’empereur Qianlong, au XVIIIᵉ siècle, plus de cent ans après leur création.', commons(''), WM + 'Emperor_qianlong_blue_banner.jpg', DP)))
M.poser('1.1', 'Mais ils sont très peu', {'type': 'foule', 't': 'Une personne sur cinquante environ', 'gens': 1, 'l': [['Sur 100 habitants', '2 dans les bannières', 100, 2]], 'n': 'En rouge : les Huit Bannières, 1,3 à 2,4 millions de personnes vers 1648. En clair : la Chine, plus de 100 millions d’habitants.'})
M.poser('1.2', 'Pendant que les Mandchous', {'type': 'voies', 't': 'Deux histoires en même temps', 'c': ['Les Mandchous', 'Les Ming et les révoltes'], 'l': [
  ['1601', 'Nurhaci crée les bannières.', 0], ['1635-1636', 'Hong Taiji choisit les noms Mandchou et Qing.', 0], ['Années 1630', 'Sécheresses, famines, révoltes de paysans.', 1], ['Avril 1644', 'Li Zicheng prend Pékin. Le dernier empereur des Ming à Pékin se suicide.', 1], ['Juin 1644', 'Les deux histoires se rejoignent : avec l’aide d’un général des Ming, les Mandchous entrent dans Pékin.', 2]]})
M.poser('1.2', 'Alors, comment les Mandchous', photo('La passe de Shanhai', oeuvre('shanhaiguan', 'Une énorme porte de brique, avec un pavillon rouge et vert au-dessus.', 'La porte que gardait Wu Sangui, aujourd’hui. Qui la tient ferme ou ouvre la route de Pékin.', commons('BenBenW'), WM + 'Shanhaiguan.jpg', BY2)))
M.poser('1.2', 'Il choisit les Mandchous.', asie('Quarante ans de conquête', '132 90 196 178', 0.6, [
  pa('pekin', 'Pékin', -5, 2, 'end', '北京', 'Prise par les paysans de Li Zicheng en avril 1644, puis par les Mandchous en juin.'), pa('shanhai', 'Passe de Shanhai', 5, -3), pa('nankin', 'Nankin', -5, 2, 'end', '南京', 'Les armées des Qing prennent la ville en 1645.'),
  pa('jiangyin', 'Jiangyin', 5, -2.5), pa('jiading', 'Jiading', 5, 5.5), pa('taiwan', 'Taïwan', 5, 7, 'start', '台湾', 'Zheng Chenggong en chasse les Hollandais en 1662. Les Qing prennent l’île en 1683.')],
  [['e', 214, 212, 'Yangtze'], ['l', 170, 236, 'Sud-Ouest']], 'Contours approximatifs, connus seulement à quelques dates. ' + CLIO, 'glisse', ans=[1643, 1645, 1650, 1662, 1677, 1683], tr=N['A']['conquete'], debut=1, jouer='Voir la conquête avancer', lien=LIEN,
  leg=['Avant la prise de Pékin : les Mandchous tiennent le Nord-Est, avec les Mongols du Sud. En 1644, ils entrent dans Pékin.', 'Les armées des Qing descendent vers le Yangtze et prennent Nankin. La natte est imposée. Jiading et Jiangyin se soulèvent.', 'Des princes des Ming se replient de plus en plus loin, vers le Sud-Ouest.', 'Le dernier de ces princes est exécuté. La même année, Zheng Chenggong prend Taïwan aux Hollandais.', 'Le Sud échappe en partie aux Qing : les trois seigneurs se révoltent, dont Wu Sangui.', 'La révolte est écrasée depuis 1681. Les Qing prennent Taïwan : plus personne ne leur dispute le pays.']))
M.poser('1.2', 'Prendre Pékin ne suffit', photo('Le front rasé et la natte', oeuvre('barbier-natte', 'Photo ancienne : dans la rue, un barbier rase la tête d’un homme assis, qui porte une longue natte.', 'Un barbier dans une rue de Hankou, dans le Hubei. La photo date de 1874 : plus de deux siècles après l’ordre de 1645, la coiffure est toujours là.', 'Photo Adolf Boyarsky, Wikimedia Commons (recadrée)', WM + 'Barber_on_the_Street_Shaving_Male_Customer._Hankou,_Hubei_Province,_China,_1874_WDL1944.png', DP)))
M.poser('1.3', 'Vous venez de voir', {'type': 'glisse', 't': 'L’empire s’agrandit, date par date', 'img': 'img/histoire/qing-etendue.webp', 'vb': '0 0 358 290', 'cote': G['A']['land'], 'eau': G['A']['riv'], 'aide': TOUCHE, 'debut': 1,
  'ans': [1637, 1645, 1683, 1697, 1760, 1800], 'tr': list(G['A']['steps'].values()),
  'leg': ['Mandchous et Mongols du Sud, avant la prise de Pékin.', 'Pékin est prise en juin 1644. Le Sud résiste encore.', 'Le Sud est conquis, puis Taïwan en 1683.', 'La Mongolie du Nord se place sous leur autorité en 1691, contre les Dzoungars.', 'La Dzoungarie et le bassin du Tarim sont conquis entre 1755 et 1759.', 'Le Tibet apparaît sur cette carte. Une armée y entre pourtant dès 1720, et les représentants de l’empereur s’installent vers 1728.'],
  'noms': [['l', 84, 163, 'Plateau tibétain'], ['l', 196, 97, 'Désert de Gobi'], ['l', 62, 127, 'Bassin du Tarim'], ['l', 168, 74, 'Mongolie du Nord'], ['e', 178, 137, 'Fleuve Jaune'], ['e', 214, 212, 'Yangtze'], ['e', 232, 28, 'Amour']],
  'villes': [[238, 126.8, 'Pékin', 6, 4, 'start', '北京', 'Prise par les paysans de Li Zicheng en avril 1644, puis par les Mandchous en juin.'], [*N['A']['pts']['dzoung'], 'Dzoungars', 0, -10, 'middle', '准噶尔', 'Leur pays, la Dzoungarie, est dans le nord du Xinjiang d’aujourd’hui. Les Qing le conquièrent entre 1755 et 1759.'], [271.7, 108.3, 'Shenyang', 6, 4, 'start'], [231.5, 244.1, 'Canton', -6, 11, 'end'],
             [97.1, 195.8, 'Lhassa', -2, 14, 'middle', '拉萨', 'Les Dzoungars l’occupent en 1717. Une armée des Qing les en chasse en 1720. Vers 1728, des représentants de l’empereur, les ambans, s’y installent.'], [279.7, 234.3, 'Taïwan', 2, 15, 'start', '台湾', 'Les Hollandais en sont chassés en 1662. Les Qing prennent l’île en 1683.']],
  'n': 'Contours approximatifs, connus seulement aux six dates. ' + CLIO + NE, 'lien': LIEN})
M.poser('1.3', 'L’empereur change aussi', photo('Lhassa, au Tibet', oeuvre('potala', 'Grand palais blanc et rouge, bâti en haut d’une colline.', 'Le Potala, palais des dalaï-lamas, aujourd’hui. Les Qing ne l’ont pas remplacé : ils ont gouverné avec le pouvoir tibétain.', commons('Antoine Taveneaux'), WM + 'Potala_Palace,_August_2009.jpg', BYSA3)))
M.poser('1.4', 'Pendant que les armées', {'type': 'barres', 't': 'La population triple en deux siècles', 'l': [B('Vers 1650', '140 millions', 140), B('Fin du XVIIIᵉ siècle', 'plus de 300 millions', 300), B('Vers 1850', '430 à 450 millions', 440)], 'max': 450, 'n': 'Estimations.'})
M.poser('1.4', 'Où vivre, quand', {'type': 'chaine', 't': 'Quand on défriche les pentes', 'l': ['On coupe les arbres.', 'La terre glisse.', 'Les rivières s’ensablent.', 'Les champs d’en bas sont recouverts.']})
M.poser('1.5', 'Premier visage', photo('Le dictionnaire de Kangxi', oeuvre('kangxi', 'Trois piles de livres anciens à couverture de papier brun.', 'Des éditions anciennes, au musée du Dictionnaire chinois. Il fallait des dizaines de volumes pour plus de 47 000 caractères.', commons('Underbar dk', True), WM + 'Kangxi_Dictionary_-_Chinese_Dictionary_Museum_2.JPG', BYSA)))
M.poser('1.5', 'Second visage', {'type': 'chiffres', 't': 'Des livres par milliers', 'l': [['47 000', 'caractères et plus dans le dictionnaire de Kangxi'], ['3 500', 'ouvrages environ recopiés à la main'], ['Des milliers', 'de titres interdits, détruits ou retouchés']]})

# ---- Partie 2
M.poser('2.1', 'Tout commence par', photo('Les comptoirs étrangers de Canton', oeuvre('canton', 'Peinture : une rangée de maisons blanches à l’occidentale au bord du fleuve, avec des drapeaux.', 'Ces maisons blanches au bord du fleuve sont les comptoirs où logent et travaillent les marchands étrangers. Peinture attribuée à Lam Qua, un peintre de Canton, entre 1825 et 1835.', commons(''), WM + 'Foreign_factories,_Canton.jpg', DP)))
M.poser('2.1', 'Seconde solution', {'type': 'carte', 't': 'La route de l’opium', 'img': 'img/histoire/route-opium.webp', 'vb': '0 60 358 302', 'cote': G['B']['land'], 'eau': G['B']['riv'], 'route': G['B']['sea'], 'aide': TOUCHE,
  'noms': [['l', 34, 134, 'Bengale'], ['l', 212, 128, 'Empire des Qing'], ['e', 214, 88, 'Yangtze']],
  'villes': [[36, 162.1, 'Calcutta', 2, -9, 'start'], [234.6, 160.6, 'Canton', 7, -3, 'start', '广州', 'À partir de 1757, c’est le seul port où les navires européens peuvent acheter et vendre.'], [159.5, 357, 'Singapour', 8, -4, 'start']],
  'n': 'Trajet schématique. ' + NE})
M.poser('2.1', 'Le trafic grandit', {'type': 'foule', 't': 'L’opium qui entre en Chine, par an', 'l': [['Vers 1790', '4 000 caisses', 4, 0], ['Vers 1839', '40 000 caisses', 40, 0]], 'n': 'Une case représente environ 1 000 caisses.', 'gros': 1})
M.poser('2.2', '1839 : Lin Zexu', photo('Humen, 1839', oeuvre('humen', 'Maquette : de grands bassins au bord de l’eau, entourés d’ouvriers, de soldats et de drapeaux.', 'La destruction de l’opium, en maquette. Musée d’Histoire de Hong Kong.', commons('Gary Todd'), WM + 'Model_Showing_Destruction_of_Opium,_1839_(10097957635).jpg')))
M.poser('2.2', 'Cependant, tous', {'type': 'duo', 't': 'Avril 1840 : neuf voix d’écart à Londres', 'a': [262, 'contre la politique du gouvernement'], 'b': [271, 'pour la laisser continuer'], 'n': 'Vote d’une motion contre la politique du gouvernement britannique.'})
_an = lambda cle, r: anneau(N['A']['pts'][cle], r)
def anneau(c, r):
    import math
    return 'M' + 'L'.join(f'{c[0] + r * math.cos(k * math.pi / 16):.1f} {c[1] + r * math.sin(k * math.pi / 16):.1f}' for k in range(32)) + 'Z'
M.poser('2.2', 'La flotte arrive', asie('La guerre remonte vers le nord', '186 112 124 164', 0.42, [
  pa('canton', 'Canton', -4, 1.5, 'end', '广州', 'Lin Zexu y arrive en mars 1839. En janvier 1841, les Britanniques prennent les forts qui gardent la rivière.'), pa('humen', 'Humen', 4, 4, 'start'), pa('dagu', 'Dagu', 4, 2, 'start'), pa('pekin', 'Pékin', -3, -3, 'end', '北京', 'La cour prend peur en août 1840 : des navires britanniques sont arrivés près de Tianjin.'),
  pa('xiamen', 'Xiamen', -3.5, 1.5, 'end'), pa('dinghai', 'Dinghai', 3, 5, 'middle'), pa('zhenjiang', 'Zhenjiang', 4, -2.5, 'start', '镇江', 'Le Yangtze y croise le Grand Canal, par où le grain du Sud monte vers Pékin. Prise en juillet 1842.'), pa('nankin', 'Nankin', -4, 2.5, 'end', '南京', 'Les navires britanniques sont devant la ville en août 1842. Le traité y est signé le 29 août.')],
  [['e', 222, 190, 'Yangtze']], '', 'glisse', ans=['Juin 1839', 'Août 1840', 'Janv. 1841', 'Fin 1841', 'Juil. 1842', 'Août 1842'], debut=1, jouer='Suivre la guerre',
  tr=[_an('humen', 9), _an('dagu', 9), _an('canton', 9), _an('xiamen', 9) + _an('dinghai', 9), _an('zhenjiang', 8), _an('nankin', 8)],
  leg=['Lin Zexu fait détruire l’opium à Humen.', 'Des navires britanniques arrivent à Dagu, à l’entrée de la rivière qui mène à Tianjin, puis vers Pékin. L’empereur démet Lin Zexu et envoie Qishan.', 'Près de Canton, les Britanniques prennent les forts de la rivière. Qishan négocie, mais personne ne veut de son accord.', 'La guerre reprend. Les Britanniques attaquent des ports de la côte.', 'Ils remontent le Yangtze et prennent Zhenjiang : la route du grain vers Pékin est coupée.', 'Leurs navires sont devant Nankin. La cour signe le traité.']))
M.poser('2.3', 'céder l’île de Hong Kong', {'type': 'carte', 't': '1842 : cinq ports ouverts, une île cédée', 'img': 'img/histoire/ports-1842.webp', 'vb': '178 56 164 132', 'z': 0.55, 'cote': G['B']['land'], 'eau': G['B']['riv'], 'aide': TOUCHE,
  'noms': [['e', 222, 86, 'Yangtze'], ['e', 210, 152, 'Rivière des Perles']],
  'villes': [[234.6, 160.6, 'Canton', -4, 1, 'end', '广州', 'Seul port ouvert aux Européens depuis 1757. En 1842, quatre autres s’ouvrent.'], [272, 145.6, 'Xiamen', -4, 1, 'end', None, None, 'p'], [280.3, 130.2, 'Fuzhou', -4, 1, 'end', None, None, 'p'], [294.2, 94, 'Ningbo', -4, 3, 'end', None, None, 'p'], [292.4, 81.7, 'Shanghai', 5, 0, 'start', None, None, 'p'], [242.3, 168, 'Hong Kong', 5, 3.5, 'start', '香港', 'L’île est cédée en 1842, par le traité de Nankin. Kowloon, en face, est cédé en 1860.', 'c']],
  'n': 'Ronds rouges : ports ouverts. Carré bleu : île cédée. ' + NE})
M.poser('2.3', 'Le négociateur français', photo('Ce qui reste du Yuanmingyuan', oeuvre('yuanmingyuan', 'Blocs de pierre sculptés, tombés dans l’herbe, près d’un ancien bassin.', 'Les ruines aujourd’hui, dans la partie de style européen.', commons('我乃野云鹤'), WM + 'Haiyantang_ruins_in_Yuanmingyuan.jpg', BYSA)))
M.poser('2.3', 'confirmer les traités', asie('1858-1860 : ce que prend la Russie', '196 0 162 140', 0.56, [
  pa('vladivostok', 'Vladivostok', -5, 5, 'end'), pa('aigun', 'Aigun', -5, 2, 'end'), pa('pekin', 'Pékin', -5, 4, 'end', '北京', 'Les alliés sont aux portes de la ville quand la cour signe, en octobre 1860.')],
  [['e', 306, 58, 'Amour'], ['e', 299, 76, 'Oussouri'], ['l', 262, 74, 'Empire des Qing'], ['l', 228, 20, 'Russie']], 'Contours approximatifs. ' + CLIO, zones=[['rouge', N['A']['amour']], ['bleu', N['A']['oussouri']]], cle=[['rouge', 'Rive gauche de l’Amour, 1858'], ['bleu', 'Est de l’Oussouri, 1860']], lien=LIEN),
  neuf('hk', 'qing-hongkong', '1842-1860 : ce que prennent les Britanniques', [], [nm('hk', 'ile', 'Île de Hong Kong', 'l', 4, 22), nm('hk', 'kowloon', 'Kowloon', 'l', 34, -14), nm('hk', 'continent', 'Empire des Qing')], 'Côtes d’aujourd’hui : une partie a été gagnée sur la mer depuis.', zones=[['or', N['hk']['ile']], ['rouge', N['hk']['kowloon']]], cle=[['or', 'Cédée en 1842'], ['rouge', 'Cédé en 1860']]))
M.poser('2.4', 'En Chine, la terre', neuf('departs', 'qing-departs', 'Du Fujian et du Guangdong vers le monde', [
  pt('departs', 'chine', 'Sud de la Chine', -14, -8, 'start'), pt('departs', 'asieSE', 'Asie du Sud-Est', 6, 4, 'start', '下南洋', 'On s’y installe depuis des siècles : c’est « descendre vers les mers du Sud ».'), pt('departs', 'californie', 'Californie', -4, -7, 'end'), pt('departs', 'cuba', 'Cuba', -2, -8, 'middle'), pt('departs', 'perou', 'Pérou', -5, 9, 'end')],
  [], 'Trajets schématiques. Celui de Cuba n’est pas dessiné.', route=N['departs']['route']))
M.poser('2.4', 'Que fait l’État chinois', {'type': 'chiffres', 't': 'Vers Cuba, de 1847 à 1874', 'l': [['140 000', 'travailleurs chinois et plus'], ['8 ans', 'de contrat, souvent signé trompé ou forcé'], ['1 100', 'témoignages et plus recueillis en 1874']]})
M.poser('2.4', 'La Californie', photo('Sur le chantier, en Californie', oeuvre('rail-californie', 'Photo ancienne : des hommes à chapeau travaillent au milieu de gros rochers.', 'Des ouvriers chinois près du tunnel du Sommet, entre 1865 et 1867 : il faut ouvrir la montagne.', 'Photo Alfred A. Hart, Wikimedia Commons (recadrée)', WM + 'Chinese_railroad_workers_near_Summit_Tunnel,_California,_1865–1867.jpg', DP)))

# ---- Partie 3
M.poser('3.1', 'La première grande révolte', photo('Les collines calcaires du Guangxi', oeuvre('karst-yangshuo', 'Un rocher raide couvert de buissons se dresse derrière un champ de riz mûr.', 'Près de Yangshuo, dans le Guangxi, en 2012. Le rocher se dresse tout droit : on ne cultive que le peu de terrain plat, à son pied.', commons('Gerd Eichmann'), WM + 'Yangshuo-Landpartie-92-Reisfeld-Berge-2012-gje.jpg', BYSA)),
  asie('Du Guangxi à Nankin', '160 112 150 150', 0.52, [pa('nankin', 'Nankin', -5, 1.5, 'end', '南京', 'Les Taiping la prennent en 1853. C’est leur capitale pour onze ans.'), pa('changshu', 'Changshu', 4, 4, 'start'), pa('pekin', 'Pékin', -5, 1.5, 'end'), pa('canton', 'Canton', 4, 4, 'start'), pa('guangxi', 'Guangxi', 0, 10, 'middle', '广西', 'Les Taiping partent d’ici, en 1851.', None)],
  [['e', 222, 190, 'Yangtze']], 'Limites du Guangxi : celles d’aujourd’hui.', zones=[['or', N['A']['prov']['Guangxi']]]))
M.poser('3.1', 'En 1864, Nankin', photo('La reprise de Nankin, vue par les vainqueurs', oeuvre('reprise-nankin', 'Peinture : une armée entoure une grande ville fermée par une longue muraille ; des drapeaux partout.', 'Les armées des Qing reprennent la ville. Wu Youru a peint cette scène en 1886, vingt-deux ans après.', commons('', True), WM + 'Regaining_Jinling.jpg', DP)))
M.poser('3.1', 'Combien de morts', {'type': 'barres', 't': 'Deux estimations des morts', 'l': [B('Étrangers de l’époque', '20 à 30 millions', 30), B('Démographes chinois', '70 millions ou plus', 70)], 'max': 72, 'n': 'La première n’a pas de vraie base. La seconde compare les registres.'})
M.poser('3.2', 'La guerre des Taiping', asie('Cinq provinces sans pluie', '176 100 112 100', 0.38, [pa('shanxi', 'Shanxi', 0, 7.5, 'middle', '山西', 'La province la plus touchée. Elle est entourée de montagnes, sans canal ni chemin de fer.', None), pa('pekin', 'Pékin', 3, -2, 'start'), pa('shanghai', 'Shanghai', -3, 1.5, 'end')],
  [['l', 200, 163, 'Shaanxi'], ['l', 229, 171, 'Henan'], ['l', 251, 150, 'Shandong'], ['l', 233, 138, 'Zhili'], ['e', 190, 121, 'Fleuve Jaune'], ['e', 226, 191, 'Yangtze']], 'Limites des provinces d’aujourd’hui. Le Zhili, autour de Pékin, correspond à peu près au Hebei.', zones=[['or', N['A']['prov']['cinq']], ['rouge', N['A']['prov']['Shanxi']]], cle=[['or', 'Provinces touchées'], ['rouge', 'La plus atteinte']]))
M.poser('3.2', 'Que se passe-t-il', {'type': 'foule', 't': 'Cinq provinces, 108 millions d’habitants', 'l': [['Morts en trois ans', '9,5 à 13 millions', 108, 13]], 'n': 'Un carré représente environ 1 million de personnes. En foncé : l’estimation haute des morts.'})
M.poser('3.2', 'Quelque chose de nouveau', photo('Une gravure de 1878', oeuvre('famine-1878', 'Gravure : devant une porte, un petit enfant est tiré entre deux adultes. Une famille en habits rapiécés, un homme bien habillé qui regarde.', 'Des familles affamées vendent leurs enfants. Un dessinateur chinois a fait cette image, publiée par un comité de secours : elle doit convaincre de donner.', commons(''), WM + 'Famine_Victims_Selling_Their_Children_from_The_Famine_in_China,_Illustrations_by_a_Native_Artist_(1878).jpg', DP)),
  {'type': 'barres', 't': 'L’argent des secours, en millions de taels', 'l': [B('Impôts abandonnés', 'plus de 18', 18), B('Distribué par l’État', 'plus de 5', 5), B('Collecté par des particuliers', 'plus de 1', 1)], 'max': 18.5})
M.poser('3.3', 'des arsenaux', photo('La fierté de la flotte du Nord', oeuvre('dingyuan', 'Photo ancienne d’un grand navire de guerre à deux mâts et deux cheminées.', 'Le Dingyuan, un cuirassé acheté à l’Allemagne. En 1894, il va combattre le Japon.', commons(''), WM + 'Dingyuan_(ship,_1884)_-_NH_1926_-_cropped.jpg', DP)))
M.poser('3.3', 'Neuf mois de guerre', neuf('merjaune', 'qing-mer-jaune', 'La guerre, étape par étape', [
  pt('merjaune', 'seoul', 'Séoul', 8, 4, 'start', '汉城', 'L’armée japonaise occupe le palais du roi de Corée en juillet 1894.'), pt('merjaune', 'portarthur', 'Port-Arthur', -8, 1, 'end', '旅顺', 'Les Japonais prennent ce port de guerre en novembre 1894, puis massacrent les habitants pendant plusieurs jours.'),
  pt('merjaune', 'weihaiwei', 'Weihaiwei', -8, 12, 'end', '威海卫', 'Encerclée dans cette base, la flotte du Nord est détruite en février 1895.'), pt('merjaune', 'shimonoseki', 'Shimonoseki', -7, 14, 'end'), pt('merjaune', 'taiwan', 'Taïwan', 12, 2, 'start', '台湾', 'Le traité la cède au Japon en 1895. Ses habitants résistent pendant cinq mois.'), pt('merjaune', 'pekin', 'Pékin', -8, 4, 'end')],
  [nm('merjaune', 'merjaune', 'Mer Jaune', 'e', 14, 84), nm('merjaune', 'coree', 'Corée', 'l', 4, 12), nm('merjaune', 'japon', 'Japon'), nm('merjaune', 'liaodong', 'Liaodong', 'l', 4, -18), ['l', 74, 220, 'Empire des Qing'], nm('merjaune', 'shandong', 'Shandong', 'l', -4, 20)],
  'Le cercle montre le lieu de chaque étape.', 'glisse', ans=['Juil. 1894', 'Sept. 1894', 'Nov. 1894', 'Févr. 1895', 'Avril 1895', 'Oct. 1895'], tr=N['merjaune']['tr'], debut=1, jouer='Suivre la guerre',
  leg=['Les soldats japonais occupent le palais royal de Séoul. La guerre est déclarée le 1ᵉʳ août.', 'Bataille de la mer Jaune : la flotte du Nord perd cinq navires.', 'Les Japonais prennent Port-Arthur et massacrent les habitants.', 'Ce qui reste de la flotte est détruit à Weihaiwei. L’amiral Ding Ruchang se suicide.', 'Le traité est signé à Shimonoseki, un port japonais.', 'Taïwan, cédée au Japon par le traité, a résisté cinq mois.']))
M.poser('3.4', 'Que se passe-t-il après', neuf('golfe', 'qing-golfe', 'Du Shandong à Pékin', [
  pt('golfe', 'pekin', 'Pékin', -7, 0, 'end', '北京', 'Le quartier des légations y est assiégé 55 jours, puis huit armées entrent dans la ville le 14 août 1900.'), pt('golfe', 'tianjin', 'Tianjin', -7, 5, 'end'), pt('golfe', 'dagu', 'Forts de Dagu', 8, 1, 'start'), pt('golfe', 'jiaozhou', 'Baie de Jiaozhou', 8, 6, 'start'), pt('golfe', 'portarthur', 'Port-Arthur', 8, 5, 'start', '旅顺', 'Rendu à la Chine en 1895 sous la pression de la Russie, qui s’y installe ensuite elle-même.'), pt('golfe', 'shandong', 'Shandong', 0, 18, 'middle', '山东', 'C’est là que les Boxers s’organisent.', None)],
  [nm('golfe', 'liaodong', 'Liaodong')], 'Limites du Shandong : celles d’aujourd’hui.', zones=[['or', N['golfe']['shandong']]]))
M.poser('3.4', 'Le siège est fini', photo('Après le siège', oeuvre('legation', 'Photo ancienne : l’entrée d’une légation derrière un mur abîmé, des gravats et des charrettes.', 'L’entrée barricadée de la légation britannique, à Pékin, en août 1900 : la ville vient d’être prise.', 'Photo C. A. Killie, Wikimedia Commons', WM + 'Sikh_troops_in_front_of_the_barricaded_entrance_to_the_British_Legation_during_the_Boxer_Rebellion,_Peking,_August_1900.jpg', DP)))
M.poser('3.4', 'payer 450 millions', {'type': 'barres', 't': 'Ce que la Chine doit payer', 'l': [B('Le montant fixé en 1901', '450 millions de taels', 450), B('Avec les intérêts, sur 39 ans', 'environ 982 millions', 982)], 'max': 1000})
M.poser('3.5', 'L’écran précédent', {'type': 'compare', 't': 'Deux défaites, deux tentatives', 'c': ['Première tentative', 'Seconde tentative'], 'l': [['Après quelle défaite ?', '1895, contre le Japon', '1900, contre les huit armées'], ['Qui réforme ?', 'L’empereur Guangxu et des lettrés', 'Cixi elle-même'], ['Quand ?', 'L’été 1898', 'De 1901 à 1911'], ['Résultat', 'Arrêtée au bout de cent jours', 'Profonde, mais elle se retourne contre la dynastie']]})
M.poser('3.5', '1905 : la fin des examens', photo('Un lieu d’examen, à Canton', oeuvre('cellules', 'Photo ancienne : une longue allée de pierre et, de chaque côté, des rangées de petites cellules.', 'Chaque petite cellule est pour un candidat ; il y reste enfermé pour écrire. La photo date de 1873, mais on passait encore l’examen ainsi trente ans plus tard.', commons(''), WM + 'Exam_cells-large.jpg', DP)))
M.poser('3.5', 'les officiers de l’armée', {'type': 'frise', 't': 'Treize ans de réformes', 'pts': [['Été 1898', 'Les Cent Jours.'], ['21 septembre 1898', 'Cixi reprend le pouvoir.'], ['1901', 'Elle lance à son tour les « nouvelles politiques ».'], ['Septembre 1905', 'Les examens impériaux sont abolis.'], ['1909', 'Des assemblées sont élues dans les provinces.'], ['Mai 1911', 'La cour prend les chemins de fer. Le Sichuan se révolte.'], ['Octobre 1911', 'Wuchang : la dynastie va tomber.']]})

# ---- Parties 4 et 5
M.poser('4.1', 'Une fois à Pékin', photo('Deux langues sur la même enseigne', oeuvre('enseigne', 'Panneau bleu à cadre rouge : à gauche trois caractères chinois, à droite des lettres mandchoues, écrites de haut en bas.', 'Une porte de la Cité interdite : le chinois à gauche, le mandchou à droite.', commons('', True), WM + 'Publicdomainpictures-plaque-19570.jpg')))
M.poser('4.1', 'Une langue très proche', asie('1764 : la longue marche des Sibe', '34 40 270 130', 0.75, [[271.5, 108.4, 'Shenyang', 0, 15, 'middle'], [238, 126.8, 'Pékin', -5, 4, 'end'], [63, 89.5, 'Vallée de l’Ili', 4, 17, 'middle', '锡伯', 'Dans l’ouest du Xinjiang. Les descendants des soldats sibe y vivent encore, et une partie d’entre eux parlent le sibe.']],
  [['l', 170, 92, 'Mongolie'], ['l', 96, 122, 'Xinjiang']], 'Trajet schématique, par la Mongolie.', route='M271.5 108.4L252 88L232.6 75.8L188.3 72L141.9 72L106.9 74L82 82L63 89.5'))
M.poser('4.1', 'Au départ, de vieux mots', {'type': 'chaine', 't': 'L’aller-retour d’un mot : jīngjì', 'l': ['En Chine, au départ : « gouverner et aider le peuple »', 'Au Japon, après 1868 : « économie »', 'De retour en Chine, après 1895 : « économie »']})
M.poser('4.2', '国', {'type': 'formes', 't': 'Quatre façons d’écrire « pays »', 'l': [['或', 'Au départ'], ['國', 'Taïwan, Hong Kong'], ['囯', 'Chez les Taiping'], ['国', 'Aujourd’hui']]},
  photo('Le « pays » des Taiping', oeuvre('monnaie-taiping', 'Les deux faces d’une pièce ronde à trou carré, avec deux caractères sur chaque face.', 'Une pièce des Taiping. À gauche, en bas, le caractère s’écrit avec le roi au centre.', commons('Gohyuloong'), WM + 'Tian_Guo_Tong_Bao.jpg', BYSA)))
M.poser('5.1', 'Années 1990', {'type': 'frise', 't': 'Une mémoire qui se construit', 'pts': [['1839', 'Début de la période.'], ['1915', 'Des écoles et des associations font du 9 mai un jour de la honte nationale.'], ['1949', 'Fin de la période.'], ['Années 1990', 'L’« éducation patriotique » s’appuie sur elle.'], ['Août 2022', 'Une porte-parole y fait allusion à propos du G7.']]})
COMP = {'旗': [['㫃', 'yǎn', 'le sens', 'un drapeau au vent'], ['其', 'qí', 'le son', 'qí']], '禁': [['示', 'shì', 'le sens', 'l’autel'], ['林', 'lín', 'le son', 'lín, proche de jìn']], '国': [['囗', '', 'le sens', 'une enceinte'], ['玉', 'yù', 'la forme', 'le jade']]}
for P in M.parties:
    for e in P['ecrans']:
        for b in e['blocs']:
            if b['k'] == 'car': b['comp'] = COMP[b['c']]
FIL = {'1.0': '问', '1.6': '记', '2.0': '问', '2.5': '记', '3.0': '问', '3.6': '记', '1.1': '旗', '1.2': '征', '1.3': '统', '1.4': '山', '1.5': '书', '2.1': '茶', '2.2': '烟', '2.3': '约', '2.4': '海', '3.1': '乱', '3.2': '荒', '3.3': '船', '3.4': '拳', '3.5': '变', '4.0': '问', '4.3': '记', '5.0': '问', '5.2': '记', '4.1': '洋', '4.2': '字', '5.1': '忆'}
for P in M.parties:
    for e in P['ecrans']: e['fil'] = FIL[e['id']]
M.sourcer('qing.txt')
M.emettre(figs_mots=('北京', '拉萨', '台湾', '香港', '广西', '南京', '山西', '山东', '汉城', '威海卫'))
