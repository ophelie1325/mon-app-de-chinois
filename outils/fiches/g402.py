# -*- coding: utf-8 -*-
"""g402 — Peu importe, puisque, sinon (HSK 4).
不管 + mot interrogatif ou alternative …都/也 (不管谁来, 不管下不下雨, 不管是A还是B),
无论 (plus soigné, 无论如何), 既然…就 (puisque), 否则 (sinon) face à 不然 (g314),
要是…，就…，否则… ; à l’oral, 不管怎么样, 不管怎么说, 既然这样, 既然来了.
Renvois : g314 (要是, 不然), g322 (谁都, 什么都, 还是), g401 (即使…也), g209 (因为…所以).
Usage : python3 outils/fiches/g402.py [--banque] [--tout] [--poser]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gram_lib import *

# ---------------------------------------------------------------------
# Écrans
# ---------------------------------------------------------------------
steps = [
  ecran('Peu importe qui, quoi, où : 不管⋯都', [
    '<b>不管</b> veut dire « peu importe » : quelle que soit la réponse, la suite ne change pas. <b>不管</b>谁来，我<b>都</b>欢迎 — <i>qui que ce soit, il sera le bienvenu</i>.',
    'Après 不管 vient une question laissée en suspens, avec 谁, 什么, 哪儿, 什么时候 ou 怎么. Vous connaissez 谁都 et 什么都 (fiche 322) ; 不管 en fait une proposition entière : <b>不管</b>你去哪儿，我<b>都</b>跟着你.',
    'La suite prend <b>都</b>, après le sujet, jamais devant lui : 不管什么时候，你<b>都</b>可以给我打电话. Le français dit « quel que soit » ou « n’importe quand » ; le chinois garde 不管 devant et 都 derrière.',
    'Avec 多 + adjectif, la mesure n’a plus de limite : <b>不管</b>多忙，他<b>都</b>每天跑步 — <i>si occupé qu’il soit, il court tous les jours</i>.'],
    [EX('不管谁来，我都欢迎。', 'bù guǎn shéi lái, wǒ dōu huān yíng', 'Qui que ce soit, il sera le bienvenu.'),
     EX('不管你去哪儿，我都跟着你。', 'bù guǎn nǐ qù nǎr, wǒ dōu gēn zhe nǐ', 'Où que tu ailles, je te suis.'),
     EX('不管多忙，他都每天跑步。', 'bù guǎn duō máng, tā dōu měi tiān pǎo bù', 'Si occupé qu’il soit, il court tous les jours.')],
    {'q': '不管谁来，我都欢迎 veut dire :', 'a': ['qui que ce soit, il sera le bienvenu', 'je ne m’occupe pas de savoir qui vient'], 'ok': 0,
     'why': 'Devant une question en suspens, 不管 dit « peu importe », et 都 rattache la suite.'}),

  ecran('Que ce soit oui ou non : 不管 + alternative', [
    'À la place d’un mot interrogatif, 不管 peut porter une alternative : oui ou non. La forme V 不 V convient : <b>不管</b>下<b>不</b>下雨，我们<b>都</b>去 — <i>qu’il pleuve ou non, nous y allons</i>.',
    'Le 不 du milieu se dit atone : 下不下雨, <i>xià bu xià yǔ</i>. L’adjectif se prête au même jeu : <b>不管</b>贵不贵，我<b>都</b>要买 — <i>cher ou pas, je l’achète</i>.',
    'L’alternative peut nommer deux choix, reliés par 还是 (fiche 322) : <b>不管</b>是男孩<b>还是</b>女孩，我们<b>都</b>喜欢. Ici, 还是 ne pose aucune question : il relie deux possibilités.',
    'Le français passe par le subjonctif : « qu’il pleuve ou non », « que ce soit… ou… ». Le chinois ne change rien au verbe : 不管 devant, l’alternative, puis 都. 不管你去不去，我<b>都</b>要去.'],
    [EX('不管下不下雨，我们都去。', 'bù guǎn xià bu xià yǔ, wǒ men dōu qù', 'Qu’il pleuve ou non, nous y allons.'),
     EX('不管贵不贵，我都要买。', 'bù guǎn guì bu guì, wǒ dōu yào mǎi', 'Cher ou pas, je l’achète.'),
     EX('不管是男孩还是女孩，我们都喜欢。', 'bù guǎn shì nán hái hái shi nǚ hái, wǒ men dōu xǐ huan', 'Garçon ou fille, nous l’aimerons.')],
    {'q': '« Qu’il pleuve ou non, nous y allons » se dit :', 'a': ['不管下雨，我们都去。', '不管下不下雨，我们都去。'], 'ok': 1,
     'why': '不管 exige une alternative ou un mot interrogatif : 下不下雨.'}),

  ecran('Toutes les possibilités ou une seule : 不管 ou 即使', [
    'Le français dit « même s’il pleut » ou « qu’il pleuve ou non » presque sans différence. Le chinois sépare : <b>即使</b> pose une seule hypothèse (fiche 401), <b>不管</b> balaie toutes les possibilités. 即使下雨，我们<b>也</b>去 ; 不管下不下雨，我们<b>都</b>去.',
    'Après 不管, une proposition affirmative seule ne tient pas : 不管下雨 est fautif. Il lui faut une question en suspens : 下不下雨, 天气怎么样, 下多大的雨.',
    'La fin diffère aussi : 即使 appelle 也 ; 不管 appelle 都, parfois 也. <b>不管</b>多晚，我<b>也</b>等你 — <i>même très tard, je t’attends</i>.',
    'Un test simple : si vous pouvez dire « quel que soit » ou ajouter « ou non », c’est 不管. <b>不管</b>天气怎么样，我们<b>都</b>去爬山 — <i>quel que soit le temps</i>.'],
    [EX('即使下雨，我们也去。', 'jí shǐ xià yǔ, wǒ men yě qù', 'Même s’il pleut, nous y allons.'),
     EX('不管天气怎么样，我们都去爬山。', 'bù guǎn tiān qì zěn me yàng, wǒ men dōu qù pá shān', 'Quel que soit le temps, nous allons en montagne.'),
     EX('不管多晚，我也等你。', 'bù guǎn duō wǎn, wǒ yě děng nǐ', 'Même très tard, je t’attends.')],
    {'q': 'Quelle phrase est correcte ?', 'a': ['不管天气好，我们都去。', '不管天气好不好，我们都去。'], 'ok': 1,
     'why': '天气好 est une simple affirmation. 不管 demande une alternative : 好不好.'}),

  ecran('Le 不管 soigné : 无论', [
    '<b>无论</b> s’emploie exactement comme 不管 : un mot interrogatif ou une alternative, puis 都. <b>无论</b>遇到什么困难，他<b>都</b>不放弃 — <i>quelles que soient les difficultés, il n’abandonne pas</i>.',
    'Il sonne plus soigné : un discours, une lettre, un message officiel. Entre amis, on dit 不管 ; dans un courriel un peu formel, 无论 convient : <b>无论</b>您什么时候来，我们<b>都</b>欢迎.',
    'Une formule se dit partout, même à l’oral : <b>无论如何</b>, « quoi qu’il arrive ». 如何 y est le 怎么 de l’écrit : 明天你<b>无论如何</b>都要来.',
    'Comme 不管, il refuse une affirmation seule : 无论下雨 ne se dit pas, 无论下不下雨 oui. Le français « quel que soit » le traduit bien : 无论结果怎么样，我们都要试一试.'],
    [EX('无论遇到什么困难，他都不放弃。', 'wú lùn yù dào shén me kùn nan, tā dōu bú fàng qì', 'Quelles que soient les difficultés, il n’abandonne pas.'),
     EX('无论您什么时候来，我们都欢迎。', 'wú lùn nín shén me shí hou lái, wǒ men dōu huān yíng', 'Quel que soit le moment où vous viendrez, vous serez le bienvenu.'),
     EX('明天你无论如何都要来。', 'míng tiān nǐ wú lùn rú hé dōu yào lái', 'Demain, viens quoi qu’il arrive.')],
    {'q': 'Entre amis, à la place de 无论, on dit plutôt :', 'a': ['不管', '即使'], 'ok': 0,
     'why': '无论 et 不管 se construisent pareil ; 不管 est le mot de la conversation. 即使 pose une seule hypothèse.'}),

  ecran('Puisque : 既然⋯就', [
    '<b>既然</b> part d’un fait que les deux interlocuteurs connaissent, et en tire une conséquence : <b>既然</b>你来了，<b>就</b>多住几天吧 — <i>puisque tu es là, reste quelques jours</i>.',
    'La suite prend <b>就</b>, après le sujet s’il y en a un : 既然你不舒服，你<b>就</b>回家休息吧. Comme après 如果 (fiche 314), 就 ne passe jamais devant le sujet.',
    'Ce qui suit est souvent un conseil, une décision ou une question : <b>既然</b>你不喜欢，<b>就</b>别买了 ; 既然你知道，为什么不告诉我？',
    'Ne le confondez pas avec 因为 (fiche 209). 因为 donne une cause que l’autre ignore ; 既然 reprend un fait déjà admis pour conclure. C’est « puisque », jamais « parce que » : <b>既然</b>大家都同意，我们<b>就</b>这么办.'],
    [EX('既然你来了，就多住几天吧。', 'jì rán nǐ lái le, jiù duō zhù jǐ tiān ba', 'Puisque tu es là, reste quelques jours.'),
     EX('既然你不喜欢，就别买了。', 'jì rán nǐ bù xǐ huan, jiù bié mǎi le', 'Puisque tu n’aimes pas, ne l’achète pas.'),
     EX('既然大家都同意，我们就这么办。', 'jì rán dà jiā dōu tóng yì, wǒ men jiù zhè me bàn', 'Puisque tout le monde est d’accord, faisons comme ça.')],
    {'q': '既然你不喜欢，就别买了 se traduit par :', 'a': ['puisque tu n’aimes pas, ne l’achète pas', 'parce que tu n’aimes pas, tu ne l’achètes pas'], 'ok': 0,
     'why': '既然 reprend un fait connu des deux et en tire un conseil : « puisque ».'}),

  ecran('Sinon : 否则', [
    '<b>否则</b> veut dire « sinon, autrement ». Il suit un conseil ou une nécessité, et dit ce qui arrivera si on ne les suit pas : 快走吧，<b>否则</b>要迟到了 — <i>dépêchons-nous, sinon nous serons en retard</i>.',
    'Il ouvre la seconde partie, devant le sujet : 你得早点儿睡，<b>否则</b>明天你会起不来. Le français place « sinon » au même endroit ; ici, les deux langues se ressemblent.',
    'La suite annonce souvent un ennui, avec 会⋯的, 就⋯了 ou 要⋯了 : 多穿点儿，<b>否则</b>会感冒的 — <i>couvre-toi, sinon tu vas attraper froid</i>.',
    'Vous connaissez 不然 (fiche 314). Les deux se valent ; 否则 est un peu plus soutenu, 不然 et 要不然 plus parlés. Entre amis : 快点儿，<b>不然</b>来不及了.'],
    [EX('快走吧，否则要迟到了。', 'kuài zǒu ba, fǒu zé yào chí dào le', 'Dépêchons-nous, sinon nous serons en retard.'),
     EX('多穿点儿，否则会感冒的。', 'duō chuān diǎnr, fǒu zé huì gǎn mào de', 'Couvre-toi, sinon tu vas attraper froid.'),
     EX('快点儿，不然来不及了。', 'kuài diǎnr, bù rán lái bu jí le', 'Vite, sinon ce sera trop tard.', reg='oral')],
    {'q': '否则 se place :', 'a': ['en tête de la seconde partie, devant le sujet', 'après le sujet, comme 就'], 'ok': 0,
     'why': '否则 est un connecteur : il ouvre la seconde partie, comme « sinon » en français.'}),

  ecran('Si…, alors…, sinon… : 要是⋯就⋯，否则', [
    'La phrase a trois parties : une condition, ce qu’il faut faire, et ce qui arrive autrement. <b>要是</b>你想去，<b>就</b>早点儿告诉我，<b>否则</b>我不买你的票了.',
    '否则 renvoie à la partie du milieu, pas à la condition : « si tu ne me le dis pas tôt ». <b>要是</b>你想学好汉语，<b>就</b>得每天练习，<b>否则</b>很快会忘.',
    'Il ne suit jamais directement la condition : 要是下雨，否则⋯ ne veut rien dire. Il faut d’abord la conduite à tenir : <b>要是</b>下雨，<b>就</b>带把伞，<b>否则</b>会淋湿的.',
    'Le français dit aussi « si…, alors…, sinon… ». Seul le 就 du milieu s’ajoute, et il peut tomber à l’oral : 要是天冷，多穿点儿，<b>否则</b>会感冒的.'],
    [EX('要是你想去，就早点儿告诉我，否则我不买你的票了。', 'yào shi nǐ xiǎng qù, jiù zǎo diǎnr gào su wǒ, fǒu zé wǒ bù mǎi nǐ de piào le', 'Si tu veux venir, dis-le-moi vite, sinon je ne prends pas ton billet.'),
     EX('要是你想学好汉语，就得每天练习，否则很快会忘。', 'yào shi nǐ xiǎng xué hǎo Hàn yǔ, jiù děi měi tiān liàn xí, fǒu zé hěn kuài huì wàng', 'Si vous voulez bien apprendre le chinois, il faut pratiquer tous les jours, sinon vous oublierez vite.'),
     EX('要是下雨，就带把伞，否则会淋湿的。', 'yào shi xià yǔ, jiù dài bǎ sǎn, fǒu zé huì lín shī de', 'S’il pleut, prends un parapluie, sinon tu seras trempé.')],
    {'q': 'Dans 要是你想去，就早点儿告诉我，否则我不买你的票了, 否则 veut dire :', 'a': ['si tu ne me le dis pas vite', 'si tu ne veux pas venir'], 'ok': 0,
     'why': '否则 renvoie à la conduite à tenir, la partie du milieu, pas à la condition.'}),

  ecran('À l’oral — 不管怎么样, 既然这样, 要不然', [
    '<b>不管怎么样</b> clôt un débat : « en tout cas, quoi qu’il en soit ». 不管怎么样，先吃饭吧 — <i>en tout cas, mangeons d’abord</i>.',
    '<b>不管怎么说</b> concède avant de trancher : « quoi qu’on en dise ». 不管怎么说，他还是你哥哥 — <i>quoi qu’il en soit, c’est ton frère</i>.',
    '<b>既然这样</b>, « dans ce cas », reprend ce que l’autre vient de dire : 既然这样，那就算了 — <i>dans ce cas, laisse tomber</i>. Sans sujet, <b>既然来了</b> accueille quelqu’un : 既然来了，就进来坐坐吧.',
    'Pour « sinon », entre amis, 不然 et 要不然 l’emportent sur 否则 : 别玩了，<b>要不然</b>妈妈要生气了.'],
    [EX('不管怎么样，先吃饭吧。', 'bù guǎn zěn me yàng, xiān chī fàn ba', 'En tout cas, mangeons d’abord.', reg='oral'),
     EX('既然这样，那就算了。', 'jì rán zhè yàng, nà jiù suàn le', 'Dans ce cas, laisse tomber.', reg='oral'),
     EX('既然来了，就进来坐坐吧。', 'jì rán lái le, jiù jìn lái zuò zuo ba', 'Puisque vous êtes là, entrez donc vous asseoir.', reg='oral'),
     EX('别玩了，要不然妈妈要生气了。', 'bié wán le, yào bù rán mā ma yào shēng qì le', 'Arrête de jouer, sinon maman va se fâcher.', reg='oral')],
    {'q': 'Votre ami ne peut pas venir ce soir. Pour dire « dans ce cas, laissons tomber », vous répondez :', 'a': ['既然这样，那就算了。', '不管怎么样，那就算了。'], 'ok': 0,
     'why': '既然这样 reprend ce que l’autre vient de dire. 不管怎么样 balaie toutes les possibilités.'},
    reg='oral'),
]

# ---------------------------------------------------------------------
# Tableau, piège
# ---------------------------------------------------------------------
tableau = {'cols': ['Construction', 'Exemple', 'Ce qu’elle fait'], 'rows': [
  ['不管 + 谁, 什么, 哪儿 …，sujet + 都 …', '不管谁来，我都欢迎', 'Qui que ce soit'],
  ['不管 + sujet + 去哪儿', '不管你去哪儿，我都跟着你', 'Où que ce soit'],
  ['不管 + 什么时候', '不管什么时候，你都可以给我打电话', 'N’importe quand'],
  ['不管 + 多 + adjectif', '不管多忙，他都每天跑步', 'Si … qu’il soit'],
  ['谁都, 什么都 (fiche 322)', '我什么都喜欢', 'Le même mécanisme, sans 不管'],
  ['不管 + V 不 V', '不管下不下雨，我们都去', 'Que ce soit oui ou non'],
  ['不管 + adjectif 不 adjectif', '不管贵不贵，我都要买', 'Cher ou pas'],
  ['不管是 A 还是 B', '不管是男孩还是女孩，我们都喜欢', 'A ou B, peu importe'],
  ['即使 + une hypothèse, 也 (fiche 401)', '即使下雨，我们也去', 'Un seul cas'],
  ['不管 + toutes les possibilités, 都', '不管天气怎么样，我们都去爬山', 'Tous les cas'],
  ['不管 …，sujet + 也 …', '不管多晚，我也等你', '也 à la place de 都'],
  ['无论 + mot interrogatif, 都', '无论遇到什么困难，他都不放弃', 'Plus soigné'],
  ['无论 + sujet + 什么时候', '无论您什么时候来，我们都欢迎', 'Un message formel'],
  ['无论如何', '明天你无论如何都要来', 'Quoi qu’il arrive'],
  ['既然 + fait connu，就 + conseil', '既然你来了，就多住几天吧', 'Puisque'],
  ['既然 …，就别 … 了', '既然你不喜欢，就别买了', 'Puisque… alors ne… pas'],
  ['既然 …，sujet + 就 …', '既然大家都同意，我们就这么办', 'La décision'],
  ['既然 …，为什么 …？', '既然你知道，为什么不告诉我？', 'Le reproche'],
  ['Conseil，否则 + ennui', '快走吧，否则要迟到了', 'Sinon'],
  ['…，否则会 … 的', '多穿点儿，否则会感冒的', 'L’ennui annoncé'],
  ['不然, 要不然 (fiche 314)', '快点儿，不然来不及了', 'Le sinon de l’oral'],
  ['要是 …，就 …，否则 …', '要是你想去，就早点儿告诉我，否则我不买你的票了', 'Si…, alors…, sinon…'],
  ['要是 …，就 …，否则 … (le milieu)', '要是下雨，就带把伞，否则会淋湿的', '否则 renvoie au milieu'],
  ['不管怎么样 (oral)', '不管怎么样，先吃饭吧', 'En tout cas'],
  ['不管怎么说 (oral)', '不管怎么说，他还是你哥哥', 'Quoi qu’on en dise'],
  ['既然这样 (oral)', '既然这样，那就算了', 'Dans ce cas'],
]}

piege = {
  'bad': {'hz': '不管下雨，我们都去。', 'py': 'bù guǎn xià yǔ, wǒ men dōu qù'},
  'good': {'hz': '不管下不下雨，我们都去。', 'py': 'bù guǎn xià bu xià yǔ, wǒ men dōu qù'},
  'why': 'Le français dit « même s’il pleut » ou « qu’il pleuve ou non » presque sans différence. 不管 n’accepte pas une affirmation seule : il lui faut une question en suspens, une alternative (下不下雨) ou un mot interrogatif (天气怎么样). 不管下不下雨，我们都去. Pour une seule hypothèse, prenez 即使 : 即使下雨，我们也去.'}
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
  B([('不管', 'bù guǎn'), ('谁', 'shéi'), ('来', 'lái'), '，', ('我', 'wǒ'), ('都', 'dōu'), ('欢迎', 'huān yíng'), '。'], 5, 'Qui que ce soit, il sera le bienvenu.'),
  B([('不管', 'bù guǎn'), ('你', 'nǐ'), ('去', 'qù'), ('哪儿', 'nǎr'), '，', ('我', 'wǒ'), ('都', 'dōu'), ('跟着你', 'gēn zhe nǐ'), '。'], 6, 'Où que tu ailles, je te suis.'),
  B([('不管', 'bù guǎn'), ('下不下雨', 'xià bu xià yǔ'), '，', ('我们', 'wǒ men'), ('都', 'dōu'), ('去', 'qù'), '。'], 0, 'Qu’il pleuve ou non, nous y allons.'),
  B([('不管', 'bù guǎn'), ('贵不贵', 'guì bu guì'), '，', ('我', 'wǒ'), ('都', 'dōu'), ('要买', 'yào mǎi'), '。'], 0, 'Cher ou pas, je l’achète.'),
  B([('不管', 'bù guǎn'), ('是男孩', 'shì nán hái'), ('还是', 'hái shi'), ('女孩', 'nǚ hái'), '，', ('我们', 'wǒ men'), ('都', 'dōu'), ('喜欢', 'xǐ huan'), '。'], 0, 'Garçon ou fille, nous l’aimerons.'),
  B([('不管', 'bù guǎn'), ('多忙', 'duō máng'), '，', ('他', 'tā'), ('都', 'dōu'), ('每天', 'měi tiān'), ('跑步', 'pǎo bù'), '。'], 0, 'Si occupé qu’il soit, il court tous les jours.'),
  B([('不管', 'bù guǎn'), ('天气', 'tiān qì'), ('怎么样', 'zěn me yàng'), '，', ('我们', 'wǒ men'), ('都', 'dōu'), ('去', 'qù'), ('爬山', 'pá shān'), '。'], 0, 'Quel que soit le temps, nous allons en montagne.'),
  B([('不管', 'bù guǎn'), ('多晚', 'duō wǎn'), '，', ('我', 'wǒ'), ('也', 'yě'), ('等你', 'děng nǐ'), '。'], 0, 'Même très tard, je t’attends.'),
  B([('无论', 'wú lùn'), ('遇到', 'yù dào'), ('什么', 'shén me'), ('困难', 'kùn nan'), '，', ('他', 'tā'), ('都', 'dōu'), ('不放弃', 'bú fàng qì'), '。'], 0, 'Quelles que soient les difficultés, il n’abandonne pas.'),
  B([('明天', 'míng tiān'), ('你', 'nǐ'), ('无论如何', 'wú lùn rú hé'), ('都', 'dōu'), ('要来', 'yào lái'), '。'], 2, 'Demain, viens quoi qu’il arrive.'),
  B([('既然', 'jì rán'), ('你', 'nǐ'), ('来了', 'lái le'), '，', ('就', 'jiù'), ('多住', 'duō zhù'), ('几天', 'jǐ tiān'), ('吧', 'ba'), '。'], 0, 'Puisque tu es là, reste quelques jours.'),
  B([('既然', 'jì rán'), ('你', 'nǐ'), ('不喜欢', 'bù xǐ huan'), '，', ('就', 'jiù'), ('别买了', 'bié mǎi le'), '。'], 4, 'Puisque tu n’aimes pas, ne l’achète pas.'),
  B([('既然', 'jì rán'), ('大家', 'dà jiā'), ('都', 'dōu'), ('同意', 'tóng yì'), '，', ('我们', 'wǒ men'), ('就', 'jiù'), ('这么办', 'zhè me bàn'), '。'], 0, 'Puisque tout le monde est d’accord, faisons comme ça.'),
  B([('快走吧', 'kuài zǒu ba'), '，', ('否则', 'fǒu zé'), ('要迟到了', 'yào chí dào le'), '。'], 2, 'Dépêchons-nous, sinon nous serons en retard.'),
  B([('多穿点儿', 'duō chuān diǎnr'), '，', ('否则', 'fǒu zé'), ('会感冒的', 'huì gǎn mào de'), '。'], 2, 'Couvre-toi, sinon tu vas attraper froid.'),
  B([('要是', 'yào shi'), ('你', 'nǐ'), ('想去', 'xiǎng qù'), '，', ('就', 'jiù'), ('早点儿', 'zǎo diǎnr'), ('告诉我', 'gào su wǒ'), '，', ('否则', 'fǒu zé'), ('我', 'wǒ'), ('不买', 'bù mǎi'), ('你的票', 'nǐ de piào'), ('了', 'le'), '。'], 8, 'Si tu veux venir, dis-le-moi vite, sinon je ne prends pas ton billet.'),
  B([('不管', 'bù guǎn'), ('怎么样', 'zěn me yàng'), '，', ('先', 'xiān'), ('吃饭', 'chī fàn'), ('吧', 'ba'), '。'], 0, 'En tout cas, mangeons d’abord.', reg='oral'),
  B([('既然', 'jì rán'), ('这样', 'zhè yàng'), '，', ('那', 'nà'), ('就', 'jiù'), ('算了', 'suàn le'), '。'], 0, 'Dans ce cas, laisse tomber.', reg='oral'),
]
leurres = ['为了', '一边', '把', '被', '比', '的', '和', '跟', '给', '往', '对', '向']
equiv = [['不管', '无论'], ['否则', '不然', '要不然']]

# ---------------------------------------------------------------------
# Gabarits
# ---------------------------------------------------------------------
gabarits = []

# 1. Écran 1 — 不管 + question en suspens，sujet + 都 + suite
gabarits.append(gab(
  [T('不管', 'bù guǎn'), S('a'), P('，'), S('b'), P('。')],
  'Peu importe …, ….',
  {'a': col(('谁来', 'shéi lái', 'qui vient'), ('谁问', 'shéi wèn', 'qui demande'),
            ('你什么时候来', 'nǐ shén me shí hou lái', 'quand tu viens'), ('你去哪儿', 'nǐ qù nǎr', 'où tu vas'),
            ('你说什么', 'nǐ shuō shén me', 'ce que tu dis'), ('他怎么解释', 'tā zěn me jiě shì', 'comment il s’explique'),
            ('你做什么菜', 'nǐ zuò shén me cài', 'le plat que tu fais'), ('谁打电话来', 'shéi dǎ diàn huà lái', 'qui appelle'),
            ('你几点回来', 'nǐ jǐ diǎn huí lái', 'l’heure où tu rentres'), ('你送什么', 'nǐ sòng shén me', 'ce que tu offres'),
            ('去哪家饭馆', 'qù nǎ jiā fàn guǎn', 'le restaurant où l’on va'), ('你想吃什么', 'nǐ xiǎng chī shén me', 'ce que tu veux manger')),
   'b': col(('我都欢迎', 'wǒ dōu huān yíng', 'il est le bienvenu'), ('我都说不知道', 'wǒ dōu shuō bù zhī dào', 'je dis que je ne sais pas'),
            ('我都在家', 'wǒ dōu zài jiā', 'je suis à la maison'), ('我都跟着你', 'wǒ dōu gēn zhe nǐ', 'je te suis'),
            ('他都不听', 'tā dōu bù tīng', 'il n’écoute pas'), ('我都不信', 'wǒ dōu bú xìn', 'je ne le crois pas'),
            ('孩子们都爱吃', 'hái zi men dōu ài chī', 'les enfants adorent'), ('你都说我不在', 'nǐ dōu shuō wǒ bú zài', 'dis que je ne suis pas là'),
            ('我都等你', 'wǒ dōu děng nǐ', 'je t’attends'), ('我都喜欢', 'wǒ dōu xǐ huan', 'ça me plaît'),
            ('都要排队', 'dōu yào pái duì', 'il faut faire la queue'), ('我都给你做', 'wǒ dōu gěi nǐ zuò', 'je te le prépare'))},
  [['a', 'b']], []))

# 2. Écran 1 — 不管多 + adjectif，sujet + 都 + suite
gabarits.append(gab(
  [T('不管', 'bù guǎn'), S('a'), P('，'), S('s'), T('都', 'dōu'), S('v'), P('。')],
  'Si … que ce soit, … ….',
  {'a': col(('多忙', 'duō máng', 'occupé'), ('多累', 'duō lèi', 'fatigué'),
            ('多晚', 'duō wǎn', 'tard'), ('多冷', 'duō lěng', 'froid'),
            ('多远', 'duō yuǎn', 'loin'), ('多贵', 'duō guì', 'cher'),
            ('多难', 'duō nán', 'difficile'), ('多饿', 'duō è', 'affamé'),
            ('多热', 'duō rè', 'chaud'), ('多早', 'duō zǎo', 'tôt'),
            ('多辣', 'duō là', 'épicé'), ('多吵', 'duō chǎo', 'bruyant')),
   's': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('她', 'tā', 'elle')),
   'v': col(('每天跑步', 'měi tiān pǎo bù', 'courir tous les jours'), ('坚持做完', 'jiān chí zuò wán', 'aller jusqu’au bout'),
            ('给妈妈打个电话', 'gěi mā ma dǎ ge diàn huà', 'appeler sa mère'), ('每天早上去游泳', 'měi tiān zǎo shang qù yóu yǒng', 'aller nager chaque matin'),
            ('走路去上班', 'zǒu lù qù shàng bān', 'aller au travail à pied'), ('买最好的', 'mǎi zuì hǎo de', 'acheter le meilleur'),
            ('不放弃', 'bú fàng qì', 'ne pas abandonner'), ('先洗手再吃饭', 'xiān xǐ shǒu zài chī fàn', 'se laver les mains avant de manger'),
            ('喝热茶', 'hē rè chá', 'boire du thé chaud'), ('起得来', 'qǐ de lái', 'arriver à se lever'),
            ('吃得下', 'chī de xià', 'arriver à le manger'), ('睡得着', 'shuì de zháo', 'arriver à dormir'))},
  [['a', 'v']], ['s']))

# 3. Écran 2 — 不管 + V 不 V，suite
gabarits.append(gab(
  [T('不管', 'bù guǎn'), S('a'), P('，'), S('b'), P('。')],
  'Que … ou non, ….',
  {'a': col(('下不下雨', 'xià bu xià yǔ', 'il pleut'), ('你去不去', 'nǐ qù bu qù', 'tu y vas'),
            ('他同意不同意', 'tā tóng yì bu tóng yì', 'il est d’accord'), ('贵不贵', 'guì bu guì', 'c’est cher'),
            ('好吃不好吃', 'hǎo chī bu hǎo chī', 'c’est bon'), ('你饿不饿', 'nǐ è bu è', 'tu as faim'),
            ('你喜欢不喜欢', 'nǐ xǐ huan bu xǐ huan', 'ça te plaît'), ('忙不忙', 'máng bu máng', 'il est occupé'),
            ('累不累', 'lèi bu lèi', 'je suis fatigué'), ('有没有时间', 'yǒu méi yǒu shí jiān', 'tu as le temps'),
            ('你信不信', 'nǐ xìn bu xìn', 'tu le crois'), ('远不远', 'yuǎn bu yuǎn', 'c’est loin')),
   'b': col(('我们都去', 'wǒ men dōu qù', 'nous y allons'), ('我都要去', 'wǒ dōu yào qù', 'moi, j’y vais'),
            ('我们都要试一试', 'wǒ men dōu yào shì yi shì', 'nous essaierons'), ('我都要买', 'wǒ dōu yào mǎi', 'je l’achète'),
            ('你都得尝一尝', 'nǐ dōu děi cháng yi cháng', 'goûtes-y'), ('都要吃早饭', 'dōu yào chī zǎo fàn', 'prends ton petit déjeuner'),
            ('都要说谢谢', 'dōu yào shuō xiè xie', 'dis merci'), ('他都来帮忙', 'tā dōu lái bāng máng', 'il vient aider'),
            ('我都每天走路回家', 'wǒ dōu měi tiān zǒu lù huí jiā', 'je rentre à pied tous les jours'), ('都给我回个电话', 'dōu gěi wǒ huí ge diàn huà', 'rappelle-moi'),
            ('这都是真的', 'zhè dōu shì zhēn de', 'c’est la vérité'), ('我们都开车去', 'wǒ men dōu kāi chē qù', 'nous y allons en voiture'))},
  [['a', 'b']], []))

# 4. Écran 2 — 不管是 A 还是 B，suite
gabarits.append(gab(
  [T('不管', 'bù guǎn'), S('a'), P('，'), S('b'), P('。')],
  'Que ce soit … ou …, ….',
  {'a': col(('是男孩还是女孩', 'shì nán hái hái shi nǚ hái', 'garçon ou fille'), ('是大人还是孩子', 'shì dà rén hái shi hái zi', 'adulte ou enfant'),
            ('是中餐还是西餐', 'shì zhōng cān hái shi xī cān', 'cuisine chinoise ou occidentale'), ('是坐火车还是坐飞机', 'shì zuò huǒ chē hái shi zuò fēi jī', 'en train ou en avion'),
            ('是平时还是周末', 'shì píng shí hái shi zhōu mò', 'en semaine ou le week-end'), ('是冬天还是夏天', 'shì dōng tiān hái shi xià tiān', 'en hiver ou en été'),
            ('是早上还是晚上', 'shì zǎo shang hái shi wǎn shang', 'le matin ou le soir'), ('是买菜还是做饭', 'shì mǎi cài hái shi zuò fàn', 'les courses ou la cuisine'),
            ('是茶还是咖啡', 'shì chá hái shi kā fēi', 'thé ou café'), ('是你还是他', 'shì nǐ hái shi tā', 'toi ou lui'),
            ('是大的还是小的', 'shì dà de hái shi xiǎo de', 'le grand ou le petit'), ('是米饭还是面条', 'shì mǐ fàn hái shi miàn tiáo', 'riz ou nouilles')),
   'b': col(('我们都喜欢', 'wǒ men dōu xǐ huan', 'nous l’aimerons'), ('都要买票', 'dōu yào mǎi piào', 'il faut un billet'),
            ('我都爱吃', 'wǒ dōu ài chī', 'j’adore'), ('都很方便', 'dōu hěn fāng biàn', 'c’est pratique'),
            ('这家饭馆人都很多', 'zhè jiā fàn guǎn rén dōu hěn duō', 'ce restaurant est plein'), ('他都喝冷水', 'tā dōu hē lěng shuǐ', 'il boit de l’eau froide'),
            ('你都可以给我打电话', 'nǐ dōu kě yǐ gěi wǒ dǎ diàn huà', 'tu peux m’appeler'), ('都是我爸爸', 'dōu shì wǒ bà ba', 'c’est mon père'),
            ('我都行', 'wǒ dōu xíng', 'ça me va'), ('都得来开会', 'dōu děi lái kāi huì', 'il faut venir à la réunion'),
            ('都卖二十块', 'dōu mài èr shí kuài', 'c’est vingt yuans'), ('孩子都不爱吃', 'hái zi dōu bú ài chī', 'l’enfant n’aime pas'))},
  [['a', 'b']], []))

# 5. Écran 4 — 无论 ou 不管 + question en suspens，suite
gabarits.append(gab(
  [S('c'), S('a'), P('，'), S('b'), P('。')],
  'Quel que soit …, ….',
  {'c': liste(('无论', 'wú lùn', 'quel que soit'), ('不管', 'bù guǎn', 'peu importe')),
   'a': col(('遇到什么困难', 'yù dào shén me kùn nan', 'la difficulté'), ('您什么时候来', 'nín shén me shí hou lái', 'le moment où vous venez'),
            ('发生什么事', 'fā shēng shén me shì', 'ce qui arrive'), ('去哪儿旅行', 'qù nǎr lǚ xíng', 'le voyage'),
            ('谁打电话来', 'shéi dǎ diàn huà lái', 'la personne qui appelle'), ('工作多忙', 'gōng zuò duō máng', 'le travail'),
            ('结果怎么样', 'jié guǒ zěn me yàng', 'le résultat'), ('别人怎么说', 'bié rén zěn me shuō', 'ce que disent les autres'),
            ('花多少钱', 'huā duō shao qián', 'le prix'), ('走到哪儿', 'zǒu dào nǎr', 'où il va'),
            ('考得好不好', 'kǎo de hǎo bu hǎo', 'la note'), ('天气多冷', 'tiān qì duō lěng', 'le froid')),
   'b': col(('他都不放弃', 'tā dōu bú fàng qì', 'il n’abandonne pas'), ('我们都欢迎', 'wǒ men dōu huān yíng', 'vous êtes le bienvenu'),
            ('你都要告诉我', 'nǐ dōu yào gào su wǒ', 'dites-le-moi'), ('她都带着这本书', 'tā dōu dài zhe zhè běn shū', 'elle emporte ce livre'),
            ('都请他留言', 'dōu qǐng tā liú yán', 'demandez-lui de laisser un message'), ('他都按时回家', 'tā dōu àn shí huí jiā', 'il rentre à l’heure'),
            ('我们都要试一试', 'wǒ men dōu yào shì yi shì', 'nous essaierons'), ('我都相信你', 'wǒ dōu xiāng xìn nǐ', 'je te crois'),
            ('都要把病治好', 'dōu yào bǎ bìng zhì hǎo', 'il faut soigner cette maladie'), ('他都想家', 'tā dōu xiǎng jiā', 'il a le mal du pays'),
            ('妈妈都爱你', 'mā ma dōu ài nǐ', 'maman t’aime'), ('他都坚持跑步', 'tā dōu jiān chí pǎo bù', 'il continue de courir'))},
  [['a', 'b']], ['c']))

# 6. Écran 5 — 既然 + fait connu，就 + conseil
gabarits.append(gab(
  [T('既然', 'jì rán'), S('a'), P('，'), S('b'), P('。')],
  'Puisque …, ….',
  {'a': col(('你来了', 'nǐ lái le', 'tu es là'), ('你累了', 'nǐ lèi le', 'tu es fatigué'),
            ('你不舒服', 'nǐ bù shū fu', 'tu ne te sens pas bien'), ('你不想去', 'nǐ bù xiǎng qù', 'tu ne veux pas y aller'),
            ('你不喜欢', 'nǐ bù xǐ huan', 'tu n’aimes pas'), ('大家都同意', 'dà jiā dōu tóng yì', 'tout le monde est d’accord'),
            ('下雨了', 'xià yǔ le', 'il pleut'), ('你已经决定了', 'nǐ yǐ jīng jué dìng le', 'tu as décidé'),
            ('饭做好了', 'fàn zuò hǎo le', 'le repas est prêt'), ('你知道错了', 'nǐ zhī dào cuò le', 'tu sais que tu as eu tort'),
            ('时间不早了', 'shí jiān bù zǎo le', 'il se fait tard'), ('你会说中文', 'nǐ huì shuō Zhōng wén', 'tu parles chinois')),
   'b': col(('就多住几天吧', 'jiù duō zhù jǐ tiān ba', 'reste quelques jours'), ('就早点儿睡吧', 'jiù zǎo diǎnr shuì ba', 'couche-toi tôt'),
            ('就回家休息吧', 'jiù huí jiā xiū xi ba', 'rentre te reposer'), ('就别去了', 'jiù bié qù le', 'n’y va pas'),
            ('就别买了', 'jiù bié mǎi le', 'ne l’achète pas'), ('我们就这么办吧', 'wǒ men jiù zhè me bàn ba', 'faisons comme ça'),
            ('我们就别出去了', 'wǒ men jiù bié chū qù le', 'ne sortons pas'), ('就去做吧', 'jiù qù zuò ba', 'vas-y'),
            ('就快来吃吧', 'jiù kuài lái chī ba', 'viens vite manger'), ('就去道个歉吧', 'jiù qù dào ge qiàn ba', 'va t’excuser'),
            ('我们就走吧', 'wǒ men jiù zǒu ba', 'partons'), ('就帮我问问吧', 'jiù bāng wǒ wèn wen ba', 'demande pour moi'))},
  [['a', 'b']], []))

# 7. Écran 5 — 既然 + fait connu，为什么 … ？
gabarits.append(gab(
  [T('既然', 'jì rán'), S('a'), P('，'), S('b'), P('？')],
  'Puisque …, pourquoi … ?',
  {'a': col(('你知道', 'nǐ zhī dào', 'tu le sais'), ('你不喜欢', 'nǐ bù xǐ huan', 'tu n’aimes pas'),
            ('你不饿', 'nǐ bú è', 'tu n’as pas faim'), ('你很忙', 'nǐ hěn máng', 'tu es occupé'),
            ('你要走', 'nǐ yào zǒu', 'tu veux partir'), ('你会做', 'nǐ huì zuò', 'tu sais le faire'),
            ('他是你朋友', 'tā shì nǐ péng you', 'c’est ton ami'), ('你同意', 'nǐ tóng yì', 'tu es d’accord'),
            ('你听懂了', 'nǐ tīng dǒng le', 'tu as compris'), ('你有钥匙', 'nǐ yǒu yào shi', 'tu as la clé'),
            ('你已经吃了', 'nǐ yǐ jīng chī le', 'tu as déjà mangé'), ('你没时间', 'nǐ méi shí jiān', 'tu n’as pas le temps')),
   'b': col(('为什么不告诉我', 'wèi shén me bú gào su wǒ', 'ne pas me le dire'), ('为什么还买', 'wèi shén me hái mǎi', 'l’acheter quand même'),
            ('为什么点这么多菜', 'wèi shén me diǎn zhè me duō cài', 'commander autant'), ('为什么还来', 'wèi shén me hái lái', 'venir quand même'),
            ('为什么不早说', 'wèi shén me bù zǎo shuō', 'ne pas le dire plus tôt'), ('为什么不做', 'wèi shén me bú zuò', 'ne pas le faire'),
            ('你为什么不帮他', 'nǐ wèi shén me bù bāng tā', 'ne pas l’aider'), ('为什么还不签字', 'wèi shén me hái bù qiān zì', 'ne pas signer'),
            ('为什么不回答', 'wèi shén me bù huí dá', 'ne pas répondre'), ('为什么还敲门', 'wèi shén me hái qiāo mén', 'frapper quand même'),
            ('为什么还要吃', 'wèi shén me hái yào chī', 'manger encore'), ('为什么还答应他', 'wèi shén me hái dā ying tā', 'lui dire oui quand même'))},
  [['a', 'b']], []))

# 8. Écran 6 — conseil，否则 / 不然 + ennui
gabarits.append(gab(
  [S('a'), P('，'), S('m'), S('b'), P('。')],
  '…, sinon ….',
  {'a': col(('快走吧', 'kuài zǒu ba', 'dépêchons-nous'), ('多穿点儿', 'duō chuān diǎnr', 'couvre-toi'),
            ('早点儿睡', 'zǎo diǎnr shuì', 'couche-toi tôt'), ('别吃太多', 'bié chī tài duō', 'ne mange pas trop'),
            ('带把伞', 'dài bǎ sǎn', 'prends un parapluie'), ('快点儿订票', 'kuài diǎnr dìng piào', 'réserve vite'),
            ('少喝点儿酒', 'shǎo hē diǎnr jiǔ', 'bois moins'), ('每天练习', 'měi tiān liàn xí', 'pratique tous les jours'),
            ('把门关好', 'bǎ mén guān hǎo', 'ferme bien la porte'), ('慢点儿开', 'màn diǎnr kāi', 'roule moins vite'),
            ('先订座', 'xiān dìng zuò', 'réserve une table'), ('把菜放进冰箱', 'bǎ cài fàng jìn bīng xiāng', 'mets les plats au frigo')),
   'm': liste(('否则', 'fǒu zé', 'sinon'), ('不然', 'bù rán', 'sinon')),
   'b': col(('要迟到了', 'yào chí dào le', 'en retard'), ('会感冒的', 'huì gǎn mào de', 'tu vas attraper froid'),
            ('明天起不来', 'míng tiān qǐ bu lái', 'tu ne pourras pas te lever'), ('会肚子疼的', 'huì dù zi téng de', 'tu auras mal au ventre'),
            ('会淋湿的', 'huì lín shī de', 'tu seras trempé'), ('就买不到了', 'jiù mǎi bu dào le', 'il n’y en aura plus'),
            ('身体会受不了', 'shēn tǐ huì shòu bu liǎo', 'ta santé n’y tiendra pas'), ('很快会忘', 'hěn kuài huì wàng', 'tu oublieras vite'),
            ('猫会跑出去', 'māo huì pǎo chū qù', 'le chat va sortir'), ('很危险', 'hěn wēi xiǎn', 'c’est dangereux'),
            ('会没有位子', 'huì méi yǒu wèi zi', 'il n’y aura pas de place'), ('明天就不能吃了', 'míng tiān jiù bù néng chī le', 'ce sera immangeable demain'))},
  [['a', 'b']], ['m']))

# 9. Écran 6 — sujet + 得 + nécessité，否则 + ennui
gabarits.append(gab(
  [S('s'), T('得', 'děi'), S('a'), P('，'), T('否则', 'fǒu zé'), S('b'), P('。')],
  '… doit …, sinon ….',
  {'s': liste(('你', 'nǐ', 'tu'), ('我们', 'wǒ men', 'nous')),
   'a': col(('早点儿出发', 'zǎo diǎnr chū fā', 'partir tôt'), ('按时吃药', 'àn shí chī yào', 'prendre ses médicaments à l’heure'),
            ('认真复习', 'rèn zhēn fù xí', 'réviser sérieusement'), ('带护照', 'dài hù zhào', 'prendre son passeport'),
            ('提前买票', 'tí qián mǎi piào', 'acheter les billets à l’avance'), ('把钱还给他', 'bǎ qián huán gěi tā', 'lui rendre son argent'),
            ('先洗手', 'xiān xǐ shǒu', 'se laver les mains d’abord'), ('记住他的电话', 'jì zhù tā de diàn huà', 'retenir son numéro'),
            ('告诉老师', 'gào su lǎo shī', 'prévenir le professeur'), ('多喝水', 'duō hē shuǐ', 'boire beaucoup d’eau'),
            ('戴帽子', 'dài mào zi', 'mettre un chapeau'), ('先问清楚', 'xiān wèn qīng chu', 'bien se renseigner d’abord')),
   'b': col(('路上会堵车', 'lù shang huì dǔ chē', 'il y aura des bouchons'), ('病不会好', 'bìng bú huì hǎo', 'on ne guérira pas'),
            ('会考不好', 'huì kǎo bu hǎo', 'l’examen se passera mal'), ('上不了飞机', 'shàng bu liǎo fēi jī', 'impossible de monter dans l’avion'),
            ('就没有座位了', 'jiù méi yǒu zuò wèi le', 'il n’y aura plus de places'), ('他会生气的', 'tā huì shēng qì de', 'il va se fâcher'),
            ('不能吃饭', 'bù néng chī fàn', 'pas de repas'), ('以后就找不到他了', 'yǐ hòu jiù zhǎo bu dào tā le', 'on ne pourra plus le joindre'),
            ('老师会担心的', 'lǎo shī huì dān xīn de', 'il va s’inquiéter'), ('会不舒服的', 'huì bù shū fu de', 'on se sentira mal'),
            ('会晒伤的', 'huì shài shāng de', 'on va attraper un coup de soleil'), ('会走错路', 'huì zǒu cuò lù', 'on va se tromper de chemin'))},
  [['a', 'b']], ['s']))

# 10. Écran 7 — 要是 …，就 …，否则 …
gabarits.append(gab(
  [T('要是', 'yào shi'), S('a'), P('，'), T('就', 'jiù'), S('b'), P('，'), T('否则', 'fǒu zé'), S('c'), P('。')],
  'Si …, alors …, sinon ….',
  {'a': col(('你想去', 'nǐ xiǎng qù', 'tu veux venir'), ('你想学好汉语', 'nǐ xiǎng xué hǎo Hàn yǔ', 'tu veux bien apprendre le chinois'),
            ('下雨', 'xià yǔ', 'il pleut'), ('天冷', 'tiān lěng', 'il fait froid'),
            ('你觉得不舒服', 'nǐ jué de bù shū fu', 'tu te sens mal'), ('菜做多了', 'cài zuò duō le', 'il y a trop à manger'),
            ('有人给我打电话', 'yǒu rén gěi wǒ dǎ diàn huà', 'quelqu’un m’appelle'), ('你要坐飞机', 'nǐ yào zuò fēi jī', 'tu prends l’avion'),
            ('你明天要早起', 'nǐ míng tiān yào zǎo qǐ', 'tu dois te lever tôt demain'), ('你借了别人的书', 'nǐ jiè le bié rén de shū', 'tu as emprunté un livre'),
            ('你开车去', 'nǐ kāi chē qù', 'tu y vas en voiture'), ('你想减肥', 'nǐ xiǎng jiǎn féi', 'tu veux maigrir')),
   'b': col(('早点儿告诉我', 'zǎo diǎnr gào su wǒ', 'dis-le-moi vite'), ('得每天练习', 'děi měi tiān liàn xí', 'pratique tous les jours'),
            ('带把伞', 'dài bǎ sǎn', 'prends un parapluie'), ('多穿点儿', 'duō chuān diǎnr', 'couvre-toi'),
            ('去医院看看', 'qù yī yuàn kàn kan', 'va voir un médecin'), ('放进冰箱', 'fàng jìn bīng xiāng', 'mets-le au frigo'),
            ('说我在开会', 'shuō wǒ zài kāi huì', 'dis que je suis en réunion'), ('得带护照', 'děi dài hù zhào', 'prends ton passeport'),
            ('早点儿睡', 'zǎo diǎnr shuì', 'couche-toi tôt'), ('要按时还', 'yào àn shí huán', 'rends-le à temps'),
            ('得早点儿出发', 'děi zǎo diǎnr chū fā', 'pars tôt'), ('得少吃甜的', 'děi shǎo chī tián de', 'mange moins de sucré')),
   'c': col(('我不买你的票了', 'wǒ bù mǎi nǐ de piào le', 'je ne prends pas ton billet'), ('很快会忘', 'hěn kuài huì wàng', 'tu oublieras vite'),
            ('会淋湿的', 'huì lín shī de', 'tu seras trempé'), ('会感冒的', 'huì gǎn mào de', 'tu vas attraper froid'),
            ('会越来越严重', 'huì yuè lái yuè yán zhòng', 'ça va empirer'), ('明天就不能吃了', 'míng tiān jiù bù néng chī le', 'ce sera immangeable demain'),
            ('他会一直打', 'tā huì yì zhí dǎ', 'il rappellera sans arrêt'), ('上不了飞机', 'shàng bu liǎo fēi jī', 'tu ne pourras pas embarquer'),
            ('会起不来的', 'huì qǐ bu lái de', 'tu ne pourras pas te lever'), ('下次就借不到了', 'xià cì jiù jiè bu dào le', 'on ne te prêtera plus rien'),
            ('会找不到地方停车', 'huì zhǎo bu dào dì fang tíng chē', 'tu ne trouveras pas où te garer'), ('瘦不了', 'shòu bu liǎo', 'tu ne maigriras pas'))},
  [['a', 'b', 'c']], []))

# 11. Écran 8 — 不管怎么样 / 不管怎么说，… (oral)
gabarits.append(gab(
  [S('r'), P('，'), S('b'), P('。')],
  'En tout cas, ….',
  {'r': liste(('不管怎么样', 'bù guǎn zěn me yàng', 'en tout cas'), ('不管怎么说', 'bù guǎn zěn me shuō', 'quoi qu’il en soit')),
   'b': liste(('先吃饭吧', 'xiān chī fàn ba', 'mangeons d’abord'), ('谢谢你', 'xiè xie nǐ', 'merci'),
              ('我们试试吧', 'wǒ men shì shi ba', 'essayons'), ('你得去看看医生', 'nǐ děi qù kàn kan yī shēng', 'va voir un médecin'),
              ('先休息一下吧', 'xiān xiū xi yí xià ba', 'reposons-nous un peu'), ('我都支持你', 'wǒ dōu zhī chí nǐ', 'je te soutiens'),
              ('我们已经尽力了', 'wǒ men yǐ jīng jìn lì le', 'nous avons fait de notre mieux'), ('你要注意身体', 'nǐ yào zhù yì shēn tǐ', 'prends soin de toi'),
              ('这次你做得很好', 'zhè cì nǐ zuò de hěn hǎo', 'tu as bien travaillé cette fois'), ('先别告诉他', 'xiān bié gào su tā', 'ne lui dis rien pour l’instant'),
              ('你先回家吧', 'nǐ xiān huí jiā ba', 'rentre d’abord'), ('他还是你哥哥', 'tā hái shi nǐ gē ge', 'c’est ton frère'))},
  [], ['r', 'b'], reg='oral'))

# 12. Écran 8 — 既然这样 / 既然你这么说，那就 … (oral)
gabarits.append(gab(
  [S('r'), P('，'), T('那就', 'nà jiù'), S('b'), P('。')],
  'Dans ce cas, ….',
  {'r': liste(('既然这样', 'jì rán zhè yàng', 'dans ce cas'), ('既然你这么说', 'jì rán nǐ zhè me shuō', 'puisque tu le dis')),
   'b': liste(('算了', 'suàn le', 'laisse tomber'), ('下次再说吧', 'xià cì zài shuō ba', 'on verra la prochaine fois'),
              ('明天再去吧', 'míng tiān zài qù ba', 'on ira demain'), ('听你的吧', 'tīng nǐ de ba', 'faisons comme tu dis'),
              ('改天吧', 'gǎi tiān ba', 'un autre jour'), ('在家吃吧', 'zài jiā chī ba', 'mangeons à la maison'),
              ('换一家吧', 'huàn yì jiā ba', 'allons ailleurs'), ('别买了', 'bié mǎi le', 'ne l’achète pas'),
              ('早点儿休息吧', 'zǎo diǎnr xiū xi ba', 'repose-toi'), ('打车去吧', 'dǎ chē qù ba', 'prenons un taxi'),
              ('再等等吧', 'zài děng deng ba', 'attendons encore'), ('不去了', 'bú qù le', 'on n’y va pas'))},
  [], ['r', 'b'], reg='oral'))

# ---------------------------------------------------------------------
# Transformations (9), 改错 (8), réemplois (4)
# ---------------------------------------------------------------------
def TR(consigne, de, vers, fr, reg=None):
    d = {'consigne': consigne, 'de': EX(*de), 'vers': {'seg': seg(*vers), 'fr': fr}}
    if reg:
        d['reg'] = reg
    return d

transfo = [
  TR('Dites-le en une phrase, avec 不管⋯都', ('如果下雨，我们去；如果不下雨，我们也去。', 'rú guǒ xià yǔ, wǒ men qù; rú guǒ bú xià yǔ, wǒ men yě qù', 'S’il pleut, nous y allons ; s’il ne pleut pas, nous y allons aussi.'),
     [('不管', 'bù guǎn'), ('下不下雨', 'xià bu xià yǔ'), '，', ('我们', 'wǒ men'), ('都', 'dōu'), ('去', 'qù'), '。'], 'Qu’il pleuve ou non, nous y allons.'),
  TR('Dites « où que tu ailles » avec 不管⋯都', ('你去什么地方，我就去什么地方。', 'nǐ qù shén me dì fang, wǒ jiù qù shén me dì fang', 'Là où tu vas, j’y vais.'),
     [('不管', 'bù guǎn'), ('你', 'nǐ'), ('去', 'qù'), ('哪儿', 'nǎr'), '，', ('我', 'wǒ'), ('都', 'dōu'), ('跟着你', 'gēn zhe nǐ'), '。'], 'Où que tu ailles, je te suis.'),
  TR('Dites « cher ou pas » avec 不管', ('这件衣服很贵，可是我要买。', 'zhè jiàn yī fu hěn guì, kě shì wǒ yào mǎi', 'Ce vêtement est cher, mais je l’achète.'),
     [('不管', 'bù guǎn'), ('贵不贵', 'guì bu guì'), '，', ('我', 'wǒ'), ('都', 'dōu'), ('要买', 'yào mǎi'), ('这件衣服', 'zhè jiàn yī fu'), '。'], 'Cher ou pas, j’achète ce vêtement.'),
  TR('Écrivez-le de façon plus soignée, avec 无论', ('不管遇到什么困难，他都不放弃。', 'bù guǎn yù dào shén me kùn nan, tā dōu bú fàng qì', 'Quelles que soient les difficultés, il n’abandonne pas.'),
     [('无论', 'wú lùn'), ('遇到', 'yù dào'), ('什么', 'shén me'), ('困难', 'kùn nan'), '，', ('他', 'tā'), ('都', 'dōu'), ('不放弃', 'bú fàng qì'), '。'], 'Quelles que soient les difficultés, il n’abandonne pas.'),
  TR('Partez du fait connu, avec 既然⋯就', ('你已经来了，多住几天吧。', 'nǐ yǐ jīng lái le, duō zhù jǐ tiān ba', 'Tu es venu, reste quelques jours.'),
     [('既然', 'jì rán'), ('你', 'nǐ'), ('来了', 'lái le'), '，', ('就', 'jiù'), ('多住', 'duō zhù'), ('几天', 'jǐ tiān'), ('吧', 'ba'), '。'], 'Puisque tu es là, reste quelques jours.'),
  TR('C’est un fait que vous connaissez tous les deux : remplacez 因为⋯所以 par 既然⋯就', ('因为你不喜欢，所以别买了。', 'yīn wèi nǐ bù xǐ huan, suǒ yǐ bié mǎi le', 'Parce que tu n’aimes pas, ne l’achète pas.'),
     [('既然', 'jì rán'), ('你', 'nǐ'), ('不喜欢', 'bù xǐ huan'), '，', ('就', 'jiù'), ('别买了', 'bié mǎi le'), '。'], 'Puisque tu n’aimes pas, ne l’achète pas.'),
  TR('Dites « sinon » avec 否则', ('快走吧，如果不走，就要迟到了。', 'kuài zǒu ba, rú guǒ bù zǒu, jiù yào chí dào le', 'Dépêchons-nous ; si nous ne partons pas, nous serons en retard.'),
     [('快走吧', 'kuài zǒu ba'), '，', ('否则', 'fǒu zé'), ('要迟到了', 'yào chí dào le'), '。'], 'Dépêchons-nous, sinon nous serons en retard.'),
  TR('Dites-le comme entre amis, avec 不然', ('多穿点儿，否则会感冒的。', 'duō chuān diǎnr, fǒu zé huì gǎn mào de', 'Couvre-toi, sinon tu vas attraper froid.'),
     [('多穿点儿', 'duō chuān diǎnr'), '，', ('不然', 'bù rán'), ('会感冒的', 'huì gǎn mào de'), '。'], 'Couvre-toi, sinon tu vas attraper froid.', reg='oral'),
  TR('Ajoutez ce qui arrivera sinon, avec 否则 : « tu oublieras vite »', ('要是你想学好汉语，就得每天练习。', 'yào shi nǐ xiǎng xué hǎo Hàn yǔ, jiù děi měi tiān liàn xí', 'Si tu veux bien apprendre le chinois, il faut pratiquer tous les jours.'),
     [('要是', 'yào shi'), ('你', 'nǐ'), ('想', 'xiǎng'), ('学好', 'xué hǎo'), ('汉语', 'Hàn yǔ'), '，', ('就', 'jiù'), ('得', 'děi'), ('每天', 'měi tiān'), ('练习', 'liàn xí'), '，', ('否则', 'fǒu zé'), ('很快', 'hěn kuài'), ('会忘', 'huì wàng'), '。'], 'Si tu veux bien apprendre le chinois, il faut pratiquer tous les jours, sinon tu oublieras vite.'),
]

def FX(toks, bad, bon, why):
    s = seg(*toks)
    assert s[bad]['p']
    return {'seg': s, 'bad': bad, 'bon': bon, 'why': why}

fixes = [
  FX([('不管', 'bù guǎn'), ('下雨', 'xià yǔ'), '，', ('我们', 'wǒ men'), ('都', 'dōu'), ('去', 'qù'), '。'], 1, '不管下不下雨，我们都去。',
     '不管 exige une alternative ou un mot interrogatif : 下不下雨.'),
  FX([('不管', 'bù guǎn'), ('谁', 'shéi'), ('来', 'lái'), '，', ('都', 'dōu'), ('我', 'wǒ'), ('欢迎', 'huān yíng'), '。'], 4, '不管谁来，我都欢迎。',
     '都 est un adverbe : il suit le sujet, 我都欢迎.'),
  FX([('不管', 'bù guǎn'), ('天气', 'tiān qì'), ('怎么样', 'zěn me yàng'), '，', ('我们', 'wǒ men'), ('就', 'jiù'), ('去', 'qù'), ('爬山', 'pá shān'), '。'], 5, '不管天气怎么样，我们都去爬山。',
     '不管 appelle 都 (ou 也) : la suite vaut dans tous les cas.'),
  FX([('无论', 'wú lùn'), ('天气', 'tiān qì'), ('好', 'hǎo'), '，', ('我们', 'wǒ men'), ('都', 'dōu'), ('去', 'qù'), '。'], 2, '无论天气好不好，我们都去。',
     'Comme 不管, 无论 refuse une affirmation seule : 好不好.'),
  FX([('既然', 'jì rán'), ('你', 'nǐ'), ('来了', 'lái le'), '，', ('所以', 'suǒ yǐ'), ('多住', 'duō zhù'), ('几天', 'jǐ tiān'), ('吧', 'ba'), '。'], 4, '既然你来了，就多住几天吧。',
     '既然 appelle 就, pas 所以 : on tire une conséquence d’un fait connu.'),
  FX([('既然', 'jì rán'), ('你', 'nǐ'), ('不舒服', 'bù shū fu'), '，', ('就', 'jiù'), ('你', 'nǐ'), ('回家', 'huí jiā'), ('休息', 'xiū xi'), ('吧', 'ba'), '。'], 4, '既然你不舒服，你就回家休息吧。',
     '就 est un adverbe : il suit le sujet, 你就回家.'),
  FX([('快走吧', 'kuài zǒu ba'), '，', ('我们', 'wǒ men'), ('否则', 'fǒu zé'), ('要迟到了', 'yào chí dào le'), '。'], 3, '快走吧，否则我们要迟到了。',
     '否则 ouvre la seconde partie, devant le sujet.'),
  FX([('要是', 'yào shi'), ('下雨', 'xià yǔ'), '，', ('否则', 'fǒu zé'), ('我们', 'wǒ men'), ('不去了', 'bú qù le'), '。'], 3, '要是下雨，我们就不去了。',
     '否则 ne suit jamais la condition : après 要是, la suite prend 就.'),
]

reemploi = [
  {'q': 'Vous partez en montagne demain, quoi qu’il arrive. Dites-le à un ami avec 不管.',
   'verif': [{'type': 'contient', 'v': '不管', 'msg': 'Peu importe : 不管.'},
             {'type': 'un_parmi', 'v': ['都', '也'], 'msg': 'La suite rattachée par 都 ou 也.'}],
   'modeles': [EX('不管下不下雨，明天我们都去爬山。', 'bù guǎn xià bu xià yǔ, míng tiān wǒ men dōu qù pá shān', 'Qu’il pleuve ou non, demain nous allons en montagne.'),
               EX('不管天气怎么样，我都要去爬山。', 'bù guǎn tiān qì zěn me yàng, wǒ dōu yào qù pá shān', 'Quel que soit le temps, j’irai en montagne.')],
   'criteres': ['Après 不管, une alternative ou un mot interrogatif', '都 ou 也 après le sujet', 'Jamais 不管下雨 tout seul']},
  {'q': 'Un ami passe chez vous à l’improviste à l’heure du dîner. Proposez-lui de rester manger, avec 既然.',
   'verif': [{'type': 'contient', 'v': '既然', 'msg': 'Puisque : 既然.'},
             {'type': 'contient', 'v': '就', 'msg': 'La conséquence rattachée par 就.'}],
   'modeles': [EX('既然你来了，就在我家吃饭吧。', 'jì rán nǐ lái le, jiù zài wǒ jiā chī fàn ba', 'Puisque tu es là, dîne à la maison.'),
               EX('既然来了，就一起吃晚饭吧。', 'jì rán lái le, jiù yì qǐ chī wǎn fàn ba', 'Puisque tu es là, dînons ensemble.', reg='oral')],
   'criteres': ['既然 devant le fait connu', '就 après le sujet, s’il y en a un', 'Une proposition avec 吧']},
  {'q': 'Votre colocataire sort sans parapluie alors que la pluie menace. Conseillez-le, et dites ce qui arrivera sinon.',
   'verif': [{'type': 'un_parmi', 'v': ['否则', '不然'], 'msg': 'Sinon : 否则, 不然 ou 要不然.'}],
   'modeles': [EX('带把伞吧，否则会淋湿的。', 'dài bǎ sǎn ba, fǒu zé huì lín shī de', 'Prends un parapluie, sinon tu seras trempé.'),
               EX('要下雨了，带把伞，不然会淋湿的。', 'yào xià yǔ le, dài bǎ sǎn, bù rán huì lín shī de', 'Il va pleuvoir, prends un parapluie, sinon tu seras trempé.', reg='oral')],
   'criteres': ['D’abord le conseil', '否则 ou 不然 en tête de la seconde partie', 'L’ennui annoncé, souvent avec 会⋯的']},
  {'q': 'Votre ami hésite entre deux restaurants et vous demande votre avis. Dites-lui que l’un ou l’autre vous va.',
   'verif': [{'type': 'contient', 'v': '不管', 'msg': 'Peu importe : 不管.'},
             {'type': 'contient', 'v': '都', 'msg': 'La suite rattachée par 都.'}],
   'modeles': [EX('不管去哪家，我都行。', 'bù guǎn qù nǎ jiā, wǒ dōu xíng', 'Peu importe lequel, ça me va.', reg='oral'),
               EX('不管是中餐还是西餐，我都爱吃。', 'bù guǎn shì zhōng cān hái shi xī cān, wǒ dōu ài chī', 'Cuisine chinoise ou occidentale, j’adore les deux.', reg='oral')],
   'criteres': ['不管 + 哪家, ou 是 A 还是 B', '都 après le sujet', '我都行 ou 都可以 pour dire que tout vous va'],
   'reg': 'oral'},
]

fiche = {
  'id': 'g402', 'hsk': 4, 'fam': 'phrase', 'th': ['avis', 'projets'],
  'title': 'Peu importe, puisque, sinon : 不管⋯都, 无论, 既然⋯就, 否则, 要是⋯就⋯否则',
  'resume': 'Dire que la suite vaut dans tous les cas (不管谁来，我都欢迎 ; 不管下不下雨), en version soignée avec 无论, partir d’un fait connu pour conclure (既然你来了，就多住几天吧), dire ce qui arrivera sinon (快走吧，否则要迟到了), et enchaîner condition, conseil et menace (要是⋯就⋯，否则⋯).',
  'hsk3': [],
  'equiv': equiv,
  'steps': steps, 'tableau': tableau, 'piege': piege,
  'voir': ['g209', 'g314', 'g322', 'g401'],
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
    print('g402 — %d écrans, %d gabarits, %d phrases engendrées' % (len(steps), len(gabarits), tot))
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
