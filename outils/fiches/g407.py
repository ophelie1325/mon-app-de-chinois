# -*- coding: utf-8 -*-
"""g407 — L’attitude, suite (HSK 4).
竟然 (contre toute attente, face à 果然) ; 差点儿 devant une chose redoutée
(差点儿摔倒 = 差点儿没摔倒) et devant une chose souhaitée (差点儿没赶上 : de
justesse ; 差点儿就赶上了 : raté) ; 也许 (adverbe seul, face à 可能) ;
说不定 (oral, et 去不去还说不定呢) ; 敢 (verbe modal, 不敢, 敢不敢) ;
正好 (tomber bien, justement, pile) ; 究竟 en reconnaissance (= 到底).
Rappels d’une ligne : 果然, 到底, 不敢相信 (g327), verbes modaux (g203),
forme potentielle (g310), 正好 seul (g330).
Renvois : g203, g310, g327, g330.
Usage : python3 outils/fiches/g407.py [--banque] [--tout] [--poser]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gram_lib import *

# ---------------------------------------------------------------------
# Écrans
# ---------------------------------------------------------------------
steps = [
  ecran('竟然 : contre toute attente', [
    '<b>竟然</b> dit qu’une chose arrive contre toute attente, et qu’elle vous étonne : 他<b>竟然</b>忘了我的生日 — <i>il a oublié mon anniversaire, figurez-vous</i>.',
    'Il se place après le sujet, devant le verbe, comme les adverbes de la fiche 327. Il raconte le plus souvent un fait accompli : 这么难的考试，他<b>竟然</b>考了一百分.',
    '果然 (fiche 327) confirme ce qu’on attendait ; 竟然 dit l’inverse. 天气预报说有雨，<b>果然</b>下雨了 constate ; 天气预报说是晴天，<b>竟然</b>下雨了 s’étonne.',
    'Le français dit « figurez-vous », « contre toute attente », ou le fait sentir par le ton. Le chinois glisse 竟然 devant le verbe, souvent après 没想到 : 没想到他<b>竟然</b>来了.'],
    [EX('他竟然忘了我的生日。', 'tā jìng rán wàng le wǒ de shēng rì', 'Il a oublié mon anniversaire, figurez-vous.'),
     EX('这么难的考试，他竟然考了一百分。', 'zhè me nán de kǎo shì, tā jìng rán kǎo le yì bǎi fēn', 'Un examen si difficile, et il a eu cent sur cent !'),
     EX('天气预报说是晴天，竟然下雨了。', 'tiān qì yù bào shuō shì qíng tiān, jìng rán xià yǔ le', 'La météo annonçait du soleil, et voilà qu’il pleut.')],
    {'q': 'Vous ne vous y attendiez pas du tout :', 'a': ['他竟然来了。', '他果然来了。'], 'ok': 0,
     'why': '竟然 dit la surprise ; 果然 confirme ce qu’on attendait.'}),

  ecran('差点儿 : ce qu’on redoutait', [
    '<b>差点儿</b> veut dire « il s’en est fallu de peu » : 我<b>差点儿</b>摔倒了 — <i>j’ai failli tomber</i>. La chose n’est pas arrivée.',
    'Il se place devant le verbe ; on dit aussi 差一点儿. 差, c’est le manque, et 一点儿 le petit peu : il a manqué un petit rien. 今天早上我<b>差点儿</b>迟到.',
    'Pour une chose qu’on redoutait, 没 ne change rien : 我差点儿摔倒了 et 我差点儿没摔倒 veulent dire la même chose, <i>j’ai failli tomber</i>. Dans vos phrases, laissez ce 没 de côté.',
    'Le français dit « j’ai failli » + infinitif. Le chinois met 差点儿 devant le verbe, et souvent 就⋯了 pour dire la frayeur : 我<b>差点儿</b>就把手机丢了.'],
    [EX('我差点儿摔倒了。', 'wǒ chà diǎnr shuāi dǎo le', 'J’ai failli tomber.'),
     EX('今天早上我差点儿迟到。', 'jīn tiān zǎo shang wǒ chà diǎnr chí dào', 'Ce matin, j’ai failli être en retard.'),
     EX('我差点儿没摔倒。', 'wǒ chà diǎnr méi shuāi dǎo', 'J’ai failli tomber.',
        note='Même sens : la chose redoutée n’est pas arrivée.')],
    {'q': '« Ce matin, j’ai failli être en retard » :', 'a': ['今天早上我差点儿迟到。', '今天早上我迟到差点儿。'], 'ok': 0,
     'why': '差点儿 se place devant le verbe.'}),

  ecran('差点儿 : ce qu’on souhaitait', [
    'Avec une chose qu’on souhaitait, 没 compte. <b>差点儿没</b> + verbe : la chose est arrivée, de justesse. 我<b>差点儿没</b>赶上火车 — <i>j’ai bien failli rater le train</i> : vous l’avez eu.',
    'Sans 没, la chose a manqué de peu, et on le regrette ; on ajoute volontiers 就⋯了 : 我<b>差点儿就</b>赶上了 — <i>je l’ai raté d’un rien</i>.',
    'Le ton aide. 差点儿没 va avec le soulagement, 好险！ ; 差点儿就⋯了 avec le regret, 真可惜！ Par exemple : 好险，我<b>差点儿没</b>考上.',
    'Le français cache la négation dans le verbe : « rater le train », c’est 没赶上. Gardez-la : « j’ai failli rater le train » se dit 我差点儿没赶上火车.'],
    [EX('我差点儿没赶上火车。', 'wǒ chà diǎnr méi gǎn shàng huǒ chē', 'J’ai bien failli rater le train.'),
     EX('真可惜，我差点儿就赶上了。', 'zhēn kě xī, wǒ chà diǎnr jiù gǎn shàng le', 'Dommage, je l’ai raté d’un rien.'),
     EX('好险，我差点儿没考上。', 'hǎo xiǎn, wǒ chà diǎnr méi kǎo shàng', 'Ouf, j’ai été reçu de justesse.')],
    {'q': 'Vous avez eu votre train, de justesse :', 'a': ['我差点儿没赶上火车。', '我差点儿就赶上火车了。'], 'ok': 0,
     'why': '差点儿没 + chose souhaitée : elle est arrivée, de justesse. 差点儿就⋯了 dit qu’elle a manqué.'}),

  ecran('也许 : peut-être', [
    '<b>也许</b> veut dire « peut-être » : 他<b>也许</b>不来了 — <i>il ne viendra peut-être pas</i>. Il se place devant le verbe, ou en tête de phrase : <b>也许</b>他在开会.',
    '可能 dit la même chose, mais il est aussi adjectif : 很可能, 不可能, 有可能. 也许 n’est qu’adverbe : 他<b>很可能</b>不来了, jamais 很也许.',
    'Avec 吧, il fait une réponse prudente : 他会来吗？——<b>也许</b>吧 — <i>peut-être</i>.',
    'Le français place « peut-être » presque partout, même en fin de phrase. Le chinois non : 也许 vient avant le verbe, jamais après. 我们<b>也许</b>明天去.'],
    [EX('他也许不来了。', 'tā yě xǔ bù lái le', 'Il ne viendra peut-être pas.'),
     EX('也许他在开会。', 'yě xǔ tā zài kāi huì', 'Il est peut-être en réunion.'),
     EX('他会来吗？——也许吧。', 'tā huì lái ma? — yě xǔ ba', 'Il va venir ? — Peut-être.')],
    {'q': 'Quelle phrase est correcte ?', 'a': ['他很可能不来了。', '他很也许不来了。'], 'ok': 0,
     'why': '很 appelle un adjectif : 可能 l’est, 也许 non.'}),

  ecran('说不定 : ça se pourrait bien', [
    '<b>说不定</b> veut dire « ça se pourrait bien », « qui sait » : <b>说不定</b>他已经到了 — <i>ça se trouve, il est déjà arrivé</i>. C’est un mot très oral.',
    'Il se place comme 也许, en tête ou devant le verbe : 他<b>说不定</b>还在睡觉. Il penche plutôt vers le oui : on avance une hypothèse qu’on croit possible.',
    'C’est la forme potentielle de 说定 (fiche 310) : « on ne peut pas le dire avec certitude ». D’où son second emploi, en fin de phrase : 去不去还<b>说不定</b>呢 — <i>on ne sait pas encore si on y va</i>.',
    'Le 不 se lit sans ton, comme dans 看不懂 : <i>shuō bu dìng</i>. Le français dit « ça se trouve » ou « qui sait » : 别着急，<b>说不定</b>他马上就到了.'],
    [EX('说不定他已经到了。', 'shuō bu dìng tā yǐ jīng dào le', 'Ça se trouve, il est déjà arrivé.', reg='oral'),
     EX('他说不定还在睡觉。', 'tā shuō bu dìng hái zài shuì jiào', 'Il dort peut-être encore.', reg='oral'),
     EX('去不去还说不定呢。', 'qù bu qù hái shuō bu dìng ne', 'On ne sait pas encore si on y va.', reg='oral')],
    {'q': '« On ne sait pas encore si on y va » :', 'a': ['去不去还说不定呢。', '说不定去不去呢。'], 'ok': 0,
     'why': 'En fin de phrase, 说不定 dit « ce n’est pas encore sûr » ; la question 去不去 vient d’abord.'},
    reg='oral'),

  ecran('敢 : oser', [
    '<b>敢</b> veut dire « oser ». C’est un verbe modal, comme 会 ou 能 (fiche 203) : il se place devant le verbe. 我不<b>敢</b>一个人走夜路 — <i>je n’ose pas marcher seul la nuit</i>.',
    'Le chinois l’emploie bien plus que le français. Là où vous dites « j’ai peur de » ou « je n’ai pas le courage de », il dit 不敢 : 我不<b>敢</b>坐飞机 — <i>j’ai peur de prendre l’avion</i>.',
    'La question se fait avec 敢不敢 : 你<b>敢不敢</b>吃这个？ — <i>tu oses manger ça ?</i> La réponse tient en un mot : 敢, ou 不敢.',
    'Vous connaissez déjà 不敢相信 (fiche 327), <i>je n’en reviens pas</i>. Seul et sur un ton sec, 你敢！ est une menace : <i>essaie un peu, pour voir !</i>'],
    [EX('我不敢一个人走夜路。', 'wǒ bù gǎn yí ge rén zǒu yè lù', 'Je n’ose pas marcher seul la nuit.'),
     EX('我不敢坐飞机。', 'wǒ bù gǎn zuò fēi jī', 'J’ai peur de prendre l’avion.'),
     EX('你敢不敢吃这个？', 'nǐ gǎn bu gǎn chī zhè ge', 'Tu oses manger ça ?')],
    {'q': '« J’ai peur de prendre l’avion » :', 'a': ['我不敢坐飞机。', '我怕不坐飞机。'], 'ok': 0,
     'why': '不敢 + verbe : « je n’ose pas », là où le français dit « j’ai peur de ».'}),

  ecran('正好 : ça tombe bien', [
    '<b>正好</b> dit que deux choses tombent bien ensemble : 你来得<b>正好</b> — <i>tu tombes bien</i>. Vous l’avez vu seul dans 不大不小，正好 (fiche 330).',
    'Devant un verbe, il veut dire « justement », « ça tombe bien » : 我<b>正好</b>也要去超市，一起走吧 — <i>justement, je vais aussi au supermarché, allons-y ensemble</i>.',
    'Devant un nombre, il dit « pile », « tout rond » : 一共<b>正好</b>一百块 — <i>ça fait cent yuans tout rond</i>. De même : 现在<b>正好</b>八点.',
    '刚好 se dit aussi, avec le même sens. Le français change de mot à chaque fois (« tomber bien », « justement », « pile ») ; le chinois garde 正好 : 这件衣服大小<b>正好</b>.'],
    [EX('你来得正好。', 'nǐ lái de zhèng hǎo', 'Tu tombes bien.'),
     EX('我正好也要去超市，一起走吧。', 'wǒ zhèng hǎo yě yào qù chāo shì, yì qǐ zǒu ba', 'Justement, je vais aussi au supermarché, allons-y ensemble.'),
     EX('一共正好一百块。', 'yí gòng zhèng hǎo yì bǎi kuài', 'Ça fait cent yuans tout rond.')],
    {'q': '« Justement, j’y vais aussi » :', 'a': ['我正好也要去。', '我也要去正好。'], 'ok': 0,
     'why': '正好 est ici un adverbe : il se place devant le verbe.'}),

  ecran('À lire : 究竟', [
    'Dans un texte, vous lirez <b>究竟</b> là où l’on dit 到底 (fiche 327) : 这<b>究竟</b>是怎么回事？ — <i>qu’est-ce qui se passe, au juste ?</i> À l’oral : 这到底是怎么回事？',
    'Comme 到底, il presse une question ouverte : un mot interrogatif, ou une forme comme 同意不同意. Il ne va jamais avec 吗 : 你<b>究竟</b>同意不同意？, jamais 你究竟同意吗.',
    'Il se place devant le verbe, ou devant le sujet quand le sujet est lui-même le mot interrogatif : <b>究竟</b>谁说得对？ — <i>qui a raison, au fond ?</i>',
    'Retenez-le pour la lecture. En conversation, 究竟 sonne livresque ; dites 到底 : 你到底想说什么？'],
    [EX('这究竟是怎么回事？', 'zhè jiū jìng shì zěn me huí shì', 'Qu’est-ce qui se passe, au juste ?',
        note='Écrit. À l’oral : 这到底是怎么回事？'),
     EX('你究竟同意不同意？', 'nǐ jiū jìng tóng yì bu tóng yì', 'Au bout du compte, êtes-vous d’accord ou non ?',
        note='Écrit. À l’oral : 你到底同意不同意？'),
     EX('究竟谁说得对？', 'jiū jìng shéi shuō de duì', 'Qui a raison, au fond ?',
        note='Écrit. À l’oral : 到底谁说得对？')],
    {'q': '这究竟是怎么回事？ se dit, à l’oral :', 'a': ['这到底是怎么回事？', '这究竟是怎么回事吗？'], 'ok': 0,
     'why': '究竟 est écrit ; à l’oral, on presse la question avec 到底, sans 吗.'}),

  ecran('À l’oral — 没想到, 好险, 说不定, 来得正好', [
    'La surprise s’annonce par 没想到 et se confirme par 竟然 : <b>没想到</b>你<b>竟然</b>还记得！ — <i>je n’aurais jamais cru que tu t’en souviennes !</i>',
    'La frayeur passée tient en deux temps : 好险！我<b>差点儿</b>摔倒了 — <i>ouf, j’ai failli tomber !</i>',
    'Pour rassurer, 说不定 ouvre une porte : 别担心，<b>说不定</b>明天就好了 — <i>ne t’en fais pas, ça ira peut-être mieux demain</i>.',
    'Pour saisir l’occasion, 正好 : 你来得<b>正好</b>，帮我拿一下 — <i>tu tombes bien, tiens-moi ça une seconde</i>.'],
    [EX('没想到你竟然还记得！', 'méi xiǎng dào nǐ jìng rán hái jì de', 'Je n’aurais jamais cru que tu t’en souviennes !', reg='oral'),
     EX('好险！我差点儿摔倒了。', 'hǎo xiǎn! wǒ chà diǎnr shuāi dǎo le', 'Ouf, j’ai failli tomber !', reg='oral'),
     EX('别担心，说不定明天就好了。', 'bié dān xīn, shuō bu dìng míng tiān jiù hǎo le', 'Ne t’en fais pas, ça ira peut-être mieux demain.', reg='oral'),
     EX('你来得正好，帮我拿一下。', 'nǐ lái de zhèng hǎo, bāng wǒ ná yí xià', 'Tu tombes bien, tiens-moi ça une seconde.', reg='oral')],
    {'q': 'Un ami s’inquiète pour son chat qui n’est pas rentré. Vous le rassurez :', 'a': ['别担心，说不定它明天就回来了。', '别担心，它竟然明天就回来了。'], 'ok': 0,
     'why': '说不定 avance une hypothèse ; 竟然 raconte une surprise déjà arrivée.'},
    reg='oral'),
]

# ---------------------------------------------------------------------
# Tableau, piège
# ---------------------------------------------------------------------
tableau = {'cols': ['Construction', 'Exemple', 'Ce qu’elle fait'], 'rows': [
  ['竟然 + verbe', '他竟然忘了我的生日', 'Contre toute attente'],
  ['没想到 + sujet + 竟然⋯', '没想到他竟然来了', 'La surprise, annoncée'],
  ['果然 + verbe (fiche 327)', '天气预报说有雨，果然下雨了', 'Comme prévu : l’inverse de 竟然'],
  ['差点儿 + chose redoutée', '我差点儿摔倒了', 'J’ai failli tomber (je ne suis pas tombé)'],
  ['差点儿没 + chose redoutée', '我差点儿没摔倒', 'Même sens : 没 ne change rien'],
  ['差点儿就 + verbe + 了', '我差点儿就把手机丢了', 'La frayeur'],
  ['差点儿没 + chose souhaitée', '我差点儿没赶上火车', 'De justesse : je l’ai eu'],
  ['差点儿就 + chose souhaitée + 了', '我差点儿就赶上了', 'Raté d’un rien : je ne l’ai pas eu'],
  ['好险，⋯差点儿没⋯', '好险，我差点儿没考上', 'Le soulagement'],
  ['也许 + verbe', '他也许不来了', 'Peut-être'],
  ['也许 + sujet + verbe', '也许他在开会', 'Peut-être, en tête de phrase'],
  ['也许吧', '他会来吗？——也许吧。', 'Réponse prudente'],
  ['很可能 / 不可能', '他很可能不来了', '可能 est aussi adjectif ; jamais 很也许'],
  ['说不定 + phrase', '说不定他已经到了', 'Ça se pourrait bien (oral)'],
  ['⋯还说不定呢', '去不去还说不定呢', 'Ce n’est pas encore sûr'],
  ['不敢 + verbe', '我不敢坐飞机', 'Ne pas oser, avoir peur de'],
  ['敢不敢 + verbe ？', '你敢不敢吃这个？', 'La question, sans 吗'],
  ['不敢相信 (fiche 327)', '我简直不敢相信', 'Je n’en reviens pas'],
  ['verbe + 得正好', '你来得正好', 'Tomber bien'],
  ['正好 + verbe', '我正好也要去超市', 'Justement'],
  ['正好 + nombre', '一共正好一百块', 'Pile, tout rond'],
  ['究竟 + question (écrit)', '这究竟是怎么回事？', 'Au juste ; à l’oral, 到底'],
  ['究竟 + mot interrogatif sujet', '究竟谁说得对？', 'Devant le sujet interrogatif'],
]}

piege = {
  'bad': {'hz': '好险，我差点儿赶上火车。', 'py': 'hǎo xiǎn, wǒ chà diǎnr gǎn shàng huǒ chē'},
  'good': {'hz': '好险，我差点儿没赶上火车。', 'py': 'hǎo xiǎn, wǒ chà diǎnr méi gǎn shàng huǒ chē'},
  'why': 'Vous voulez dire « ouf, j’ai failli rater le train » : vous l’avez eu. En français, la négation se cache dans « rater » ; en chinois, rater se dit 没赶上, et il faut garder ce 没. Avec une chose souhaitée (赶上, 考上, 买到), 差点儿 seul dit qu’elle a manqué de peu : 差点儿赶上, c’est « presque eu », donc raté. Avec une chose redoutée (摔倒, 迟到), 没 ne change rien : 差点儿摔倒 et 差点儿没摔倒 disent tous deux que vous n’êtes pas tombé.'}
assert_py(piege['bad']['hz'], piege['bad']['py']); assert_py(piege['good']['hz'], piege['good']['py'])
lectures(piege['bad']['hz'], piege['bad']['py']); lectures(piege['good']['hz'], piege['good']['py'])
for h, p in [('我差点儿就把手机丢了', 'wǒ chà diǎnr jiù bǎ shǒu jī diū le'), ('天气预报说有雨，果然下雨了', 'tiān qì yù bào shuō yǒu yǔ, guǒ rán xià yǔ le'),
             ('我简直不敢相信', 'wǒ jiǎn zhí bù gǎn xiāng xìn'), ('这件衣服大小正好', 'zhè jiàn yī fu dà xiǎo zhèng hǎo'),
             ('现在正好八点', 'xiàn zài zhèng hǎo bā diǎn'), ('你到底想说什么', 'nǐ dào dǐ xiǎng shuō shén me'),
             ('没想到他竟然来了', 'méi xiǎng dào tā jìng rán lái le'), ('我们也许明天去', 'wǒ men yě xǔ míng tiān qù'),
             ('别着急，说不定他马上就到了', 'bié zháo jí, shuō bu dìng tā mǎ shàng jiù dào le')]:
    assert_py(h, p); lectures(h, p)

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
  B([('他', 'tā'), ('竟然', 'jìng rán'), ('忘了', 'wàng le'), ('我的生日', 'wǒ de shēng rì'), '。'], 1, 'Il a oublié mon anniversaire, figurez-vous.'),
  B([('没想到', 'méi xiǎng dào'), ('他', 'tā'), ('竟然', 'jìng rán'), ('来了', 'lái le'), '。'], 2, 'Je n’aurais jamais cru qu’il viendrait.'),
  B([('这碗面', 'zhè wǎn miàn'), ('竟然', 'jìng rán'), ('要', 'yào'), ('八十块', 'bā shí kuài'), '！'], 1, 'Ce bol de nouilles coûte quatre-vingts yuans, rendez-vous compte !'),
  B([('我', 'wǒ'), ('差点儿', 'chà diǎnr'), ('摔倒了', 'shuāi dǎo le'), '。'], 1, 'J’ai failli tomber.'),
  B([('今天早上', 'jīn tiān zǎo shang'), ('我', 'wǒ'), ('差点儿', 'chà diǎnr'), ('迟到', 'chí dào'), '。'], 2, 'Ce matin, j’ai failli être en retard.'),
  B([('我', 'wǒ'), ('差点儿', 'chà diǎnr'), ('没', 'méi'), ('赶上', 'gǎn shàng'), ('火车', 'huǒ chē'), '。'], 1, 'J’ai bien failli rater le train.'),
  B([('真可惜', 'zhēn kě xī'), '，', ('我', 'wǒ'), ('差点儿', 'chà diǎnr'), ('就', 'jiù'), ('赢了', 'yíng le'), '。'], 3, 'Dommage, j’ai failli gagner.'),
  B([('他', 'tā'), ('也许', 'yě xǔ'), ('不来了', 'bù lái le'), '。'], 1, 'Il ne viendra peut-être pas.'),
  B([('也许', 'yě xǔ'), ('他', 'tā'), ('在', 'zài'), ('开会', 'kāi huì'), '。'], 0, 'Il est peut-être en réunion.'),
  B([('他', 'tā'), ('很', 'hěn'), ('可能', 'kě néng'), ('不来了', 'bù lái le'), '。'], 2, 'Il est fort possible qu’il ne vienne pas.'),
  B([('说不定', 'shuō bu dìng'), ('他', 'tā'), ('已经', 'yǐ jīng'), ('到了', 'dào le'), '。'], 0, 'Ça se trouve, il est déjà arrivé.', reg='oral'),
  B([('去不去', 'qù bu qù'), ('还', 'hái'), ('说不定', 'shuō bu dìng'), ('呢', 'ne'), '。'], 2, 'On ne sait pas encore si on y va.', reg='oral'),
  B([('别担心', 'bié dān xīn'), '，', ('说不定', 'shuō bu dìng'), ('明天', 'míng tiān'), ('就好了', 'jiù hǎo le'), '。'], 2, 'Ne t’en fais pas, ça ira peut-être mieux demain.', reg='oral'),
  B([('我', 'wǒ'), ('不敢', 'bù gǎn'), ('一个人', 'yí ge rén'), ('走夜路', 'zǒu yè lù'), '。'], 1, 'Je n’ose pas marcher seul la nuit.'),
  B([('你', 'nǐ'), ('敢不敢', 'gǎn bu gǎn'), ('吃', 'chī'), ('这个', 'zhè ge'), '？'], 1, 'Tu oses manger ça ?', reg='oral'),
  B([('你', 'nǐ'), ('来得', 'lái de'), ('正好', 'zhèng hǎo'), '。'], 2, 'Tu tombes bien.'),
  B([('我', 'wǒ'), ('正好', 'zhèng hǎo'), ('也要', 'yě yào'), ('去超市', 'qù chāo shì'), '，', ('一起', 'yì qǐ'), ('走吧', 'zǒu ba'), '。'], 1, 'Justement, je vais aussi au supermarché, allons-y ensemble.'),
  B([('一共', 'yí gòng'), ('正好', 'zhèng hǎo'), ('一百块', 'yì bǎi kuài'), '。'], 1, 'Ça fait cent yuans tout rond.'),
]
leurres = ['为了', '一边', '把', '往', '关于', '而是', '离', '被', '比', '除了', '向', '给']
equiv = [['也许', '说不定'], ['到底', '究竟'], ['正好', '刚好']]

# ---------------------------------------------------------------------
# Gabarits
# ---------------------------------------------------------------------
gabarits = []

# 1. Écran 1 — (真)没想到，sujet + 竟然 + fait accompli
gabarits.append(gab(
  [S('x'), P('，'), S('s'), T('竟然', 'jìng rán'), S('v'), P('。')],
  '…, … contre toute attente.',
  {'x': liste(('没想到', 'méi xiǎng dào', 'je n’aurais pas cru'), ('真没想到', 'zhēn méi xiǎng dào', 'qui l’eût cru')),
   's': liste(('他', 'tā', 'il'), ('她', 'tā', 'elle'), ('我同事', 'wǒ tóng shì', 'mon collègue')),
   'v': liste(('忘了我的生日', 'wàng le wǒ de shēng rì', 'a oublié mon anniversaire'), ('辞职了', 'cí zhí le', 'a démissionné'),
              ('结婚了', 'jié hūn le', 's’est marié'), ('考了第一名', 'kǎo le dì yī míng', 'a été premier à l’examen'),
              ('还记得我', 'hái jì de wǒ', 'se souvient encore de moi'), ('学会了做饭', 'xué huì le zuò fàn', 'a appris à cuisiner'),
              ('一句话也没说', 'yí jù huà yě méi shuō', 'n’a pas dit un mot'), ('不认识我了', 'bú rèn shi wǒ le', 'ne me reconnaît plus'),
              ('把钱都花完了', 'bǎ qián dōu huā wán le', 'a dépensé tout l’argent'), ('搬到上海去了', 'bān dào Shàng hǎi qù le', 's’est installé à Shanghai'),
              ('一天就看完了这本书', 'yì tiān jiù kàn wán le zhè běn shū', 'a lu ce livre en un jour'), ('同意了', 'tóng yì le', 'a accepté'))},
  [], ['x', 's', 'v']))

# 2. Écran 1 — 哇 / 没想到，X 竟然 + qualité ou prix ! (oral, nourriture)
gabarits.append(gab(
  [S('x'), P('，'), S('n'), T('竟然', 'jìng rán'), S('a'), P('！')],
  '…, … — qui l’eût cru !',
  {'x': liste(('哇', 'wā', 'waouh'), ('没想到', 'méi xiǎng dào', 'je n’aurais pas cru')),
   'n': col(('这家小饭馆', 'zhè jiā xiǎo fàn guǎn', 'ce petit restaurant'), ('这碗面', 'zhè wǎn miàn', 'ce bol de nouilles'),
            ('这个菜', 'zhè ge cài', 'ce plat'), ('这么小的蛋糕', 'zhè me xiǎo de dàn gāo', 'un gâteau si petit'),
            ('他做的饭', 'tā zuò de fàn', 'sa cuisine'), ('这家店的咖啡', 'zhè jiā diàn de kā fēi', 'le café de cette boutique'),
            ('这个西瓜', 'zhè ge xī guā', 'cette pastèque'), ('这杯茶', 'zhè bēi chá', 'ce thé'),
            ('这么多菜', 'zhè me duō cài', 'tant de plats'), ('这么大的包子', 'zhè me dà de bāo zi', 'une brioche si grosse'),
            ('我儿子', 'wǒ ér zi', 'mon fils'), ('这瓶酒', 'zhè píng jiǔ', 'cette bouteille')),
   'a': col(('这么好吃', 'zhè me hǎo chī', 'est si bon'), ('要八十块', 'yào bā shí kuài', 'coûte quatre-vingts yuans'),
            ('这么辣', 'zhè me là', 'est si pimenté'), ('要两百块', 'yào liǎng bǎi kuài', 'coûte deux cents yuans'),
            ('这么好吃', 'zhè me hǎo chī', 'est si bonne'), ('这么便宜', 'zhè me pián yi', 'est si bon marché'),
            ('这么甜', 'zhè me tián', 'est si sucrée'), ('一点儿也不苦', 'yì diǎnr yě bù kǔ', 'n’est pas amer du tout'),
            ('只要一百块', 'zhǐ yào yì bǎi kuài', 'ne coûtent que cent yuans'), ('只要两块钱', 'zhǐ yào liǎng kuài qián', 'ne coûte que deux yuans'),
            ('吃了五碗饭', 'chī le wǔ wǎn fàn', 'a mangé cinq bols de riz'), ('要三千块', 'yào sān qiān kuài', 'coûte trois mille yuans'))},
  [['n', 'a']], ['x'], reg='oral'))

# 3. Écran 2 — sujet + moment + 差点儿 + chose redoutée
gabarits.append(gab(
  [S('s'), S('x'), T('差点儿', 'chà diǎnr'), S('v'), P('。')],
  '… … a failli ….',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('我妹妹', 'wǒ mèi mei', 'ma petite sœur')),
   'x': liste(('今天', 'jīn tiān', 'aujourd’hui'), ('昨天', 'zuó tiān', 'hier')),
   'v': liste(('摔倒了', 'shuāi dǎo le', 'tomber'), ('迟到了', 'chí dào le', 'être en retard'),
              ('坐错车', 'zuò cuò chē', 'se tromper de bus'), ('忘了带钥匙', 'wàng le dài yào shi', 'oublier ses clés'),
              ('把手机丢了', 'bǎ shǒu jī diū le', 'perdre son téléphone'), ('睡着了', 'shuì zháo le', 's’endormir'),
              ('走错路', 'zǒu cuò lù', 'se tromper de chemin'), ('错过了飞机', 'cuò guò le fēi jī', 'rater l’avion'),
              ('被车撞了', 'bèi chē zhuàng le', 'se faire renverser'), ('把汤洒了', 'bǎ tāng sǎ le', 'renverser la soupe'),
              ('被狗咬了', 'bèi gǒu yǎo le', 'se faire mordre par un chien'), ('把饭做糊了', 'bǎ fàn zuò hú le', 'faire brûler le repas'))},
  [], ['s', 'x', 'v']))

# 4. Écran 3 — 好险，我差点儿没 + chose souhaitée (oral, soulagement)
gabarits.append(gab(
  [S('x'), P('，'), T('我', 'wǒ'), T('差点儿没', 'chà diǎnr méi'), S('v'), P('。')],
  '…, j’ai bien failli ne pas … (mais si).',
  {'x': liste(('好险', 'hǎo xiǎn', 'ouf'), ('太险了', 'tài xiǎn le', 'c’était moins une')),
   'v': liste(('赶上火车', 'gǎn shàng huǒ chē', 'avoir le train'), ('赶上飞机', 'gǎn shàng fēi jī', 'avoir l’avion'),
              ('买到票', 'mǎi dào piào', 'avoir un billet'), ('考上大学', 'kǎo shàng dà xué', 'être reçu à l’université'),
              ('找到钥匙', 'zhǎo dào yào shi', 'retrouver mes clés'), ('找到你家', 'zhǎo dào nǐ jiā', 'trouver ta maison'),
              ('赶上最后一班车', 'gǎn shàng zuì hòu yì bān chē', 'avoir le dernier bus'), ('通过考试', 'tōng guò kǎo shì', 'réussir l’examen'),
              ('拿到签证', 'ná dào qiān zhèng', 'obtenir le visa'), ('订到房间', 'dìng dào fáng jiān', 'réserver une chambre'),
              ('听见闹钟', 'tīng jiàn nào zhōng', 'entendre le réveil'), ('吃上饭', 'chī shàng fàn', 'avoir à manger'))},
  [], ['x', 'v'], reg='oral'))

# 5. Écran 3 — 真可惜，sujet + 差点儿就 + chose souhaitée + 了 (regret)
gabarits.append(gab(
  [S('x'), P('，'), S('s'), T('差点儿就', 'chà diǎnr jiù'), S('v'), P('。')],
  '…, … a manqué de peu de ….',
  {'x': liste(('真可惜', 'zhēn kě xī', 'dommage'), ('太可惜了', 'tài kě xī le', 'quel dommage')),
   's': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('她', 'tā', 'elle')),
   'v': liste(('赢了', 'yíng le', 'gagner'), ('赶上了', 'gǎn shàng le', 'l’avoir'),
              ('买到了', 'mǎi dào le', 'l’acheter'), ('考上了', 'kǎo shàng le', 'être reçu'),
              ('及格了', 'jí gé le', 'avoir la moyenne'), ('猜对了', 'cāi duì le', 'deviner juste'),
              ('中奖了', 'zhòng jiǎng le', 'gagner un prix'), ('拿到冠军了', 'ná dào guàn jūn le', 'être champion'),
              ('找到了', 'zhǎo dào le', 'le trouver'), ('修好了', 'xiū hǎo le', 'le réparer'),
              ('跑完了', 'pǎo wán le', 'finir la course'), ('做完了', 'zuò wán le', 'finir'))},
  [], ['x', 's', 'v']))

# 6. Écran 4 — indice，也许 / 可能 + hypothèse
gabarits.append(gab(
  [S('c'), P('，'), S('a'), S('g'), P('。')],
  '…, peut-être que ….',
  {'a': liste(('也许', 'yě xǔ', 'peut-être'), ('可能', 'kě néng', 'peut-être')),
   'c': col(('他没接电话', 'tā méi jiē diàn huà', 'il ne répond pas'), ('她今天没来上班', 'tā jīn tiān méi lái shàng bān', 'elle n’est pas venue travailler'),
            ('门开着', 'mén kāi zhe', 'la porte est ouverte'), ('他还没回消息', 'tā hái méi huí xiāo xi', 'il n’a pas encore répondu'),
            ('地是湿的', 'dì shì shī de', 'le sol est mouillé'), ('灯不亮了', 'dēng bú liàng le', 'la lumière s’est éteinte'),
            ('她看起来很累', 'tā kàn qǐ lái hěn lèi', 'elle a l’air fatiguée'), ('这家店没开门', 'zhè jiā diàn méi kāi mén', 'cette boutique est fermée'),
            ('菜还没上', 'cài hái méi shàng', 'les plats ne sont pas encore servis'), ('汤有点儿咸', 'tāng yǒu diǎnr xián', 'la soupe est un peu salée'),
            ('孩子一直哭', 'hái zi yì zhí kū', 'l’enfant pleure sans arrêt'), ('他今天特别高兴', 'tā jīn tiān tè bié gāo xìng', 'il est très content aujourd’hui')),
   'g': col(('在开会', 'zài kāi huì', 'il est en réunion'), ('生病了', 'shēng bìng le', 'elle est malade'),
            ('有人在家', 'yǒu rén zài jiā', 'il y a quelqu’un'), ('在睡觉', 'zài shuì jiào', 'il dort'),
            ('刚下过雨', 'gāng xià guo yǔ', 'il vient de pleuvoir'), ('停电了', 'tíng diàn le', 'il y a une coupure'),
            ('昨天没睡好', 'zuó tiān méi shuì hǎo', 'elle a mal dormi'), ('今天休息', 'jīn tiān xiū xi', 'elle est fermée aujourd’hui'),
            ('厨房太忙了', 'chú fáng tài máng le', 'la cuisine est débordée'), ('盐放多了', 'yán fàng duō le', 'on a mis trop de sel'),
            ('饿了', 'è le', 'il a faim'), ('有什么好消息', 'yǒu shén me hǎo xiāo xi', 'il a une bonne nouvelle'))},
  [['c', 'g']], ['a']))

# 7. Écran 5 — 别着急 / 别担心，说不定 + hypothèse (oral)
gabarits.append(gab(
  [S('x'), P('，'), T('说不定', 'shuō bu dìng'), S('e'), P('。')],
  '…, ça se trouve ….',
  {'x': liste(('别着急', 'bié zháo jí', 'pas de panique'), ('别担心', 'bié dān xīn', 'ne t’en fais pas')),
   'e': liste(('他马上就到了', 'tā mǎ shàng jiù dào le', 'il arrive dans un instant'), ('明天就好了', 'míng tiān jiù hǎo le', 'ça ira mieux demain'),
              ('她已经在路上了', 'tā yǐ jīng zài lù shang le', 'elle est déjà en route'), ('钥匙在你包里', 'yào shi zài nǐ bāo lǐ', 'les clés sont dans ton sac'),
              ('车一会儿就来了', 'chē yí huìr jiù lái le', 'le bus arrive bientôt'), ('他只是忘了', 'tā zhǐ shì wàng le', 'il a juste oublié'),
              ('你考得不错', 'nǐ kǎo de bú cuò', 'tu as bien réussi'), ('他们会同意的', 'tā men huì tóng yì de', 'ils vont accepter'),
              ('还有票', 'hái yǒu piào', 'il reste des billets'), ('手机在车上', 'shǒu jī zài chē shang', 'le téléphone est dans la voiture'),
              ('雨马上就停了', 'yǔ mǎ shàng jiù tíng le', 'la pluie va s’arrêter'), ('是好事', 'shì hǎo shì', 'c’est une bonne chose'))},
  [], ['x', 'e'], reg='oral'))

# 8. Écran 5 — moment + question + 还说不定呢 (oral)
gabarits.append(gab(
  [S('t'), S('q'), T('还说不定呢', 'hái shuō bu dìng ne'), P('。')],
  '… on ne sait pas encore ….',
  {'t': liste(('明天', 'míng tiān', 'demain'), ('这个周末', 'zhè ge zhōu mò', 'ce week-end'), ('下个星期', 'xià ge xīng qī', 'la semaine prochaine')),
   'q': liste(('我们去不去', 'wǒ men qù bu qù', 'si on y va'), ('他来不来', 'tā lái bu lái', 's’il vient'),
              ('下不下雨', 'xià bu xià yǔ', 's’il pleuvra'), ('我加不加班', 'wǒ jiā bu jiā bān', 'si je fais des heures sup'),
              ('谁去', 'shéi qù', 'qui ira'), ('我们怎么去', 'wǒ men zěn me qù', 'comment on y va'),
              ('我们在哪儿见面', 'wǒ men zài nǎr jiàn miàn', 'où on se retrouve'), ('他有没有时间', 'tā yǒu méi yǒu shí jiān', 's’il aura le temps'),
              ('我能不能去', 'wǒ néng bu néng qù', 'si je pourrai y aller'), ('我们住哪儿', 'wǒ men zhù nǎr', 'où on dormira'),
              ('天气好不好', 'tiān qì hǎo bu hǎo', 's’il fera beau'), ('饭馆有没有位子', 'fàn guǎn yǒu méi yǒu wèi zi', 's’il y aura de la place au restaurant'))},
  [], ['t', 'q'], reg='oral'))

# 9. Écran 6 — sujet + 不敢 + verbe
gabarits.append(gab(
  [S('s'), T('不敢', 'bù gǎn'), S('v'), P('。')],
  '… n’ose pas ….',
  {'s': liste(('我', 'wǒ', 'je'), ('我女儿', 'wǒ nǚ ér', 'ma fille'), ('他', 'tā', 'il')),
   'v': liste(('一个人走夜路', 'yí ge rén zǒu yè lù', 'marcher seul la nuit'), ('坐飞机', 'zuò fēi jī', 'prendre l’avion'),
              ('吃辣的', 'chī là de', 'manger pimenté'), ('看恐怖片', 'kàn kǒng bù piàn', 'regarder des films d’horreur'),
              ('下水', 'xià shuǐ', 'aller dans l’eau'), ('开车', 'kāi chē', 'conduire'),
              ('坐过山车', 'zuò guò shān chē', 'faire les montagnes russes'), ('问老师问题', 'wèn lǎo shī wèn tí', 'poser des questions au professeur'),
              ('上台唱歌', 'shàng tái chàng gē', 'chanter sur scène'), ('摸那只狗', 'mō nà zhī gǒu', 'caresser ce chien'),
              ('告诉爸爸', 'gào su bà ba', 'le dire à papa'), ('一个人在家', 'yí ge rén zài jiā', 'rester seul à la maison'))},
  [], ['s', 'v']))

# 10. Écran 6 — 你(们)敢不敢 + verbe？ (oral)
gabarits.append(gab(
  [S('s'), T('敢不敢', 'gǎn bu gǎn'), S('v'), P('？')],
  '… ose … ?',
  {'s': liste(('你', 'nǐ', 'tu'), ('你们', 'nǐ men', 'vous')),
   'v': liste(('吃这个', 'chī zhè ge', 'manger ça'), ('进去看看', 'jìn qù kàn kan', 'entrer voir'),
              ('跟他说', 'gēn tā shuō', 'le lui dire'), ('坐过山车', 'zuò guò shān chē', 'faire les montagnes russes'),
              ('摸一下', 'mō yí xià', 'toucher'), ('唱一首歌', 'chàng yì shǒu gē', 'chanter une chanson'),
              ('尝尝这个辣椒', 'cháng chang zhè ge là jiāo', 'goûter ce piment'), ('晚上去那儿', 'wǎn shang qù nàr', 'y aller le soir'),
              ('告诉老师', 'gào su lǎo shī', 'le dire au professeur'), ('跟我比一比', 'gēn wǒ bǐ yi bǐ', 'te mesurer à moi'),
              ('给她打电话', 'gěi tā dǎ diàn huà', 'l’appeler'), ('上台跳舞', 'shàng tái tiào wǔ', 'danser sur scène'))},
  [], ['s', 'v'], reg='oral'))

# 11. Écran 7 — 你去 X？我正好也要 Y，fin
gabarits.append(gab(
  [S('q'), P('？'), T('我', 'wǒ'), T('正好', 'zhèng hǎo'), T('也要', 'yě yào'), S('v'), P('，'), S('f'), P('。')],
  '… ? Justement, moi aussi je dois …, ….',
  {'q': col(('你去超市', 'nǐ qù chāo shì', 'tu vas au supermarché'), ('你去邮局', 'nǐ qù yóu jú', 'tu vas à la poste'),
            ('你去银行', 'nǐ qù yín háng', 'tu vas à la banque'), ('你去图书馆', 'nǐ qù tú shū guǎn', 'tu vas à la bibliothèque'),
            ('你去吃午饭', 'nǐ qù chī wǔ fàn', 'tu vas déjeuner'), ('你去药店', 'nǐ qù yào diàn', 'tu vas à la pharmacie'),
            ('你去车站', 'nǐ qù chē zhàn', 'tu vas à la gare'), ('你去医院', 'nǐ qù yī yuàn', 'tu vas à l’hôpital'),
            ('你去健身房', 'nǐ qù jiàn shēn fáng', 'tu vas à la salle de sport'), ('你去咖啡馆', 'nǐ qù kā fēi guǎn', 'tu vas au café'),
            ('你去书店', 'nǐ qù shū diàn', 'tu vas à la librairie'), ('你去学校', 'nǐ qù xué xiào', 'tu vas à l’école')),
   'v': col(('买点儿东西', 'mǎi diǎnr dōng xi', 'faire quelques courses'), ('寄个包裹', 'jì ge bāo guǒ', 'envoyer un colis'),
            ('取钱', 'qǔ qián', 'retirer de l’argent'), ('还书', 'huán shū', 'rendre des livres'),
            ('吃饭', 'chī fàn', 'manger'), ('买药', 'mǎi yào', 'acheter des médicaments'),
            ('接人', 'jiē rén', 'aller chercher quelqu’un'), ('看医生', 'kàn yī shēng', 'voir le médecin'),
            ('锻炼', 'duàn liàn', 'faire du sport'), ('喝咖啡', 'hē kā fēi', 'boire un café'),
            ('买本书', 'mǎi běn shū', 'acheter un livre'), ('找老师', 'zhǎo lǎo shī', 'voir un professeur')),
   'f': liste(('一起去吧', 'yì qǐ qù ba', 'allons-y ensemble'), ('我们一起走吧', 'wǒ men yì qǐ zǒu ba', 'faisons la route ensemble'),
              ('等我一下', 'děng wǒ yí xià', 'attends-moi une seconde'))},
  [['q', 'v']], ['f']))

# 12. Écran 7 et 9 — (你)来得正好，… (oral)
gabarits.append(gab(
  [S('x'), P('，'), S('v'), P('。')],
  'Tu tombes bien, ….',
  {'x': liste(('你来得正好', 'nǐ lái de zhèng hǎo', 'tu tombes bien'), ('来得正好', 'lái de zhèng hǎo', 'tu tombes bien')),
   'v': liste(('帮我拿一下', 'bāng wǒ ná yí xià', 'tiens-moi ça une seconde'), ('饭刚做好', 'fàn gāng zuò hǎo', 'le repas vient d’être prêt'),
              ('我们正要出门', 'wǒ men zhèng yào chū mén', 'on allait sortir'), ('我有事问你', 'wǒ yǒu shì wèn nǐ', 'j’ai une question à te poser'),
              ('快来尝尝', 'kuài lái cháng chang', 'viens vite goûter'), ('我正想给你打电话', 'wǒ zhèng xiǎng gěi nǐ dǎ diàn huà', 'je voulais justement t’appeler'),
              ('帮我看看这个', 'bāng wǒ kàn kan zhè ge', 'jette un œil à ça'), ('菜刚上', 'cài gāng shàng', 'les plats viennent d’arriver'),
              ('我们还缺一个人', 'wǒ men hái quē yí ge rén', 'il nous manque une personne'), ('我的电脑又坏了', 'wǒ de diàn nǎo yòu huài le', 'mon ordinateur a encore planté'),
              ('我们在说你呢', 'wǒ men zài shuō nǐ ne', 'on parlait de toi'), ('蛋糕还热着呢', 'dàn gāo hái rè zhe ne', 'le gâteau est encore chaud'))},
  [], ['x', 'v'], reg='oral'))

# ---------------------------------------------------------------------
# Transformations (9), 改错 (8), réemplois (4)
# ---------------------------------------------------------------------
def TR(consigne, de, vers, fr, reg=None):
    d = {'consigne': consigne, 'de': EX(*de), 'vers': {'seg': seg(*vers), 'fr': fr}}
    if reg:
        d['reg'] = reg
    return d

transfo = [
  TR('Dites que vous ne vous y attendiez pas, avec 竟然', ('他忘了我的生日。', 'tā wàng le wǒ de shēng rì', 'Il a oublié mon anniversaire.'),
     [('他', 'tā'), ('竟然', 'jìng rán'), ('忘了', 'wàng le'), ('我的生日', 'wǒ de shēng rì'), '。'], 'Il a oublié mon anniversaire, figurez-vous.'),
  TR('Vous l’avez eu de justesse : dites-le avec 差点儿没', ('我赶上火车了，不过时间很紧。', 'wǒ gǎn shàng huǒ chē le, bú guò shí jiān hěn jǐn', 'J’ai eu le train, mais c’était juste.'),
     [('我', 'wǒ'), ('差点儿', 'chà diǎnr'), ('没', 'méi'), ('赶上', 'gǎn shàng'), ('火车', 'huǒ chē'), '。'], 'J’ai bien failli rater le train.'),
  TR('Dites-le en une phrase, avec 差点儿', ('我没摔倒，可是很危险。', 'wǒ méi shuāi dǎo, kě shì hěn wēi xiǎn', 'Je ne suis pas tombé, mais c’était dangereux.'),
     [('我', 'wǒ'), ('差点儿', 'chà diǎnr'), ('摔倒了', 'shuāi dǎo le'), '。'], 'J’ai failli tomber.'),
  TR('Dites votre regret, avec 差点儿就⋯了', ('我没赢，只差一点儿。', 'wǒ méi yíng, zhǐ chà yì diǎnr', 'Je n’ai pas gagné, il s’en est fallu d’un rien.'),
     [('真可惜', 'zhēn kě xī'), '，', ('我', 'wǒ'), ('差点儿', 'chà diǎnr'), ('就', 'jiù'), ('赢了', 'yíng le'), '。'], 'Dommage, j’ai failli gagner.'),
  TR('Remplacez 可能 par 也许', ('他可能不来了。', 'tā kě néng bù lái le', 'Il ne viendra peut-être pas.'),
     [('他', 'tā'), ('也许', 'yě xǔ'), ('不来了', 'bù lái le'), '。'], 'Il ne viendra peut-être pas.'),
  TR('Dites-le comme on le dit entre amis, avec 说不定', ('也许他已经到了。', 'yě xǔ tā yǐ jīng dào le', 'Il est peut-être déjà arrivé.'),
     [('说不定', 'shuō bu dìng'), ('他', 'tā'), ('已经', 'yǐ jīng'), ('到了', 'dào le'), '。'], 'Ça se trouve, il est déjà arrivé.', reg='oral'),
  TR('Posez la question avec 敢不敢', ('你敢吃这个吗？', 'nǐ gǎn chī zhè ge ma', 'Tu oses manger ça ?'),
     [('你', 'nǐ'), ('敢不敢', 'gǎn bu gǎn'), ('吃', 'chī'), ('这个', 'zhè ge'), '？'], 'Tu oses manger ça ?', reg='oral'),
  TR('Dites que ça tombe bien, avec 正好', ('我也要去超市，一起走吧。', 'wǒ yě yào qù chāo shì, yì qǐ zǒu ba', 'Je vais aussi au supermarché, allons-y ensemble.'),
     [('我', 'wǒ'), ('正好', 'zhèng hǎo'), ('也要', 'yě yào'), ('去超市', 'qù chāo shì'), '，', ('一起', 'yì qǐ'), ('走吧', 'zǒu ba'), '。'], 'Justement, je vais aussi au supermarché, allons-y ensemble.'),
  TR('Dites-le à l’oral, à la place de 究竟', ('这究竟是怎么回事？', 'zhè jiū jìng shì zěn me huí shì', 'Qu’est-ce qui se passe, au juste ?'),
     [('这', 'zhè'), ('到底', 'dào dǐ'), ('是', 'shì'), ('怎么回事', 'zěn me huí shì'), '？'], 'Qu’est-ce qui se passe, au juste ?'),
]

def FX(toks, bad, bon, why):
    s = seg(*toks)
    assert s[bad]['p']
    return {'seg': s, 'bad': bad, 'bon': bon, 'why': why}

fixes = [
  FX([('好险', 'hǎo xiǎn'), '，', ('我', 'wǒ'), ('差点儿', 'chà diǎnr'), ('赶上', 'gǎn shàng'), ('火车', 'huǒ chē'), '。'], 3, '好险，我差点儿没赶上火车。',
     'Vous avez eu le train de justesse : avec une chose souhaitée, gardez 没, 差点儿没赶上.'),
  FX([('他', 'tā'), ('很', 'hěn'), ('也许', 'yě xǔ'), ('不来了', 'bù lái le'), '。'], 2, '他很可能不来了。',
     '也许 n’est qu’adverbe : il ne prend pas 很. Avec 很, dites 可能.'),
  FX([('你', 'nǐ'), ('敢不敢', 'gǎn bu gǎn'), ('吃这个', 'chī zhè ge'), ('吗', 'ma'), '？'], 3, '你敢不敢吃这个？',
     '敢不敢 pose déjà la question : pas de 吗.'),
  FX([('你', 'nǐ'), ('究竟', 'jiū jìng'), ('去', 'qù'), ('吗', 'ma'), '？'], 3, '你究竟去不去？',
     'Comme 到底, 究竟 ne va pas avec 吗 : il presse une question 去不去.'),
  FX([('我们', 'wǒ men'), ('去', 'qù'), ('也许', 'yě xǔ'), '。'], 2, '我们也许去。',
     '« Peut-être » peut finir une phrase française ; 也许 se place toujours avant le verbe.'),
  FX([('我', 'wǒ'), ('也要去', 'yě yào qù'), ('超市', 'chāo shì'), ('正好', 'zhèng hǎo'), '。'], 3, '我正好也要去超市。',
     'Au sens de « justement », 正好 est adverbe : il précède le verbe.'),
  FX([('今天早上', 'jīn tiān zǎo shang'), ('我', 'wǒ'), ('迟到', 'chí dào'), ('差点儿', 'chà diǎnr'), '。'], 3, '今天早上我差点儿迟到。',
     '差点儿 se place devant le verbe, comme un adverbe.'),
  FX([('天气预报', 'tiān qì yù bào'), ('说', 'shuō'), ('有雨', 'yǒu yǔ'), '，', ('竟然', 'jìng rán'), ('下雨了', 'xià yǔ le'), '。'], 4, '天气预报说有雨，果然下雨了。',
     'La pluie était annoncée : ce n’est pas une surprise. 竟然 dit l’inattendu ; 果然, ce qu’on attendait.'),
]

reemploi = [
  {'q': 'Un ami que vous n’avez pas vu depuis dix ans se souvient encore de votre prénom. Dites votre surprise.',
   'verif': [{'type': 'contient', 'v': '竟然', 'msg': 'La surprise : 竟然 devant le verbe.'},
             {'type': 'contient', 'v': '记得', 'msg': 'Se souvenir : 记得.'}],
   'modeles': [EX('没想到你竟然还记得我的名字！', 'méi xiǎng dào nǐ jìng rán hái jì de wǒ de míng zi', 'Je n’aurais jamais cru que tu te souviennes de mon prénom !', reg='oral'),
               EX('你竟然还记得我！', 'nǐ jìng rán hái jì de wǒ', 'Tu te souviens encore de moi, incroyable !', reg='oral')],
   'criteres': ['竟然 après le sujet, devant le verbe', '没想到 pour annoncer la surprise', '还 : encore, après tout ce temps']},
  {'q': 'Ce matin, vous avez eu votre avion de justesse. Racontez-le à un collègue.',
   'verif': [{'type': 'contient', 'v': '差点儿没', 'msg': 'De justesse : 差点儿没 + chose souhaitée.'},
             {'type': 'contient', 'v': '赶上', 'msg': 'Avoir l’avion : 赶上.'}],
   'modeles': [EX('好险，我今天早上差点儿没赶上飞机。', 'hǎo xiǎn, wǒ jīn tiān zǎo shang chà diǎnr méi gǎn shàng fēi jī', 'Ouf, ce matin, j’ai bien failli rater l’avion.', reg='oral'),
               EX('我差点儿没赶上飞机，太险了！', 'wǒ chà diǎnr méi gǎn shàng fēi jī, tài xiǎn le', 'J’ai failli rater l’avion, c’était moins une !', reg='oral')],
   'criteres': ['差点儿没 : vous l’avez eu', 'Pas de 差点儿就⋯了, qui dirait que vous l’avez raté', '好险 ou 太险了 pour le soulagement']},
  {'q': 'Une amie attend un collègue en retard et s’inquiète. Rassurez-la par une hypothèse.',
   'verif': [{'type': 'contient', 'v': '说不定', 'msg': 'L’hypothèse, à l’oral : 说不定.'},
             {'type': 'contient', 'v': '别', 'msg': 'Rassurer : 别着急 ou 别担心.'}],
   'modeles': [EX('别担心，说不定他马上就到了。', 'bié dān xīn, shuō bu dìng tā mǎ shàng jiù dào le', 'Ne t’en fais pas, ça se trouve, il arrive dans un instant.', reg='oral'),
               EX('别着急，他说不定已经在路上了。', 'bié zháo jí, tā shuō bu dìng yǐ jīng zài lù shang le', 'Pas de panique, il est peut-être déjà en route.', reg='oral')],
   'criteres': ['说不定 en tête ou devant le verbe', '别着急 ou 别担心 pour commencer', '就⋯了 ou 已经 pour l’hypothèse']},
  {'q': 'Un ami vous propose d’aller voir un film d’horreur. Dites que vous n’osez pas.',
   'verif': [{'type': 'contient', 'v': '不敢', 'msg': 'Ne pas oser : 不敢 + verbe.'},
             {'type': 'contient', 'v': '恐怖片', 'msg': 'Un film d’horreur : 恐怖片.'}],
   'modeles': [EX('我不敢看恐怖片。', 'wǒ bù gǎn kàn kǒng bù piàn', 'Je n’ose pas regarder les films d’horreur.'),
               EX('不行，我不敢看恐怖片。', 'bù xíng, wǒ bù gǎn kàn kǒng bù piàn', 'Non, je n’ose pas regarder les films d’horreur.', reg='oral')],
   'criteres': ['不敢 devant le verbe', 'Le verbe 看 après 不敢', 'Pas de « j’ai peur de » traduit mot à mot']},
]

fiche = {
  'id': 'g407', 'hsk': 4, 'fam': 'phrase', 'th': ['avis', 'quotidien'],
  'title': 'L’attitude, suite : 竟然, 差点儿, 也许, 说不定, 敢, 正好, 究竟',
  'resume': 'Dire sa surprise devant l’inattendu (他竟然来了) ; dire qu’une chose a failli arriver, et pourquoi 差点儿摔倒 et 差点儿没赶上 ne se lisent pas pareil ; avancer une hypothèse (也许, 说不定) ; oser ou ne pas oser (不敢, 你敢不敢？) ; tomber bien (正好) ; lire 究竟, le 到底 de l’écrit.',
  'hsk3': [],
  'equiv': equiv,
  'steps': steps, 'tableau': tableau, 'piege': piege,
  'voir': ['g203', 'g310', 'g327', 'g330'],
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
    print('g407 — %d écrans, %d gabarits, %d phrases engendrées' % (len(steps), len(gabarits), tot))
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
