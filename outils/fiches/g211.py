# -*- coding: utf-8 -*-
"""g211 — Ajouter une remarque : 也, 还, 但是, 所以 (HSK 2).
Ouverte avec l’atelier « Ajouter une remarque » de la leçon 2 (decrire-2).
也 (remarque du même ordre, 不…也不…, « moi aussi »), 还 (en plus), 但是 (la
réserve), 所以 (la conséquence), enchaîner trois remarques ; à l’oral,
人挺好的，就是有点儿…. Renvois : g206 (place de 也, 都, 还, 再), g209 (因为…所以),
g302 (verbe + 得). 可是 en reconnaissance seulement.
Usage : python3 outils/fiches/g211.py [--banque] [--tout] [--poser]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gram_lib import *

steps = [
  ecran('也 : une remarque du même ordre', [
    'Pour décrire quelqu’un, on enchaîne les remarques. <b>也</b> en ajoute une qui va dans le même sens : 她很高，<b>也</b>很瘦 — <i>elle est grande, et mince aussi</i>.',
    'En français, « aussi » se promène : « elle aussi », « aussi mince », « et aussi ». En chinois, <b>也</b> n’a qu’une place : devant le verbe ou l’adjectif, après le sujet.',
    'Quand le sujet ne change pas, on ne le répète pas : 她很高，也很瘦. Une virgule suffit, sans 和 : <b>和</b> relie des noms, pas des remarques.',
    'Avec 得, 也 reste devant le verbe : 他说得很快，<b>也</b>写得很快 — <i>il parle vite et il écrit vite aussi</i>.'],
    [EX('她很高，也很瘦。', 'tā hěn gāo, yě hěn shòu', 'Elle est grande, et mince aussi.'),
     EX('他会唱歌，也会跳舞。', 'tā huì chàng gē, yě huì tiào wǔ', 'Il sait chanter, et danser aussi.'),
     EX('他说得很快，也写得很快。', 'tā shuō de hěn kuài, yě xiě de hěn kuài', 'Il parle vite et il écrit vite aussi.')],
    {'q': 'Pour « elle est jeune, et jolie aussi » :', 'a': ['她很年轻，也很漂亮。', '她很年轻，很漂亮也。'], 'ok': 0,
     'why': '也 se place devant l’adjectif, jamais en fin de phrase.'}),

  ecran('不…，也不… : ni l’un ni l’autre', [
    'Pour écarter deux choses, on nie deux fois et on place 也 devant la seconde négation : 他不高，<b>也不</b>矮 — <i>il n’est ni grand ni petit</i>.',
    'L’ordre ne change jamais : <b>也 + 不 + adjectif ou verbe</b>. 不也矮 est impossible.',
    'Le ton de 不 dépend du mot qui suit : <i>yě bù ǎi</i>, mais <i>yě bú pàng</i> devant un quatrième ton.',
    'Avec 没, même construction : 他没来，<b>也没</b>打电话 — <i>il n’est pas venu, et il n’a pas appelé non plus</i>. Le français dit « non plus » ; le chinois garde 也.'],
    [EX('他不高，也不矮。', 'tā bù gāo, yě bù ǎi', 'Il n’est ni grand ni petit.'),
     EX('她不瘦，也不胖。', 'tā bú shòu, yě bú pàng', 'Elle n’est ni mince ni ronde.'),
     EX('他没来，也没打电话。', 'tā méi lái, yě méi dǎ diàn huà', 'Il n’est pas venu, et il n’a pas appelé non plus.')],
    {'q': '« Moi non plus, je ne fume pas » se dit :', 'a': ['我不也抽烟。', '我也不抽烟。'], 'ok': 1,
     'why': '也 vient avant la négation : 也不.'}),

  ecran('还 : et en plus', [
    '<b>还</b> ajoute une information de plus, qui s’empile sur la première : 她会说英语，<b>还</b>会说法语 — <i>elle parle anglais, et en plus elle parle français</i>.',
    'Le sujet est toujours le même : on continue de parler de la même personne. 他很高，<b>还</b>戴眼镜 — <i>il est grand, et il porte aussi des lunettes</i>.',
    'La place est celle de 也 : devant le verbe. « En plus » se met souvent en tête en français ; 还 ne quitte pas sa place : jamais 还他戴眼镜.',
    'Attention, 还 a un autre sens que vous connaissez : 他<b>还</b>没来 — <i>il n’est pas encore arrivé</i> (fiche 206). Le contexte tranche.'],
    [EX('她会说英语，还会说法语。', 'tā huì shuō Yīng yǔ, hái huì shuō Fǎ yǔ', 'Elle parle anglais, et en plus elle parle français.'),
     EX('他很高，还戴眼镜。', 'tā hěn gāo, hái dài yǎn jìng', 'Il est grand, et il porte aussi des lunettes.'),
     EX('他说得太快了，还不写汉字。', 'tā shuō de tài kuài le, hái bù xiě Hàn zì', 'Il parle trop vite, et en plus il n’écrit pas les caractères.')],
    {'q': 'Laquelle est correcte ?', 'a': ['她很年轻，还她很聪明。', '她很年轻，还很聪明。'], 'ok': 1,
     'why': '还 se place devant le verbe ou l’adjectif ; le sujet, déjà dit, ne revient pas.'}),

  ecran('也 ou 还 ?', [
    'Les deux ajoutent, et souvent les deux vont : 她很高，也很瘦 range deux traits côte à côte ; 她很高，还很瘦 ajoute un trait au premier, comme « et en plus ».',
    'Quand le <b>sujet change</b>, seul 也 convient : 我戴眼镜，我弟弟<b>也</b>戴眼镜 — <i>je porte des lunettes, mon petit frère aussi</i>.',
    'Pour dire « moi aussi », la réponse tient en trois mots : 我<b>也是</b>. 我还是 voudrait dire autre chose (« je suis toujours »).',
    'Retenez l’idée : <b>也</b> = pareil, <b>还</b> = en plus.'],
    [EX('我戴眼镜，我弟弟也戴眼镜。', 'wǒ dài yǎn jìng, wǒ dì di yě dài yǎn jìng', 'Je porte des lunettes, mon petit frère aussi.'),
     EX('他教中文，还教英语。', 'tā jiāo Zhōng wén, hái jiāo Yīng yǔ', 'Il enseigne le chinois, et en plus l’anglais.'),
     EX('我也是法国人。', 'wǒ yě shì Fǎ guó rén', 'Moi aussi, je suis français.')],
    {'q': 'Marie est grande. Sa sœur aussi :', 'a': ['她姐姐也很高。', '她姐姐还很高。'], 'ok': 0,
     'why': 'Le sujet change, la remarque est la même : 也.'}),

  ecran('但是 : la réserve', [
    '<b>但是</b> oppose la remarque qui suit à celle qui précède : 张老师人很好，<b>但是</b>他说得太快了 — <i>monsieur Zhang est quelqu’un de bien, mais il parle trop vite</i>.',
    'À la différence de 也 et de 还, 但是 ouvre la seconde partie, avant le sujet : 但是<b>他</b>…. Si le sujet est le même, on peut l’omettre.',
    'Le tour 人很好 revient sans cesse pour nuancer un jugement : on commence par la personne, puis vient la réserve.',
    'Vous entendrez aussi <b>可是</b>, de même sens (fiche 209). Pour l’instant, reconnaissez-le seulement.'],
    [EX('张老师人很好，但是他说得太快了。', 'Zhāng lǎo shī rén hěn hǎo, dàn shì tā shuō de tài kuài le', 'Monsieur Zhang est quelqu’un de bien, mais il parle trop vite.'),
     EX('他个子不高，但是跑得很快。', 'tā gè zi bù gāo, dàn shì pǎo de hěn kuài', 'Il n’est pas grand, mais il court vite.'),
     EX('课很有意思，但是时间太长了。', 'kè hěn yǒu yì si, dàn shì shí jiān tài cháng le', 'Le cours est intéressant, mais il dure trop longtemps.')],
    {'q': 'Laquelle est correcte ?', 'a': ['他很年轻，他但是很有名。', '他很年轻，但是他很有名。'], 'ok': 1,
     'why': '但是 ouvre la seconde partie : il se place avant le sujet.'}),

  ecran('所以 : la conséquence', [
    '<b>所以</b> tire la conclusion de ce qui précède : 她说得很慢，<b>所以</b>我都能听懂 — <i>elle parle lentement, donc je comprends tout</i>.',
    'Il se place comme 但是, en tête de la seconde partie, avant le sujet : 所以<b>我</b>…, jamais 我所以….',
    'Le 因为 de la fiche 209 n’est pas obligatoire : à l’oral, on énonce le fait, puis 所以 suffit.',
    'Ne cumulez pas : 所以 conclut, 但是 oppose. 他说得太快了，<b>所以</b>我学得很慢 ; 他说得很快，<b>但是</b>我都懂.'],
    [EX('她说得很慢，所以我都能听懂。', 'tā shuō de hěn màn, suǒ yǐ wǒ dōu néng tīng dǒng', 'Elle parle lentement, donc je comprends tout.'),
     EX('他说得太快了，所以我学得很慢。', 'tā shuō de tài kuài le, suǒ yǐ wǒ xué de hěn màn', 'Il parle trop vite, donc j’apprends lentement.'),
     EX('他很忙，所以来得很晚。', 'tā hěn máng, suǒ yǐ lái de hěn wǎn', 'Il est très occupé, donc il arrive tard.')],
    {'q': '他说得很快，___我都懂。', 'a': ['所以', '但是'], 'ok': 1,
     'why': 'On ne s’attend pas à comprendre quelqu’un qui parle vite : c’est une opposition.'}),

  ecran('Enchaîner trois remarques', [
    'Pour présenter quelqu’un, deux ou trois remarques suffisent, si chacune a son lien : 她很年轻，<b>也</b>很热情，<b>但是</b>经常来得很晚.',
    'L’ordre le plus naturel : d’abord ce qui va ensemble (也, 还), puis la réserve (但是), enfin la conséquence (所以).',
    'Le sujet se dit une fois, au début. On ne le reprend que s’il change : 他说得太快了，还不写汉字，所以<b>我</b>学得很慢.',
    'Évitez la liste sans lien, 她很年轻。她很热情。她很高。 : chaque phrase est juste, l’ensemble sonne comme un exercice.'],
    [EX('她很年轻，也很热情，但是经常来得很晚。', 'tā hěn nián qīng, yě hěn rè qíng, dàn shì jīng cháng lái de hěn wǎn', 'Elle est jeune, chaleureuse aussi, mais elle arrive souvent en retard.'),
     EX('他说得太快了，还不写汉字，所以我学得很慢。', 'tā shuō de tài kuài le, hái bù xiě Hàn zì, suǒ yǐ wǒ xué de hěn màn', 'Il parle trop vite, en plus il n’écrit pas les caractères, donc j’apprends lentement.'),
     EX('他个子很高，还戴眼镜，所以我看见他了。', 'tā gè zi hěn gāo, hái dài yǎn jìng, suǒ yǐ wǒ kàn jiàn tā le', 'Il est grand, et en plus il porte des lunettes : je l’ai donc vu.')],
    {'q': '她教得很好，___不贵，___离我家太远了。', 'a': ['也 … 但是', '但是 … 也'], 'ok': 0,
     'why': 'Deux qualités vont ensemble (也), puis vient la réserve (但是).'}),

  ecran('À l’oral — 人挺好的，就是有点儿…', [
    'En conversation, la réserve s’adoucit. Au lieu de 但是, on dit <b>就是</b> — <i>c’est juste que…</i> : 他人挺好的，<b>就是</b>有点儿磨蹭.',
    'Le moule est tout fait : 人挺好的，就是<b>有点儿</b> + défaut. 有点儿 se place avant l’adjectif et ne va qu’avec ce qui gêne.',
    '<b>还</b> sert aussi à se dire agréablement surpris : 他中文说得<b>还</b>不错 — <i>son chinois n’est pas mal du tout</i>.',
    'Pour demander la suite : <b>所以呢？</b> — <i>et alors ?</i> Entre amis seulement, le ton est vite sec.'],
    [EX('他人挺好的，就是有点儿磨蹭。', 'tā rén tǐng hǎo de, jiù shì yǒu diǎnr mó ceng', 'Il est sympa, c’est juste qu’il est un peu lent.', reg='oral'),
     EX('他中文说得还不错。', 'tā Zhōng wén shuō de hái bú cuò', 'Son chinois n’est pas mal du tout.', reg='oral'),
     EX('所以呢？', 'suǒ yǐ ne', 'Et alors ?', reg='oral')],
    {'q': 'Votre ami est gentil, mais un peu lent. Vous le dites gentiment :', 'a': ['他人挺好的，就是有点儿慢。', '他人挺好的，就是一点儿慢。'], 'ok': 0,
     'why': 'Devant un adjectif, c’est 有点儿 ; 一点儿 se place après.'},
    reg='oral'),
]

tableau = {'cols': ['Construction', 'Exemple', 'Ce qu’elle fait'], 'rows': [
  ['…，也 + adjectif', '她很高，也很瘦', 'Une remarque du même ordre'],
  ['…，也 + verbe', '他会唱歌，也会跳舞', 'Du même ordre'],
  ['…，也 + verbe + 得', '他说得很快，也写得很快', '也 reste devant le verbe'],
  ['不 …，也不 …', '他不高，也不矮', 'Ni l’un ni l’autre'],
  ['没 …，也没 …', '他没来，也没打电话', 'Non plus'],
  ['Autre sujet + 也', '我弟弟也戴眼镜', 'Lui aussi'],
  ['也 + 是', '我也是法国人', 'Moi aussi'],
  ['…，还 + verbe', '她会说英语，还会说法语', 'Et en plus'],
  ['…，还 + 不', '他说得太快了，还不写汉字', 'Et en plus, il ne … pas'],
  ['还没 … (fiche 206)', '他还没来', 'Pas encore : autre sens'],
  ['…，但是 + sujet', '张老师人很好，但是他说得太快了', 'Mais'],
  ['…，但是 + verbe', '他个子不高，但是跑得很快', 'Même sujet : il peut tomber'],
  ['…，所以 + sujet', '她说得很慢，所以我都能听懂', 'Donc'],
  ['… 也 …，但是 …', '她很年轻，也很热情，但是经常来得很晚', 'Trois remarques'],
  ['… 还 …，所以 …', '他说得太快了，还不写汉字，所以我学得很慢', 'Trois remarques'],
  ['人挺好的，就是有点儿 … (oral)', '他人挺好的，就是有点儿磨蹭', 'C’est juste que'],
  ['还不错 (oral)', '他中文说得还不错', 'Pas mal du tout'],
]}

piege = {
  'bad': {'hz': '也她很漂亮。', 'py': 'yě tā hěn piào liang'},
  'good': {'hz': '她也很漂亮。', 'py': 'tā yě hěn piào liang'},
  'why': 'Le français met « aussi » ou « en plus » en tête : « Aussi, elle est jolie », « En plus, il porte des lunettes ». 也 et 还 ne s’y placent jamais : ils viennent après le sujet, juste devant le verbe ou l’adjectif. Seuls 但是 et 所以 ouvrent la seconde partie. Un repère : 也 et 还 collent au verbe, 但是 et 所以 collent à la virgule.'}
for k in ('bad', 'good'):
    assert_py(piege[k]['hz'], piege[k]['py']); lectures(piege[k]['hz'], piege[k]['py'])

def B(toks, cle, fr, reg=None):
    s = seg(*toks)
    assert s[cle]['p'], 'Clé sur un jeton non touchable'
    d = {'seg': s, 'cle': cle, 'fr': fr}
    if reg:
        d['reg'] = reg
    return d

YE, HAI, DAN, SUO = ('也', 'yě'), ('还', 'hái'), ('但是', 'dàn shì'), ('所以', 'suǒ yǐ')
banque = [
  B([('她', 'tā'), ('很高', 'hěn gāo'), '，', YE, ('很瘦', 'hěn shòu'), '。'], 3, 'Elle est grande, et mince aussi.'),
  B([('他', 'tā'), ('会唱歌', 'huì chàng gē'), '，', YE, ('会跳舞', 'huì tiào wǔ'), '。'], 3, 'Il sait chanter, et danser aussi.'),
  B([('他', 'tā'), ('不高', 'bù gāo'), '，', YE, ('不矮', 'bù ǎi'), '。'], 3, 'Il n’est ni grand ni petit.'),
  B([('她', 'tā'), ('不瘦', 'bú shòu'), '，', YE, ('不胖', 'bú pàng'), '。'], 3, 'Elle n’est ni mince ni ronde.'),
  B([('他', 'tā'), ('没来', 'méi lái'), '，', YE, ('没打电话', 'méi dǎ diàn huà'), '。'], 3, 'Il n’est pas venu, et il n’a pas appelé non plus.'),
  B([('我', 'wǒ'), ('戴眼镜', 'dài yǎn jìng'), '，', ('我弟弟', 'wǒ dì di'), YE, ('戴眼镜', 'dài yǎn jìng'), '。'], 4, 'Je porte des lunettes, mon petit frère aussi.'),
  B([('她', 'tā'), ('会说', 'huì shuō'), ('英语', 'Yīng yǔ'), '，', HAI, ('会说', 'huì shuō'), ('法语', 'Fǎ yǔ'), '。'], 4, 'Elle parle anglais, et en plus elle parle français.'),
  B([('他', 'tā'), ('很高', 'hěn gāo'), '，', HAI, ('戴眼镜', 'dài yǎn jìng'), '。'], 3, 'Il est grand, et il porte aussi des lunettes.'),
  B([('他', 'tā'), ('说得', 'shuō de'), ('太快了', 'tài kuài le'), '，', HAI, ('不写汉字', 'bù xiě Hàn zì'), '。'], 4, 'Il parle trop vite, et en plus il n’écrit pas les caractères.'),
  B([('他', 'tā'), ('教中文', 'jiāo Zhōng wén'), '，', HAI, ('教英语', 'jiāo Yīng yǔ'), '。'], 3, 'Il enseigne le chinois, et en plus l’anglais.'),
  B([('张老师', 'Zhāng lǎo shī'), ('人很好', 'rén hěn hǎo'), '，', DAN, ('他', 'tā'), ('说得', 'shuō de'), ('太快了', 'tài kuài le'), '。'], 3, 'Monsieur Zhang est quelqu’un de bien, mais il parle trop vite.'),
  B([('他', 'tā'), ('个子', 'gè zi'), ('不高', 'bù gāo'), '，', DAN, ('跑得', 'pǎo de'), ('很快', 'hěn kuài'), '。'], 4, 'Il n’est pas grand, mais il court vite.'),
  B([('课', 'kè'), ('很有意思', 'hěn yǒu yì si'), '，', DAN, ('时间', 'shí jiān'), ('太长了', 'tài cháng le'), '。'], 3, 'Le cours est intéressant, mais il dure trop longtemps.'),
  B([('她', 'tā'), ('说得', 'shuō de'), ('很慢', 'hěn màn'), '，', SUO, ('我', 'wǒ'), ('都能听懂', 'dōu néng tīng dǒng'), '。'], 4, 'Elle parle lentement, donc je comprends tout.'),
  B([('他', 'tā'), ('很忙', 'hěn máng'), '，', SUO, ('来得', 'lái de'), ('很晚', 'hěn wǎn'), '。'], 3, 'Il est très occupé, donc il arrive tard.'),
  B([('她', 'tā'), ('很年轻', 'hěn nián qīng'), '，', ('也很热情', 'yě hěn rè qíng'), '，', DAN, ('经常', 'jīng cháng'), ('来得很晚', 'lái de hěn wǎn'), '。'], 5, 'Elle est jeune, chaleureuse aussi, mais elle arrive souvent en retard.'),
  B([('他', 'tā'), ('说得太快了', 'shuō de tài kuài le'), '，', ('还不写汉字', 'hái bù xiě Hàn zì'), '，', SUO, ('我', 'wǒ'), ('学得很慢', 'xué de hěn màn'), '。'], 5, 'Il parle trop vite, en plus il n’écrit pas les caractères, donc j’apprends lentement.'),
  B([('他', 'tā'), ('人挺好的', 'rén tǐng hǎo de'), '，', ('就是', 'jiù shì'), ('有点儿磨蹭', 'yǒu diǎnr mó ceng'), '。'], 3, 'Il est sympa, c’est juste qu’il est un peu lent.', reg='oral'),
]
leurres = ['的', '得', '把', '离', '往', '从', '被', '向', '过', '了', '吗', '给']
equiv = [['也', '还'], ['但是', '就是', '可是']]

gabarits = []
QUI = liste(('我姐姐', 'wǒ jiě jie', 'ma grande sœur'), ('我朋友', 'wǒ péng you', 'mon amie'), ('我同事', 'wǒ tóng shì', 'ma collègue'))
PERS = liste(('他', 'tā', 'il'), ('我同事', 'wǒ tóng shì', 'mon collègue'), ('我邻居', 'wǒ lín jū', 'mon voisin'), ('新来的老师', 'xīn lái de lǎo shī', 'le nouveau professeur'))

# 1. 也, même sujet
gabarits.append(gab([S('q'), S('a'), P('，'), T('也', 'yě'), S('b'), P('。')], '… …, et … aussi.',
  {'q': QUI,
   'a': col(('很高', 'hěn gāo', 'est grande'), ('很年轻', 'hěn nián qīng', 'est jeune'), ('很聪明', 'hěn cōng ming', 'est intelligente'),
            ('很忙', 'hěn máng', 'est occupée'), ('会唱歌', 'huì chàng gē', 'sait chanter'), ('喜欢看书', 'xǐ huan kàn shū', 'aime lire'),
            ('不抽烟', 'bù chōu yān', 'ne fume pas'), ('会做饭', 'huì zuò fàn', 'sait cuisiner'), ('有一只猫', 'yǒu yì zhī māo', 'a un chat'),
            ('跑得很快', 'pǎo de hěn kuài', 'court vite'), ('学过英语', 'xué guo Yīng yǔ', 'a étudié l’anglais'), ('起得很早', 'qǐ de hěn zǎo', 'se lève tôt')),
   'b': col(('很瘦', 'hěn shòu', 'mince'), ('很漂亮', 'hěn piào liang', 'jolie'), ('很热情', 'hěn rè qíng', 'chaleureuse'),
            ('很累', 'hěn lèi', 'fatiguée'), ('会跳舞', 'huì tiào wǔ', 'danser'), ('喜欢看电影', 'xǐ huan kàn diàn yǐng', 'le cinéma'),
            ('不喝酒', 'bù hē jiǔ', 'elle ne boit pas non plus'), ('会开车', 'huì kāi chē', 'conduire'), ('有一只狗', 'yǒu yì zhī gǒu', 'un chien'),
            ('游得很快', 'yóu de hěn kuài', 'elle nage vite'), ('学过法语', 'xué guo Fǎ yǔ', 'le français'), ('睡得很早', 'shuì de hěn zǎo', 'elle se couche tôt'))},
  [['a', 'b']], ['q']))
# 2. 不…也不…
gabarits.append(gab([S('q'), S('a'), P('，'), T('也', 'yě'), S('b'), P('。')], '… : ni … ni ….',
  {'q': col(('我哥哥个子', 'wǒ gē ge gè zi', 'la taille de mon grand frère'), ('我姐姐', 'wǒ jiě jie', 'ma grande sœur'), ('他说得', 'tā shuō de', 'sa façon de parler'),
            ('我的房间', 'wǒ de fáng jiān', 'ma chambre'), ('她的头发', 'tā de tóu fa', 'ses cheveux'), ('今天', 'jīn tiān', 'aujourd’hui'),
            ('那家饭馆', 'nà jiā fàn guǎn', 'ce restaurant'), ('这本书', 'zhè běn shū', 'ce livre'), ('我家的房子', 'wǒ jiā de fáng zi', 'notre maison'),
            ('她走得', 'tā zǒu de', 'sa démarche'), ('他', 'tā', 'lui'), ('我同事', 'wǒ tóng shì', 'mon collègue')),
   'a': col(('不高', 'bù gāo', 'grande'), ('不胖', 'bú pàng', 'ronde'), ('不快', 'bú kuài', 'rapide'), ('不大', 'bú dà', 'grande'),
            ('不长', 'bù cháng', 'longs'), ('不冷', 'bù lěng', 'froid'), ('不贵', 'bú guì', 'cher'), ('不难', 'bù nán', 'difficile'),
            ('不新', 'bù xīn', 'neuve'), ('不快', 'bú kuài', 'rapide'), ('不抽烟', 'bù chōu yān', 'fumer'), ('不喝茶', 'bù hē chá', 'thé')),
   'b': col(('不矮', 'bù ǎi', 'petite'), ('不瘦', 'bú shòu', 'mince'), ('不慢', 'bú màn', 'lente'), ('不小', 'bù xiǎo', 'petite'),
            ('不短', 'bù duǎn', 'courts'), ('不热', 'bú rè', 'chaud'), ('不远', 'bù yuǎn', 'loin'), ('不长', 'bù cháng', 'long'),
            ('不旧', 'bú jiù', 'vieille'), ('不慢', 'bú màn', 'lente'), ('不喝酒', 'bù hē jiǔ', 'boire'), ('不喝咖啡', 'bù hē kā fēi', 'café'))},
  [['q', 'a', 'b']], []))
# 3. autre sujet + 也
gabarits.append(gab([S('a'), S('v'), P('，'), S('b'), T('也', 'yě'), S('v'), P('。')], '… …, … aussi.',
  {'a': col(('我', 'wǒ', 'je'), ('王老师', 'Wáng lǎo shī', 'madame Wang'), ('他爸爸', 'tā bà ba', 'son père'), ('我姐姐', 'wǒ jiě jie', 'ma grande sœur'),
            ('她', 'tā', 'elle'), ('我同学', 'wǒ tóng xué', 'mon camarade'), ('你', 'nǐ', 'tu'), ('我女儿', 'wǒ nǚ ér', 'ma fille'),
            ('大伟', 'Dà wěi', 'Dawei'), ('我妈妈', 'wǒ mā ma', 'ma mère'), ('他哥哥', 'tā gē ge', 'son grand frère'), ('我的邻居', 'wǒ de lín jū', 'mon voisin')),
   'b': col(('我弟弟', 'wǒ dì di', 'mon petit frère'), ('张老师', 'Zhāng lǎo shī', 'monsieur Zhang'), ('他', 'tā', 'lui'), ('我', 'wǒ', 'moi'),
            ('她妹妹', 'tā mèi mei', 'sa petite sœur'), ('我同事', 'wǒ tóng shì', 'mon collègue'), ('你哥哥', 'nǐ gē ge', 'ton grand frère'), ('我儿子', 'wǒ ér zi', 'mon fils'),
            ('小周', 'Xiǎo Zhōu', 'Xiao Zhou'), ('我爸爸', 'wǒ bà ba', 'mon père'), ('他姐姐', 'tā jiě jie', 'sa grande sœur'), ('他的朋友', 'tā de péng you', 'son ami')),
   'v': liste(('戴眼镜', 'dài yǎn jìng', 'porter des lunettes'), ('个子很高', 'gè zi hěn gāo', 'être grand'), ('说得很快', 'shuō de hěn kuài', 'parler vite'),
              ('会说法语', 'huì shuō Fǎ yǔ', 'parler français'), ('起得很早', 'qǐ de hěn zǎo', 'se lever tôt'), ('喜欢唱歌', 'xǐ huan chàng gē', 'aimer chanter'))},
  [['a', 'b']], ['v']))
# 4. 还
gabarits.append(gab([S('q'), S('a'), P('，'), T('还', 'hái'), S('b'), P('。')], '… …, et en plus ….',
  {'q': QUI,
   'a': col(('会说英语', 'huì shuō Yīng yǔ', 'parle anglais'), ('个子很高', 'gè zi hěn gāo', 'est grande'), ('工作很忙', 'gōng zuò hěn máng', 'travaille beaucoup'),
            ('有一个儿子', 'yǒu yí ge ér zi', 'a un fils'), ('买了水果', 'mǎi le shuǐ guǒ', 'a acheté des fruits'), ('教中文', 'jiāo Zhōng wén', 'enseigne le chinois'),
            ('去过北京', 'qù guo Běi jīng', 'est allée à Pékin'), ('请我吃饭了', 'qǐng wǒ chī fàn le', 'm’a invitée à manger'), ('很聪明', 'hěn cōng ming', 'est intelligente'),
            ('会做饭', 'huì zuò fàn', 'sait cuisiner'), ('每天跑步', 'měi tiān pǎo bù', 'court tous les jours'), ('学过英语', 'xué guo Yīng yǔ', 'a étudié l’anglais')),
   'b': col(('会说法语', 'huì shuō Fǎ yǔ', 'parle français'), ('戴眼镜', 'dài yǎn jìng', 'porte des lunettes'), ('要学中文', 'yào xué Zhōng wén', 'doit étudier le chinois'),
            ('有两个女儿', 'yǒu liǎng ge nǚ ér', 'a deux filles'), ('买了一本书', 'mǎi le yì běn shū', 'a acheté un livre'), ('教英语', 'jiāo Yīng yǔ', 'enseigne l’anglais'),
            ('去过上海', 'qù guo Shàng hǎi', 'est allée à Shanghai'), ('送了我一本书', 'sòng le wǒ yì běn shū', 'm’a offert un livre'), ('学得很快', 'xué de hěn kuài', 'apprend vite'),
            ('做得很好吃', 'zuò de hěn hǎo chī', 'cuisine très bien'), ('去游泳', 'qù yóu yǒng', 'va nager'), ('学过中文', 'xué guo Zhōng wén', 'a étudié le chinois'))},
  [['a', 'b']], ['q']))
# 5. 人很好，但是…
gabarits.append(gab([S('q'), T('人很好', 'rén hěn hǎo'), P('，'), T('但是', 'dàn shì'), S('v'), P('。')], '… : quelqu’un de bien, mais ….',
  {'q': PERS,
   'v': liste(('说得太快了', 'shuō de tài kuài le', 'parle trop vite'), ('经常来得很晚', 'jīng cháng lái de hěn wǎn', 'arrive souvent en retard'), ('不爱说话', 'bú ài shuō huà', 'n’aime pas parler'),
              ('工作太忙了', 'gōng zuò tài máng le', 'est trop pris par son travail'), ('走得很慢', 'zǒu de hěn màn', 'marche lentement'), ('不会做饭', 'bú huì zuò fàn', 'ne sait pas cuisiner'),
              ('汉字写得不好看', 'Hàn zì xiě de bù hǎo kàn', 'écrit mal les caractères'), ('开车开得太快了', 'kāi chē kāi de tài kuài le', 'conduit trop vite'), ('唱歌唱得不好听', 'chàng gē chàng de bù hǎo tīng', 'chante mal'),
              ('不喜欢开会', 'bù xǐ huan kāi huì', 'n’aime pas les réunions'), ('说话声音太大了', 'shuō huà shēng yīn tài dà le', 'parle trop fort'), ('经常忘带手机', 'jīng cháng wàng dài shǒu jī', 'oublie souvent son téléphone'))},
  [], ['q', 'v']))
# 6. A，但是 B
gabarits.append(gab([S('a'), P('，'), T('但是', 'dàn shì'), S('b'), P('。')], '…, mais ….',
  {'a': col(('他个子不高', 'tā gè zi bù gāo', 'il n’est pas grand'), ('她很年轻', 'tā hěn nián qīng', 'elle est jeune'), ('他说得很快', 'tā shuō de hěn kuài', 'il parle vite'),
            ('这个老师教得很好', 'zhè ge lǎo shī jiāo de hěn hǎo', 'ce professeur enseigne bien'), ('我弟弟很聪明', 'wǒ dì di hěn cōng ming', 'mon petit frère est intelligent'), ('她很瘦', 'tā hěn shòu', 'elle est mince'),
            ('我爷爷八十岁了', 'wǒ yé ye bā shí suì le', 'mon grand-père a quatre-vingts ans'), ('她家很远', 'tā jiā hěn yuǎn', 'elle habite loin'), ('这家饭馆很小', 'zhè jiā fàn guǎn hěn xiǎo', 'ce restaurant est petit'),
            ('他是法国人', 'tā shì Fǎ guó rén', 'il est français'), ('外面很冷', 'wài miàn hěn lěng', 'il fait froid dehors'), ('我学得很慢', 'wǒ xué de hěn màn', 'j’apprends lentement')),
   'b': col(('跑得很快', 'pǎo de hěn kuài', 'il court vite'), ('她有两个孩子', 'tā yǒu liǎng ge hái zi', 'elle a deux enfants'), ('我都懂', 'wǒ dōu dǒng', 'je comprends tout'),
            ('太贵了', 'tài guì le', 'il est trop cher'), ('不喜欢学习', 'bù xǐ huan xué xí', 'il n’aime pas étudier'), ('吃得很多', 'chī de hěn duō', 'elle mange beaucoup'),
            ('身体很好', 'shēn tǐ hěn hǎo', 'il est en bonne santé'), ('她来得很早', 'tā lái de hěn zǎo', 'elle arrive tôt'), ('菜很好吃', 'cài hěn hǎo chī', 'la cuisine est bonne'),
            ('中文说得很好', 'Zhōng wén shuō de hěn hǎo', 'il parle très bien chinois'), ('我想出去', 'wǒ xiǎng chū qù', 'j’ai envie de sortir'), ('我很喜欢中文', 'wǒ hěn xǐ huan Zhōng wén', 'j’aime beaucoup le chinois'))},
  [['a', 'b']], []))
# 7. A，所以 B
gabarits.append(gab([S('a'), P('，'), T('所以', 'suǒ yǐ'), S('b'), P('。')], '…, donc ….',
  {'a': col(('老师说得很慢', 'lǎo shī shuō de hěn màn', 'le professeur parle lentement'), ('他来得太晚了', 'tā lái de tài wǎn le', 'il est arrivé trop tard'), ('她每天跑步', 'tā měi tiān pǎo bù', 'elle court tous les jours'),
            ('我今天很累', 'wǒ jīn tiān hěn lèi', 'je suis fatiguée aujourd’hui'), ('他说得太快了', 'tā shuō de tài kuài le', 'il parle trop vite'), ('今天下雨了', 'jīn tiān xià yǔ le', 'il pleut aujourd’hui'),
            ('我不会做饭', 'wǒ bú huì zuò fàn', 'je ne sais pas cuisiner'), ('这个手机太贵了', 'zhè ge shǒu jī tài guì le', 'ce téléphone est trop cher'), ('他们家很远', 'tā men jiā hěn yuǎn', 'ils habitent loin'),
            ('我明天要上班', 'wǒ míng tiān yào shàng bān', 'je travaille demain'), ('她想去中国工作', 'tā xiǎng qù Zhōng guó gōng zuò', 'elle veut travailler en Chine'), ('他没吃早饭', 'tā méi chī zǎo fàn', 'il n’a pas pris de petit-déjeuner')),
   'b': col(('我都能听懂', 'wǒ dōu néng tīng dǒng', 'je comprends tout'), ('我们先吃了', 'wǒ men xiān chī le', 'nous avons mangé avant lui'), ('身体很好', 'shēn tǐ hěn hǎo', 'elle est en bonne santé'),
            ('想早点儿睡觉', 'xiǎng zǎo diǎnr shuì jiào', 'je veux me coucher tôt'), ('我没听懂', 'wǒ méi tīng dǒng', 'je n’ai pas compris'), ('我们不去公园了', 'wǒ men bú qù gōng yuán le', 'nous n’allons plus au parc'),
            ('每天在外面吃', 'měi tiān zài wài miàn chī', 'je mange dehors tous les jours'), ('我没买', 'wǒ méi mǎi', 'je ne l’ai pas acheté'), ('他们坐地铁来', 'tā men zuò dì tiě lái', 'ils viennent en métro'),
            ('今天不喝酒', 'jīn tiān bù hē jiǔ', 'je ne bois pas aujourd’hui'), ('她在学中文', 'tā zài xué Zhōng wén', 'elle apprend le chinois'), ('他现在很饿', 'tā xiàn zài hěn è', 'il a très faim maintenant'))},
  [['a', 'b']], []))
# 8. trois remarques
gabarits.append(gab([S('q'), S('a'), P('，'), T('也', 'yě'), S('b'), P('，'), T('但是', 'dàn shì'), S('c'), P('。')], '… …, et … aussi, mais ….',
  {'q': PERS,
   'a': col(('很年轻', 'hěn nián qīng', 'est jeune'), ('教得很好', 'jiāo de hěn hǎo', 'explique bien'), ('很聪明', 'hěn cōng ming', 'est intelligent'), ('个子很高', 'gè zi hěn gāo', 'est grand'),
            ('会做饭', 'huì zuò fàn', 'sait cuisiner'), ('跑得很快', 'pǎo de hěn kuài', 'court vite'), ('很热情', 'hěn rè qíng', 'est chaleureux'), ('会说英语', 'huì shuō Yīng yǔ', 'parle anglais'),
            ('很有意思', 'hěn yǒu yì si', 'est intéressant'), ('喜欢音乐', 'xǐ huan yīn yuè', 'aime la musique'), ('来得很早', 'lái de hěn zǎo', 'arrive tôt'), ('不抽烟', 'bù chōu yān', 'ne fume pas')),
   'b': col(('很热情', 'hěn rè qíng', 'chaleureux'), ('说得很慢', 'shuō de hěn màn', 'il parle lentement'), ('很努力', 'hěn nǔ lì', 'travailleur'), ('很瘦', 'hěn shòu', 'mince'),
            ('做得很好吃', 'zuò de hěn hǎo chī', 'il cuisine bien'), ('喜欢游泳', 'xǐ huan yóu yǒng', 'il aime nager'), ('很会说话', 'hěn huì shuō huà', 'il parle bien'), ('会说法语', 'huì shuō Fǎ yǔ', 'français'),
            ('爱帮助别人', 'ài bāng zhù bié rén', 'il aime aider'), ('喜欢唱歌', 'xǐ huan chàng gē', 'chanter'), ('工作得很好', 'gōng zuò de hěn hǎo', 'il travaille bien'), ('不喝酒', 'bù hē jiǔ', 'il ne boit pas')),
   'c': col(('经常来得很晚', 'jīng cháng lái de hěn wǎn', 'il arrive souvent en retard'), ('不写汉字', 'bù xiě Hàn zì', 'il n’écrit pas les caractères'), ('不太说话', 'bú tài shuō huà', 'il parle peu'), ('走得很慢', 'zǒu de hěn màn', 'il marche lentement'),
            ('没有时间', 'méi yǒu shí jiān', 'il n’a pas le temps'), ('游得不太快', 'yóu de bú tài kuài', 'il ne nage pas très vite'), ('有点儿磨蹭', 'yǒu diǎnr mó ceng', 'il est un peu lent'), ('不会说中文', 'bú huì shuō Zhōng wén', 'il ne parle pas chinois'),
            ('太忙了', 'tài máng le', 'il est trop occupé'), ('唱得不太好听', 'chàng de bú tài hǎo tīng', 'il ne chante pas très bien'), ('说话说得太快了', 'shuō huà shuō de tài kuài le', 'il parle trop vite'), ('睡得太晚了', 'shuì de tài wǎn le', 'il se couche trop tard'))},
  [['a', 'b', 'c']], ['q']))
# 9. oral : 人挺好的，就是有点儿…
gabarits.append(gab([S('q'), T('人挺好的', 'rén tǐng hǎo de'), P('，'), T('就是', 'jiù shì'), T('有点儿', 'yǒu diǎnr'), S('j'), P('。')], '… est sympa, c’est juste un peu ….',
  {'q': PERS,
   'j': liste(('磨蹭', 'mó ceng', 'lent'), ('忙', 'máng', 'occupé'), ('懒', 'lǎn', 'paresseux'), ('急', 'jí', 'pressé'), ('马虎', 'mǎ hu', 'négligent'), ('慢', 'màn', 'lent'),
              ('奇怪', 'qí guài', 'bizarre'), ('爱说话', 'ài shuō huà', 'bavard'))},
  [], ['q', 'j'], reg='oral'))

def TR(consigne, de, vers, fr, reg=None):
    d = {'consigne': consigne, 'de': EX(*de), 'vers': {'seg': seg(*vers), 'fr': fr}}
    if reg:
        d['reg'] = reg
    return d

transfo = [
  TR('Réunissez les deux phrases avec 也', ('她很高。她很瘦。', 'tā hěn gāo. tā hěn shòu', 'Elle est grande. Elle est mince.'),
     [('她', 'tā'), ('很高', 'hěn gāo'), '，', YE, ('很瘦', 'hěn shòu'), '。'], 'Elle est grande, et mince aussi.'),
  TR('Ajoutez « il n’est pas petit non plus »', ('他不高。', 'tā bù gāo', 'Il n’est pas grand.'),
     [('他', 'tā'), ('不高', 'bù gāo'), '，', YE, ('不矮', 'bù ǎi'), '。'], 'Il n’est ni grand ni petit.'),
  TR('Dites la même chose de votre petit frère', ('我戴眼镜。', 'wǒ dài yǎn jìng', 'Je porte des lunettes.'),
     [('我弟弟', 'wǒ dì di'), YE, ('戴眼镜', 'dài yǎn jìng'), '。'], 'Mon petit frère aussi porte des lunettes.'),
  TR('Ajoutez « et en plus » avec 还', ('他很高。他戴眼镜。', 'tā hěn gāo. tā dài yǎn jìng', 'Il est grand. Il porte des lunettes.'),
     [('他', 'tā'), ('很高', 'hěn gāo'), '，', HAI, ('戴眼镜', 'dài yǎn jìng'), '。'], 'Il est grand, et il porte aussi des lunettes.'),
  TR('Réunissez avec 还', ('她会说英语。她会说法语。', 'tā huì shuō Yīng yǔ. tā huì shuō Fǎ yǔ', 'Elle parle anglais. Elle parle français.'),
     [('她', 'tā'), ('会说', 'huì shuō'), ('英语', 'Yīng yǔ'), '，', HAI, ('会说', 'huì shuō'), ('法语', 'Fǎ yǔ'), '。'], 'Elle parle anglais, et en plus elle parle français.'),
  TR('Opposez les deux remarques', ('他个子不高。他跑得很快。', 'tā gè zi bù gāo. tā pǎo de hěn kuài', 'Il n’est pas grand. Il court vite.'),
     [('他', 'tā'), ('个子', 'gè zi'), ('不高', 'bù gāo'), '，', DAN, ('跑得', 'pǎo de'), ('很快', 'hěn kuài'), '。'], 'Il n’est pas grand, mais il court vite.'),
  TR('Tirez la conséquence', ('她说得很慢。我都能听懂。', 'tā shuō de hěn màn. wǒ dōu néng tīng dǒng', 'Elle parle lentement. Je comprends tout.'),
     [('她', 'tā'), ('说得', 'shuō de'), ('很慢', 'hěn màn'), '，', SUO, ('我', 'wǒ'), ('都能听懂', 'dōu néng tīng dǒng'), '。'], 'Elle parle lentement, donc je comprends tout.'),
  TR('Enchaînez les trois remarques : même ordre, puis réserve', ('她很年轻。她很热情。她经常来得很晚。', 'tā hěn nián qīng. tā hěn rè qíng. tā jīng cháng lái de hěn wǎn', 'Elle est jeune. Elle est chaleureuse. Elle arrive souvent en retard.'),
     [('她', 'tā'), ('很年轻', 'hěn nián qīng'), '，', ('也很热情', 'yě hěn rè qíng'), '，', DAN, ('经常', 'jīng cháng'), ('来得很晚', 'lái de hěn wǎn'), '。'], 'Elle est jeune, chaleureuse aussi, mais elle arrive souvent en retard.'),
  TR('Adoucissez la réserve, comme à l’oral', ('他人很好，但是很磨蹭。', 'tā rén hěn hǎo, dàn shì hěn mó ceng', 'Il est gentil, mais il est lent.'),
     [('他', 'tā'), ('人挺好的', 'rén tǐng hǎo de'), '，', ('就是', 'jiù shì'), ('有点儿磨蹭', 'yǒu diǎnr mó ceng'), '。'], 'Il est sympa, c’est juste qu’il est un peu lent.', reg='oral'),
]

def FX(toks, bad, bon, why):
    s = seg(*toks)
    assert s[bad]['p']
    return {'seg': s, 'bad': bad, 'bon': bon, 'why': why}

fixes = [
  FX([('她', 'tā'), ('很高', 'hěn gāo'), '，', ('也她', 'yě tā'), ('很瘦', 'hěn shòu'), '。'], 3, '她很高，也很瘦。',
     '也 se place devant l’adjectif, après le sujet ; et le sujet, déjà dit, ne revient pas.'),
  FX([('她', 'tā'), ('很高', 'hěn gāo'), ('和', 'hé'), ('很瘦', 'hěn shòu'), '。'], 2, '她很高，也很瘦。',
     '和 relie des noms. Entre deux remarques, prenez 也 : 她很高，也很瘦.'),
  FX([('他', 'tā'), ('不高', 'bù gāo'), '，', ('不也', 'bù yě'), ('矮', 'ǎi'), '。'], 3, '他不高，也不矮。',
     '也 vient avant la négation : 也不矮.'),
  FX([('他', 'tā'), ('很高', 'hěn gāo'), '，', ('还他', 'hái tā'), ('戴眼镜', 'dài yǎn jìng'), '。'], 3, '他很高，还戴眼镜。',
     '还 se colle au verbe : 还戴眼镜. Il n’ouvre pas la phrase comme « en plus ».'),
  FX([('我', 'wǒ'), ('戴眼镜', 'dài yǎn jìng'), '，', ('我弟弟', 'wǒ dì di'), ('还', 'hái'), ('戴眼镜', 'dài yǎn jìng'), '。'], 4, '我戴眼镜，我弟弟也戴眼镜。',
     'Le sujet change et la remarque est la même : « lui aussi », c’est 也. Avec 还, on comprendrait « il en porte toujours ».'),
  FX([('他', 'tā'), ('很年轻', 'hěn nián qīng'), '，', ('他但是', 'tā dàn shì'), ('很有名', 'hěn yǒu míng'), '。'], 3, '他很年轻，但是他很有名。',
     '但是 ouvre la seconde partie, avant le sujet : 但是他很有名.'),
  FX([('她', 'tā'), ('说得很慢', 'shuō de hěn màn'), '，', ('我所以', 'wǒ suǒ yǐ'), ('都能听懂', 'dōu néng tīng dǒng'), '。'], 3, '她说得很慢，所以我都能听懂。',
     '所以 vient avant le sujet : 所以我都能听懂.'),
  FX([('他', 'tā'), ('人挺好的', 'rén tǐng hǎo de'), '，', ('就是', 'jiù shì'), ('一点儿磨蹭', 'yì diǎnr mó ceng'), '。'], 4, '他人挺好的，就是有点儿磨蹭。',
     'Devant un adjectif, « un peu » se dit 有点儿.'),
]

reemploi = [
  {'q': 'Une amie chinoise vous demande à quoi ressemble votre meilleur ami. Donnez deux traits, liés par 也 ou 还.',
   'verif': [{'type': 'un_parmi', 'v': ['也', '还'], 'msg': 'Liez les deux remarques avec 也 ou 还.'},
             {'type': 'absent', 'v': '和', 'msg': '和 relie des noms, pas des remarques.'}],
   'modeles': [EX('他个子很高，还戴眼镜。', 'tā gè zi hěn gāo, hái dài yǎn jìng', 'Il est grand, et il porte aussi des lunettes.'),
               EX('她很年轻，也很漂亮。', 'tā hěn nián qīng, yě hěn piào liang', 'Elle est jeune, et jolie aussi.')],
   'criteres': ['Deux remarques sur la même personne', '也 ou 还 devant le verbe ou l’adjectif', 'Le sujet dit une seule fois']},
  {'q': 'Donnez votre avis sur un professeur que vous avez eu : une qualité, puis une réserve.',
   'verif': [{'type': 'un_parmi', 'v': ['但是', '就是'], 'msg': 'La réserve : 但是, ou 就是 à l’oral.'}],
   'modeles': [EX('他教得很好，但是说得太快了。', 'tā jiāo de hěn hǎo, dàn shì shuō de tài kuài le', 'Il enseigne bien, mais il parle trop vite.'),
               EX('她人挺好的，就是有点儿磨蹭。', 'tā rén tǐng hǎo de, jiù shì yǒu diǎnr mó ceng', 'Elle est sympa, c’est juste qu’elle est un peu lente.', reg='oral')],
   'criteres': ['La qualité d’abord', '但是 (ou 就是) en tête de la réserve', 'Un jugement avec 得 si vous parlez de sa façon de faire']},
  {'q': 'Dites pourquoi vous comprenez bien, ou mal, quelqu’un : un fait, puis sa conséquence.',
   'verif': [{'type': 'contient', 'v': '所以', 'msg': 'La conséquence : 所以.'}],
   'modeles': [EX('她说得很慢，所以我都能听懂。', 'tā shuō de hěn màn, suǒ yǐ wǒ dōu néng tīng dǒng', 'Elle parle lentement, donc je comprends tout.'),
               EX('他说得太快了，所以我没听懂。', 'tā shuō de tài kuài le, suǒ yǐ wǒ méi tīng dǒng', 'Il parle trop vite, donc je n’ai pas compris.')],
   'criteres': ['Le fait, une virgule, puis 所以', 'Le sujet après 所以']},
  {'q': 'On vous demande si vous buvez du thé et du café. Vous ne buvez ni l’un ni l’autre.',
   'verif': [{'type': 'contient', 'v': '也不', 'msg': 'Ni l’un ni l’autre : 不…，也不….'}],
   'modeles': [EX('我不喝茶，也不喝咖啡。', 'wǒ bù hē chá, yě bù hē kā fēi', 'Je ne bois ni thé ni café.'),
               EX('我不爱喝茶，也不爱喝咖啡。', 'wǒ bú ài hē chá, yě bú ài hē kā fēi', 'Je n’aime ni le thé ni le café.')],
   'criteres': ['Deux négations', '也 devant la seconde négation']},
]

fiche = {
  'id': 'g211', 'hsk': 2, 'fam': 'phrase', 'th': ['decrire', 'avis'],
  'title': 'Ajouter une remarque : 也, 还, 但是, 所以',
  'resume': 'Enchaîner deux ou trois remarques sur quelqu’un : du même ordre (她很高，也很瘦), ni l’un ni l’autre (不高，也不矮), en plus (还戴眼镜), avec une réserve (人很好，但是说得太快了) ou une conséquence (所以我都能听懂). 也 et 还 collent au verbe, 但是 et 所以 à la virgule. À l’oral : 人挺好的，就是有点儿磨蹭.',
  'hsk3': [], 'equiv': equiv,
  'steps': steps, 'tableau': tableau, 'piege': piege,
  'voir': ['g206', 'g209', 'g302'],
  'banque': banque, 'leurres': leurres, 'gabarits': gabarits,
  'transfo': transfo, 'fixes': fixes, 'reemploi': reemploi,
}

assert len(steps) <= 9 and len(gabarits) >= 5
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
    print('g211 — %d écrans, %d gabarits, %d phrases engendrées' % (len(steps), len(gabarits), sum(combos(g) for g in gabarits)))
    for i, g in enumerate(gabarits, 1):
        print('\n— gabarit %d (%d phrases)%s : %s' % (i, combos(g), ' [oral]' if g.get('reg') else '', g['fr']))
        for s in tirages(g, None if '--tout' in sys.argv else 4, graine=i):
            print('   ', hz(s), ' | ', py(s))
    if '--banque' in sys.argv:
        for b in banque:
            print('  '.join(''.join(l if k == b['cle'] else t['h'] for k, t in enumerate(b['seg'])) for l in leurres))
    import gram_lib
    sd = sorted({m for h, p, _ in gram_lib._LECTURES for m in sandhi(h, p)})
    print('\nSandhi à relire :', len(sd)); [print('   ', m) for m in sd]
    ec = rapport_lectures()
    print('\nÉcarts de lecture à relire :', len(ec)); [print('   ', m) for m in ec]
    if '--poser' in sys.argv:
        print('\nFiche posée (+%d caractères).' % poser(fiche, os.path.join(os.path.dirname(__file__), '..', '..', 'data-gram.js')))
