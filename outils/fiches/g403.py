# -*- coding: utf-8 -*-
"""g403 — Rectifier et enchaîner (HSK 4).
不是…而是 (rectifier ; à l’oral 不是…，是…), face à 不是…就是 (g329) ;
既…又 / 既…也 / 既不…也不 (g321 pour 又…又) ; 首先…其次 (g329 pour 首先…然后) ;
于是 face à 所以 (g209) ; (再)加上 ; 此外 et 而 de contraste en reconnaissance.
Renvois : g209, g321, g329.
Usage : python3 outils/fiches/g403.py [--banque] [--tout] [--poser]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gram_lib import *

# ---------------------------------------------------------------------
# Écrans
# ---------------------------------------------------------------------
steps = [
  ecran('Pas A, mais B : 不是⋯而是', [
    '<b>不是</b>⋯<b>而是</b>⋯ corrige une idée : ce n’est pas A, c’est B. 他<b>不是</b>不想来，<b>而是</b>没有时间 — <i>ce n’est pas qu’il ne veuille pas venir, c’est qu’il n’a pas le temps</i>.',
    'La première partie reprend ce que l’on croit, ou ce que l’autre vient de dire ; la seconde rétablit les faits : 我学中文<b>不是</b>为了工作，<b>而是</b>因为喜欢.',
    'Les deux parties ont la même forme : deux noms, deux verbes ou deux causes. 这<b>不是</b>我的书，<b>而是</b>图书馆的. Le sujet se dit une seule fois, devant 不是.',
    'Le français dit « ce n’est pas que…, c’est que… » ou « non pas…, mais… ». Le chinois garde 不是 devant et place 而是 en tête de la seconde partie : 这<b>不是</b>问题，<b>而是</b>机会.'],
    [EX('他不是不想来，而是没有时间。', 'tā bú shì bù xiǎng lái, ér shì méi yǒu shí jiān', 'Ce n’est pas qu’il ne veuille pas venir, c’est qu’il n’a pas le temps.'),
     EX('我学中文不是为了工作，而是因为喜欢。', 'wǒ xué Zhōng wén bú shì wèi le gōng zuò, ér shì yīn wèi xǐ huan', 'J’apprends le chinois non pas pour le travail, mais parce que j’aime ça.'),
     EX('这不是我的书，而是图书馆的。', 'zhè bú shì wǒ de shū, ér shì tú shū guǎn de', 'Ce n’est pas mon livre, c’est celui de la bibliothèque.')],
    {'q': '他不是不想来，而是没有时间 veut dire :', 'a': ['il aimerait venir, mais il n’a pas le temps', 'il ne veut pas venir et n’a pas le temps'], 'ok': 0,
     'why': '不是 écarte une explication (il ne veut pas) ; 而是 donne la vraie : le manque de temps.'}),

  ecran('Un seul mot change tout : 而是 ou 就是', [
    'Vous connaissez <b>不是</b>⋯<b>就是</b>⋯ (fiche 329) : l’un ou l’autre. 他每天<b>不是</b>看电视<b>就是</b>玩儿手机. Les deux choses arrivent, tour à tour.',
    '不是⋯<b>而是</b> fait l’inverse : il écarte la première et garde la seconde. 他<b>不是</b>在看电视，<b>而是</b>在看书 — <i>il ne regarde pas la télévision, il lit</i>.',
    'Tout tient au second mot. Avec 就是, les deux possibilités restent ouvertes ; avec 而是, une seule est vraie.',
    'Le rythme aide aussi : 不是⋯就是 file d’un trait, 不是下雨就是刮风 ; 不是⋯而是 marque une pause avant la correction : 他不是在看电视，<b>而是</b>在看书.'],
    [EX('他每天不是看电视就是玩儿手机。', 'tā měi tiān bú shì kàn diàn shì jiù shì wánr shǒu jī', 'Tous les jours, c’est télévision ou téléphone.'),
     EX('他不是在看电视，而是在看书。', 'tā bú shì zài kàn diàn shì, ér shì zài kàn shū', 'Il ne regarde pas la télévision, il lit.'),
     EX('这两天不是下雨就是刮风。', 'zhè liǎng tiān bú shì xià yǔ jiù shì guā fēng', 'Ces jours-ci, c’est la pluie ou le vent.')],
    {'q': '« Il ne dort pas, il travaille » se dit :', 'a': ['他不是在睡觉，而是在工作。', '他不是在睡觉就是在工作。'], 'ok': 0,
     'why': '而是 écarte la première possibilité ; 就是 les garde toutes les deux.'}),

  ecran('À la fois : 既⋯又, 既⋯也', [
    '<b>既</b>⋯<b>又</b>⋯ réunit deux qualités : 这个菜<b>既</b>便宜<b>又</b>好吃 — <i>ce plat est à la fois bon marché et bon</i>. Vous connaissez 又⋯又 (fiche 321) ; 既⋯又 dit la même chose, un peu plus posément.',
    'Avec deux groupes verbaux, la seconde partie prend souvent <b>也</b>, après une virgule : 他<b>既</b>会说英语，<b>也</b>会说法语.',
    '既 se place après le sujet, comme 又 et 也 : 她<b>既</b>聪明<b>又</b>努力. Les deux parties ont la même forme : deux adjectifs, ou deux verbes.',
    'Avec la négation, 既不⋯也不 veut dire « ni… ni… » : 他<b>既</b>不抽烟<b>也</b>不喝酒. Le français pose « ne » une seule fois ; le chinois répète 不 dans chaque partie.'],
    [EX('这个菜既便宜又好吃。', 'zhè ge cài jì pián yi yòu hǎo chī', 'Ce plat est à la fois bon marché et bon.'),
     EX('他既会说英语，也会说法语。', 'tā jì huì shuō Yīng yǔ, yě huì shuō Fǎ yǔ', 'Il parle anglais, et aussi français.'),
     EX('他既不抽烟也不喝酒。', 'tā jì bù chōu yān yě bù hē jiǔ', 'Il ne fume pas et ne boit pas.')],
    {'q': '既 se place :', 'a': ['après le sujet, devant le premier adjectif ou verbe', 'en tête de phrase, devant le sujet'], 'ok': 0,
     'why': 'Comme 又 et 也, 既 est un adverbe : 这个菜既便宜又好吃.'}),

  ecran('Des raisons à la suite : 首先⋯其次', [
    'Vous connaissez 首先⋯然后⋯最后 (fiche 329) pour dérouler des étapes. Pour aligner des raisons, le chinois dit <b>首先</b>⋯<b>其次</b>⋯ : <b>首先</b>，这里很安静；<b>其次</b>，房租不贵.',
    '然后 suit le temps : ce qui se fait après. <b>其次</b> suit l’importance : ce qui compte ensuite. 学中文，<b>首先</b>要有兴趣，<b>其次</b>要有时间.',
    'La liste se ferme avec <b>最后</b>, ou avec 还有 à l’oral. Chaque mot ouvre sa partie : <b>首先</b>，价格合适；<b>其次</b>，服务很好；<b>最后</b>，离家很近.',
    'Le français dit « d’abord…, ensuite… » dans les deux cas. Le chinois choisit : 然后 pour une suite d’actions, 其次 pour une liste de raisons. 我选这家饭馆，<b>首先</b>是因为便宜，<b>其次</b>是因为离家近.'],
    [EX('首先，这里很安静；其次，房租不贵。', 'shǒu xiān, zhè lǐ hěn ān jìng; qí cì, fáng zū bú guì', 'D’abord, c’est calme ici ; ensuite, le loyer n’est pas cher.'),
     EX('学中文，首先要有兴趣，其次要有时间。', 'xué Zhōng wén, shǒu xiān yào yǒu xìng qù, qí cì yào yǒu shí jiān', 'Pour apprendre le chinois, il faut d’abord de l’intérêt, ensuite du temps.'),
     EX('我选这家饭馆，首先是因为便宜，其次是因为离家近。', 'wǒ xuǎn zhè jiā fàn guǎn, shǒu xiān shì yīn wèi pián yi, qí cì shì yīn wèi lí jiā jìn', 'J’ai choisi ce restaurant d’abord parce qu’il est bon marché, ensuite parce qu’il est près de chez moi.')],
    {'q': 'Pour donner la deuxième raison d’un choix, vous dites :', 'a': ['其次', '然后'], 'ok': 0,
     'why': '然后 enchaîne des actions dans le temps ; 其次 classe des raisons.'}),

  ecran('Et alors : 于是', [
    '<b>于是</b> raconte ce qui s’est passé ensuite, à cause de ce qui précède : 车一直不来，<b>于是</b>我们走路回家了 — <i>le bus ne venait pas, alors nous sommes rentrés à pied</i>.',
    'Il ouvre la seconde partie, devant le sujet. Si le sujet est le même, on ne le répète pas : 他觉得很累，<b>于是</b>回家休息了.',
    'Ce qui suit 于是 est une action qui a vraiment eu lieu : on raconte. 大家都饿了，<b>于是</b>我们去吃饭了.',
    'Le français dit « alors » ou « du coup ». Le chinois réserve 于是 au récit : pour un conseil ou un projet, il ne convient pas (écran suivant).'],
    [EX('车一直不来，于是我们走路回家了。', 'chē yì zhí bù lái, yú shì wǒ men zǒu lù huí jiā le', 'Le bus ne venait pas, alors nous sommes rentrés à pied.'),
     EX('他觉得很累，于是回家休息了。', 'tā jué de hěn lèi, yú shì huí jiā xiū xi le', 'Il se sentait fatigué, alors il est rentré se reposer.'),
     EX('大家都饿了，于是我们去吃饭了。', 'dà jiā dōu è le, yú shì wǒ men qù chī fàn le', 'Tout le monde avait faim, alors nous sommes allés manger.')],
    {'q': '于是 introduit :', 'a': ['une action qui a suivi, dans un récit', 'un conseil pour plus tard'], 'ok': 0,
     'why': '于是 raconte : ce qui suit s’est vraiment produit.'}),

  ecran('Raconter ou conclure : 于是 ou 所以', [
    '<b>所以</b> (fiche 209) tire une conséquence, quelle qu’elle soit : un état, un jugement, un conseil. 今天很冷，<b>所以</b>你要多穿点儿.',
    '<b>于是</b> enchaîne deux faits dans le temps : le second s’est produit après le premier. Pour un conseil ou un projet, il ne convient pas : 明天会下雨，于是我们别去了 est fautif ; dites <b>所以</b>.',
    'Un état qui découle d’un autre prend aussi 所以 : 他很聪明，<b>所以</b>学得很快. 于是 attend une action : 他饿了，<b>于是</b>去买了一个面包.',
    'Avec 因为, gardez la paire 因为⋯<b>所以</b> : <b>因为</b>下雨，<b>所以</b>我们没去公园. Pour raconter sans 因为, 于是 convient : 下雨了，<b>于是</b>我们在家看了一部电影.'],
    [EX('今天很冷，所以你要多穿点儿。', 'jīn tiān hěn lěng, suǒ yǐ nǐ yào duō chuān diǎnr', 'Il fait froid aujourd’hui, alors couvre-toi.'),
     EX('他饿了，于是去买了一个面包。', 'tā è le, yú shì qù mǎi le yí ge miàn bāo', 'Il avait faim, alors il est allé s’acheter un pain.'),
     EX('下雨了，于是我们在家看了一部电影。', 'xià yǔ le, yú shì wǒ men zài jiā kàn le yí bù diàn yǐng', 'Il pleuvait, alors nous avons regardé un film à la maison.')],
    {'q': 'Quelle phrase est correcte ?', 'a': ['明天会下雨，所以我们别去了。', '明天会下雨，于是我们别去了。'], 'ok': 0,
     'why': '于是 raconte ce qui a eu lieu ; un conseil ou un projet demande 所以.'}),

  ecran('Ajoutez à cela : (再)加上', [
    '<b>加上</b> ajoute une seconde raison à la première, et la suite dit le résultat : 他工作很忙，<b>加上</b>孩子还小，所以很少出去玩 — <i>il est très pris, et avec un enfant encore petit, il sort peu</i>.',
    'On dit très souvent <b>再加上</b> : 路很远，<b>再加上</b>下雨，我们迟到了. Le français dit « ajoutez à cela », « en plus » ou « avec ».',
    'Les raisons empilées pèsent dans le même sens, et le résultat suit, souvent avec 所以 ou 就 : 太晚了，<b>再加上</b>我有点儿累，就不去了.',
    'Au sens propre, 加上 veut dire « ajouter » : 再<b>加上</b>一点儿盐 — <i>ajoutez encore un peu de sel</i>. Le connecteur vient de là : on ajoute une raison comme on ajoute du sel.'],
    [EX('他工作很忙，加上孩子还小，所以很少出去玩。', 'tā gōng zuò hěn máng, jiā shàng hái zi hái xiǎo, suǒ yǐ hěn shǎo chū qù wán', 'Il est très pris, et avec un enfant encore petit, il sort peu.'),
     EX('路很远，再加上下雨，我们迟到了。', 'lù hěn yuǎn, zài jiā shàng xià yǔ, wǒ men chí dào le', 'La route était longue, et avec la pluie en plus, nous sommes arrivés en retard.'),
     EX('再加上一点儿盐。', 'zài jiā shàng yì diǎnr yán', 'Ajoutez encore un peu de sel.')],
    {'q': 'Dans 路很远，再加上下雨，我们迟到了, 再加上 introduit :', 'a': ['une raison de plus', 'une opposition'], 'ok': 0,
     'why': '加上 empile une seconde raison, qui pèse dans le même sens que la première.'}),

  ecran('À lire : 此外 et le 而 de contraste', [
    '<b>此外</b> est le 另外 de l’écrit (fiche 329) : il ajoute un nouvel élément, en tête de phrase. 这里交通方便，<b>此外</b>，房租也不贵. À l’oral, dites 另外 ou 还有.',
    'Entre deux propositions, <b>而</b> oppose deux faits mis côte à côte : 哥哥很高，<b>而</b>弟弟很矮 — <i>l’aîné est grand, alors que le cadet est petit</i>.',
    '而 ouvre la seconde partie, devant le sujet, comme « alors que » ou « tandis que ». À l’oral, on dit 可是, ou l’on pose simplement les deux phrases côte à côte : 哥哥很高，弟弟很矮.',
    'Vous avez déjà vu ce 而 dans 而且 et dans 不是⋯而是 : il marque une articulation entre deux parties. Pour « et » entre deux noms, c’est 和 : 哥哥和弟弟.'],
    [EX('这里交通方便，此外，房租也不贵。', 'zhè lǐ jiāo tōng fāng biàn, cǐ wài, fáng zū yě bú guì', 'Ici, les transports sont pratiques ; de plus, le loyer n’est pas cher.'),
     EX('哥哥很高，而弟弟很矮。', 'gē ge hěn gāo, ér dì di hěn ǎi', 'L’aîné est grand, alors que le cadet est petit.'),
     EX('南方人爱吃米饭，而北方人爱吃面条。', 'nán fāng rén ài chī mǐ fàn, ér běi fāng rén ài chī miàn tiáo', 'Les gens du Sud aiment le riz, tandis que ceux du Nord aiment les nouilles.')],
    {'q': 'À l’oral, à la place de 哥哥很高，而弟弟很矮, vous diriez plutôt :', 'a': ['哥哥很高，可是弟弟很矮。', '哥哥很高和弟弟很矮。'], 'ok': 0,
     'why': 'Le 而 de contraste est écrit ; à l’oral, 可是, ou rien. 和 ne relie jamais deux propositions.'}),

  ecran('À l’oral — 不是⋯，是⋯, 再加上, 就', [
    'Entre amis, 而 tombe : <b>不是</b>我不想帮你，<b>是</b>我真的不会 — <i>ce n’est pas que je ne veuille pas t’aider, c’est que je ne sais vraiment pas</i>.',
    'Le tour sert à se justifier ou à dissiper un malentendu : 我<b>不是</b>说你，<b>是</b>说他 — <i>je ne parlais pas de toi, je parlais de lui</i>.',
    'Pour raconter, la conversation préfère souvent <b>就</b>, après le sujet, à 于是 : 车一直不来，我们<b>就</b>走回家了.',
    '<b>再加上</b> se dit volontiers pour empiler les excuses : 太晚了，<b>再加上</b>我有点儿累，就不去了 — <i>il est tard, et en plus je suis un peu fatigué : je n’y vais pas</i>.'],
    [EX('不是我不想帮你，是我真的不会。', 'bú shì wǒ bù xiǎng bāng nǐ, shì wǒ zhēn de bú huì', 'Ce n’est pas que je ne veuille pas t’aider, c’est que je ne sais vraiment pas.', reg='oral'),
     EX('我不是说你，是说他。', 'wǒ bú shì shuō nǐ, shì shuō tā', 'Je ne parlais pas de toi, je parlais de lui.', reg='oral'),
     EX('车一直不来，我们就走回家了。', 'chē yì zhí bù lái, wǒ men jiù zǒu huí jiā le', 'Le bus ne venait pas, du coup on est rentrés à pied.', reg='oral'),
     EX('太晚了，再加上我有点儿累，就不去了。', 'tài wǎn le, zài jiā shàng wǒ yǒu diǎnr lèi, jiù bú qù le', 'Il est tard, et en plus je suis un peu fatigué : je n’y vais pas.', reg='oral')],
    {'q': 'Votre amie croit que vous critiquez son travail. Vous la rassurez :', 'a': ['我不是说你，是说他。', '我不是说你就是说他。'], 'ok': 0,
     'why': '不是⋯，是⋯ corrige le malentendu ; 不是⋯就是 dirait « toi ou lui ».'},
    reg='oral'),
]

# ---------------------------------------------------------------------
# Tableau, piège
# ---------------------------------------------------------------------
tableau = {'cols': ['Construction', 'Exemple', 'Ce qu’elle fait'], 'rows': [
  ['不是 A，而是 B', '他不是不想来，而是没有时间', 'Rectifier une explication'],
  ['Sujet + 不是为了 …，而是因为 …', '我学中文不是为了工作，而是因为喜欢', 'Rectifier un motif'],
  ['这不是 A，而是 B', '这不是我的书，而是图书馆的', 'Rectifier une chose'],
  ['不是在 A，而是在 B', '他不是在看电视，而是在看书', 'Une seule est vraie'],
  ['不是 A 就是 B (fiche 329)', '这两天不是下雨就是刮风', 'L’un ou l’autre'],
  ['既 + adjectif + 又 + adjectif', '这个菜既便宜又好吃', 'Deux qualités'],
  ['既 + verbe，也 + verbe', '他既会说英语，也会说法语', 'Deux savoir-faire'],
  ['既不 …也不 …', '他既不抽烟也不喝酒', 'Ni… ni…'],
  ['又 … 又 … (fiche 321)', '这个菜又便宜又好吃', 'La même chose, plus parlé'],
  ['首先 …，其次 …', '首先，这里很安静；其次，房租不贵', 'Classer des raisons'],
  ['首先 …，其次 …，最后 …', '首先，价格合适；其次，服务很好；最后，离家很近', 'Une liste complète'],
  ['首先 …，然后 … (fiche 329)', '首先放油，然后放菜', 'Des étapes dans le temps'],
  ['…，于是 + action', '车一直不来，于是我们走路回家了', 'Ce qui a suivi'],
  ['…，于是 + action (même sujet)', '他觉得很累，于是回家休息了', 'Le sujet ne se répète pas'],
  ['…，所以 + état ou conseil (fiche 209)', '今天很冷，所以你要多穿点儿', 'La conséquence'],
  ['因为 …，所以 …', '因为下雨，所以我们没去公园', 'La paire reste 因为⋯所以'],
  ['…，加上 …，所以 …', '他工作很忙，加上孩子还小，所以很少出去玩', 'Ajouter une raison'],
  ['…，再加上 …', '路很远，再加上下雨，我们迟到了', 'La forme la plus courante'],
  ['加上 (verbe)', '再加上一点儿盐', 'Ajouter, au sens propre'],
  ['此外 (écrit)', '这里交通方便，此外，房租也不贵', 'De plus : 另外, 还有 à l’oral'],
  ['A，而 B (écrit)', '哥哥很高，而弟弟很矮', 'Alors que : 可是 à l’oral'],
  ['不是 A，是 B (oral)', '不是我不想帮你，是我真的不会', 'Se justifier'],
  ['我不是说 A，是说 B (oral)', '我不是说你，是说他', 'Dissiper un malentendu'],
  ['…，sujet + 就 … 了 (oral)', '车一直不来，我们就走回家了', 'Raconter sans 于是'],
]}

piege = {
  'bad': {'hz': '明天会下雨，于是我们别去了。', 'py': 'míng tiān huì xià yǔ, yú shì wǒ men bié qù le'},
  'good': {'hz': '明天会下雨，所以我们别去了。', 'py': 'míng tiān huì xià yǔ, suǒ yǐ wǒ men bié qù le'},
  'why': 'Le français dit « alors » pour raconter comme pour conclure. Le chinois sépare : 于是 raconte ce qui s’est vraiment passé ensuite (车一直不来，于是我们走路回家了) ; il ne s’emploie ni pour un conseil, ni pour un projet. Ici, on conclut et l’on propose : 明天会下雨，所以我们别去了.'}
assert_py(piege['bad']['hz'], piege['bad']['py']); assert_py(piege['good']['hz'], piege['good']['py'])
lectures(piege['bad']['hz'], piege['bad']['py']); lectures(piege['good']['hz'], piege['good']['py'])

# ---------------------------------------------------------------------
# Banque (18), leurres (12)
# ---------------------------------------------------------------------
def B(toks, cle, fr, reg=None):
    s = seg(*toks)
    assert s[cle]['p'], 'Clé sur un jeton non touchable'
    d = {'seg': s, 'cle': cle, 'fr': fr}
    if reg:
        d['reg'] = reg
    return d

banque = [
  B([('他', 'tā'), ('不是', 'bú shì'), ('不想来', 'bù xiǎng lái'), '，', ('而是', 'ér shì'), ('没有', 'méi yǒu'), ('时间', 'shí jiān'), '。'], 4, 'Ce n’est pas qu’il ne veuille pas venir, c’est qu’il n’a pas le temps.'),
  B([('我', 'wǒ'), ('学中文', 'xué Zhōng wén'), ('不是', 'bú shì'), ('为了', 'wèi le'), ('工作', 'gōng zuò'), '，', ('而是', 'ér shì'), ('因为', 'yīn wèi'), ('喜欢', 'xǐ huan'), '。'], 6, 'J’apprends le chinois non pas pour le travail, mais parce que j’aime ça.'),
  B([('这', 'zhè'), ('不是', 'bú shì'), ('我的书', 'wǒ de shū'), '，', ('而是', 'ér shì'), ('图书馆的', 'tú shū guǎn de'), '。'], 4, 'Ce n’est pas mon livre, c’est celui de la bibliothèque.'),
  B([('他', 'tā'), ('不是', 'bú shì'), ('在看电视', 'zài kàn diàn shì'), '，', ('而是', 'ér shì'), ('在看书', 'zài kàn shū'), '。'], 1, 'Il ne regarde pas la télévision, il lit.'),
  B([('这个菜', 'zhè ge cài'), ('既', 'jì'), ('便宜', 'pián yi'), ('又', 'yòu'), ('好吃', 'hǎo chī'), '。'], 1, 'Ce plat est à la fois bon marché et bon.'),
  B([('她', 'tā'), ('既', 'jì'), ('聪明', 'cōng ming'), ('又', 'yòu'), ('努力', 'nǔ lì'), '。'], 3, 'Elle est à la fois intelligente et travailleuse.'),
  B([('他', 'tā'), ('既', 'jì'), ('会说', 'huì shuō'), ('英语', 'Yīng yǔ'), '，', ('也', 'yě'), ('会说', 'huì shuō'), ('法语', 'Fǎ yǔ'), '。'], 1, 'Il parle anglais, et aussi français.'),
  B([('他', 'tā'), ('既', 'jì'), ('不抽烟', 'bù chōu yān'), ('也', 'yě'), ('不喝酒', 'bù hē jiǔ'), '。'], 3, 'Il ne fume pas et ne boit pas.'),
  B([('首先', 'shǒu xiān'), '，', ('这里', 'zhè lǐ'), ('很安静', 'hěn ān jìng'), '；', ('其次', 'qí cì'), '，', ('房租', 'fáng zū'), ('不贵', 'bú guì'), '。'], 5, 'D’abord, c’est calme ici ; ensuite, le loyer n’est pas cher.'),
  B([('学中文', 'xué Zhōng wén'), '，', ('首先', 'shǒu xiān'), ('要有兴趣', 'yào yǒu xìng qù'), '，', ('其次', 'qí cì'), ('要有时间', 'yào yǒu shí jiān'), '。'], 5, 'Pour apprendre le chinois, il faut d’abord de l’intérêt, ensuite du temps.'),
  B([('车', 'chē'), ('一直', 'yì zhí'), ('不来', 'bù lái'), '，', ('于是', 'yú shì'), ('我们', 'wǒ men'), ('走路', 'zǒu lù'), ('回家了', 'huí jiā le'), '。'], 4, 'Le bus ne venait pas, alors nous sommes rentrés à pied.'),
  B([('他', 'tā'), ('觉得', 'jué de'), ('很累', 'hěn lèi'), '，', ('于是', 'yú shì'), ('回家', 'huí jiā'), ('休息了', 'xiū xi le'), '。'], 4, 'Il se sentait fatigué, alors il est rentré se reposer.'),
  B([('大家', 'dà jiā'), ('都', 'dōu'), ('饿了', 'è le'), '，', ('于是', 'yú shì'), ('我们', 'wǒ men'), ('去吃饭了', 'qù chī fàn le'), '。'], 4, 'Tout le monde avait faim, alors nous sommes allés manger.'),
  B([('今天', 'jīn tiān'), ('很冷', 'hěn lěng'), '，', ('所以', 'suǒ yǐ'), ('你', 'nǐ'), ('要', 'yào'), ('多穿点儿', 'duō chuān diǎnr'), '。'], 3, 'Il fait froid aujourd’hui, alors couvre-toi.'),
  B([('他', 'tā'), ('工作', 'gōng zuò'), ('很忙', 'hěn máng'), '，', ('加上', 'jiā shàng'), ('孩子', 'hái zi'), ('还小', 'hái xiǎo'), '，', ('所以', 'suǒ yǐ'), ('很少', 'hěn shǎo'), ('出去玩', 'chū qù wán'), '。'], 4, 'Il est très pris, et avec un enfant encore petit, il sort peu.'),
  B([('路', 'lù'), ('很远', 'hěn yuǎn'), '，', ('再', 'zài'), ('加上', 'jiā shàng'), ('下雨', 'xià yǔ'), '，', ('我们', 'wǒ men'), ('迟到了', 'chí dào le'), '。'], 4, 'La route était longue, et avec la pluie en plus, nous sommes arrivés en retard.'),
  B([('不是', 'bú shì'), ('我', 'wǒ'), ('不想', 'bù xiǎng'), ('帮你', 'bāng nǐ'), '，', ('是', 'shì'), ('我', 'wǒ'), ('真的', 'zhēn de'), ('不会', 'bú huì'), '。'], 5, 'Ce n’est pas que je ne veuille pas t’aider, c’est que je ne sais vraiment pas.', reg='oral'),
  B([('我', 'wǒ'), ('不是', 'bú shì'), ('说你', 'shuō nǐ'), '，', ('是', 'shì'), ('说他', 'shuō tā'), '。'], 1, 'Je ne parlais pas de toi, je parlais de lui.', reg='oral'),
]
leurres = ['为了', '一边', '把', '被', '比', '的', '和', '跟', '给', '往', '从', '向']
equiv = [['此外', '另外', '还有']]

# ---------------------------------------------------------------------
# Gabarits
# ---------------------------------------------------------------------
gabarits = []

# 1. Écran 1 — sujet + 不是 + explication écartée，而是 + vraie raison
gabarits.append(gab(
  [S('s'), T('不是', 'bú shì'), S('a'), P('，'), T('而是', 'ér shì'), S('b'), P('。')],
  'Ce n’est pas que …, c’est que ….',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('她', 'tā', 'elle')),
   'a': col(('不想来', 'bù xiǎng lái', 'ne pas vouloir venir'), ('不喜欢你', 'bù xǐ huan nǐ', 'ne pas t’aimer'),
            ('不想帮忙', 'bù xiǎng bāng máng', 'ne pas vouloir aider'), ('不想吃', 'bù xiǎng chī', 'ne pas vouloir manger'),
            ('忘了', 'wàng le', 'avoir oublié'), ('不想去', 'bù xiǎng qù', 'ne pas vouloir y aller'),
            ('不想说', 'bù xiǎng shuō', 'ne pas vouloir le dire'), ('生气了', 'shēng qì le', 'être fâché'),
            ('不认真', 'bú rèn zhēn', 'manquer de sérieux'), ('不想买', 'bù xiǎng mǎi', 'ne pas vouloir l’acheter'),
            ('不愿意', 'bú yuàn yì', 'ne pas vouloir'), ('不想睡', 'bù xiǎng shuì', 'ne pas vouloir dormir')),
   'b': col(('没有时间', 'méi yǒu shí jiān', 'manquer de temps'), ('不了解你', 'bù liǎo jiě nǐ', 'mal te connaître'),
            ('不会做', 'bú huì zuò', 'ne pas savoir le faire'), ('已经吃饱了', 'yǐ jīng chī bǎo le', 'avoir déjà assez mangé'),
            ('太忙了', 'tài máng le', 'être débordé'), ('走不开', 'zǒu bu kāi', 'ne pas pouvoir se libérer'),
            ('不知道怎么说', 'bù zhī dào zěn me shuō', 'ne pas savoir comment le dire'), ('太累了', 'tài lèi le', 'être épuisé'),
            ('太紧张了', 'tài jǐn zhāng le', 'être trop stressé'), ('钱不够', 'qián bú gòu', 'manquer d’argent'),
            ('没有办法', 'méi yǒu bàn fǎ', 'ne pas avoir le choix'), ('睡不着', 'shuì bu zháo', 'ne pas arriver à dormir'))},
  [['a', 'b']], ['s']))

# 2. Écran 1 — 这不是 A，而是 B
gabarits.append(gab(
  [T('这不是', 'zhè bú shì'), S('a'), P('，'), T('而是', 'ér shì'), S('b'), P('。')],
  'Ce n’est pas …, c’est ….',
  {'a': col(('我的书', 'wǒ de shū', 'mon livre'), ('咖啡', 'kā fēi', 'du café'),
            ('我的手机', 'wǒ de shǒu jī', 'mon téléphone'), ('牛肉', 'niú ròu', 'du bœuf'),
            ('糖', 'táng', 'du sucre'), ('中国菜', 'Zhōng guó cài', 'de la cuisine chinoise'),
            ('我写的', 'wǒ xiě de', 'moi qui l’ai écrit'), ('鸡肉', 'jī ròu', 'du poulet'),
            ('水', 'shuǐ', 'de l’eau'), ('礼物', 'lǐ wù', 'un cadeau'),
            ('问题', 'wèn tí', 'un problème'), ('他的错', 'tā de cuò', 'sa faute')),
   'b': col(('图书馆的', 'tú shū guǎn de', 'celui de la bibliothèque'), ('茶', 'chá', 'du thé'),
            ('我妹妹的', 'wǒ mèi mei de', 'celui de ma sœur'), ('羊肉', 'yáng ròu', 'du mouton'),
            ('盐', 'yán', 'du sel'), ('日本菜', 'Rì běn cài', 'de la cuisine japonaise'),
            ('我朋友写的', 'wǒ péng you xiě de', 'mon ami'), ('鱼', 'yú', 'du poisson'),
            ('酒', 'jiǔ', 'de l’alcool'), ('我自己买的', 'wǒ zì jǐ mǎi de', 'je l’ai acheté moi-même'),
            ('机会', 'jī huì', 'une chance'), ('我的错', 'wǒ de cuò', 'la mienne'))},
  [['a', 'b']], []))

# 3. Écran 1 — action + 不是为了 / 因为 …，而是 …
gabarits.append(gab(
  [S('v'), T('不是', 'bú shì'), S('a'), P('，'), T('而是', 'ér shì'), S('b'), P('。')],
  '… non pas …, mais ….',
  {'v': col(('我学中文', 'wǒ xué Zhōng wén', 'j’apprends le chinois'), ('他打电话来', 'tā dǎ diàn huà lái', 'il appelle'),
            ('我减肥', 'wǒ jiǎn féi', 'je fais un régime'), ('她生气', 'tā shēng qì', 'elle est fâchée'),
            ('我不去', 'wǒ bú qù', 'je n’y vais pas'), ('他每天跑步', 'tā měi tiān pǎo bù', 'il court tous les jours'),
            ('我做饭', 'wǒ zuò fàn', 'je cuisine'), ('我们搬家', 'wǒ men bān jiā', 'nous déménageons'),
            ('他不吃肉', 'tā bù chī ròu', 'il ne mange pas de viande'), ('我找你', 'wǒ zhǎo nǐ', 'je viens te voir'),
            ('她学做菜', 'tā xué zuò cài', 'elle apprend à cuisiner'), ('他学开车', 'tā xué kāi chē', 'il apprend à conduire')),
   'a': col(('为了工作', 'wèi le gōng zuò', 'pour le travail'), ('为了借钱', 'wèi le jiè qián', 'pour emprunter de l’argent'),
            ('为了好看', 'wèi le hǎo kàn', 'pour être belle'), ('因为你迟到', 'yīn wèi nǐ chí dào', 'parce que tu es en retard'),
            ('因为没钱', 'yīn wèi méi qián', 'faute d’argent'), ('为了减肥', 'wèi le jiǎn féi', 'pour maigrir'),
            ('为了省钱', 'wèi le shěng qián', 'pour économiser'), ('因为房租贵', 'yīn wèi fáng zū guì', 'parce que le loyer est cher'),
            ('因为不喜欢', 'yīn wèi bù xǐ huan', 'parce qu’il n’aime pas ça'), ('为了借钱', 'wèi le jiè qián', 'pour emprunter de l’argent'),
            ('为了工作', 'wèi le gōng zuò', 'pour le travail'), ('为了上班', 'wèi le shàng bān', 'pour aller travailler')),
   'b': col(('因为喜欢', 'yīn wèi xǐ huan', 'parce que j’aime ça'), ('想请你吃饭', 'xiǎng qǐng nǐ chī fàn', 'pour t’inviter à dîner'),
            ('为了健康', 'wèi le jiàn kāng', 'pour la santé'), ('因为你没打电话', 'yīn wèi nǐ méi dǎ diàn huà', 'parce que tu n’as pas appelé'),
            ('因为没时间', 'yīn wèi méi shí jiān', 'faute de temps'), ('因为喜欢', 'yīn wèi xǐ huan', 'parce qu’il aime ça'),
            ('因为喜欢做', 'yīn wèi xǐ huan zuò', 'parce que j’aime ça'), ('因为离公司远', 'yīn wèi lí gōng sī yuǎn', 'parce que c’est loin du bureau'),
            ('为了身体健康', 'wèi le shēn tǐ jiàn kāng', 'pour sa santé'), ('想跟你聊聊', 'xiǎng gēn nǐ liáo liao', 'pour bavarder avec toi'),
            ('因为她爱吃', 'yīn wèi tā ài chī', 'parce qu’elle est gourmande'), ('为了带孩子出去玩', 'wèi le dài hái zi chū qù wán', 'pour sortir avec les enfants'))},
  [['v', 'a', 'b']], []))

# 4. Écran 3 — sujet + 既 + adjectif + 又 + adjectif
gabarits.append(gab(
  [S('s'), T('既', 'jì'), S('a'), T('又', 'yòu'), S('b'), P('。')],
  '… est à la fois … et ….',
  {'s': col(('这个菜', 'zhè ge cài', 'ce plat'), ('她', 'tā', 'elle'),
            ('这个房间', 'zhè ge fáng jiān', 'cette chambre'), ('他的中文', 'tā de Zhōng wén', 'son chinois'),
            ('这个工作', 'zhè ge gōng zuò', 'ce travail'), ('这件衣服', 'zhè jiàn yī fu', 'ce vêtement'),
            ('我的老师', 'wǒ de lǎo shī', 'mon professeur'), ('这条路', 'zhè tiáo lù', 'ce chemin'),
            ('这种水果', 'zhè zhǒng shuǐ guǒ', 'ce fruit'), ('他', 'tā', 'il'),
            ('那个地方', 'nà ge dì fang', 'cet endroit'), ('这个手机', 'zhè ge shǒu jī', 'ce téléphone')),
   'a': col(('便宜', 'pián yi', 'bon marché'), ('聪明', 'cōng ming', 'intelligente'),
            ('干净', 'gān jìng', 'propre'), ('流利', 'liú lì', 'fluide'),
            ('轻松', 'qīng sōng', 'tranquille'), ('好看', 'hǎo kàn', 'joli'),
            ('耐心', 'nài xīn', 'patient'), ('近', 'jìn', 'court'),
            ('甜', 'tián', 'sucré'), ('高', 'gāo', 'grand'),
            ('远', 'yuǎn', 'loin'), ('好用', 'hǎo yòng', 'pratique')),
   'b': col(('好吃', 'hǎo chī', 'bon'), ('努力', 'nǔ lì', 'travailleuse'),
            ('安静', 'ān jìng', 'calme'), ('标准', 'biāo zhǔn', 'correct'),
            ('有意思', 'yǒu yì si', 'intéressant'), ('舒服', 'shū fu', 'confortable'),
            ('热情', 'rè qíng', 'chaleureux'), ('安全', 'ān quán', 'sûr'),
            ('新鲜', 'xīn xiān', 'frais'), ('帅', 'shuài', 'beau'),
            ('贵', 'guì', 'cher'), ('不贵', 'bú guì', 'pas cher'))},
  [['s', 'a', 'b']], []))

# 5. Écran 3 — sujet + 既 + verbe，也 + verbe
gabarits.append(gab(
  [S('s'), T('既', 'jì'), S('a'), P('，'), T('也', 'yě'), S('b'), P('。')],
  '… … et aussi ….',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('她', 'tā', 'elle')),
   'a': col(('会说英语', 'huì shuō Yīng yǔ', 'parler anglais'), ('喜欢喝茶', 'xǐ huan hē chá', 'aimer le thé'),
            ('会做中国菜', 'huì zuò Zhōng guó cài', 'savoir cuisiner chinois'), ('要工作', 'yào gōng zuò', 'devoir travailler'),
            ('去过北京', 'qù guo Běi jīng', 'être allé à Pékin'), ('学过钢琴', 'xué guo gāng qín', 'avoir appris le piano'),
            ('认识你哥哥', 'rèn shi nǐ gē ge', 'connaître ton frère'), ('吃肉', 'chī ròu', 'manger de la viande'),
            ('喜欢夏天', 'xǐ huan xià tiān', 'aimer l’été'), ('会开车', 'huì kāi chē', 'savoir conduire'),
            ('能说中文', 'néng shuō Zhōng wén', 'parler chinois'), ('要多休息', 'yào duō xiū xi', 'devoir se reposer')),
   'b': col(('会说法语', 'huì shuō Fǎ yǔ', 'parler français'), ('喜欢喝咖啡', 'xǐ huan hē kā fēi', 'aimer le café'),
            ('会做法国菜', 'huì zuò Fǎ guó cài', 'savoir cuisiner français'), ('要照顾孩子', 'yào zhào gù hái zi', 'devoir s’occuper des enfants'),
            ('去过上海', 'qù guo Shàng hǎi', 'être allé à Shanghai'), ('学过跳舞', 'xué guo tiào wǔ', 'avoir appris la danse'),
            ('认识你姐姐', 'rèn shi nǐ jiě jie', 'connaître ta sœur'), ('吃鱼', 'chī yú', 'manger du poisson'),
            ('喜欢冬天', 'xǐ huan dōng tiān', 'aimer l’hiver'), ('会骑自行车', 'huì qí zì xíng chē', 'savoir faire du vélo'),
            ('能写汉字', 'néng xiě Hàn zì', 'écrire les caractères'), ('要多运动', 'yào duō yùn dòng', 'devoir faire du sport'))},
  [['a', 'b']], ['s']))

# 6. Écran 3 — sujet + 既不 … 也不 … (le 不 porté par les listes)
gabarits.append(gab(
  [S('s'), T('既', 'jì'), S('a'), T('也', 'yě'), S('b'), P('。')],
  '… ne … ni ….',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('她', 'tā', 'elle')),
   'a': col(('不抽烟', 'bù chōu yān', 'ne pas fumer'), ('不吃肉', 'bù chī ròu', 'pas de viande'),
            ('不喜欢喝茶', 'bù xǐ huan hē chá', 'ne pas aimer le thé'), ('不想出去', 'bù xiǎng chū qù', 'ne pas vouloir sortir'),
            ('不打电话', 'bù dǎ diàn huà', 'ne pas appeler'), ('不看电视', 'bú kàn diàn shì', 'ne pas regarder la télévision'),
            ('不胖', 'bú pàng', 'pas gros'), ('不同意', 'bù tóng yì', 'ne pas être d’accord'),
            ('不说话', 'bù shuō huà', 'ne pas parler'), ('不爱运动', 'bú ài yùn dòng', 'ne pas aimer le sport'),
            ('不认识新老板', 'bú rèn shi xīn lǎo bǎn', 'ne pas connaître le nouveau patron'), ('不会做饭', 'bú huì zuò fàn', 'ne pas savoir cuisiner')),
   'b': col(('不喝酒', 'bù hē jiǔ', 'ne pas boire'), ('不吃鱼', 'bù chī yú', 'pas de poisson'),
            ('不喜欢喝咖啡', 'bù xǐ huan hē kā fēi', 'ne pas aimer le café'), ('不想在家', 'bù xiǎng zài jiā', 'ne pas vouloir rester à la maison'),
            ('不回短信', 'bù huí duǎn xìn', 'ne pas répondre aux messages'), ('不玩儿手机', 'bù wánr shǒu jī', 'ne pas jouer sur son téléphone'),
            ('不瘦', 'bú shòu', 'pas mince'), ('不反对', 'bù fǎn duì', 'ne pas s’y opposer'),
            ('不吃饭', 'bù chī fàn', 'ne pas manger'), ('不爱看书', 'bú ài kàn shū', 'ne pas aimer lire'),
            ('不认识新同事', 'bú rèn shi xīn tóng shì', 'ne pas connaître les nouveaux collègues'), ('不会洗衣服', 'bú huì xǐ yī fu', 'ne pas savoir faire la lessive'))},
  [['a', 'b']], ['s']))

# 7. Écran 4 — sujet de la décision，首先 …，其次 …
gabarits.append(gab(
  [S('t'), P('，'), T('首先', 'shǒu xiān'), S('a'), P('，'), T('其次', 'qí cì'), S('b'), P('。')],
  '…, d’abord …, ensuite ….',
  {'t': col(('我选这家饭馆', 'wǒ xuǎn zhè jiā fàn guǎn', 'j’ai choisi ce restaurant'), ('我喜欢这个房子', 'wǒ xǐ huan zhè ge fáng zi', 'j’aime cette maison'),
            ('学中文', 'xué Zhōng wén', 'pour apprendre le chinois'), ('做这个菜', 'zuò zhè ge cài', 'pour faire ce plat'),
            ('我不想换工作', 'wǒ bù xiǎng huàn gōng zuò', 'je ne veux pas changer de travail'), ('找房子', 'zhǎo fáng zi', 'pour chercher un logement'),
            ('我喜欢这个城市', 'wǒ xǐ huan zhè ge chéng shì', 'j’aime cette ville'), ('我们今天不去', 'wǒ men jīn tiān bú qù', 'nous n’y allons pas aujourd’hui'),
            ('选手机', 'xuǎn shǒu jī', 'pour choisir un téléphone'), ('他是个好老师', 'tā shì ge hǎo lǎo shī', 'c’est un bon professeur'),
            ('要身体好', 'yào shēn tǐ hǎo', 'pour être en forme'), ('我推荐这本书', 'wǒ tuī jiàn zhè běn shū', 'je recommande ce livre')),
   'a': col(('是因为便宜', 'shì yīn wèi pián yi', 'parce qu’il est bon marché'), ('这里很安静', 'zhè lǐ hěn ān jìng', 'c’est calme'),
            ('要有兴趣', 'yào yǒu xìng qù', 'il faut de l’intérêt'), ('要把肉切好', 'yào bǎ ròu qiē hǎo', 'bien couper la viande'),
            ('我喜欢现在的同事', 'wǒ xǐ huan xiàn zài de tóng shì', 'j’aime mes collègues actuels'), ('要看交通', 'yào kàn jiāo tōng', 'regarder les transports'),
            ('这里的人很热情', 'zhè lǐ de rén hěn rè qíng', 'les gens sont chaleureux'), ('天气不好', 'tiān qì bù hǎo', 'il fait mauvais'),
            ('要好用', 'yào hǎo yòng', 'il doit être pratique'), ('他很有耐心', 'tā hěn yǒu nài xīn', 'il est très patient'),
            ('要睡好', 'yào shuì hǎo', 'bien dormir'), ('它很有意思', 'tā hěn yǒu yì si', 'il est passionnant')),
   'b': col(('是因为离家近', 'shì yīn wèi lí jiā jìn', 'parce qu’il est près de chez moi'), ('房租不贵', 'fáng zū bú guì', 'le loyer n’est pas cher'),
            ('要有时间', 'yào yǒu shí jiān', 'il faut du temps'), ('火不能太大', 'huǒ bù néng tài dà', 'le feu ne doit pas être trop fort'),
            ('新工作太远', 'xīn gōng zuò tài yuǎn', 'le nouveau est trop loin'), ('要看价格', 'yào kàn jià gé', 'regarder le prix'),
            ('东西不太贵', 'dōng xi bú tài guì', 'ce n’est pas trop cher'), ('大家都很累', 'dà jiā dōu hěn lèi', 'tout le monde est fatigué'),
            ('不能太贵', 'bù néng tài guì', 'il ne doit pas être trop cher'), ('他讲得很清楚', 'tā jiǎng de hěn qīng chu', 'il explique clairement'),
            ('要多运动', 'yào duō yùn dòng', 'faire du sport'), ('它不太难', 'tā bú tài nán', 'il n’est pas trop difficile'))},
  [['t', 'a', 'b']], []))

# 8. Écran 5 — fait，于是 + ce qui a suivi
gabarits.append(gab(
  [S('a'), P('，'), T('于是', 'yú shì'), S('b'), P('。')],
  '…, alors ….',
  {'a': col(('车一直不来', 'chē yì zhí bù lái', 'le bus ne venait pas'), ('他觉得很累', 'tā jué de hěn lèi', 'il se sentait fatigué'),
            ('大家都饿了', 'dà jiā dōu è le', 'tout le monde avait faim'), ('下雨了', 'xià yǔ le', 'il pleuvait'),
            ('他想去中国工作', 'tā xiǎng qù Zhōng guó gōng zuò', 'il voulait travailler en Chine'), ('饭馆人太多', 'fàn guǎn rén tài duō', 'le restaurant était bondé'),
            ('冰箱里没有菜了', 'bīng xiāng lǐ méi yǒu cài le', 'le frigo était vide'), ('我找不到钥匙', 'wǒ zhǎo bu dào yào shi', 'je ne trouvais pas mes clés'),
            ('他听说那部电影很好看', 'tā tīng shuō nà bù diàn yǐng hěn hǎo kàn', 'il avait entendu dire que ce film était bien'), ('天黑了', 'tiān hēi le', 'la nuit tombait'),
            ('汤太咸了', 'tāng tài xián le', 'la soupe était trop salée'), ('我的手机没电了', 'wǒ de shǒu jī méi diàn le', 'mon téléphone n’avait plus de batterie')),
   'b': col(('我们走路回家了', 'wǒ men zǒu lù huí jiā le', 'nous sommes rentrés à pied'), ('回家休息了', 'huí jiā xiū xi le', 'il est rentré se reposer'),
            ('我们去吃饭了', 'wǒ men qù chī fàn le', 'nous sommes allés manger'), ('我们在家看了一部电影', 'wǒ men zài jiā kàn le yí bù diàn yǐng', 'nous avons regardé un film à la maison'),
            ('开始学中文了', 'kāi shǐ xué Zhōng wén le', 'il s’est mis au chinois'), ('我们换了一家', 'wǒ men huàn le yì jiā', 'nous sommes allés ailleurs'),
            ('她去超市买了一些', 'tā qù chāo shì mǎi le yì xiē', 'elle est allée en acheter au supermarché'), ('给妈妈打了个电话', 'gěi mā ma dǎ le ge diàn huà', 'j’ai appelé ma mère'),
            ('也去看了', 'yě qù kàn le', 'il est allé le voir aussi'), ('我们回家了', 'wǒ men huí jiā le', 'nous sommes rentrés'),
            ('我加了一点儿水', 'wǒ jiā le yì diǎnr shuǐ', 'j’ai ajouté un peu d’eau'), ('借了朋友的', 'jiè le péng you de', 'j’ai emprunté celui d’un ami'))},
  [['a', 'b']], []))

# 9. Écran 7 — raison，(再)加上 + seconde raison，résultat
gabarits.append(gab(
  [S('a'), P('，'), S('j'), S('b'), P('，'), S('c'), P('。')],
  '…, et en plus …, ….',
  {'j': liste(('加上', 'jiā shàng', 'avec'), ('再加上', 'zài jiā shàng', 'et en plus')),
   'a': col(('他工作很忙', 'tā gōng zuò hěn máng', 'il est très pris'), ('路很远', 'lù hěn yuǎn', 'la route était longue'),
            ('这家饭馆很便宜', 'zhè jiā fàn guǎn hěn pián yi', 'ce restaurant est bon marché'), ('我昨天睡得很晚', 'wǒ zuó tiān shuì de hěn wǎn', 'je me suis couché tard hier'),
            ('他的中文本来就不错', 'tā de Zhōng wén běn lái jiù bú cuò', 'son chinois était déjà bon'), ('房租太贵', 'fáng zū tài guì', 'le loyer était trop cher'),
            ('天气很冷', 'tiān qì hěn lěng', 'il faisait froid'), ('她很聪明', 'tā hěn cōng ming', 'elle est intelligente'),
            ('那天是周末', 'nà tiān shì zhōu mò', 'c’était le week-end'), ('我对这儿不熟', 'wǒ duì zhèr bù shú', 'je ne connais pas le coin'),
            ('这个菜很辣', 'zhè ge cài hěn là', 'ce plat est épicé'), ('他刚来中国', 'tā gāng lái Zhōng guó', 'il vient d’arriver en Chine')),
   'b': col(('孩子还小', 'hái zi hái xiǎo', 'un enfant encore petit'), ('下雨', 'xià yǔ', 'la pluie'),
            ('菜也好吃', 'cài yě hǎo chī', 'c’est bon'), ('今天起得很早', 'jīn tiān qǐ de hěn zǎo', 'levé tôt ce matin'),
            ('他每天练习', 'tā měi tiān liàn xí', 'il pratique tous les jours'), ('离公司太远', 'lí gōng sī tài yuǎn', 'trop loin du bureau'),
            ('我没穿大衣', 'wǒ méi chuān dà yī', 'sans manteau'), ('又很努力', 'yòu hěn nǔ lì', 'travailleuse'),
            ('天气很好', 'tiān qì hěn hǎo', 'il faisait beau'), ('手机没电了', 'shǒu jī méi diàn le', 'plus de batterie'),
            ('我刚吃过饭', 'wǒ gāng chī guo fàn', 'je sortais de table'), ('不会说中文', 'bú huì shuō Zhōng wén', 'il ne parle pas chinois')),
   'c': col(('所以很少出去玩', 'suǒ yǐ hěn shǎo chū qù wán', 'il sort peu'), ('我们迟到了', 'wǒ men chí dào le', 'nous sommes arrivés en retard'),
            ('所以人很多', 'suǒ yǐ rén hěn duō', 'il y a beaucoup de monde'), ('所以现在很困', 'suǒ yǐ xiàn zài hěn kùn', 'j’ai sommeil'),
            ('所以进步很快', 'suǒ yǐ jìn bù hěn kuài', 'il progresse vite'), ('所以我们搬家了', 'suǒ yǐ wǒ men bān jiā le', 'nous avons déménagé'),
            ('所以感冒了', 'suǒ yǐ gǎn mào le', 'j’ai pris froid'), ('所以考得很好', 'suǒ yǐ kǎo de hěn hǎo', 'elle a bien réussi l’examen'),
            ('所以公园里人很多', 'suǒ yǐ gōng yuán lǐ rén hěn duō', 'le parc était plein'), ('所以走错路了', 'suǒ yǐ zǒu cuò lù le', 'je me suis trompé de chemin'),
            ('所以只吃了一点儿', 'suǒ yǐ zhǐ chī le yì diǎnr', 'je n’en ai mangé qu’un peu'), ('所以常常要别人帮忙', 'suǒ yǐ cháng cháng yào bié rén bāng máng', 'il a souvent besoin d’aide'))},
  [['a', 'b', 'c']], ['j']))

# 10. Écran 9 — 不是 A，是 B (oral : se justifier)
gabarits.append(gab(
  [T('不是', 'bú shì'), S('a'), P('，'), T('是', 'shì'), S('b'), P('。')],
  'Ce n’est pas que …, c’est que ….',
  {'a': col(('我不想帮你', 'wǒ bù xiǎng bāng nǐ', 'je ne veux pas t’aider'), ('我不想去', 'wǒ bù xiǎng qù', 'je ne veux pas y aller'),
            ('我不喜欢', 'wǒ bù xǐ huan', 'ça ne me plaît pas'), ('他不来', 'tā bù lái', 'il ne vient pas'),
            ('我忘了', 'wǒ wàng le', 'j’ai oublié'), ('我不想吃', 'wǒ bù xiǎng chī', 'je ne veux pas manger'),
            ('菜不好吃', 'cài bù hǎo chī', 'ce n’est pas bon'), ('你做得不好', 'nǐ zuò de bù hǎo', 'tu as mal travaillé'),
            ('我生气了', 'wǒ shēng qì le', 'je suis fâché'), ('我不想说', 'wǒ bù xiǎng shuō', 'je ne veux pas le dire'),
            ('他不认真', 'tā bú rèn zhēn', 'il manque de sérieux'), ('我不想等', 'wǒ bù xiǎng děng', 'je ne veux pas attendre')),
   'b': col(('我真的不会', 'wǒ zhēn de bú huì', 'je ne sais vraiment pas'), ('我明天有事', 'wǒ míng tiān yǒu shì', 'je suis pris demain'),
            ('太贵了', 'tài guì le', 'c’est trop cher'), ('他生病了', 'tā shēng bìng le', 'il est malade'),
            ('我太忙了', 'wǒ tài máng le', 'j’étais débordé'), ('我吃过了', 'wǒ chī guo le', 'j’ai déjà mangé'),
            ('我不饿', 'wǒ bú è', 'je n’ai pas faim'), ('时间太短了', 'shí jiān tài duǎn le', 'le temps était trop court'),
            ('我太累了', 'wǒ tài lèi le', 'je suis épuisé'), ('我不知道怎么说', 'wǒ bù zhī dào zěn me shuō', 'je ne sais pas comment le dire'),
            ('题太难了', 'tí tài nán le', 'l’exercice est trop dur'), ('时间来不及了', 'shí jiān lái bu jí le', 'on n’a plus le temps'))},
  [['a', 'b']], [], reg='oral'))

# 11. Écran 9 — 我不是 A，是 B (oral : dissiper un malentendu)
gabarits.append(gab(
  [T('我', 'wǒ'), T('不是', 'bú shì'), S('a'), P('，'), T('是', 'shì'), S('b'), P('。')],
  'Je ne …, je ….',
  {'a': col(('说你', 'shuō nǐ', 'parler de toi'), ('找你', 'zhǎo nǐ', 'te chercher'),
            ('要咖啡', 'yào kā fēi', 'vouloir du café'), ('问价格', 'wèn jià gé', 'demander le prix'),
            ('生你的气', 'shēng nǐ de qì', 'être fâché contre toi'), ('想买', 'xiǎng mǎi', 'vouloir acheter'),
            ('不想吃', 'bù xiǎng chī', 'ne pas vouloir manger'), ('不想去', 'bù xiǎng qù', 'ne pas vouloir y aller'),
            ('要大的', 'yào dà de', 'vouloir le grand'), ('在等车', 'zài děng chē', 'attendre le bus'),
            ('跟你开玩笑', 'gēn nǐ kāi wán xiào', 'plaisanter'), ('去上班', 'qù shàng bān', 'aller au travail')),
   'b': col(('说他', 'shuō tā', 'parler de lui'), ('找你妈妈', 'zhǎo nǐ mā ma', 'chercher ta mère'),
            ('要茶', 'yào chá', 'vouloir du thé'), ('问时间', 'wèn shí jiān', 'demander l’heure'),
            ('生自己的气', 'shēng zì jǐ de qì', 'être fâché contre moi-même'), ('想看看', 'xiǎng kàn kan', 'vouloir regarder'),
            ('吃不下', 'chī bu xià', 'ne plus avoir de place'), ('去不了', 'qù bu liǎo', 'ne pas pouvoir'),
            ('要小的', 'yào xiǎo de', 'vouloir le petit'), ('在等人', 'zài děng rén', 'attendre quelqu’un'),
            ('说真的', 'shuō zhēn de', 'parler sérieusement'), ('去看医生', 'qù kàn yī shēng', 'aller chez le médecin'))},
  [['a', 'b']], [], reg='oral'))

# 12. Écran 9 — fait，sujet + 就 + ce qui a suivi (oral, à la place de 于是)
gabarits.append(gab(
  [S('a'), P('，'), S('s'), T('就', 'jiù'), S('b'), P('。')],
  '…, du coup ….',
  {'s': liste(('我们', 'wǒ men', 'nous'), ('我', 'wǒ', 'je'), ('他', 'tā', 'il')),
   'a': col(('车一直不来', 'chē yì zhí bù lái', 'le bus ne venait pas'), ('饭馆人太多', 'fàn guǎn rén tài duō', 'le restaurant était bondé'),
            ('天太热', 'tiān tài rè', 'il faisait trop chaud'), ('电影票卖完了', 'diàn yǐng piào mài wán le', 'les places de cinéma étaient vendues'),
            ('雨停了', 'yǔ tíng le', 'la pluie s’est arrêtée'), ('冰箱里什么都没有', 'bīng xiāng lǐ shén me dōu méi yǒu', 'le frigo était vide'),
            ('外面太吵', 'wài mian tài chǎo', 'c’était trop bruyant dehors'), ('朋友说那家店很好吃', 'péng you shuō nà jiā diàn hěn hǎo chī', 'un ami disait que c’était bon'),
            ('等了半天没人来', 'děng le bàn tiān méi rén lái', 'personne ne venait'), ('天黑了', 'tiān hēi le', 'la nuit tombait'),
            ('路上堵车', 'lù shang dǔ chē', 'la route était bouchée'), ('钱不够', 'qián bú gòu', 'il manquait de l’argent')),
   'b': col(('走回家了', 'zǒu huí jiā le', 'rentrer à pied'), ('换了一家', 'huàn le yì jiā', 'aller ailleurs'),
            ('去游泳了', 'qù yóu yǒng le', 'aller nager'), ('去喝咖啡了', 'qù hē kā fēi le', 'aller boire un café'),
            ('出去散步了', 'chū qù sàn bù le', 'sortir se promener'), ('叫了外卖', 'jiào le wài mài', 'commander à emporter'),
            ('关上了窗户', 'guān shang le chuāng hu', 'fermer la fenêtre'), ('去尝了尝', 'qù cháng le cháng', 'aller goûter'),
            ('先走了', 'xiān zǒu le', 'partir le premier'), ('回家了', 'huí jiā le', 'rentrer'),
            ('改坐地铁了', 'gǎi zuò dì tiě le', 'prendre le métro à la place'), ('没买', 'méi mǎi', 'ne pas acheter'))},
  [['a', 'b']], ['s'], reg='oral'))

# ---------------------------------------------------------------------
# Transformations (9), 改错 (8), réemplois (4)
# ---------------------------------------------------------------------
def TR(consigne, de, vers, fr, reg=None):
    d = {'consigne': consigne, 'de': EX(*de), 'vers': {'seg': seg(*vers), 'fr': fr}}
    if reg:
        d['reg'] = reg
    return d

transfo = [
  TR('Corrigez l’idée reçue en une phrase, avec 不是⋯而是', ('大家以为他不想来，其实他没有时间。', 'dà jiā yǐ wéi tā bù xiǎng lái, qí shí tā méi yǒu shí jiān', 'Tout le monde croit qu’il ne veut pas venir ; en fait, il n’a pas le temps.'),
     [('他', 'tā'), ('不是', 'bú shì'), ('不想来', 'bù xiǎng lái'), '，', ('而是', 'ér shì'), ('没有', 'méi yǒu'), ('时间', 'shí jiān'), '。'], 'Ce n’est pas qu’il ne veuille pas venir, c’est qu’il n’a pas le temps.'),
  TR('Écrivez-le de façon plus soignée, avec 而是', ('这不是我的书，是图书馆的。', 'zhè bú shì wǒ de shū, shì tú shū guǎn de', 'Ce n’est pas mon livre, c’est celui de la bibliothèque.'),
     [('这', 'zhè'), ('不是', 'bú shì'), ('我的书', 'wǒ de shū'), '，', ('而是', 'ér shì'), ('图书馆的', 'tú shū guǎn de'), '。'], 'Ce n’est pas mon livre, c’est celui de la bibliothèque.'),
  TR('Réunissez les deux qualités avec 既⋯又', ('这个菜很便宜，也很好吃。', 'zhè ge cài hěn pián yi, yě hěn hǎo chī', 'Ce plat est bon marché, et il est bon aussi.'),
     [('这个菜', 'zhè ge cài'), ('既', 'jì'), ('便宜', 'pián yi'), ('又', 'yòu'), ('好吃', 'hǎo chī'), '。'], 'Ce plat est à la fois bon marché et bon.'),
  TR('Dites « ni… ni… » avec 既不⋯也不', ('他不抽烟，他也不喝酒。', 'tā bù chōu yān, tā yě bù hē jiǔ', 'Il ne fume pas, et il ne boit pas non plus.'),
     [('他', 'tā'), ('既', 'jì'), ('不抽烟', 'bù chōu yān'), ('也', 'yě'), ('不喝酒', 'bù hē jiǔ'), '。'], 'Il ne fume pas et ne boit pas.'),
  TR('Classez les deux raisons avec 首先⋯其次', ('我喜欢这个房子，因为这里很安静，还因为房租不贵。', 'wǒ xǐ huan zhè ge fáng zi, yīn wèi zhè lǐ hěn ān jìng, hái yīn wèi fáng zū bú guì', 'J’aime cette maison parce que c’est calme, et aussi parce que le loyer n’est pas cher.'),
     [('我', 'wǒ'), ('喜欢', 'xǐ huan'), ('这个房子', 'zhè ge fáng zi'), '，', ('首先', 'shǒu xiān'), ('这里', 'zhè lǐ'), ('很安静', 'hěn ān jìng'), '，', ('其次', 'qí cì'), ('房租', 'fáng zū'), ('不贵', 'bú guì'), '。'], 'J’aime cette maison : d’abord c’est calme, ensuite le loyer n’est pas cher.'),
  TR('Racontez la suite avec 于是', ('车一直不来。我们走路回家了。', 'chē yì zhí bù lái. wǒ men zǒu lù huí jiā le', 'Le bus ne venait pas. Nous sommes rentrés à pied.'),
     [('车', 'chē'), ('一直', 'yì zhí'), ('不来', 'bù lái'), '，', ('于是', 'yú shì'), ('我们', 'wǒ men'), ('走路', 'zǒu lù'), ('回家了', 'huí jiā le'), '。'], 'Le bus ne venait pas, alors nous sommes rentrés à pied.'),
  TR('Ajoutez la seconde raison avec 再加上', ('路很远，又下雨，所以我们迟到了。', 'lù hěn yuǎn, yòu xià yǔ, suǒ yǐ wǒ men chí dào le', 'La route était longue, et il pleuvait, donc nous sommes arrivés en retard.'),
     [('路', 'lù'), ('很远', 'hěn yuǎn'), '，', ('再', 'zài'), ('加上', 'jiā shàng'), ('下雨', 'xià yǔ'), '，', ('所以', 'suǒ yǐ'), ('我们', 'wǒ men'), ('迟到了', 'chí dào le'), '。'], 'La route était longue, et avec la pluie en plus, nous sommes arrivés en retard.'),
  TR('Dites-le à l’oral, à la place de 此外', ('这里交通方便，此外，房租也不贵。', 'zhè lǐ jiāo tōng fāng biàn, cǐ wài, fáng zū yě bú guì', 'Ici, les transports sont pratiques ; de plus, le loyer n’est pas cher.'),
     [('这里', 'zhè lǐ'), ('交通', 'jiāo tōng'), ('方便', 'fāng biàn'), '，', ('另外', 'lìng wài'), '，', ('房租', 'fáng zū'), ('也', 'yě'), ('不贵', 'bú guì'), '。'], 'Ici, les transports sont pratiques ; en plus, le loyer n’est pas cher.'),
  TR('Dites-le comme entre amis, sans 而', ('不是我不想帮你，而是我真的不会。', 'bú shì wǒ bù xiǎng bāng nǐ, ér shì wǒ zhēn de bú huì', 'Ce n’est pas que je ne veuille pas t’aider, c’est que je ne sais vraiment pas.'),
     [('不是', 'bú shì'), ('我', 'wǒ'), ('不想', 'bù xiǎng'), ('帮你', 'bāng nǐ'), '，', ('是', 'shì'), ('我', 'wǒ'), ('真的', 'zhēn de'), ('不会', 'bú huì'), '。'], 'Ce n’est pas que je ne veuille pas t’aider, c’est que je ne sais vraiment pas.', reg='oral'),
]

def FX(toks, bad, bon, why):
    s = seg(*toks)
    assert s[bad]['p']
    return {'seg': s, 'bad': bad, 'bon': bon, 'why': why}

fixes = [
  FX([('他', 'tā'), ('不是', 'bú shì'), ('不想来', 'bù xiǎng lái'), '，', ('就是', 'jiù shì'), ('没有', 'méi yǒu'), ('时间', 'shí jiān'), '。'], 4, '他不是不想来，而是没有时间。',
     '就是 garde les deux possibilités ; pour écarter la première et donner la vraie raison, dites 而是.'),
  FX([('这个菜', 'zhè ge cài'), ('又', 'yòu'), ('便宜', 'pián yi'), ('既', 'jì'), ('好吃', 'hǎo chī'), '。'], 1, '这个菜既便宜又好吃。',
     '既 ouvre la paire, 又 la ferme : 既便宜又好吃.'),
  FX([('既', 'jì'), ('他', 'tā'), ('会说', 'huì shuō'), ('英语', 'Yīng yǔ'), '，', ('也', 'yě'), ('会说', 'huì shuō'), ('法语', 'Fǎ yǔ'), '。'], 0, '他既会说英语，也会说法语。',
     '既 est un adverbe : il se place après le sujet.'),
  FX([('他', 'tā'), ('既', 'jì'), ('不抽烟', 'bù chōu yān'), ('也', 'yě'), ('喝酒', 'hē jiǔ'), '。'], 4, '他既不抽烟也不喝酒。',
     'Pour « ni… ni… », le chinois répète la négation : 也不喝酒.'),
  FX([('首先', 'shǒu xiān'), ('放油', 'fàng yóu'), '，', ('其次', 'qí cì'), ('放菜', 'fàng cài'), '，', ('最后', 'zuì hòu'), ('放盐', 'fàng yán'), '。'], 3, '首先放油，然后放菜，最后放盐。',
     '其次 classe des raisons ; pour des étapes dans le temps, dites 然后.'),
  FX([('明天', 'míng tiān'), ('会下雨', 'huì xià yǔ'), '，', ('于是', 'yú shì'), ('我们', 'wǒ men'), ('别去了', 'bié qù le'), '。'], 3, '明天会下雨，所以我们别去了。',
     '于是 raconte ce qui a eu lieu ; pour un conseil ou un projet, dites 所以.'),
  FX([('他', 'tā'), ('很聪明', 'hěn cōng ming'), '，', ('于是', 'yú shì'), ('学得', 'xué de'), ('很快', 'hěn kuài'), '。'], 3, '他很聪明，所以学得很快。',
     'Un état qui découle d’un autre prend 所以 ; 于是 attend une action qui a suivi.'),
  FX([('哥哥', 'gē ge'), ('很高', 'hěn gāo'), ('和', 'hé'), ('弟弟', 'dì di'), ('很矮', 'hěn ǎi'), '。'], 2, '哥哥很高，可是弟弟很矮。',
     '和 relie deux noms, jamais deux propositions. À l’oral, 可是 ; à l’écrit, 而.'),
]

reemploi = [
  {'q': 'Un collègue croit que vous déclinez son invitation parce qu’elle ne vous plaît pas. Corrigez : vous avez déjà un rendez-vous ce soir-là.',
   'verif': [{'type': 'contient', 'v': '不是', 'msg': 'L’explication écartée : 不是.'},
             {'type': 'un_parmi', 'v': ['而是', '，是'], 'msg': 'La vraie raison : 而是, ou 是 à l’oral.'}],
   'modeles': [EX('我不是不想去，而是那天晚上已经有约了。', 'wǒ bú shì bù xiǎng qù, ér shì nà tiān wǎn shang yǐ jīng yǒu yuē le', 'Ce n’est pas que je ne veuille pas venir : ce soir-là, j’ai déjà un rendez-vous.'),
               EX('不是我不想去，是我那天晚上有事。', 'bú shì wǒ bù xiǎng qù, shì wǒ nà tiān wǎn shang yǒu shì', 'Ce n’est pas que je ne veuille pas venir, c’est que je suis pris ce soir-là.', reg='oral')],
   'criteres': ['不是 devant l’explication écartée', '而是, ou 是 à l’oral, devant la vraie raison', 'Pas 就是, qui garderait les deux possibilités']},
  {'q': 'Un ami vous demande pourquoi vous allez toujours dans le même restaurant. Donnez deux qualités avec 既⋯又.',
   'verif': [{'type': 'contient', 'v': '既', 'msg': 'La paire s’ouvre par 既.'},
             {'type': 'contient', 'v': '又', 'msg': 'Et se ferme par 又.'}],
   'modeles': [EX('那家饭馆既便宜又好吃。', 'nà jiā fàn guǎn jì pián yi yòu hǎo chī', 'Ce restaurant est à la fois bon marché et bon.'),
               EX('那儿的菜既新鲜又不贵。', 'nàr de cài jì xīn xiān yòu bú guì', 'Là-bas, les plats sont à la fois frais et pas chers.')],
   'criteres': ['既 après le sujet', 'Deux adjectifs de même forme', '又 devant le second']},
  {'q': 'Expliquez à un ami pourquoi vous avez choisi votre logement : deux raisons, avec 首先⋯其次.',
   'verif': [{'type': 'contient', 'v': '首先', 'msg': 'La première raison : 首先.'},
             {'type': 'contient', 'v': '其次', 'msg': 'La deuxième : 其次.'}],
   'modeles': [EX('我选这个房子，首先是因为很安静，其次是因为离公司近。', 'wǒ xuǎn zhè ge fáng zi, shǒu xiān shì yīn wèi hěn ān jìng, qí cì shì yīn wèi lí gōng sī jìn', 'J’ai choisi ce logement d’abord parce qu’il est calme, ensuite parce qu’il est près du bureau.'),
               EX('首先，房租不贵；其次，交通很方便。', 'shǒu xiān, fáng zū bú guì; qí cì, jiāo tōng hěn fāng biàn', 'D’abord, le loyer n’est pas cher ; ensuite, les transports sont pratiques.')],
   'criteres': ['首先 devant la première raison', '其次, pas 然后, devant la deuxième', 'Éventuellement 最后 pour une troisième']},
  {'q': 'Racontez un petit contretemps d’hier : ce qui s’est passé, puis ce que vous avez fait.',
   'verif': [{'type': 'un_parmi', 'v': ['于是', '就'], 'msg': 'Ce qui a suivi : 于是, ou 就 à l’oral.'}],
   'modeles': [EX('昨天车一直不来，于是我走路回家了。', 'zuó tiān chē yì zhí bù lái, yú shì wǒ zǒu lù huí jiā le', 'Hier, le bus ne venait pas, alors je suis rentré à pied.'),
               EX('昨天饭馆人太多，我们就换了一家。', 'zuó tiān fàn guǎn rén tài duō, wǒ men jiù huàn le yì jiā', 'Hier, le restaurant était bondé, du coup nous sommes allés ailleurs.', reg='oral')],
   'criteres': ['D’abord ce qui s’est passé', '于是 en tête de la suite, ou 就 après le sujet', 'Une action qui a vraiment eu lieu, souvent avec 了'],
   'reg': 'oral'},
]

fiche = {
  'id': 'g403', 'hsk': 4, 'fam': 'phrase', 'th': ['avis', 'passe'],
  'title': 'Rectifier et enchaîner : 不是⋯而是, 既⋯又, 首先⋯其次, 于是, 加上, 此外, 而',
  'resume': 'Corriger une idée reçue (他不是不想来，而是没有时间 ; à l’oral 不是⋯，是⋯), réunir deux qualités (既便宜又好吃, 既不⋯也不), classer des raisons (首先⋯其次), raconter ce qui a suivi (于是, à ne pas confondre avec 所以), ajouter une raison (再加上), et lire 此外 et le 而 de contraste.',
  'hsk3': [],
  'equiv': equiv,
  'steps': steps, 'tableau': tableau, 'piege': piege,
  'voir': ['g209', 'g321', 'g329'],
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
err = controles(fiche)
assert not err, '\n'.join(err)

if __name__ == '__main__':
    tot = sum(combos(g) for g in gabarits)
    print('g403 — %d écrans, %d gabarits, %d phrases engendrées' % (len(steps), len(gabarits), tot))
    for i, g in enumerate(gabarits, 1):
        print('\n— gabarit %d (%d phrases)%s : %s' % (i, combos(g), ' [oral]' if g.get('reg') else '', g['fr']))
        for s in tirages(g, 4, graine=i):
            print('   ', hz(s), ' | ', py(s))
    if '--banque' in sys.argv:
        print('\nBanque × leurres :')
        for b in banque:
            for l in leurres:
                print('   ', ''.join(l if k == b['cle'] else t['h'] for k, t in enumerate(b['seg'])))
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
