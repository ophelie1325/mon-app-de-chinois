# -*- coding: utf-8 -*-
"""g406 — Le temps et la manière (HSK 4).
按时 ; 偶尔 ; 忽然 et 突然 (seul 突然 est adjectif) ; 重新 face à 再, et 再次 ;
老 de répétition agacée ; 故意 et 不是故意的 ; 互相 (相互 plus écrit, devant un
nom) ; 将, 将要, 已 en reconnaissance, avec leur équivalent parlé.
Rappels d’une ligne : place de l’adverbe et 再 (g206), 又⋯了 et 就要⋯了 (g303),
总是 et 只好 (g327), 按照 (g328).
Renvois : g327, g206, g303, g328.
Usage : python3 outils/fiches/g406.py [--banque] [--tout] [--poser]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gram_lib import *

# ---------------------------------------------------------------------
# Écrans
# ---------------------------------------------------------------------
steps = [
  ecran('按时 : à l’heure prévue', [
    '<b>按时</b> veut dire « à l’heure prévue », « en respectant l’horaire » : 你要<b>按时</b>吃药 — <i>il faut prendre tes médicaments à heure fixe</i>.',
    'Il se place devant le verbe, comme tous les adverbes (fiche 206). Vous avez croisé 按 avec 按照 (fiche 328) : 按时, c’est « selon l’heure ». 他每天都<b>按时</b>上班.',
    'La négation se met devant 按时 : 没有按时 pour un fait, 不按时 pour une habitude. 他没有<b>按时</b>交房租 — <i>il n’a pas payé son loyer à temps</i>.',
    'Le français dit « à l’heure », « à temps », « régulièrement », et place ces mots après le verbe. Le chinois dit 按时, toujours devant : 请<b>按时</b>到.'],
    [EX('你要按时吃药。', 'nǐ yào àn shí chī yào', 'Il faut prendre tes médicaments à heure fixe.'),
     EX('他每天都按时上班。', 'tā měi tiān dōu àn shí shàng bān', 'Il arrive tous les jours à l’heure au travail.'),
     EX('他没有按时交房租。', 'tā méi yǒu àn shí jiāo fáng zū', 'Il n’a pas payé son loyer à temps.')],
    {'q': '« Il n’a pas payé son loyer à temps » :', 'a': ['他没有按时交房租。', '他按时没有交房租。'], 'ok': 0,
     'why': 'La négation se place devant 按时, qui reste collé au verbe.'}),

  ecran('偶尔 : de temps en temps', [
    '<b>偶尔</b> dit qu’une chose arrive rarement, de loin en loin : 我<b>偶尔</b>喝一点儿酒 — <i>je bois un peu d’alcool de temps en temps</i>.',
    'Il se place devant le verbe. Sur l’échelle de la fréquence, il vient tout en bas : 总是 (fiche 327), 经常, 有时候, puis 偶尔. 他<b>偶尔</b>也做饭.',
    'Il sert souvent à nuancer une négation : 我不常看电视，只是<b>偶尔</b>看一会儿 — <i>je ne regarde pas souvent la télévision, juste un moment de temps en temps</i>.',
    'Seul, il fait une réponse complète. Le français dit « ça m’arrive », le chinois un seul mot : 你常去健身房吗？——<b>偶尔</b>.'],
    [EX('我偶尔喝一点儿酒。', 'wǒ ǒu ěr hē yì diǎnr jiǔ', 'Je bois un peu d’alcool de temps en temps.'),
     EX('我不常看电视，只是偶尔看一会儿。', 'wǒ bù cháng kàn diàn shì, zhǐ shì ǒu ěr kàn yí huìr', 'Je ne regarde pas souvent la télévision, juste un moment de temps en temps.'),
     EX('你常去健身房吗？——偶尔。', 'nǐ cháng qù jiàn shēn fáng ma? — ǒu ěr', 'Tu vas souvent à la salle de sport ? — Ça m’arrive.')],
    {'q': 'Quelle phrase est correcte ?', 'a': ['我偶尔喝酒。', '我喝酒偶尔。'], 'ok': 0,
     'why': '偶尔 est un adverbe : il se place devant le verbe.'}),

  ecran('忽然 et 突然 : tout à coup', [
    '<b>忽然</b> et <b>突然</b> disent qu’une chose arrive sans prévenir : 电话<b>忽然</b>响了 — <i>le téléphone a sonné tout à coup</i>. Le plus souvent, 了 suit.',
    'Comme adverbes, ils se valent : 天<b>突然</b>下雨了 se dit aussi 天忽然下雨了. Ils se placent devant le verbe, ou en tête pour mettre la surprise en avant : <b>忽然</b>，灯不亮了.',
    'La différence : 突然 est aussi un adjectif. Il prend 很, 太, 有点儿, comme 快 ou 好 : 这个消息太<b>突然</b>了 — <i>cette nouvelle est trop soudaine</i>. 忽然 ne le peut pas.',
    'Le français « soudain » est adjectif et adverbe à la fois ; en chinois, seul 突然 fait les deux. Après 得, même règle : 他走得很<b>突然</b>, jamais 他走得很忽然.'],
    [EX('电话忽然响了。', 'diàn huà hū rán xiǎng le', 'Le téléphone a sonné tout à coup.'),
     EX('天突然下雨了。', 'tiān tū rán xià yǔ le', 'Il s’est mis à pleuvoir tout à coup.'),
     EX('这个消息太突然了。', 'zhè ge xiāo xi tài tū rán le', 'Cette nouvelle est trop soudaine.',
        note='Adjectif : 突然 seulement.')],
    {'q': 'Pour « c’est trop soudain » :', 'a': ['这太突然了。', '这太忽然了。'], 'ok': 0,
     'why': '太 appelle un adjectif : 突然 l’est, 忽然 n’est qu’adverbe.'}),

  ecran('重新, 再, 再次 : refaire', [
    '<b>再</b> (fiche 206) répète une action plus tard, à l’identique : 请<b>再</b>说一遍 — <i>répétez, s’il vous plaît</i>. On refait la même chose une fois de plus.',
    '<b>重新</b> reprend depuis le début, souvent autrement, parce que la première fois n’allait pas : 写错了，<b>重新</b>写一遍吧 — <i>c’est faux, réécris-le</i>. 重 se lit ici <i>chóng</i>, et non <i>zhòng</i> comme dans 重要.',
    'Au passé, 再 ne va plus : une répétition accomplie prend 又⋯了 (fiche 303). 重新, lui, reste : 电脑坏了，我只好<b>重新</b>写了一遍 — <i>l’ordinateur a planté, j’ai dû tout réécrire</i>.',
    '<b>再次</b> veut dire « une nouvelle fois », sur un ton plus soutenu : discours, courriels, annonces. 最后，我<b>再次</b>感谢大家 — <i>pour finir, merci encore à tous</i>. Dans la conversation, 再 suffit.'],
    [EX('请再说一遍。', 'qǐng zài shuō yí biàn', 'Répétez, s’il vous plaît.'),
     EX('写错了，重新写一遍吧。', 'xiě cuò le, chóng xīn xiě yí biàn ba', 'C’est faux, réécris-le.'),
     EX('电脑坏了，我只好重新写了一遍。', 'diàn nǎo huài le, wǒ zhǐ hǎo chóng xīn xiě le yí biàn', 'L’ordinateur a planté, j’ai dû tout réécrire.'),
     EX('最后，我再次感谢大家。', 'zuì hòu, wǒ zài cì gǎn xiè dà jiā', 'Pour finir, merci encore à tous.')],
    {'q': '« J’ai dû tout réécrire » (c’est fait) :', 'a': ['我只好重新写了一遍。', '我只好再写了一遍。'], 'ok': 0,
     'why': '再 annonce une répétition à venir ; au passé, 重新 reste possible, 再 non.'}),

  ecran('老 : tout le temps, et ça agace', [
    'Devant un verbe, <b>老</b> veut dire « sans arrêt », « tout le temps », avec une pointe d’agacement : 你怎么<b>老</b>迟到？ — <i>pourquoi es-tu toujours en retard ?</i>',
    'C’est le caractère de 老师 et de 老朋友, mais ici il est adverbe et se place devant le verbe : 他<b>老</b>说这句话 — <i>il répète sans cesse cette phrase</i>.',
    '总是 (fiche 327) constate une habitude, sans jugement ; 老 se plaint. 她<b>总是</b>七点起床 décrit, 她<b>老</b>玩手机 reproche.',
    'Avec la négation, 老不 dit un refus qui dure : 他<b>老</b>不接电话 — <i>il ne répond jamais au téléphone</i>. Le reproche vise souvent une promesse : 他<b>老</b>说要请我吃饭.'],
    [EX('你怎么老迟到？', 'nǐ zěn me lǎo chí dào', 'Pourquoi es-tu toujours en retard ?'),
     EX('他老说这句话。', 'tā lǎo shuō zhè jù huà', 'Il répète sans cesse cette phrase.'),
     EX('他老不接电话。', 'tā lǎo bù jiē diàn huà', 'Il ne répond jamais au téléphone.')],
    {'q': 'Laquelle de ces phrases fait un reproche ?', 'a': ['她老玩手机。', '她总是七点起床。'], 'ok': 0,
     'why': '老 devant le verbe se plaint d’une habitude ; 总是 la constate.'}),

  ecran('故意 : exprès', [
    '<b>故意</b> veut dire « exprès », « délibérément ». Il se place devant le verbe : 他<b>故意</b>不接我的电话 — <i>il ne répond pas à mes appels, exprès</i>.',
    'Pour nier, le chinois dit « ce n’est pas exprès » : 我<b>不是故意的</b> — <i>je ne l’ai pas fait exprès</i>. Le moule 不是⋯的 est obligatoire : on ne dit jamais 我不故意.',
    'Le même moule, sans 不, sert à accuser : 你是<b>故意</b>的吧？ — <i>tu l’as fait exprès, avoue</i>. 是⋯的 met l’intention en relief.',
    'Le français place « exprès » après le verbe : « il parle lentement exprès ». Le chinois le met devant : 她<b>故意</b>说得很慢.'],
    [EX('他故意不接我的电话。', 'tā gù yì bù jiē wǒ de diàn huà', 'Il ne répond pas à mes appels, exprès.'),
     EX('我不是故意的。', 'wǒ bú shì gù yì de', 'Je ne l’ai pas fait exprès.'),
     EX('你是故意的吧？', 'nǐ shì gù yì de ba', 'Tu l’as fait exprès, avoue.')],
    {'q': '« Je ne l’ai pas fait exprès » :', 'a': ['我不是故意的。', '我不故意的。'], 'ok': 0,
     'why': '故意 se nie avec le moule 不是⋯的.'}),

  ecran('互相 et 相互 : l’un l’autre', [
    '<b>互相</b> dit que l’action va dans les deux sens : 我们<b>互相</b>帮助 — <i>nous nous entraidons</i>. Il se place devant le verbe.',
    'Le sujet est donc au pluriel, et le verbe n’a pas d’objet. Le français dit « se » ou « l’un l’autre » ; le chinois ne dit rien : 我们互相帮助, jamais 我们互相帮助我们.',
    'Le verbe peut garder un complément : 他们<b>互相</b>看了一眼 — <i>ils ont échangé un regard</i>. De même, 我们<b>互相</b>介绍了一下.',
    '<b>相互</b> a le même sens, en plus écrit. Il se place aussi devant un nom, ce que 互相 ne fait pas : 两国的<b>相互</b>关系 — <i>les relations entre les deux pays</i>. À l’oral, gardez 互相.'],
    [EX('我们互相帮助。', 'wǒ men hù xiāng bāng zhù', 'Nous nous entraidons.'),
     EX('他们互相看了一眼。', 'tā men hù xiāng kàn le yì yǎn', 'Ils ont échangé un regard.'),
     EX('两国的相互关系很好。', 'liǎng guó de xiāng hù guān xì hěn hǎo', 'Les relations entre les deux pays sont bonnes.',
        note='Écrit : 相互 devant un nom. À l’oral, 互相 devant un verbe.')],
    {'q': 'Quelle phrase est correcte ?', 'a': ['我们互相帮助。', '我互相帮助你。'], 'ok': 0,
     'why': '互相 veut un sujet pluriel et pas d’objet : l’action va de l’un à l’autre.'}),

  ecran('À lire : 将, 将要, 已', [
    'Dans les annonces, la presse ou les courriers, vous lirez <b>将</b> pour le futur : 会议<b>将</b>在明天上午举行 — <i>la réunion se tiendra demain matin</i>. À l’oral : 会议明天上午开.',
    '<b>将要</b> annonce que c’est imminent, comme 就要⋯了 (fiche 303) : 飞机<b>将要</b>起飞 — <i>l’avion va décoller</i>. À l’oral : 飞机就要起飞了.',
    '<b>已</b> est le 已经 de l’écrit, en une seule syllabe : 他<b>已</b>离开北京 — <i>il a déjà quitté Pékin</i>. À l’oral : 他已经离开北京了.',
    'Ces trois mots se lisent, ils ne se disent pas : en conversation, ils sonnent comme un journal télévisé. Reconnaissez-les, puis répondez avec 要, 就要⋯了 ou 已经 : 我已经知道了.'],
    [EX('会议将在明天上午举行。', 'huì yì jiāng zài míng tiān shàng wǔ jǔ xíng', 'La réunion se tiendra demain matin.',
        note='Écrit. À l’oral : 会议明天上午开。'),
     EX('飞机将要起飞。', 'fēi jī jiāng yào qǐ fēi', 'L’avion va décoller.',
        note='Écrit. À l’oral : 飞机就要起飞了。'),
     EX('他已离开北京。', 'tā yǐ lí kāi Běi jīng', 'Il a déjà quitté Pékin.',
        note='Écrit. À l’oral : 他已经离开北京了。')],
    {'q': '飞机将要起飞 se dit, à l’oral :', 'a': ['飞机就要起飞了。', '飞机将起飞了。'], 'ok': 0,
     'why': '将要 est écrit ; à l’oral, l’imminence se dit 就要⋯了.'}),

  ecran('À l’oral — 不是故意的, 怎么老, 太突然了', [
    'Une excuse tient en quelques mots : 对不起，我真<b>不是故意的</b>！ 真 insiste sur votre bonne foi.',
    'Le reproche commence par 怎么 et s’appuie sur 老 : 你怎么<b>老</b>这样？ — <i>pourquoi tu fais toujours ça ?</i>',
    'La surprise passe par 突然, l’adjectif, souvent avec 也太⋯了吧 : 这也太<b>突然</b>了吧！ — <i>c’est un peu brusque, non ?</i>',
    'Pour rassurer quelqu’un, 偶尔 suffit : <b>偶尔</b>一次，没关系 — <i>une fois de temps en temps, ce n’est pas grave</i>.'],
    [EX('对不起，我真不是故意的！', 'duì bu qǐ, wǒ zhēn bú shì gù yì de', 'Pardon, je ne l’ai vraiment pas fait exprès !', reg='oral'),
     EX('你怎么老这样？', 'nǐ zěn me lǎo zhè yàng', 'Pourquoi tu fais toujours ça ?', reg='oral'),
     EX('这也太突然了吧！', 'zhè yě tài tū rán le ba', 'C’est un peu brusque, non ?', reg='oral'),
     EX('偶尔一次，没关系。', 'ǒu ěr yí cì, méi guān xi', 'Une fois de temps en temps, ce n’est pas grave.', reg='oral')],
    {'q': 'Vous avez marché sur le pied de quelqu’un. Vous dites :', 'a': ['对不起，我不是故意的！', '对不起，我没有故意！'], 'ok': 0,
     'why': 'L’excuse passe par le moule 不是故意的.'},
    reg='oral'),
]

# ---------------------------------------------------------------------
# Tableau, piège
# ---------------------------------------------------------------------
tableau = {'cols': ['Construction', 'Exemple', 'Ce qu’elle fait'], 'rows': [
  ['按时 + verbe', '你要按时吃药', 'À l’heure prévue'],
  ['没有按时 + verbe', '他没有按时交房租', 'La négation devant 按时'],
  ['偶尔 + verbe', '我偶尔喝一点儿酒', 'De temps en temps'],
  ['不常⋯，只是偶尔⋯', '我不常看电视，只是偶尔看一会儿', 'Nuancer une négation'],
  ['偶尔 (réponse seule)', '你常去健身房吗？——偶尔。', 'Ça m’arrive'],
  ['忽然 + verbe + 了', '电话忽然响了', 'Tout à coup'],
  ['突然 + verbe + 了', '天突然下雨了', 'Le même sens, en adverbe'],
  ['忽然，⋯ (en tête)', '忽然，灯不亮了', 'La surprise d’abord'],
  ['太 / 很 + 突然', '这个消息太突然了', '突然 adjectif ; jamais 忽然'],
  ['verbe + 得很突然', '他走得很突然', '突然 après 得'],
  ['再 + verbe (fiche 206)', '请再说一遍', 'Une fois de plus, à l’identique'],
  ['重新 + verbe', '写错了，重新写一遍吧', 'Reprendre depuis le début'],
  ['重新 + verbe + 了', '我只好重新写了一遍', 'Au passé : 重新, pas 再'],
  ['又 + verbe + 了 (fiche 303)', '你怎么又迟到了？', 'Une répétition déjà arrivée'],
  ['再次 + verbe', '最后，我再次感谢大家', 'Une nouvelle fois, ton soutenu'],
  ['老 + verbe', '你怎么老迟到？', 'Sans arrêt, avec agacement'],
  ['老不 + verbe', '他老不接电话', 'Un refus qui dure'],
  ['总是 + verbe (fiche 327)', '她总是七点起床', 'Une habitude, sans jugement'],
  ['故意 + verbe', '他故意不接我的电话', 'Exprès'],
  ['不是故意的', '我不是故意的', 'Pas exprès ; jamais 不故意'],
  ['互相 + verbe', '我们互相帮助', 'L’un l’autre, sans objet'],
  ['互相 + verbe + complément', '他们互相看了一眼', 'Échanger un regard'],
  ['相互 + nom (écrit)', '两国的相互关系', 'Devant un nom ; à l’oral, 互相'],
  ['将 + verbe (écrit)', '会议将在明天上午举行', 'Le futur ; à l’oral, sans mot'],
  ['将要 + verbe (écrit)', '飞机将要起飞', 'Imminent ; à l’oral, 就要⋯了'],
  ['已 + verbe (écrit)', '他已离开北京', 'Déjà ; à l’oral, 已经⋯了'],
]}

piege = {
  'bad': {'hz': '这个消息很忽然。', 'py': 'zhè ge xiāo xi hěn hū rán'},
  'good': {'hz': '这个消息很突然。', 'py': 'zhè ge xiāo xi hěn tū rán'},
  'why': 'En français, « soudain » est à la fois adjectif (« une nouvelle soudaine ») et adverbe (« soudain, il est parti »). En chinois, 忽然 n’est qu’adverbe : il se place devant un verbe, 他忽然走了. Dès que le mot suit 很, 太 ou 得, il faut un adjectif, et seul 突然 en est un : 这个消息很突然, 他走得很突然. Dans le doute, 突然 marche partout.'}
assert_py(piege['bad']['hz'], piege['bad']['py']); assert_py(piege['good']['hz'], piege['good']['py'])
lectures(piege['bad']['hz'], piege['bad']['py']); lectures(piege['good']['hz'], piege['good']['py'])
lectures('他忽然走了', 'tā hū rán zǒu le'); lectures('他走得很突然', 'tā zǒu de hěn tū rán')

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
  B([('你', 'nǐ'), ('要', 'yào'), ('按时', 'àn shí'), ('吃药', 'chī yào'), '。'], 2, 'Il faut prendre tes médicaments à heure fixe.'),
  B([('他', 'tā'), ('没有', 'méi yǒu'), ('按时', 'àn shí'), ('交房租', 'jiāo fáng zū'), '。'], 2, 'Il n’a pas payé son loyer à temps.'),
  B([('我', 'wǒ'), ('偶尔', 'ǒu ěr'), ('喝', 'hē'), ('一点儿酒', 'yì diǎnr jiǔ'), '。'], 1, 'Je bois un peu d’alcool de temps en temps.'),
  B([('我', 'wǒ'), ('不常', 'bù cháng'), ('看电视', 'kàn diàn shì'), '，', ('只是', 'zhǐ shì'), ('偶尔', 'ǒu ěr'), ('看', 'kàn'), ('一会儿', 'yí huìr'), '。'], 5, 'Je ne regarde pas souvent la télévision, juste un moment de temps en temps.'),
  B([('电话', 'diàn huà'), ('忽然', 'hū rán'), ('响了', 'xiǎng le'), '。'], 1, 'Le téléphone a sonné tout à coup.'),
  B([('天', 'tiān'), ('突然', 'tū rán'), ('下雨了', 'xià yǔ le'), '。'], 1, 'Il s’est mis à pleuvoir tout à coup.'),
  B([('这个消息', 'zhè ge xiāo xi'), ('太', 'tài'), ('突然', 'tū rán'), ('了', 'le'), '。'], 2, 'Cette nouvelle est trop soudaine.'),
  B([('写错了', 'xiě cuò le'), '，', ('重新', 'chóng xīn'), ('写', 'xiě'), ('一遍', 'yí biàn'), ('吧', 'ba'), '。'], 2, 'C’est faux, réécris-le.'),
  B([('请', 'qǐng'), ('再', 'zài'), ('说', 'shuō'), ('一遍', 'yí biàn'), '。'], 1, 'Répétez, s’il vous plaît.'),
  B([('电脑', 'diàn nǎo'), ('坏了', 'huài le'), '，', ('我', 'wǒ'), ('只好', 'zhǐ hǎo'), ('重新', 'chóng xīn'), ('写了', 'xiě le'), ('一遍', 'yí biàn'), '。'], 5, 'L’ordinateur a planté, j’ai dû tout réécrire.'),
  B([('最后', 'zuì hòu'), '，', ('我', 'wǒ'), ('再次', 'zài cì'), ('感谢', 'gǎn xiè'), ('大家', 'dà jiā'), '。'], 3, 'Pour finir, merci encore à tous.'),
  B([('你', 'nǐ'), ('怎么', 'zěn me'), ('老', 'lǎo'), ('迟到', 'chí dào'), '？'], 2, 'Pourquoi es-tu toujours en retard ?'),
  B([('他', 'tā'), ('老', 'lǎo'), ('不接', 'bù jiē'), ('电话', 'diàn huà'), '。'], 1, 'Il ne répond jamais au téléphone.'),
  B([('他', 'tā'), ('故意', 'gù yì'), ('不接', 'bù jiē'), ('我的电话', 'wǒ de diàn huà'), '。'], 1, 'Il ne répond pas à mes appels, exprès.'),
  B([('我', 'wǒ'), ('不是', 'bú shì'), ('故意', 'gù yì'), ('的', 'de'), '。'], 2, 'Je ne l’ai pas fait exprès.'),
  B([('我们', 'wǒ men'), ('互相', 'hù xiāng'), ('帮助', 'bāng zhù'), '。'], 1, 'Nous nous entraidons.'),
  B([('他们', 'tā men'), ('互相', 'hù xiāng'), ('看了', 'kàn le'), ('一眼', 'yì yǎn'), '。'], 1, 'Ils ont échangé un regard.'),
  B([('这', 'zhè'), ('也', 'yě'), ('太', 'tài'), ('突然', 'tū rán'), ('了', 'le'), ('吧', 'ba'), '！'], 3, 'C’est un peu brusque, non ?', reg='oral'),
]
leurres = ['为了', '一边', '把', '往', '向', '关于', '而是', '离', '虽然', '因为', '跟', '比']
equiv = [['忽然', '突然']]

# ---------------------------------------------------------------------
# Gabarits
# ---------------------------------------------------------------------
gabarits = []

# 1. Écran 1 — sujet + (每天都 / 从来不 / 没有 / 一直) + 按时 + verbe
gabarits.append(gab(
  [S('s'), S('m'), T('按时', 'àn shí'), S('v'), P('。')],
  '… … à l’heure prévue.',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('我哥哥', 'wǒ gē ge', 'mon grand frère'), ('她', 'tā', 'elle')),
   'm': col(('每天都', 'měi tiān dōu', 'tous les jours'), ('每天都', 'měi tiān dōu', 'tous les jours'),
            ('从来不', 'cóng lái bú', 'jamais'), ('一直', 'yì zhí', 'toujours'),
            ('没有', 'méi yǒu', 'pas'), ('每天都', 'měi tiān dōu', 'tous les jours'),
            ('从来不', 'cóng lái bú', 'jamais'), ('没有', 'méi yǒu', 'pas'),
            ('每个月都', 'měi ge yuè dōu', 'tous les mois'), ('没有', 'méi yǒu', 'pas'),
            ('一直', 'yì zhí', 'toujours'), ('从来不', 'cóng lái bú', 'jamais')),
   'v': col(('吃药', 'chī yào', 'prendre ses médicaments'), ('起床', 'qǐ chuáng', 'se lever'),
            ('吃饭', 'chī fàn', 'manger'), ('交房租', 'jiāo fáng zū', 'payer le loyer'),
            ('到', 'dào', 'arriver'), ('上班', 'shàng bān', 'aller au travail'),
            ('睡觉', 'shuì jiào', 'se coucher'), ('还钱', 'huán qián', 'rendre l’argent'),
            ('交房租', 'jiāo fáng zū', 'payer le loyer'), ('完成工作', 'wán chéng gōng zuò', 'finir le travail'),
            ('吃早饭', 'chī zǎo fàn', 'prendre le petit déjeuner'), ('回家', 'huí jiā', 'rentrer'))},
  [['m', 'v']], ['s']))

# 2. Écran 2 — sujet + 不常 + V，只是偶尔 + V + quantité
gabarits.append(gab(
  [S('s'), T('不常', 'bù cháng'), S('v'), P('，'), T('只是', 'zhǐ shì'), T('偶尔', 'ǒu ěr'), S('w'), P('。')],
  '… ne … pas souvent, juste … de temps en temps.',
  {'s': liste(('我', 'wǒ', 'je'), ('我爸爸', 'wǒ bà ba', 'mon père'), ('她', 'tā', 'elle')),
   'v': col(('喝酒', 'hē jiǔ', 'boire de l’alcool'), ('做饭', 'zuò fàn', 'cuisiner'),
            ('看电视', 'kàn diàn shì', 'regarder la télévision'), ('吃甜的', 'chī tián de', 'manger sucré'),
            ('去电影院', 'qù diàn yǐng yuàn', 'aller au cinéma'), ('坐出租车', 'zuò chū zū chē', 'prendre le taxi'),
            ('喝咖啡', 'hē kā fēi', 'boire du café'), ('上网买衣服', 'shàng wǎng mǎi yī fu', 'acheter des vêtements en ligne'),
            ('吃外卖', 'chī wài mài', 'manger des plats livrés'), ('去健身房', 'qù jiàn shēn fáng', 'aller à la salle de sport'),
            ('玩游戏', 'wán yóu xì', 'jouer aux jeux vidéo'), ('去爬山', 'qù pá shān', 'faire de la randonnée')),
   'w': col(('喝一点儿', 'hē yì diǎnr', 'en boire un peu'), ('做一次', 'zuò yí cì', 'cuisiner une fois'),
            ('看一会儿', 'kàn yí huìr', 'la regarder un moment'), ('吃一块蛋糕', 'chī yí kuài dàn gāo', 'manger une part de gâteau'),
            ('去一次', 'qù yí cì', 'y aller une fois'), ('坐一次', 'zuò yí cì', 'le prendre une fois'),
            ('喝一杯', 'hē yì bēi', 'en boire une tasse'), ('买一件', 'mǎi yí jiàn', 'en acheter un'),
            ('吃一次', 'chī yí cì', 'en manger une fois'), ('去一下', 'qù yí xià', 'y passer'),
            ('玩一会儿', 'wán yí huìr', 'jouer un moment'), ('去一次', 'qù yí cì', 'y aller une fois'))},
  [['v', 'w']], ['s']))

# 3. Écran 3 — moment，sujet + 忽然 / 突然 + événement
gabarits.append(gab(
  [S('x'), P('，'), S('s'), S('a'), S('v'), P('。')],
  '…, … tout à coup.',
  {'x': liste(('刚才', 'gāng cái', 'tout à l’heure'), ('昨天晚上', 'zuó tiān wǎn shang', 'hier soir')),
   'a': liste(('忽然', 'hū rán', 'tout à coup'), ('突然', 'tū rán', 'tout à coup')),
   's': col(('外面', 'wài miàn', 'dehors'), ('电话', 'diàn huà', 'le téléphone'),
            ('灯', 'dēng', 'la lumière'), ('他', 'tā', 'il'),
            ('孩子', 'hái zi', 'l’enfant'), ('车', 'chē', 'la voiture'),
            ('她', 'tā', 'elle'), ('我', 'wǒ', 'je'),
            ('风', 'fēng', 'le vent'), ('门', 'mén', 'la porte'),
            ('狗', 'gǒu', 'le chien'), ('手机', 'shǒu jī', 'le téléphone')),
   'v': col(('下雨了', 'xià yǔ le', 'il s’est mis à pleuvoir'), ('响了', 'xiǎng le', 'a sonné'),
            ('不亮了', 'bú liàng le', 's’est éteinte'), ('哭了', 'kū le', 'a pleuré'),
            ('笑了', 'xiào le', 'a ri'), ('停了', 'tíng le', 's’est arrêtée'),
            ('不说话了', 'bù shuō huà le', 's’est tue'), ('想起一件事', 'xiǎng qǐ yí jiàn shì', 'me suis souvenu de quelque chose'),
            ('大了', 'dà le', 'a forci'), ('开了', 'kāi le', 's’est ouverte'),
            ('叫了', 'jiào le', 'a aboyé'), ('没电了', 'méi diàn le', 'n’avait plus de batterie'))},
  [['s', 'v']], ['x', 'a']))

# 4. Écran 3 — …，X 太突然了！ (oral : 突然 adjectif)
gabarits.append(gab(
  [S('x'), P('，'), S('n'), T('太突然了', 'tài tū rán le'), P('！')],
  '…, … trop soudain !',
  {'x': liste(('说实话', 'shuō shí huà', 'à vrai dire'), ('哎呀', 'āi yā', 'oh là là'), ('真的', 'zhēn de', 'vraiment')),
   'n': liste(('这个消息', 'zhè ge xiāo xi', 'cette nouvelle'), ('这件事', 'zhè jiàn shì', 'cette affaire'),
              ('他的决定', 'tā de jué dìng', 'sa décision'), ('他走得', 'tā zǒu de', 'il est parti'),
              ('你来得', 'nǐ lái de', 'tu es arrivé'), ('事情来得', 'shì qing lái de', 'les choses sont arrivées'),
              ('这个变化', 'zhè ge biàn huà', 'ce changement'), ('这次搬家', 'zhè cì bān jiā', 'ce déménagement'))},
  [], ['x', 'n'], reg='oral'))

# 5. Écran 4 — situation，你 / 我们 + 再 ou 重新 + verbe + 吧
gabarits.append(gab(
  [S('r'), P('，'), S('s'), S('v'), T('吧', 'ba'), P('。')],
  '…, … (refaire à l’identique : 再 ; reprendre à zéro : 重新).',
  {'s': liste(('你', 'nǐ', 'tu'), ('我们', 'wǒ men', 'nous'), ('咱们', 'zán men', 'nous')),
   'r': col(('写错了', 'xiě cuò le', 'c’est mal écrit'), ('这个计划不行', 'zhè ge jì huà bù xíng', 'ce projet ne va pas'),
            ('照片没拍好', 'zhào piàn méi pāi hǎo', 'la photo est ratée'), ('这首歌真好听', 'zhè shǒu gē zhēn hǎo tīng', 'cette chanson est si belle'),
            ('衣服没洗干净', 'yī fu méi xǐ gān jìng', 'le linge n’est pas propre'), ('票买错了', 'piào mǎi cuò le', 'on a pris le mauvais billet'),
            ('这部电影真不错', 'zhè bù diàn yǐng zhēn bú cuò', 'ce film est vraiment bien'), ('太晚了', 'tài wǎn le', 'il est trop tard'),
            ('菜凉了', 'cài liáng le', 'le plat a refroidi'), ('这里没有', 'zhè lǐ méi yǒu', 'ce n’est pas ici'),
            ('第一次没做好', 'dì yī cì méi zuò hǎo', 'la première fois était ratée'), ('号码打错了', 'hào mǎ dǎ cuò le', 'c’était un faux numéro')),
   'v': col(('重新写一遍', 'chóng xīn xiě yí biàn', 'réécrire'), ('重新做一个', 'chóng xīn zuò yí ge', 'en faire un autre'),
            ('重新拍一张', 'chóng xīn pāi yì zhāng', 'en reprendre une'), ('再听一遍', 'zài tīng yí biàn', 'la réécouter'),
            ('重新洗一遍', 'chóng xīn xǐ yí biàn', 'le relaver'), ('重新买一张', 'chóng xīn mǎi yì zhāng', 'en racheter un'),
            ('再看一遍', 'zài kàn yí biàn', 'le revoir'), ('明天再说', 'míng tiān zài shuō', 'en reparler demain'),
            ('再热一下', 'zài rè yí xià', 'le réchauffer'), ('再找找', 'zài zhǎo zhao', 'chercher encore'),
            ('重新来一次', 'chóng xīn lái yí cì', 'tout recommencer'), ('重新打一次', 'chóng xīn dǎ yí cì', 'refaire le numéro'))},
  [['r', 'v']], ['s']))

# 6. Écran 4 — situation，sujet + 只好重新 + V了 + quantité (passé)
gabarits.append(gab(
  [S('r'), P('，'), S('s'), T('只好', 'zhǐ hǎo'), T('重新', 'chóng xīn'), S('v'), P('。')],
  '…, … a dû tout reprendre.',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('她', 'tā', 'elle')),
   'r': col(('文件没保存', 'wén jiàn méi bǎo cún', 'le fichier n’était pas enregistré'), ('菜做咸了', 'cài zuò xián le', 'le plat était trop salé'),
            ('票丢了', 'piào diū le', 'le billet était perdu'), ('手机坏了', 'shǒu jī huài le', 'le téléphone était cassé'),
            ('照片没拍好', 'zhào piàn méi pāi hǎo', 'la photo était ratée'), ('工作没了', 'gōng zuò méi le', 'l’emploi était perdu'),
            ('地址写错了', 'dì zhǐ xiě cuò le', 'l’adresse était fausse'), ('表填错了', 'biǎo tián cuò le', 'le formulaire était mal rempli'),
            ('第一次没考好', 'dì yī cì méi kǎo hǎo', 'le premier examen était raté'), ('房间没打扫干净', 'fáng jiān méi dǎ sǎo gān jìng', 'la chambre n’était pas propre'),
            ('歌没唱好', 'gē méi chàng hǎo', 'la chanson était ratée'), ('字写得太小了', 'zì xiě de tài xiǎo le', 'l’écriture était trop petite')),
   'v': col(('写了一遍', 'xiě le yí biàn', 'tout réécrire'), ('做了一个', 'zuò le yí ge', 'en refaire un'),
            ('买了一张', 'mǎi le yì zhāng', 'en racheter un'), ('买了一个', 'mǎi le yí ge', 'en racheter un'),
            ('拍了一张', 'pāi le yì zhāng', 'en reprendre une'), ('找了一份', 'zhǎo le yí fèn', 'en chercher un autre'),
            ('寄了一次', 'jì le yí cì', 'renvoyer le colis'), ('填了一张', 'tián le yì zhāng', 'en remplir un autre'),
            ('考了一次', 'kǎo le yí cì', 'repasser l’examen'), ('打扫了一遍', 'dǎ sǎo le yí biàn', 'refaire le ménage'),
            ('唱了一遍', 'chàng le yí biàn', 'la rechanter'), ('写了一遍', 'xiě le yí biàn', 'tout réécrire'))},
  [['r', 'v']], ['s']))

# 7. Écran 4 — 最后 / 在这里，我(们) + 再次 + formule
gabarits.append(gab(
  [S('x'), P('，'), S('s'), T('再次', 'zài cì'), S('v'), P('。')],
  '…, … une nouvelle fois ….',
  {'x': liste(('最后', 'zuì hòu', 'pour finir'), ('在这里', 'zài zhè lǐ', 'ici')),
   's': liste(('我', 'wǒ', 'je'), ('我们', 'wǒ men', 'nous')),
   'v': liste(('感谢大家', 'gǎn xiè dà jiā', 'remercier tout le monde'), ('向大家道歉', 'xiàng dà jiā dào qiàn', 'présenter nos excuses'),
              ('提醒大家', 'tí xǐng dà jiā', 'rappeler à tous'), ('欢迎大家', 'huān yíng dà jiā', 'souhaiter la bienvenue'),
              ('祝大家新年快乐', 'zhù dà jiā xīn nián kuài lè', 'souhaiter une bonne année'), ('感谢您的帮助', 'gǎn xiè nín de bāng zhù', 'vous remercier de votre aide'),
              ('请大家注意安全', 'qǐng dà jiā zhù yì ān quán', 'demander à tous la prudence'), ('向您表示感谢', 'xiàng nín biǎo shì gǎn xiè', 'vous dire merci'),
              ('欢迎各位', 'huān yíng gè wèi', 'souhaiter la bienvenue'), ('谢谢各位老师', 'xiè xie gè wèi lǎo shī', 'remercier les professeurs'),
              ('祝大家身体健康', 'zhù dà jiā shēn tǐ jiàn kāng', 'souhaiter une bonne santé'), ('感谢各位的支持', 'gǎn xiè gè wèi de zhī chí', 'remercier pour le soutien'))},
  [], ['x', 's', 'v']))

# 8. Écran 5 — 你怎么老 + V？ (oral)
gabarits.append(gab(
  [S('s'), T('怎么', 'zěn me'), T('老', 'lǎo'), S('v'), P('？')],
  'Pourquoi … tout le temps … ?',
  {'s': liste(('你', 'nǐ', 'tu'), ('你们', 'nǐ men', 'vous'), ('他', 'tā', 'il')),
   'v': liste(('迟到', 'chí dào', 'être en retard'), ('忘带钥匙', 'wàng dài yào shi', 'oublier les clés'),
              ('玩手机', 'wán shǒu jī', 'jouer sur le téléphone'), ('说这句话', 'shuō zhè jù huà', 'dire cette phrase'),
              ('问我', 'wèn wǒ', 'me demander'), ('吃外卖', 'chī wài mài', 'manger des plats livrés'),
              ('不接电话', 'bù jiē diàn huà', 'ne pas répondre au téléphone'), ('让我等', 'ràng wǒ děng', 'me faire attendre'),
              ('找我借钱', 'zhǎo wǒ jiè qián', 'm’emprunter de l’argent'), ('改主意', 'gǎi zhǔ yi', 'changer d’avis'),
              ('加班', 'jiā bān', 'faire des heures supplémentaires'), ('不吃早饭', 'bù chī zǎo fàn', 'sauter le petit déjeuner'))},
  [], ['s', 'v'], reg='oral'))

# 9. Écran 5 — X 老说要 V，可是一次也没 V 过 (oral)
gabarits.append(gab(
  [S('s'), T('老', 'lǎo'), T('说要', 'shuō yào'), S('v'), P('，'), T('可是', 'kě shì'), T('一次也没', 'yí cì yě méi'), S('w'), T('过', 'guo'), P('。')],
  '… dit tout le temps qu’il va …, mais ne l’a jamais fait.',
  {'s': liste(('他', 'tā', 'il'), ('我哥哥', 'wǒ gē ge', 'mon grand frère'), ('我男朋友', 'wǒ nán péng you', 'mon copain')),
   'v': col(('请我吃饭', 'qǐng wǒ chī fàn', 'm’inviter au restaurant'), ('带我去玩', 'dài wǒ qù wán', 'm’emmener en sortie'),
            ('来看我', 'lái kàn wǒ', 'venir me voir'), ('打扫房间', 'dǎ sǎo fáng jiān', 'ranger la chambre'),
            ('去健身房', 'qù jiàn shēn fáng', 'aller à la salle de sport'), ('给我打电话', 'gěi wǒ dǎ diàn huà', 'm’appeler'),
            ('做饭', 'zuò fàn', 'cuisiner'), ('还我钱', 'huán wǒ qián', 'me rendre l’argent'),
            ('去爬山', 'qù pá shān', 'faire de la randonnée'), ('学游泳', 'xué yóu yǒng', 'apprendre à nager'),
            ('换工作', 'huàn gōng zuò', 'changer de travail'), ('陪我逛街', 'péi wǒ guàng jiē', 'faire les magasins avec moi')),
   'w': col(('请', 'qǐng', 'invité'), ('带', 'dài', 'emmené'),
            ('来', 'lái', 'venu'), ('打扫', 'dǎ sǎo', 'rangé'),
            ('去', 'qù', 'allé'), ('打', 'dǎ', 'appelé'),
            ('做', 'zuò', 'cuisiné'), ('还', 'huán', 'rendu'),
            ('去', 'qù', 'allé'), ('学', 'xué', 'appris'),
            ('换', 'huàn', 'changé'), ('陪', 'péi', 'accompagné'))},
  [['v', 'w']], ['s'], reg='oral'))

# 10. Écran 6 — 我觉得 + sujet + 故意 + V
gabarits.append(gab(
  [S('x'), S('s'), T('故意', 'gù yì'), S('v'), P('。')],
  '… … exprès.',
  {'x': liste(('我觉得', 'wǒ jué de', 'je trouve que'), ('我知道', 'wǒ zhī dào', 'je sais que'), ('我猜', 'wǒ cāi', 'je parie que')),
   's': liste(('他', 'tā', 'il'), ('她', 'tā', 'elle'), ('我儿子', 'wǒ ér zi', 'mon fils')),
   'v': liste(('不接我的电话', 'bù jiē wǒ de diàn huà', 'ne répond pas à mes appels'), ('没告诉我', 'méi gào su wǒ', 'ne m’a rien dit'),
              ('说得很慢', 'shuō de hěn màn', 'parle lentement'), ('走得很慢', 'zǒu de hěn màn', 'marche lentement'),
              ('不看我', 'bú kàn wǒ', 'ne me regarde pas'), ('来晚了', 'lái wǎn le', 'est arrivé en retard'),
              ('问这个问题', 'wèn zhè ge wèn tí', 'pose cette question'), ('不回我的消息', 'bù huí wǒ de xiāo xi', 'ne répond pas à mes messages'),
              ('少放了糖', 'shǎo fàng le táng', 'a mis moins de sucre'), ('输给了我', 'shū gěi le wǒ', 'a perdu contre moi'),
              ('坐在我旁边', 'zuò zài wǒ páng biān', 's’est assis à côté de moi'), ('大声说话', 'dà shēng shuō huà', 'parle fort'))},
  [], ['x', 's', 'v']))

# 11. Écran 6 — 对不起，我 + V，我不是故意的。 (oral)
gabarits.append(gab(
  [T('对不起', 'duì bu qǐ'), P('，'), T('我', 'wǒ'), S('v'), P('，'), S('e'), P('。')],
  'Pardon, je …, je ne l’ai pas fait exprès.',
  {'v': liste(('忘了你的生日', 'wàng le nǐ de shēng rì', 'ai oublié ton anniversaire'), ('踩了你的脚', 'cǎi le nǐ de jiǎo', 't’ai marché sur le pied'),
              ('来晚了', 'lái wǎn le', 'suis en retard'), ('拿错了你的伞', 'ná cuò le nǐ de sǎn', 'ai pris ton parapluie par erreur'),
              ('说错话了', 'shuō cuò huà le', 'ai dit une bêtise'), ('吃了你的蛋糕', 'chī le nǐ de dàn gāo', 'ai mangé ton gâteau'),
              ('弄坏了你的手机', 'nòng huài le nǐ de shǒu jī', 'ai cassé ton téléphone'), ('没看见你', 'méi kàn jiàn nǐ', 'ne t’ai pas vu'),
              ('忘了给你回电话', 'wàng le gěi nǐ huí diàn huà', 'ai oublié de te rappeler'), ('用了你的杯子', 'yòng le nǐ de bēi zi', 'ai pris ta tasse'),
              ('吵醒你了', 'chǎo xǐng nǐ le', 't’ai réveillé'), ('没听见你叫我', 'méi tīng jiàn nǐ jiào wǒ', 'ne t’ai pas entendu m’appeler')),
   'e': liste(('我不是故意的', 'wǒ bú shì gù yì de', 'je ne l’ai pas fait exprès'), ('我真不是故意的', 'wǒ zhēn bú shì gù yì de', 'je ne l’ai vraiment pas fait exprès'),
              ('我真的不是故意的', 'wǒ zhēn de bú shì gù yì de', 'vraiment, je ne l’ai pas fait exprès'))},
  [], ['v', 'e'], reg='oral'))

# 12. Écran 7 — sujet pluriel + 互相 + V
gabarits.append(gab(
  [S('s'), T('互相', 'hù xiāng'), S('v'), P('。')],
  '… … l’un l’autre.',
  {'s': liste(('我们', 'wǒ men', 'nous'), ('他们', 'tā men', 'ils'), ('我们俩', 'wǒ men liǎ', 'nous deux'),
              ('邻居们', 'lín jū men', 'les voisins'), ('同学们', 'tóng xué men', 'les camarades')),
   'v': liste(('帮助', 'bāng zhù', 's’entraider'), ('问好', 'wèn hǎo', 'se saluer poliment'),
              ('关心', 'guān xīn', 'veiller les uns sur les autres'), ('握了握手', 'wò le wò shǒu', 'se serrer la main'),
              ('照顾', 'zhào gu', 's’occuper les uns des autres'), ('看了一眼', 'kàn le yì yǎn', 'échanger un regard'),
              ('打了个招呼', 'dǎ le ge zhāo hu', 'se saluer'), ('介绍了一下', 'jiè shào le yí xià', 'se présenter'),
              ('送了礼物', 'sòng le lǐ wù', 'échanger des cadeaux'), ('尊重', 'zūn zhòng', 'se respecter'),
              ('鼓励', 'gǔ lì', 's’encourager'), ('留了电话', 'liú le diàn huà', 'échanger leurs numéros'))},
  [], ['s', 'v']))

# ---------------------------------------------------------------------
# Transformations (9), 改错 (8), réemplois (4)
# ---------------------------------------------------------------------
def TR(consigne, de, vers, fr, reg=None):
    d = {'consigne': consigne, 'de': EX(*de), 'vers': {'seg': seg(*vers), 'fr': fr}}
    if reg:
        d['reg'] = reg
    return d

transfo = [
  TR('Précisez que c’est à heure fixe, avec 按时', ('你要吃药。', 'nǐ yào chī yào', 'Il faut prendre tes médicaments.'),
     [('你', 'nǐ'), ('要', 'yào'), ('按时', 'àn shí'), ('吃药', 'chī yào'), '。'], 'Il faut prendre tes médicaments à heure fixe.'),
  TR('Mettez la phrase à la forme négative', ('他按时交了房租。', 'tā àn shí jiāo le fáng zū', 'Il a payé son loyer à temps.'),
     [('他', 'tā'), ('没有', 'méi yǒu'), ('按时', 'àn shí'), ('交房租', 'jiāo fáng zū'), '。'], 'Il n’a pas payé son loyer à temps.'),
  TR('Réagissez avec 突然, l’adjectif, après 得', ('他突然走了。', 'tā tū rán zǒu le', 'Il est parti tout à coup.'),
     [('他', 'tā'), ('走得', 'zǒu de'), ('太突然了', 'tài tū rán le'), '。'], 'Il est parti trop brusquement.'),
  TR('Reprenez tout depuis le début, avec 重新', ('我们开始吧。', 'wǒ men kāi shǐ ba', 'Commençons.'),
     [('我们', 'wǒ men'), ('重新', 'chóng xīn'), ('开始', 'kāi shǐ'), ('吧', 'ba'), '。'], 'Recommençons depuis le début.'),
  TR('Dites-le sur un ton plus soutenu, avec 再次', ('最后，再谢谢大家。', 'zuì hòu, zài xiè xie dà jiā', 'Pour finir, merci encore à tous.'),
     [('最后', 'zuì hòu'), '，', ('我', 'wǒ'), ('再次', 'zài cì'), ('感谢', 'gǎn xiè'), ('大家', 'dà jiā'), '。'], 'Pour finir, je remercie une nouvelle fois tout le monde.'),
  TR('Ce n’est pas la première fois : reprochez l’habitude avec 老', ('你怎么又迟到了？', 'nǐ zěn me yòu chí dào le', 'Comment, tu es encore en retard ?'),
     [('你', 'nǐ'), ('怎么', 'zěn me'), ('老', 'lǎo'), ('迟到', 'chí dào'), '？'], 'Pourquoi es-tu toujours en retard ?', reg='oral'),
  TR('Dites-le en une phrase, avec 互相', ('我帮助他，他也帮助我。', 'wǒ bāng zhù tā, tā yě bāng zhù wǒ', 'Je l’aide, et il m’aide aussi.'),
     [('我们', 'wǒ men'), ('互相', 'hù xiāng'), ('帮助', 'bāng zhù'), '。'], 'Nous nous entraidons.'),
  TR('Dites-le à l’oral, à la place de 已', ('他已离开北京。', 'tā yǐ lí kāi Běi jīng', 'Il a déjà quitté Pékin.'),
     [('他', 'tā'), ('已经', 'yǐ jīng'), ('离开', 'lí kāi'), ('北京', 'Běi jīng'), ('了', 'le'), '。'], 'Il a déjà quitté Pékin.'),
  TR('Dites-le à l’oral, à la place de 将要', ('飞机将要起飞。', 'fēi jī jiāng yào qǐ fēi', 'L’avion va décoller.'),
     [('飞机', 'fēi jī'), ('就要', 'jiù yào'), ('起飞', 'qǐ fēi'), ('了', 'le'), '。'], 'L’avion va décoller.'),
]

def FX(toks, bad, bon, why):
    s = seg(*toks)
    assert s[bad]['p']
    return {'seg': s, 'bad': bad, 'bon': bon, 'why': why}

fixes = [
  FX([('这个消息', 'zhè ge xiāo xi'), ('很', 'hěn'), ('忽然', 'hū rán'), '。'], 2, '这个消息很突然。',
     '忽然 n’est qu’adverbe. Après 很, il faut un adjectif : 突然.'),
  FX([('他', 'tā'), ('走得', 'zǒu de'), ('很', 'hěn'), ('忽然', 'hū rán'), '。'], 3, '他走得很突然。',
     'Après 得, il faut un adjectif : seul 突然 en est un.'),
  FX([('我', 'wǒ'), ('不', 'bú'), ('故意', 'gù yì'), ('的', 'de'), '。'], 1, '我不是故意的。',
     '故意 se nie avec le moule 不是⋯的 : 我不是故意的.'),
  FX([('我们', 'wǒ men'), ('互相', 'hù xiāng'), ('帮助', 'bāng zhù'), ('我们', 'wǒ men'), '。'], 3, '我们互相帮助。',
     '互相 dit déjà « l’un l’autre » : le verbe ne prend pas d’objet.'),
  FX([('电脑', 'diàn nǎo'), ('坏了', 'huài le'), '，', ('我', 'wǒ'), ('只好', 'zhǐ hǎo'), ('再', 'zài'), ('写了', 'xiě le'), ('一遍', 'yí biàn'), '。'], 5, '电脑坏了，我只好重新写了一遍。',
     '再 ne raconte pas le passé. Pour une reprise accomplie, prenez 重新.'),
  FX([('他', 'tā'), ('按时', 'àn shí'), ('没有', 'méi yǒu'), ('交房租', 'jiāo fáng zū'), '。'], 2, '他没有按时交房租。',
     'La négation se place devant 按时 : 没有按时交房租.'),
  FX([('你', 'nǐ'), ('要', 'yào'), ('吃药', 'chī yào'), ('按时', 'àn shí'), '。'], 3, '你要按时吃药。',
     'Le français dit « à l’heure » après le verbe ; 按时 se place devant : 按时吃药.'),
  FX([('我', 'wǒ'), ('喝酒', 'hē jiǔ'), ('偶尔', 'ǒu ěr'), '。'], 2, '我偶尔喝酒。',
     '偶尔 est un adverbe : il précède le verbe.'),
]

reemploi = [
  {'q': 'Votre ami arrive encore en retard au rendez-vous, comme chaque fois. Faites-lui un reproche.',
   'verif': [{'type': 'contient', 'v': '老', 'msg': 'L’habitude qui agace : 老 devant le verbe.'},
             {'type': 'contient', 'v': '怎么', 'msg': 'Le reproche s’ouvre par 怎么.'}],
   'modeles': [EX('你怎么老迟到？', 'nǐ zěn me lǎo chí dào', 'Pourquoi es-tu toujours en retard ?', reg='oral'),
               EX('你怎么老让我等啊？', 'nǐ zěn me lǎo ràng wǒ děng a', 'Pourquoi tu me fais toujours attendre ?', reg='oral')],
   'criteres': ['怎么 + 老 + verbe', '老 devant le verbe', 'Point d’interrogation : c’est un reproche']},
  {'q': 'Vous avez cassé par accident la tasse d’une collègue. Excusez-vous.',
   'verif': [{'type': 'contient', 'v': '不是故意的', 'msg': 'L’excuse : 不是故意的.'}],
   'modeles': [EX('对不起，我不是故意的。', 'duì bu qǐ, wǒ bú shì gù yì de', 'Pardon, je ne l’ai pas fait exprès.', reg='oral'),
               EX('真不好意思，我真不是故意的！', 'zhēn bù hǎo yì si, wǒ zhēn bú shì gù yì de', 'Je suis vraiment désolé, je ne l’ai vraiment pas fait exprès !', reg='oral')],
   'criteres': ['不是⋯的, jamais 不故意', '对不起 ou 不好意思 pour commencer', '真 pour insister']},
  {'q': 'Le médecin vous a prescrit des médicaments. Expliquez à un ami ce que vous devez faire.',
   'verif': [{'type': 'contient', 'v': '按时', 'msg': 'À l’heure prévue : 按时.'},
             {'type': 'contient', 'v': '吃药', 'msg': 'Prendre ses médicaments : 吃药.'}],
   'modeles': [EX('医生说我要按时吃药。', 'yī shēng shuō wǒ yào àn shí chī yào', 'Le médecin dit que je dois prendre mes médicaments à heure fixe.'),
               EX('我每天都要按时吃药。', 'wǒ měi tiān dōu yào àn shí chī yào', 'Je dois prendre mes médicaments à heure fixe tous les jours.')],
   'criteres': ['按时 devant le verbe', '要 pour l’obligation', 'Pas de « à l’heure » rejeté à la fin']},
  {'q': 'Une amie vous demande si vous mangez souvent des plats livrés. Répondez que cela vous arrive rarement.',
   'verif': [{'type': 'contient', 'v': '偶尔', 'msg': 'De temps en temps : 偶尔.'},
             {'type': 'contient', 'v': '外卖', 'msg': 'Les plats livrés : 外卖.'}],
   'modeles': [EX('我不常吃外卖，只是偶尔吃一次。', 'wǒ bù cháng chī wài mài, zhǐ shì ǒu ěr chī yí cì', 'Je n’en mange pas souvent, juste de temps en temps.'),
               EX('偶尔吃外卖，不常吃。', 'ǒu ěr chī wài mài, bù cháng chī', 'De temps en temps, pas souvent.', reg='oral')],
   'criteres': ['偶尔 devant le verbe', '不常 pour nuancer', 'Une quantité possible : 吃一次']},
]

fiche = {
  'id': 'g406', 'hsk': 4, 'fam': 'phrase', 'th': ['temps', 'quotidien'],
  'title': 'Le temps et la manière : 按时, 偶尔, 忽然, 重新, 老, 故意, 互相',
  'resume': 'Faire une chose à l’heure prévue (按时吃药) ou de temps en temps (偶尔) ; dire ce qui arrive tout à coup (忽然, 突然) et pourquoi seul 突然 est adjectif (太突然了) ; reprendre à zéro (重新) plutôt que refaire (再, 再次) ; reprocher une habitude (你怎么老迟到？) ; dire l’intention (故意, 我不是故意的) et la réciprocité (互相帮助) ; lire 将, 将要 et 已.',
  'hsk3': [],
  'equiv': equiv,
  'steps': steps, 'tableau': tableau, 'piege': piege,
  'voir': ['g206', 'g303', 'g327', 'g328'],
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
    print('g406 — %d écrans, %d gabarits, %d phrases engendrées' % (len(steps), len(gabarits), tot))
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
