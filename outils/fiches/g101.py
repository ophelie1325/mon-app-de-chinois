# -*- coding: utf-8 -*-
"""g101 — L’ordre de la phrase (HSK 1).
Ligne 14 c du bilan (sortie de réserve). Points : sujet, verbe, objet ; ce qui
précise un nom passe devant lui ; le moment, puis le lieu, puis le verbe ;
verbes en série : but (去商店买东西), moyen (坐地铁去), outil (用微信付) ;
tout ensemble, négation et question ; phrase sans sujet (下雨了), ajoutée
d’après le document de correspondance (absent du niveau 1).
Piège : le moyen et le lieu passent avant le verbe, à l’inverse du français.
Rappels d’une ligne seulement : double objet (g332), 在 + lieu (g207),
le déterminant devant le nom (g331), le mot interrogatif en place (g201),
了 de changement (g303).
Mots et structures d’appui : HSK 1 ou 2 seulement (用, point enseigné, est
HSK 3 dans la liste de 2025 ; 微信 et 付 restent dans un exemple d’écran,
cité par le bilan).
Usage : python3 outils/fiches/g101.py [--banque] [--tout] [--poser]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gram_lib import *

# ---------------------------------------------------------------------
# Écrans
# ---------------------------------------------------------------------
steps = [
  ecran('Sujet, verbe, objet : comme en français', [
    'La base est la même qu’en français : le sujet, le verbe, puis l’objet. 我<b>喝</b>茶 — <i>je bois du thé</i>.',
    'Le verbe ne se conjugue pas : 我喝, 你喝, 他们喝. Il garde la même forme quelle que soit la personne : 他<b>学</b>汉语 — <i>il apprend le chinois</i>.',
    'Ce qui précise un nom se place toujours devant lui : 我妈妈的<b>手机</b> — <i>le téléphone de ma mère</i>. Le français fait l’inverse (fiche 331).',
    'Avec deux objets, la personne vient d’abord, la chose ensuite : 他给我一本书. Voyez la fiche 332.'],
    [EX('我喝茶。', 'wǒ hē chá', 'Je bois du thé.'),
     EX('他学汉语。', 'tā xué Hàn yǔ', 'Il apprend le chinois.'),
     EX('这是我妈妈的手机。', 'zhè shì wǒ mā ma de shǒu jī', 'C’est le téléphone de ma mère.')],
    {'q': '« Je bois du thé » :', 'a': ['我喝茶。', '我茶喝。'], 'ok': 0,
     'why': 'L’objet suit le verbe, comme en français.'}),

  ecran('Le moment, puis le lieu, puis le verbe', [
    'Ce qui encadre l’action se dit avant le verbe : d’abord le moment, puis le lieu. 我<b>明天</b><b>在家</b>吃饭 — <i>demain, je mange à la maison</i>.',
    'Le français met volontiers le moment à la fin : « je travaille demain ». En chinois, 我工作明天 est impossible : 我<b>明天</b>工作.',
    'Le moment peut aussi ouvrir la phrase, devant le sujet : <b>明天</b>我在家吃饭. Le lieu, lui, reste juste devant le verbe.',
    'L’objet reste derrière le verbe, comme en français : 他晚上在家<b>看电视</b>. Pour 在 et les lieux, voyez la fiche 207.'],
    [EX('我明天在家吃饭。', 'wǒ míng tiān zài jiā chī fàn', 'Demain, je mange à la maison.'),
     EX('我明天工作。', 'wǒ míng tiān gōng zuò', 'Je travaille demain.'),
     EX('他晚上在家看电视。', 'tā wǎn shang zài jiā kàn diàn shì', 'Le soir, il regarde la télévision à la maison.')],
    {'q': '« Je travaille demain » :', 'a': ['我工作明天。', '我明天工作。'], 'ok': 1,
     'why': 'Le moment se place avant le verbe, jamais à la fin.'}),

  ecran('去商店买东西 : aller quelque part pour faire quelque chose', [
    'Pour dire pourquoi on va quelque part, le chinois pose deux verbes à la suite, sans rien entre eux : 我<b>去</b>商店<b>买</b>东西 — <i>je vais au magasin faire des courses</i>.',
    'L’ordre suit les faits : d’abord on va, ensuite on agit. 他<b>来</b>中国<b>学</b>汉语 — <i>il vient en Chine apprendre le chinois</i>.',
    'Le français ajoute souvent « pour » : « je vais au magasin pour acheter du pain ». Le chinois n’ajoute rien : 我去商店买面包.',
    'Le lieu se place juste après 去 ou 来, jamais à la fin : 我去买东西商店 est impossible. On dit 我<b>去商店</b>买东西.'],
    [EX('我去商店买东西。', 'wǒ qù shāng diàn mǎi dōng xi', 'Je vais au magasin faire des courses.'),
     EX('他来中国学汉语。', 'tā lái Zhōng guó xué Hàn yǔ', 'Il vient en Chine apprendre le chinois.'),
     EX('我们去饭馆吃饭。', 'wǒ men qù fàn guǎn chī fàn', 'Nous allons manger au restaurant.')],
    {'q': '« Il va consulter à l’hôpital » :', 'a': ['他去医院看病。', '他看病去医院。'], 'ok': 0,
     'why': 'D’abord 去 + lieu, ensuite ce qu’on y fait.'}),

  ecran('坐地铁去 : le moyen avant le déplacement', [
    'Le moyen de transport se place avant 去 ou 来 : 我<b>坐地铁</b>去 — <i>j’y vais en métro</i>. 坐 veut dire ici « prendre » un transport.',
    'Le français le met après : « je vais au bureau en métro ». Le chinois suit l’ordre des faits — on monte dans le métro, puis on va : 我<b>坐地铁</b>去公司.',
    'Une voiture qu’on conduit, c’est 开车 : 他<b>开车</b>去上班. À pied, c’est 走路 : 我<b>走路</b>去学校. En taxi, à l’oral : <b>打车</b>.',
    'On demande le moyen avec 怎么, à la même place : 你<b>怎么</b>去公司？ — <i>comment allez-vous au bureau ?</i>'],
    [EX('我坐地铁去公司。', 'wǒ zuò dì tiě qù gōng sī', 'Je vais au bureau en métro.'),
     EX('他开车去上班。', 'tā kāi chē qù shàng bān', 'Il va travailler en voiture.'),
     EX('你怎么去机场？', 'nǐ zěn me qù jī chǎng', 'Comment allez-vous à l’aéroport ?')],
    {'q': '« Elle va à Pékin en avion » :', 'a': ['她去北京坐飞机。', '她坐飞机去北京。'], 'ok': 1,
     'why': 'Le moyen d’abord, le déplacement ensuite.'}),

  ecran('用微信付 : l’outil avant le verbe', [
    '<b>用</b> veut dire « se servir de ». Il présente l’outil, et se place lui aussi avant le verbe : 我<b>用</b>手机买票 — <i>j’achète le billet avec mon téléphone</i>.',
    'Le français dit « avec » ou « en » après le verbe : « payer avec WeChat », « parler en chinois ». Le chinois commence par l’outil : <b>用</b>微信付, <b>用</b>中文说.',
    'Une langue est un outil comme un autre : 请<b>用</b>中文说 — <i>dites-le en chinois, s’il vous plaît</i>.',
    '用 ne s’emploie que pour une chose. « Avec quelqu’un », c’est 跟 : 我<b>跟</b>朋友去 — <i>j’y vais avec un ami</i>.'],
    [EX('我用手机买票。', 'wǒ yòng shǒu jī mǎi piào', 'J’achète le billet avec mon téléphone.'),
     EX('我用微信付。', 'wǒ yòng wēi xìn fù', 'Je paie avec WeChat.'),
     EX('请用中文说。', 'qǐng yòng Zhōng wén shuō', 'Dites-le en chinois, s’il vous plaît.')],
    {'q': '« Je vais au cinéma avec un ami » :', 'a': ['我用朋友去看电影。', '我跟朋友去看电影。'], 'ok': 1,
     'why': '用 présente une chose ; pour une personne, c’est 跟.'}),

  ecran('Tout ensemble : 我明天坐地铁去商店买东西', [
    'Les morceaux s’emboîtent toujours dans le même ordre : sujet, moment, moyen, 去 + lieu, puis l’action. 我<b>明天</b><b>坐地铁</b><b>去商店</b><b>买东西</b>.',
    'Le français range presque tout ailleurs : « demain, je vais faire des courses au magasin en métro ». Suivez le film des événements : 他<b>坐飞机</b><b>去北京</b><b>看朋友</b>.',
    'La négation se place devant le premier verbe : 我<b>不坐</b>地铁去，我走路去 — <i>je n’y vais pas en métro, j’y vais à pied</i>. Devant 坐, au quatrième ton, 不 se lit <i>bú</i>.',
    'La question garde l’ordre : le mot interrogatif prend la place de la réponse. 你明天<b>去哪儿</b>买东西？ (fiche 201).'],
    [EX('我明天坐地铁去商店买东西。', 'wǒ míng tiān zuò dì tiě qù shāng diàn mǎi dōng xi', 'Demain, je vais faire des courses au magasin en métro.'),
     EX('他坐飞机去北京看朋友。', 'tā zuò fēi jī qù Běi jīng kàn péng you', 'Il va voir des amis à Pékin en avion.'),
     EX('我不坐地铁去，我走路去。', 'wǒ bú zuò dì tiě qù, wǒ zǒu lù qù', 'Je n’y vais pas en métro, j’y vais à pied.')],
    {'q': '« Demain, il va au cinéma en taxi » :', 'a': ['他明天打车去看电影。', '他明天去看电影打车。'], 'ok': 0,
     'why': 'Le moment, puis le moyen, puis le déplacement et l’action.'}),

  ecran('下雨了 : la phrase sans sujet', [
    'Pour le temps qu’il fait, le chinois n’a pas de sujet : <b>下雨了</b> — <i>il pleut</i>. Le français a besoin d’un « il » qui ne désigne rien ; le chinois s’en passe.',
    'De même pour ce qui concerne tout le monde : <b>上课了</b> — <i>le cours commence</i> ; <b>吃饭了</b> — <i>à table !</i> ; <b>到了</b> — <i>on est arrivés</i>.',
    'Ces phrases finissent presque toujours par 了 : quelque chose vient de changer. <b>下雪了</b> — <i>il s’est mis à neiger</i>. Pour ce 了, voyez la fiche 303.',
    'N’ajoutez pas de sujet : 它下雨了 ne se dit pas. On enchaîne souvent avec ce qu’on fait : 下雨了，我们打车去吧.'],
    [EX('下雨了。', 'xià yǔ le', 'Il pleut.'),
     EX('上课了！', 'shàng kè le', 'Le cours commence !'),
     EX('下雨了，我们打车去吧。', 'xià yǔ le, wǒ men dǎ chē qù ba', 'Il pleut, prenons un taxi.')],
    {'q': '« Il neige » :', 'a': ['它下雪了。', '下雪了。'], 'ok': 1,
     'why': 'La météo se dit sans sujet : 下雪了.'}),

  ecran('À l’oral — 吃饭去！, 怎么去？——打车。', [
    'À l’oral, 去 passe souvent derrière l’action : <b>走，吃饭去！</b> — <i>allez, on va manger !</i> C’est une invitation à partir tout de suite.',
    'On répond sans répéter le sujet ni le lieu : ——你怎么去？——<b>打车</b>. Ou un peu plus long : <b>坐地铁去</b>.',
    'À ——你去哪儿？ on répond en commençant par 去, sans sujet : <b>去超市买点儿东西</b> — <i>au supermarché, faire deux ou trois courses</i>.',
    'Pour proposer un moyen, ajoutez 吧 : <b>我们打车去吧</b> — <i>prenons un taxi</i>. Et avec la raison : 太远了，<b>坐地铁吧</b>.'],
    [EX('走，吃饭去！', 'zǒu, chī fàn qù', 'Allez, on va manger !', reg='oral'),
     EX('你怎么去？——打车。', 'nǐ zěn me qù? — dǎ chē', 'Tu y vas comment ? — En taxi.', reg='oral'),
     EX('你去哪儿？——去超市买点儿东西。', 'nǐ qù nǎr? — qù chāo shì mǎi diǎnr dōng xi', 'Tu vas où ? — Au supermarché, faire deux ou trois courses.', reg='oral'),
     EX('太远了，坐地铁吧。', 'tài yuǎn le, zuò dì tiě ba', 'C’est trop loin, prenons le métro.', reg='oral')],
    {'q': 'Vous proposez à un ami de partir manger tout de suite :', 'a': ['走，吃饭去！', '我吃饭去饭馆。'], 'ok': 0,
     'why': 'À l’oral, 去 en fin de phrase invite à partir tout de suite.'},
    reg='oral'),
]

# ---------------------------------------------------------------------
# Tableau, piège
# ---------------------------------------------------------------------
tableau = {'cols': ['Ordre', 'Exemple', 'Ce qu’il dit'], 'rows': [
  ['sujet + verbe + objet', '我喝茶', 'Comme en français'],
  ['précision + 的 + nom (fiche 331)', '我妈妈的手机', 'Ce qui précise passe devant'],
  ['verbe + personne + chose (fiche 332)', '他给我一本书', 'Deux objets'],
  ['sujet + moment + verbe', '我明天工作', 'Le moment avant le verbe'],
  ['moment + sujet + verbe', '明天我工作', 'Le moment en tête'],
  ['sujet + moment + 在 + lieu + verbe (fiche 207)', '我明天在家吃饭', 'Le moment, puis le lieu'],
  ['去 + lieu + action', '我去商店买东西', 'Aller quelque part pour…'],
  ['来 + lieu + action', '他来中国学汉语', 'Venir quelque part pour…'],
  ['坐 + transport + 去', '我坐地铁去公司', 'En métro, en avion…'],
  ['开车 + 去', '他开车去上班', 'En voiture'],
  ['走路 + 去', '我走路去学校', 'À pied'],
  ['打车 + 去 (oral)', '我们打车去吧', 'En taxi'],
  ['用 + outil + verbe', '我用手机买票', 'Avec quel outil'],
  ['用 + langue + verbe', '请用中文说', 'En quelle langue'],
  ['跟 + personne + verbe', '我跟朋友去', 'Avec quelqu’un'],
  ['moment + moyen + 去 + lieu + action', '我明天坐地铁去商店买东西', 'Tout ensemble'],
  ['不 + premier verbe', '我不坐地铁去', 'La négation'],
  ['怎么 + 去', '你怎么去机场？', 'Demander le moyen'],
  ['去哪儿 + action', '你明天去哪儿买东西？', 'Demander le lieu'],
  ['météo + 了, sans sujet', '下雨了', 'Il pleut'],
  ['événement + 了, sans sujet', '上课了', 'Le cours commence'],
  ['……了，suite', '下雨了，我们打车去吧', 'Ce qu’on fait alors'],
  ['action + 去 ! (oral)', '走，吃饭去！', 'On y va tout de suite'],
  ['——怎么去？——moyen (oral)', '打车', 'La réponse nue'],
  ['——去哪儿？——去 + lieu + action (oral)', '去超市买点儿东西', 'La réponse sans sujet'],
]}

piege = {
  'bad': {'hz': '我去公司坐地铁。', 'py': 'wǒ qù gōng sī zuò dì tiě'},
  'good': {'hz': '我坐地铁去公司。', 'py': 'wǒ zuò dì tiě qù gōng sī'},
  'why': 'Le français dit « je vais au bureau en métro » : le moyen vient à la fin, et on le recopie tel quel. Le chinois suit l’ordre des faits : on prend d’abord le métro, puis on va au bureau. Le moyen (坐地铁, 开车, 用手机) et le lieu (在家) se placent donc avant le verbe principal : 我坐地铁去公司, 我用手机买票, 我在家吃饭. Seul l’objet reste derrière le verbe, comme en français.'}
for k in ('bad', 'good'):
    assert_py(piege[k]['hz'], piege[k]['py']); lectures(piege[k]['hz'], piege[k]['py'])

# ---------------------------------------------------------------------
# Banque, leurres
# ---------------------------------------------------------------------
def B(toks, cle, fr, reg=None):
    s = seg(*toks)
    assert s[cle]['p'], 'Clé sur un jeton non touchable'
    d = {'seg': s, 'cle': cle, 'fr': fr}
    if reg:
        d['reg'] = reg
    return d

ZUO, QU, YONG, ZAI = ('坐', 'zuò'), ('去', 'qù'), ('用', 'yòng'), ('在', 'zài')
banque = [
  B([('我', 'wǒ'), ('喝', 'hē'), ('茶', 'chá'), '。'], 1, 'Je bois du thé.'),
  B([('我', 'wǒ'), ('明天', 'míng tiān'), ZAI, ('家', 'jiā'), ('吃饭', 'chī fàn'), '。'], 2, 'Demain, je mange à la maison.'),
  B([('他', 'tā'), ('晚上', 'wǎn shang'), ZAI, ('家', 'jiā'), ('看电视', 'kàn diàn shì'), '。'], 2, 'Le soir, il regarde la télévision à la maison.'),
  B([('我', 'wǒ'), QU, ('商店', 'shāng diàn'), ('买东西', 'mǎi dōng xi'), '。'], 1, 'Je vais au magasin faire des courses.'),
  B([('他', 'tā'), ('来', 'lái'), ('中国', 'Zhōng guó'), ('学汉语', 'xué Hàn yǔ'), '。'], 1, 'Il vient en Chine apprendre le chinois.'),
  B([('我们', 'wǒ men'), QU, ('饭馆', 'fàn guǎn'), ('吃饭', 'chī fàn'), '。'], 1, 'Nous allons manger au restaurant.'),
  B([('我', 'wǒ'), ZUO, ('地铁', 'dì tiě'), QU, ('公司', 'gōng sī'), '。'], 1, 'Je vais au bureau en métro.'),
  B([('她', 'tā'), ZUO, ('飞机', 'fēi jī'), QU, ('北京', 'Běi jīng'), '。'], 3, 'Elle va à Pékin en avion.'),
  B([('他', 'tā'), ('开车', 'kāi chē'), QU, ('上班', 'shàng bān'), '。'], 2, 'Il va travailler en voiture.'),
  B([('我', 'wǒ'), ('走路', 'zǒu lù'), QU, ('学校', 'xué xiào'), '。'], 2, 'Je vais à l’école à pied.'),
  B([('你', 'nǐ'), ('怎么', 'zěn me'), QU, ('机场', 'jī chǎng'), '？'], 2, 'Comment allez-vous à l’aéroport ?'),
  B([('我', 'wǒ'), YONG, ('手机', 'shǒu jī'), ('买票', 'mǎi piào'), '。'], 1, 'J’achète le billet avec mon téléphone.'),
  B([('请', 'qǐng'), YONG, ('中文', 'Zhōng wén'), ('说', 'shuō'), '。'], 1, 'Dites-le en chinois, s’il vous plaît.'),
  B([('我', 'wǒ'), ('明天', 'míng tiān'), ZUO, ('地铁', 'dì tiě'), QU, ('商店', 'shāng diàn'), ('买东西', 'mǎi dōng xi'), '。'], 2, 'Demain, je vais faire des courses au magasin en métro.'),
  B([('他', 'tā'), ZUO, ('飞机', 'fēi jī'), QU, ('北京', 'Běi jīng'), ('看朋友', 'kàn péng you'), '。'], 3, 'Il va voir des amis à Pékin en avion.'),
  B([('我', 'wǒ'), ('不', 'bú'), ZUO, ('地铁', 'dì tiě'), QU, '。'], 2, 'Je n’y vais pas en métro.'),
  B([('下雨了', 'xià yǔ le'), '，', ('我们', 'wǒ men'), ('打车', 'dǎ chē'), QU, ('吧', 'ba'), '。'], 4, 'Il pleut, prenons un taxi.', reg='oral'),
  B([('你', 'nǐ'), ('去哪儿', 'qù nǎr'), '？', '——', QU, ('超市', 'chāo shì'), ('买点儿东西', 'mǎi diǎnr dōng xi'), '。'], 4, 'Tu vas où ? — Au supermarché, faire deux ou trois courses.', reg='oral'),
]
leurres = ['把', '被', '比', '吗', '很', '着', '地', '得', '呢', '太', '都', '也']
equiv = []

# ---------------------------------------------------------------------
# Gabarits
# ---------------------------------------------------------------------
gabarits = []
SUJ3 = liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('我妈妈', 'wǒ mā ma', 'ma mère'))

# 1. sujet + moment + 在 lieu + action
gabarits.append(gab([S('s'), S('t'), S('a'), P('。')], '… : à tel moment, à tel endroit, ….',
  {'s': SUJ3,
   't': liste(('今天晚上', 'jīn tiān wǎn shang', 'ce soir'), ('明天', 'míng tiān', 'demain'), ('星期六', 'xīng qī liù', 'samedi')),
   'a': liste(('在家吃饭', 'zài jiā chī fàn', 'manger à la maison'), ('在公司上班', 'zài gōng sī shàng bān', 'travailler au bureau'), ('在学校上课', 'zài xué xiào shàng kè', 'avoir cours à l’école'),
              ('在超市买菜', 'zài chāo shì mǎi cài', 'faire les courses au supermarché'), ('在饭馆吃饭', 'zài fàn guǎn chī fàn', 'manger au restaurant'), ('在医院看病', 'zài yī yuàn kàn bìng', 'consulter à l’hôpital'),
              ('在书店买书', 'zài shū diàn mǎi shū', 'acheter des livres à la librairie'), ('在家看电视', 'zài jiā kàn diàn shì', 'regarder la télévision à la maison'), ('在电影院看电影', 'zài diàn yǐng yuàn kàn diàn yǐng', 'voir un film au cinéma'),
              ('在朋友家吃饭', 'zài péng you jiā chī fàn', 'manger chez des amis'), ('在外边跑步', 'zài wài bian pǎo bù', 'courir dehors'), ('在家做饭', 'zài jiā zuò fàn', 'faire la cuisine à la maison'))},
  [], ['s', 't', 'a']))
# 2. sujet + moment + 去 + lieu + action (but)
gabarits.append(gab([S('s'), S('t'), T('去', 'qù'), S('l'), S('v'), P('。')], '… va … à … pour ….',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('我妈妈', 'wǒ mā ma', 'ma mère')),
   't': liste(('明天', 'míng tiān', 'demain'), ('星期六', 'xīng qī liù', 'samedi')),
   'l': col(('商店', 'shāng diàn', 'au magasin'), ('超市', 'chāo shì', 'au supermarché'), ('饭馆', 'fàn guǎn', 'au restaurant'),
            ('医院', 'yī yuàn', 'à l’hôpital'), ('书店', 'shū diàn', 'à la librairie'), ('电影院', 'diàn yǐng yuàn', 'au cinéma'),
            ('朋友家', 'péng you jiā', 'chez des amis'), ('中国', 'Zhōng guó', 'en Chine'), ('学校', 'xué xiào', 'à l’école'),
            ('公司', 'gōng sī', 'au bureau'), ('北京', 'Běi jīng', 'à Pékin'), ('商店', 'shāng diàn', 'au magasin')),
   'v': col(('买东西', 'mǎi dōng xi', 'faire des courses'), ('买水果', 'mǎi shuǐ guǒ', 'acheter des fruits'), ('吃饭', 'chī fàn', 'manger'),
            ('看病', 'kàn bìng', 'consulter'), ('买书', 'mǎi shū', 'acheter des livres'), ('看电影', 'kàn diàn yǐng', 'voir un film'),
            ('玩儿', 'wánr', 's’amuser'), ('学汉语', 'xué Hàn yǔ', 'apprendre le chinois'), ('上课', 'shàng kè', 'avoir cours'),
            ('上班', 'shàng bān', 'travailler'), ('看朋友', 'kàn péng you', 'voir des amis'), ('买衣服', 'mǎi yī fu', 'acheter des vêtements'))},
  [['l', 'v']], ['s', 't']))
# 3. sujet + moment + moyen + 去 lieu
MOY = col(('坐地铁', 'zuò dì tiě', 'en métro'), ('坐飞机', 'zuò fēi jī', 'en avion'), ('坐火车', 'zuò huǒ chē', 'en train'),
          ('打车', 'dǎ chē', 'en taxi'), ('走路', 'zǒu lù', 'à pied'), ('开车', 'kāi chē', 'en voiture'),
          ('坐公交车', 'zuò gōng jiāo chē', 'en bus'), ('坐出租车', 'zuò chū zū chē', 'en taxi'), ('坐地铁', 'zuò dì tiě', 'en métro'),
          ('坐飞机', 'zuò fēi jī', 'en avion'), ('开车', 'kāi chē', 'en voiture'), ('走路', 'zǒu lù', 'à pied'))
gabarits.append(gab([S('s'), S('t'), S('m'), S('d'), P('。')], '… va à … ….',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('我姐姐', 'wǒ jiě jie', 'ma grande sœur')),
   't': liste(('明天', 'míng tiān', 'demain'), ('今天', 'jīn tiān', 'aujourd’hui')),
   'm': MOY,
   'd': col(('去公司', 'qù gōng sī', 'aller au bureau'), ('去北京', 'qù Běi jīng', 'aller à Pékin'), ('去上海', 'qù Shàng hǎi', 'aller à Shanghai'),
            ('去机场', 'qù jī chǎng', 'aller à l’aéroport'), ('去学校', 'qù xué xiào', 'aller à l’école'), ('去超市', 'qù chāo shì', 'aller au supermarché'),
            ('去医院', 'qù yī yuàn', 'aller à l’hôpital'), ('去车站', 'qù chē zhàn', 'aller à la gare'), ('去学校', 'qù xué xiào', 'aller à l’école'),
            ('去中国', 'qù Zhōng guó', 'aller en Chine'), ('去朋友家', 'qù péng you jiā', 'aller chez des amis'), ('去商店', 'qù shāng diàn', 'aller au magasin'))},
  [['m', 'd']], ['s', 't']))
# 4. oral : ——… 怎么去 lieu？——moyen。
gabarits.append(gab([S('q'), T('怎么', 'zěn me'), T('去', 'qù'), S('l'), P('？'), P('——'), S('m'), P('。')], '— Comment … va à … ? — ….',
  {'q': liste(('你', 'nǐ', 'tu'), ('你们', 'nǐ men', 'vous'), ('他', 'tā', 'il')),
   'l': col(('机场', 'jī chǎng', 'l’aéroport'), ('公司', 'gōng sī', 'le bureau'), ('北京', 'Běi jīng', 'Pékin'),
            ('学校', 'xué xiào', 'l’école'), ('上海', 'Shàng hǎi', 'Shanghai'), ('医院', 'yī yuàn', 'l’hôpital'),
            ('超市', 'chāo shì', 'le supermarché'), ('朋友家', 'péng you jiā', 'chez son ami'), ('车站', 'chē zhàn', 'la gare'),
            ('书店', 'shū diàn', 'la librairie'), ('电影院', 'diàn yǐng yuàn', 'le cinéma'), ('中国', 'Zhōng guó', 'la Chine')),
   'm': col(('打车', 'dǎ chē', 'en taxi'), ('坐地铁', 'zuò dì tiě', 'en métro'), ('坐飞机', 'zuò fēi jī', 'en avion'),
            ('走路去', 'zǒu lù qù', 'à pied'), ('坐火车', 'zuò huǒ chē', 'en train'), ('打车去', 'dǎ chē qù', 'en taxi'),
            ('开车去', 'kāi chē qù', 'en voiture'), ('坐公交车', 'zuò gōng jiāo chē', 'en bus'), ('坐出租车', 'zuò chū zū chē', 'en taxi'),
            ('走路', 'zǒu lù', 'à pied'), ('坐地铁去', 'zuò dì tiě qù', 'en métro'), ('坐飞机去', 'zuò fēi jī qù', 'en avion'))},
  [['l', 'm']], ['q'], reg='oral'))
# 5. sujet + 用 outil + verbe
gabarits.append(gab([S('s'), T('用', 'yòng'), S('o'), S('v'), P('。')], '… … avec ….',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('我妈妈', 'wǒ mā ma', 'ma mère')),
   'o': col(('手机', 'shǒu jī', 'le téléphone'), ('中文', 'Zhōng wén', 'le chinois'), ('汉字', 'Hàn zì', 'les caractères'),
            ('电脑', 'diàn nǎo', 'l’ordinateur'), ('手机', 'shǒu jī', 'le téléphone'), ('杯子', 'bēi zi', 'un verre'),
            ('电脑', 'diàn nǎo', 'l’ordinateur'), ('笔', 'bǐ', 'un stylo'), ('中文', 'Zhōng wén', 'le chinois'),
            ('汉语', 'Hàn yǔ', 'le chinois'), ('手机', 'shǒu jī', 'le téléphone'), ('电脑', 'diàn nǎo', 'l’ordinateur')),
   'v': col(('买票', 'mǎi piào', 'acheter les billets'), ('说', 'shuō', 'parler'), ('写名字', 'xiě míng zi', 'écrire son nom'),
            ('工作', 'gōng zuò', 'travailler'), ('打电话', 'dǎ diàn huà', 'téléphoner'), ('喝水', 'hē shuǐ', 'boire de l’eau'),
            ('看电影', 'kàn diàn yǐng', 'regarder des films'), ('写汉字', 'xiě Hàn zì', 'écrire les caractères'), ('问老师', 'wèn lǎo shī', 'interroger le professeur'),
            ('介绍自己', 'jiè shào zì jǐ', 'se présenter'), ('听歌', 'tīng gē', 'écouter des chansons'), ('上网', 'shàng wǎng', 'aller sur Internet'))},
  [['o', 'v']], ['s']))
# 6. tout ensemble : sujet + moment + moyen + 去 + lieu + action
gabarits.append(gab([S('s'), S('t'), S('m'), T('去', 'qù'), S('l'), S('v'), P('。')], '… … va à … … pour ….',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('我们', 'wǒ men', 'nous')),
   't': liste(('明天', 'míng tiān', 'demain'), ('星期六', 'xīng qī liù', 'samedi')),
   'm': col(('坐地铁', 'zuò dì tiě', 'en métro'), ('打车', 'dǎ chē', 'en taxi'), ('坐飞机', 'zuò fēi jī', 'en avion'),
            ('坐火车', 'zuò huǒ chē', 'en train'), ('走路', 'zǒu lù', 'à pied'), ('开车', 'kāi chē', 'en voiture'),
            ('坐公交车', 'zuò gōng jiāo chē', 'en bus'), ('坐地铁', 'zuò dì tiě', 'en métro'), ('坐出租车', 'zuò chū zū chē', 'en taxi'),
            ('坐飞机', 'zuò fēi jī', 'en avion'), ('走路', 'zǒu lù', 'à pied'), ('开车', 'kāi chē', 'en voiture')),
   'l': col(('商店', 'shāng diàn', 'au magasin'), ('医院', 'yī yuàn', 'à l’hôpital'), ('北京', 'Běi jīng', 'à Pékin'),
            ('上海', 'Shàng hǎi', 'à Shanghai'), ('超市', 'chāo shì', 'au supermarché'), ('超市', 'chāo shì', 'au supermarché'),
            ('学校', 'xué xiào', 'à l’école'), ('电影院', 'diàn yǐng yuàn', 'au cinéma'), ('饭馆', 'fàn guǎn', 'au restaurant'),
            ('中国', 'Zhōng guó', 'en Chine'), ('书店', 'shū diàn', 'à la librairie'), ('朋友家', 'péng you jiā', 'chez des amis')),
   'v': col(('买东西', 'mǎi dōng xi', 'faire des courses'), ('看病', 'kàn bìng', 'consulter'), ('看朋友', 'kàn péng you', 'voir des amis'),
            ('玩儿', 'wánr', 's’amuser'), ('买菜', 'mǎi cài', 'faire les courses'), ('买水果', 'mǎi shuǐ guǒ', 'acheter des fruits'),
            ('上课', 'shàng kè', 'avoir cours'), ('看电影', 'kàn diàn yǐng', 'voir un film'), ('吃饭', 'chī fàn', 'manger'),
            ('学汉语', 'xué Hàn yǔ', 'apprendre le chinois'), ('买书', 'mǎi shū', 'acheter des livres'), ('吃饭', 'chī fàn', 'manger'))},
  [['m', 'l', 'v']], ['s', 't']))
# 7. négation : sujet + 不 + moyen + 去 lieu，autre moyen + 去
gabarits.append(gab([S('s'), S('n'), T('去', 'qù'), S('l'), P('，'), S('a'), T('去', 'qù'), P('。')], '… ne va pas à … …, … y va ….',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('我妈妈', 'wǒ mā ma', 'ma mère'), ('我们', 'wǒ men', 'nous')),
   'n': col(('不坐地铁', 'bú zuò dì tiě', 'pas en métro'), ('不坐飞机', 'bú zuò fēi jī', 'pas en avion'), ('不开车', 'bù kāi chē', 'pas en voiture'),
            ('不打车', 'bù dǎ chē', 'pas en taxi'), ('不走路', 'bù zǒu lù', 'pas à pied'), ('不坐公交车', 'bú zuò gōng jiāo chē', 'pas en bus'),
            ('不坐火车', 'bú zuò huǒ chē', 'pas en train'), ('不开车', 'bù kāi chē', 'pas en voiture'), ('不坐出租车', 'bú zuò chū zū chē', 'pas en taxi'),
            ('不走路', 'bù zǒu lù', 'pas à pied'), ('不坐地铁', 'bú zuò dì tiě', 'pas en métro'), ('不打车', 'bù dǎ chē', 'pas en taxi')),
   'l': col(('公司', 'gōng sī', 'au bureau'), ('上海', 'Shàng hǎi', 'à Shanghai'), ('超市', 'chāo shì', 'au supermarché'),
            ('机场', 'jī chǎng', 'à l’aéroport'), ('医院', 'yī yuàn', 'à l’hôpital'), ('学校', 'xué xiào', 'à l’école'),
            ('北京', 'Běi jīng', 'à Pékin'), ('公司', 'gōng sī', 'au bureau'), ('车站', 'chē zhàn', 'à la gare'),
            ('车站', 'chē zhàn', 'à la gare'), ('朋友家', 'péng you jiā', 'chez des amis'), ('饭馆', 'fàn guǎn', 'au restaurant')),
   'a': col(('开车', 'kāi chē', 'en voiture'), ('坐火车', 'zuò huǒ chē', 'en train'), ('走路', 'zǒu lù', 'à pied'),
            ('坐地铁', 'zuò dì tiě', 'en métro'), ('打车', 'dǎ chē', 'en taxi'), ('走路', 'zǒu lù', 'à pied'),
            ('坐飞机', 'zuò fēi jī', 'en avion'), ('坐地铁', 'zuò dì tiě', 'en métro'), ('坐公交车', 'zuò gōng jiāo chē', 'en bus'),
            ('打车', 'dǎ chē', 'en taxi'), ('走路', 'zǒu lù', 'à pied'), ('走路', 'zǒu lù', 'à pied'))},
  [['n', 'l', 'a']], ['s']))
# 8. phrase sans sujet + suite
gabarits.append(gab([S('e'), P('，'), S('b'), P('。')], '… : ….',
  {'e': col(('下雨了', 'xià yǔ le', 'il pleut'), ('下雨了', 'xià yǔ le', 'il pleut'), ('下雪了', 'xià xuě le', 'il neige'),
            ('上课了', 'shàng kè le', 'le cours commence'), ('吃饭了', 'chī fàn le', 'à table'), ('下课了', 'xià kè le', 'le cours est fini'),
            ('下雨了', 'xià yǔ le', 'il pleut'), ('下雪了', 'xià xuě le', 'il neige'), ('到了', 'dào le', 'on est arrivés'),
            ('上课了', 'shàng kè le', 'le cours commence'), ('下课了', 'xià kè le', 'le cours est fini'), ('到了', 'dào le', 'on est arrivés')),
   'b': col(('我们打车去吧', 'wǒ men dǎ chē qù ba', 'prenons un taxi'), ('别走路去了', 'bié zǒu lù qù le', 'n’y allons pas à pied'), ('我们坐地铁去吧', 'wǒ men zuò dì tiě qù ba', 'prenons le métro'),
            ('快进来', 'kuài jìn lái', 'entrez vite'), ('快来', 'kuài lái', 'venez vite'), ('我们去吃饭吧', 'wǒ men qù chī fàn ba', 'allons manger'),
            ('我们在家看电视吧', 'wǒ men zài jiā kàn diàn shì ba', 'regardons la télévision à la maison'), ('我们在家吃饭吧', 'wǒ men zài jiā chī fàn ba', 'mangeons à la maison'), ('我们下车吧', 'wǒ men xià chē ba', 'descendons'),
            ('别说话了', 'bié shuō huà le', 'arrêtez de parler'), ('我们去喝咖啡吧', 'wǒ men qù hē kā fēi ba', 'allons prendre un café'), ('就是这儿', 'jiù shì zhèr', 'c’est ici'))},
  [['e', 'b']], []))
# 9. oral : 走，action + 去！
gabarits.append(gab([S('a'), P('，'), S('v'), T('去', 'qù'), P('！')], '…, on va … !',
  {'a': liste(('走', 'zǒu', 'allez'), ('走吧', 'zǒu ba', 'allez, viens')),
   'v': liste(('吃饭', 'chī fàn', 'manger'), ('买东西', 'mǎi dōng xi', 'faire des courses'), ('看电影', 'kàn diàn yǐng', 'voir un film'),
              ('喝咖啡', 'hē kā fēi', 'prendre un café'), ('跑步', 'pǎo bù', 'courir'), ('买菜', 'mǎi cài', 'faire les courses'),
              ('吃饺子', 'chī jiǎo zi', 'manger des raviolis'), ('喝茶', 'hē chá', 'prendre un thé'), ('唱歌', 'chàng gē', 'chanter'),
              ('买水果', 'mǎi shuǐ guǒ', 'acheter des fruits'), ('游泳', 'yóu yǒng', 'nager'), ('吃早饭', 'chī zǎo fàn', 'prendre le petit-déjeuner'))},
  [], ['a', 'v'], reg='oral'))
# 10. oral : ——… 去哪儿？——去 + lieu + action。
gabarits.append(gab([S('q'), T('去哪儿', 'qù nǎr'), P('？'), P('——'), T('去', 'qù'), S('l'), S('v'), P('。')], '— Où va … ? — À …, pour ….',
  {'q': liste(('你', 'nǐ', 'tu'), ('你们', 'nǐ men', 'vous'), ('你妈妈', 'nǐ mā ma', 'ta mère')),
   'l': col(('超市', 'chāo shì', 'au supermarché'), ('饭馆', 'fàn guǎn', 'au restaurant'), ('医院', 'yī yuàn', 'à l’hôpital'),
            ('书店', 'shū diàn', 'à la librairie'), ('电影院', 'diàn yǐng yuàn', 'au cinéma'), ('朋友家', 'péng you jiā', 'chez des amis'),
            ('学校', 'xué xiào', 'à l’école'), ('公司', 'gōng sī', 'au bureau'), ('商店', 'shāng diàn', 'au magasin'),
            ('北京', 'Běi jīng', 'à Pékin'), ('中国', 'Zhōng guó', 'en Chine'), ('超市', 'chāo shì', 'au supermarché')),
   'v': col(('买点儿东西', 'mǎi diǎnr dōng xi', 'faire deux ou trois courses'), ('吃饭', 'chī fàn', 'manger'), ('看病', 'kàn bìng', 'consulter'),
            ('买书', 'mǎi shū', 'acheter des livres'), ('看电影', 'kàn diàn yǐng', 'voir un film'), ('玩儿', 'wánr', 's’amuser'),
            ('上课', 'shàng kè', 'avoir cours'), ('上班', 'shàng bān', 'travailler'), ('买衣服', 'mǎi yī fu', 'acheter des vêtements'),
            ('看朋友', 'kàn péng you', 'voir des amis'), ('学汉语', 'xué Hàn yǔ', 'apprendre le chinois'), ('买水果', 'mǎi shuǐ guǒ', 'acheter des fruits'))},
  [['l', 'v']], ['q'], reg='oral'))

# ---------------------------------------------------------------------
# Transformations, 改错, réemplois
# ---------------------------------------------------------------------
def TR(consigne, de, vers, fr, reg=None):
    d = {'consigne': consigne, 'de': EX(*de), 'vers': {'seg': seg(*vers), 'fr': fr}}
    if reg:
        d['reg'] = reg
    return d

transfo = [
  TR('Ajoutez « demain »', ('我工作。', 'wǒ gōng zuò', 'Je travaille.'),
     [('我', 'wǒ'), ('明天', 'míng tiān'), ('工作', 'gōng zuò'), '。'], 'Je travaille demain.'),
  TR('Ajoutez le lieu : à la maison', ('我明天吃饭。', 'wǒ míng tiān chī fàn', 'Demain, je mange.'),
     [('我', 'wǒ'), ('明天', 'míng tiān'), ZAI, ('家', 'jiā'), ('吃饭', 'chī fàn'), '。'], 'Demain, je mange à la maison.'),
  TR('Mettez le moment en tête de phrase', ('我明天在家吃饭。', 'wǒ míng tiān zài jiā chī fàn', 'Demain, je mange à la maison.'),
     [('明天', 'míng tiān'), ('我', 'wǒ'), ZAI, ('家', 'jiā'), ('吃饭', 'chī fàn'), '。'], 'Demain, je mange à la maison.'),
  TR('Dites pourquoi il y va : faire des courses', ('他去商店。', 'tā qù shāng diàn', 'Il va au magasin.'),
     [('他', 'tā'), QU, ('商店', 'shāng diàn'), ('买东西', 'mǎi dōng xi'), '。'], 'Il va au magasin faire des courses.'),
  TR('Ajoutez le moyen : en métro', ('我去公司。', 'wǒ qù gōng sī', 'Je vais au bureau.'),
     [('我', 'wǒ'), ZUO, ('地铁', 'dì tiě'), QU, ('公司', 'gōng sī'), '。'], 'Je vais au bureau en métro.'),
  TR('Ajoutez l’outil : avec le téléphone', ('我买票。', 'wǒ mǎi piào', 'J’achète les billets.'),
     [('我', 'wǒ'), YONG, ('手机', 'shǒu jī'), ('买票', 'mǎi piào'), '。'], 'J’achète les billets avec mon téléphone.'),
  TR('Mettez la phrase à la forme négative', ('我坐地铁去。', 'wǒ zuò dì tiě qù', 'J’y vais en métro.'),
     [('我', 'wǒ'), ('不', 'bú'), ZUO, ('地铁', 'dì tiě'), QU, '。'], 'Je n’y vais pas en métro.'),
  TR('Posez la question sur le moyen', ('他坐飞机去北京。', 'tā zuò fēi jī qù Běi jīng', 'Il va à Pékin en avion.'),
     [('他', 'tā'), ('怎么', 'zěn me'), QU, ('北京', 'Běi jīng'), '？'], 'Comment va-t-il à Pékin ?'),
  TR('Dites-le comme à l’oral, avec 去 à la fin', ('我们去吃饭吧。', 'wǒ men qù chī fàn ba', 'Allons manger.'),
     [('走', 'zǒu'), '，', ('吃饭', 'chī fàn'), QU, '！'], 'Allez, on va manger !', reg='oral'),
]

def FX(toks, bad, bon, why):
    s = seg(*toks)
    assert s[bad]['p']
    return {'seg': s, 'bad': bad, 'bon': bon, 'why': why}

fixes = [
  FX([('我', 'wǒ'), ('茶', 'chá'), ('喝', 'hē'), '。'], 1, '我喝茶。',
     'L’objet suit le verbe, comme en français : 我喝茶.'),
  FX([('我', 'wǒ'), ('工作', 'gōng zuò'), ('明天', 'míng tiān'), '。'], 2, '我明天工作。',
     'Le moment se place avant le verbe, jamais à la fin.'),
  FX([('他', 'tā'), ('吃饭', 'chī fàn'), ('在饭馆', 'zài fàn guǎn'), '。'], 2, '他在饭馆吃饭。',
     'Le lieu avec 在 se place avant le verbe.'),
  FX([('我', 'wǒ'), ('去公司', 'qù gōng sī'), ('坐地铁', 'zuò dì tiě'), '。'], 2, '我坐地铁去公司。',
     'Le moyen se place avant 去 : on prend le métro, puis on va.'),
  FX([('我', 'wǒ'), ('买东西', 'mǎi dōng xi'), ('去商店', 'qù shāng diàn'), '。'], 2, '我去商店买东西。',
     'D’abord 去 + lieu, ensuite ce qu’on y fait.'),
  FX([('他', 'tā'), ('说', 'shuō'), ('用中文', 'yòng Zhōng wén'), '。'], 2, '他用中文说。',
     'L’outil, avec 用, se place avant le verbe : 用中文说.'),
  FX([('它', 'tā'), ('下雨了', 'xià yǔ le'), '。'], 0, '下雨了。',
     'La météo se dit sans sujet : 下雨了.'),
  FX([('我', 'wǒ'), ('用', 'yòng'), ('朋友', 'péng you'), ('去看电影', 'qù kàn diàn yǐng'), '。'], 1, '我跟朋友去看电影。',
     '用 présente une chose ; avec une personne, c’est 跟.'),
]

reemploi = [
  {'q': 'Une collègue vous demande comment vous allez au bureau. Répondez avec le moyen de transport.',
   'verif': [{'type': 'contient', 'v': '去公司', 'msg': 'Le déplacement : 去公司.'},
             {'type': 'un_parmi', 'v': ['坐', '开车', '走路', '打车'], 'msg': 'Le moyen : 坐…, 开车, 走路 ou 打车, avant 去.'}],
   'modeles': [EX('我坐地铁去公司。', 'wǒ zuò dì tiě qù gōng sī', 'Je vais au bureau en métro.'),
               EX('我开车去公司。', 'wǒ kāi chē qù gōng sī', 'Je vais au bureau en voiture.')],
   'criteres': ['Le moyen avant 去', 'Le lieu juste après 去']},
  {'q': 'Un ami vous demande ce que vous faites samedi. Dites où vous allez et pour quoi faire.',
   'verif': [{'type': 'contient', 'v': '星期六', 'msg': 'Le moment : 星期六, avant le verbe.'},
             {'type': 'contient', 'v': '去', 'msg': 'Le déplacement : 去 + lieu.'}],
   'modeles': [EX('我星期六去商店买东西。', 'wǒ xīng qī liù qù shāng diàn mǎi dōng xi', 'Samedi, je vais faire des courses au magasin.'),
               EX('星期六我去朋友家玩儿。', 'xīng qī liù wǒ qù péng you jiā wánr', 'Samedi, je vais m’amuser chez des amis.')],
   'criteres': ['Le moment avant le verbe', '去 + lieu, puis l’action']},
  {'q': 'Il pleut. Proposez à un ami de prendre un taxi.',
   'verif': [{'type': 'contient', 'v': '下雨了', 'msg': 'La météo, sans sujet : 下雨了.'},
             {'type': 'contient', 'v': '打车', 'msg': 'Le taxi : 打车.'}],
   'modeles': [EX('下雨了，我们打车去吧。', 'xià yǔ le, wǒ men dǎ chē qù ba', 'Il pleut, prenons un taxi.', reg='oral'),
               EX('下雨了，打车吧。', 'xià yǔ le, dǎ chē ba', 'Il pleut, prenons un taxi.', reg='oral')],
   'criteres': ['下雨了 sans sujet', '吧 pour proposer']},
  {'q': 'Quelqu’un vous parle en anglais. Demandez-lui de parler chinois.',
   'verif': [{'type': 'contient', 'v': '用中文', 'msg': 'La langue, avec 用, avant le verbe : 用中文.'},
             {'type': 'contient', 'v': '说', 'msg': 'Le verbe : 说.'}],
   'modeles': [EX('请用中文说。', 'qǐng yòng Zhōng wén shuō', 'Parlez chinois, s’il vous plaît.'),
               EX('你可以用中文说吗？', 'nǐ kě yǐ yòng Zhōng wén shuō ma', 'Pouvez-vous parler chinois ?')],
   'criteres': ['用 + langue avant le verbe', '请 pour la politesse']},
]

fiche = {
  'id': 'g101', 'hsk': 1, 'fam': 'phrase', 'th': ['voyage', 'espace'],
  'title': 'L’ordre de la phrase : 我明天坐地铁去商店买东西, 用中文说, 下雨了',
  'resume': 'Sujet, verbe, objet, comme en français ; mais tout ce qui encadre l’action passe avant le verbe : le moment, puis le lieu (我明天在家吃饭). Deux verbes à la suite disent le but (去商店买东西), le moyen (坐地铁去) ou l’outil (用手机买票, 用中文说), dans l’ordre des faits. La négation se met devant le premier verbe (我不坐地铁去). La météo se dit sans sujet : 下雨了.',
  'hsk3': [],
  'equiv': equiv,
  'steps': steps, 'tableau': tableau, 'piege': piege,
  'voir': ['g201', 'g207', 'g303', 'g308', 'g331', 'g332'],
  'banque': banque, 'leurres': leurres, 'gabarits': gabarits,
  'transfo': transfo, 'fixes': fixes, 'reemploi': reemploi,
}

# ---------------------------------------------------------------------
# Contrôles
# ---------------------------------------------------------------------
assert len(steps) <= 9
assert any(s.get('reg') == 'oral' for s in steps)
assert any(g.get('reg') == 'oral' for g in gabarits)
assert len(gabarits) >= 5
assert len(banque) == 18 and len(leurres) == 12 and len(transfo) == 9 and len(fixes) == 8 and len(reemploi) == 4
assert 14 <= len(tableau['rows']) <= 28
for b in banque:
    assert b['seg'][b['cle']]['h'] not in leurres
for r in reemploi:
    for v in r['verif']:
        if v['type'] == 'contient': assert all(v['v'] in m['hz'] for m in r['modeles']), v
        if v['type'] == 'absent': assert all(v['v'] not in m['hz'] for m in r['modeles']), v
        if v['type'] == 'un_parmi': assert all(any(x in m['hz'] for x in v['v']) for m in r['modeles']), v
# Garde-fous : jamais de moyen ni de lieu en 在 après le verbe principal ; jamais 每天 sans 都.
for g in gabarits:
    for s in tirages(g, None):
        h = hz(s)
        assert '每天' not in h, h
        assert not re.search('去[^，。？！]*(坐|开车|走路|打车)', h.split('——')[0]) or '，' in h, h
err = controles(fiche)
assert not err, '\n'.join(err)

if __name__ == '__main__':
    tot = sum(combos(g) for g in gabarits)
    print('g101 — %d écrans, %d gabarits, %d phrases engendrées' % (len(steps), len(gabarits), tot))
    for i, g in enumerate(gabarits, 1):
        print('\n— gabarit %d (%d phrases)%s : %s' % (i, combos(g), ' [oral]' if g.get('reg') else '', g['fr']))
        for s in tirages(g, 4, graine=i):
            print('   ', hz(s), ' | ', py(s))
    if '--banque' in sys.argv:
        print('\nBanque × leurres :')
        for b in banque:
            print('   ', '  '.join(''.join(l if k == b['cle'] else t['h'] for k, t in enumerate(b['seg'])) for l in leurres))
    if '--tout' in sys.argv:
        for i, g in enumerate(gabarits, 1):
            print('\n== gabarit %d' % i)
            for s in tirages(g, None):
                print('   ', hz(s))
    import gram_lib
    sd = sorted({m for h, p, _ in gram_lib._LECTURES for m in sandhi(h, p)})
    print('\nSandhi à relire :', len(sd)); [print('   ', m) for m in sd]
    ec = rapport_lectures()
    print('\nÉcarts de lecture (pypinyin) à relire :', len(ec)); [print('   ', m) for m in ec]
    if '--poser' in sys.argv:
        d = poser(fiche, os.path.join(os.path.dirname(__file__), '..', '..', 'data-gram.js'))
        print('\nFiche posée dans data-gram.js (+%d caractères).' % d)
