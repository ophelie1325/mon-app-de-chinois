# -*- coding: utf-8 -*-
"""g410 — Dans quel but, en attendant quoi (HSK 4).
好 de but (seconde proposition) ; 为了 ou 好 : le but avant ou après ;
为了⋯而 en reconnaissance ; 等⋯再 ; 等⋯以后, 等⋯就, 等⋯的时候 (récit) ;
当⋯的时候, et 当⋯时 en reconnaissance ; écran oral.
Rappels d’une ligne : 为了 (g328), ⋯以后 et ⋯的时候 (g323).
Renvois : g328, g323.
Usage : python3 outils/fiches/g410.py [--banque] [--tout] [--poser]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gram_lib import *

# ---------------------------------------------------------------------
# Écrans
# ---------------------------------------------------------------------
steps = [
  ecran('好 : pour pouvoir ensuite', [
    '<b>好</b> annonce ce qu’une première action rendra possible : « pour pouvoir », « afin de ». Il se place dans la seconde proposition, juste devant le verbe : 你把电话号码给我，我<b>好</b>给你打电话 — <i>donnez-moi votre numéro, que je puisse vous appeler</i>.',
    'La première proposition dit ce qu’on fait ou ce qu’on demande ; la seconde dit ce que cela permet. Le sujet de la seconde se met devant 好, ou disparaît s’il est évident : 快点儿吃，吃完了<b>好</b>去看电影.',
    'Ce 好 se lit <i>hǎo</i>, mais il ne veut plus dire « bon » : il garde l’idée de « commode ». 早点儿睡，明天<b>好</b>早点儿起床 — <i>couchez-vous tôt, pour pouvoir vous lever tôt demain</i>.',
    'Le français ouvre le but par « pour que », devant le sujet : « pour que je puisse vous appeler ». Le chinois ne met jamais 好 devant le sujet : on dit 我<b>好</b>给你打电话, jamais 好我给你打电话.'],
    [EX('你把电话号码给我，我好给你打电话。', 'nǐ bǎ diàn huà hào mǎ gěi wǒ, wǒ hǎo gěi nǐ dǎ diàn huà', 'Donnez-moi votre numéro, que je puisse vous appeler.'),
     EX('快点儿吃，吃完了好去看电影。', 'kuài diǎnr chī, chī wán le hǎo qù kàn diàn yǐng', 'Mange vite, qu’on puisse aller au cinéma après.'),
     EX('早点儿睡，明天好早点儿起床。', 'zǎo diǎnr shuì, míng tiān hǎo zǎo diǎnr qǐ chuáng', 'Couche-toi tôt, pour pouvoir te lever tôt demain.')],
    {'q': '« Donnez-moi votre numéro, que je puisse vous appeler » :', 'a': ['你把电话号码给我，我好给你打电话。', '你把电话号码给我，好我给你打电话。'], 'ok': 0,
     'why': 'Le sujet se place devant 好, jamais après.'}),

  ecran('为了 ou 好 : le but avant ou après', [
    'Vous connaissez <b>为了</b> (fiche 328) : le but vient en tête, l’action ensuite. <b>为了</b>学好中文，我每天都看中文电视 — <i>pour bien apprendre le chinois, je regarde la télévision chinoise tous les jours</i>.',
    '<b>好</b> fait le chemin inverse : l’action d’abord, le but ensuite. 你先告诉我时间，我<b>好</b>准备一下 — <i>dites-moi d’abord l’heure, que je puisse me préparer</i>.',
    'Les deux ne disent pas tout à fait la même chose. 为了 annonce un objectif, souvent important. 好 ajoute un but pratique et proche, très souvent après une demande : 把菜单给我吧，我<b>好</b>先点几个菜.',
    'Le français dit « pour » dans les deux cas, et le place où il veut. Le chinois choisit selon l’ordre : 为了 devant, en tête de phrase ; 好 derrière, dans la seconde proposition.'],
    [EX('为了学好中文，我每天都看中文电视。', 'wèi le xué hǎo zhōng wén, wǒ měi tiān dōu kàn zhōng wén diàn shì', 'Pour bien apprendre le chinois, je regarde la télévision chinoise tous les jours.'),
     EX('你先告诉我时间，我好准备一下。', 'nǐ xiān gào su wǒ shí jiān, wǒ hǎo zhǔn bèi yí xià', 'Dites-moi d’abord l’heure, que je puisse me préparer.'),
     EX('把菜单给我吧，我好先点几个菜。', 'bǎ cài dān gěi wǒ ba, wǒ hǎo xiān diǎn jǐ ge cài', 'Passez-moi la carte, que je commande déjà quelques plats.')],
    {'q': '« Dites-moi l’heure, que je puisse me préparer » :', 'a': ['你先告诉我时间，我好准备一下。', '为了你先告诉我时间，我准备一下。'], 'ok': 0,
     'why': 'Le but vient après l’action : c’est 好. 为了 ouvre la phrase et annonce un objectif.'}),

  ecran('À lire : 为了⋯而⋯', [
    'À l’écrit, 为了 appelle souvent <b>而</b> devant le verbe : 很多年轻人<b>为了</b>理想<b>而</b>努力 — <i>beaucoup de jeunes se battent pour leur idéal</i>. 而 relie le but à l’action ; il n’ajoute aucun sens.',
    'Le schéma est fixe : sujet + 为了 + but + 而 + verbe. 他<b>为了</b>孩子<b>而</b>放弃了工作 — <i>il a renoncé à son travail pour ses enfants</i>.',
    'Vous lirez aussi 为⋯而, sans 了, dans les titres et les slogans : <b>为</b>健康<b>而</b>跑步 — <i>courir pour sa santé</i>.',
    'En conversation, 而 disparaît et une pause le remplace : 他为了孩子，放弃了工作. Le français n’a qu’un « pour » ; le chinois écrit en ajoute un second, 而, devant le verbe.'],
    [EX('他为了孩子而放弃了工作。', 'tā wèi le hái zi ér fàng qì le gōng zuò', 'Il a renoncé à son travail pour ses enfants.', note='À l’oral : 他为了孩子，放弃了工作.'),
     EX('很多年轻人为了理想而努力。', 'hěn duō nián qīng rén wèi le lǐ xiǎng ér nǔ lì', 'Beaucoup de jeunes se battent pour leur idéal.', note='À l’oral : 很多年轻人为了理想努力.'),
     EX('为健康而跑步。', 'wèi jiàn kāng ér pǎo bù', 'Courir pour sa santé.', note='À l’oral : 为了身体好，我每天跑步.')],
    {'q': '« Il a renoncé à son travail pour ses enfants », en conversation :', 'a': ['他为了孩子，放弃了工作。', '他为了孩子而放弃了工作。'], 'ok': 0,
     'why': '而 appartient à l’écrit ; à l’oral, une simple pause suffit.'}),

  ecran('等⋯再 : attendre avant de faire', [
    '<b>等⋯再⋯</b> remet une action à plus tard : on attend que la première chose arrive, et alors seulement on fait la seconde. <b>等</b>他来了<b>再</b>说 — <i>attendons qu’il soit là pour en parler</i>.',
    'La première action doit être achevée : un 了 ou un complément de résultat le dit. <b>等</b>我吃完饭<b>再</b>去 — <i>j’irai quand j’aurai fini de manger</i>.',
    'S’il y a deux sujets, 再 se place après le second, juste devant le verbe : <b>等</b>你到了，我<b>再</b>告诉你. 等 peut aussi porter un simple moment : 这件事<b>等</b>明天<b>再</b>说吧.',
    'Le français dit « quand », au futur : « je te le dirai quand tu seras arrivé ». Le chinois ouvre par 等 et met 再 devant le verbe. Sans 再, l’idée d’attente se perd.'],
    [EX('等他来了再说。', 'děng tā lái le zài shuō', 'Attendons qu’il soit là pour en parler.', reg='oral'),
     EX('等我吃完饭再去。', 'děng wǒ chī wán fàn zài qù', 'J’irai quand j’aurai fini de manger.'),
     EX('等你到了，我再告诉你。', 'děng nǐ dào le, wǒ zài gào su nǐ', 'Je te le dirai quand tu seras arrivé.'),
     EX('这件事等明天再说吧。', 'zhè jiàn shì děng míng tiān zài shuō ba', 'On reparlera de cette affaire demain.', reg='oral')],
    {'q': '« Je te le dirai quand tu seras arrivé » :', 'a': ['等你到了，我再告诉你。', '我再告诉你，等你到了。'], 'ok': 0,
     'why': 'Ce qu’on attend vient d’abord, avec 等 ; l’action remise ensuite, avec 再.'}),

  ecran('等⋯以后, 等⋯的时候 : quand ce sera fait', [
    'Vous connaissez ⋯以后 et ⋯的时候 (fiche 323). Devant un fait à venir, le chinois les ouvre volontiers par <b>等</b> : <b>等</b>你到了<b>以后</b>，给我打个电话 — <i>quand tu seras arrivé, appelle-moi</i>.',
    'La seconde proposition prend souvent 就 : <b>等</b>我有钱了，我<b>就</b>去中国旅行 — <i>quand j’aurai de l’argent, j’irai voyager en Chine</i>. Avec 就, on dit ce qui suivra ; avec 再, on insiste sur l’attente.',
    'Dans un récit, <b>等⋯的时候</b> dit « le temps que » : ce qu’on attendait est arrivé trop tard. <b>等</b>我到车站<b>的时候</b>，火车已经开了 — <i>le temps que j’arrive à la gare, le train était parti</i>.',
    'Le français marque le futur dans le verbe : « quand tu <i>seras arrivé</i> ». Le verbe chinois ne change pas : 等 dit qu’il faut attendre ce fait, 了 qu’il sera accompli.'],
    [EX('等你到了以后，给我打个电话。', 'děng nǐ dào le yǐ hòu, gěi wǒ dǎ ge diàn huà', 'Quand tu seras arrivé, appelle-moi.'),
     EX('等我有钱了，我就去中国旅行。', 'děng wǒ yǒu qián le, wǒ jiù qù zhōng guó lǚ xíng', 'Quand j’aurai de l’argent, j’irai voyager en Chine.'),
     EX('等我到车站的时候，火车已经开了。', 'děng wǒ dào chē zhàn de shí hou, huǒ chē yǐ jīng kāi le', 'Le temps que j’arrive à la gare, le train était parti.')],
    {'q': '« Quand tu seras arrivé, appelle-moi » :', 'a': ['等你到了以后，给我打个电话。', '你到了等以后，给我打个电话。'], 'ok': 0,
     'why': '等 ouvre la proposition, 以后 la ferme.'}),

  ecran('当⋯的时候 : lorsque', [
    '<b>当⋯的时候</b> encadre un moment : « lorsque », « au moment où ». C’est ⋯的时候, avec 当 devant, sur un ton plus soigné : <b>当</b>我到家<b>的时候</b>，天已经黑了 — <i>lorsque je suis rentré, il faisait déjà nuit</i>.',
    '当 se lit <i>dāng</i>, premier ton. Il ouvre la proposition, devant le sujet : <b>当</b>他知道这个消息<b>的时候</b>，他特别高兴. Jamais 他当知道⋯',
    'En conversation, on laisse souvent tomber 当 : 我到家的时候，天已经黑了. 当 sert surtout pour un souvenir ou un récit : <b>当</b>我第一次来中国<b>的时候</b>，一句中文也不会说.',
    'À l’écrit, 的时候 se réduit à 时 : <b>当</b>你需要帮助<b>时</b>，可以找我. Lisez 当⋯时, et dites ⋯的时候. Le français, lui, n’a qu’un mot : « quand ».'],
    [EX('当我到家的时候，天已经黑了。', 'dāng wǒ dào jiā de shí hou, tiān yǐ jīng hēi le', 'Lorsque je suis rentré, il faisait déjà nuit.'),
     EX('当我第一次来中国的时候，一句中文也不会说。', 'dāng wǒ dì yī cì lái zhōng guó de shí hou, yí jù zhōng wén yě bú huì shuō', 'La première fois que je suis venu en Chine, je ne savais pas dire un mot de chinois.'),
     EX('当你需要帮助时，可以找我。', 'dāng nǐ xū yào bāng zhù shí, kě yǐ zhǎo wǒ', 'Lorsque vous aurez besoin d’aide, vous pourrez vous adresser à moi.', note='À l’oral : 你需要帮助的时候，就来找我.')],
    {'q': '« Lorsque je suis rentré, il faisait déjà nuit » :', 'a': ['当我到家的时候，天已经黑了。', '我当到家的时候，天已经黑了。'], 'ok': 0,
     'why': '当 se place en tête, devant le sujet.'}),

  ecran('À l’oral — 等会儿再说, 我好⋯, 等你有空儿了', [
    'Pour remettre une discussion : <b>等会儿再说</b> — <i>on en reparle tout à l’heure</i>. Plus tard encore : 以后再说吧.',
    'Pour finir ce qu’on fait d’abord : 别急，<b>等</b>我吃完饭<b>再</b>说 — <i>pas si vite, laisse-moi finir de manger</i>.',
    'Pour demander un petit service utile : 你到了给我发个消息，我<b>好</b>下楼接你 — <i>envoie-moi un message en arrivant, que je descende te chercher</i>.',
    'Pour proposer un rendez-vous sans date : <b>等</b>你有空儿了，我们一起吃个饭 — <i>quand tu auras le temps, on ira manger ensemble</i>.'],
    [EX('等会儿再说。', 'děng huìr zài shuō', 'On en reparle tout à l’heure.', reg='oral'),
     EX('别急，等我吃完饭再说。', 'bié jí, děng wǒ chī wán fàn zài shuō', 'Pas si vite, laisse-moi finir de manger.', reg='oral'),
     EX('你到了给我发个消息，我好下楼接你。', 'nǐ dào le gěi wǒ fā ge xiāo xi, wǒ hǎo xià lóu jiē nǐ', 'Envoie-moi un message en arrivant, que je descende te chercher.', reg='oral'),
     EX('等你有空儿了，我们一起吃个饭。', 'děng nǐ yǒu kòngr le, wǒ men yì qǐ chī ge fàn', 'Quand tu auras le temps, on ira manger ensemble.', reg='oral')],
    {'q': 'Un ami veut en discuter tout de suite ; vous préférez plus tard :', 'a': ['等会儿再说吧。', '为了一会儿再说吧。'], 'ok': 0,
     'why': 'Pour remettre à plus tard, c’est 等⋯再.'},
    reg='oral'),
]

# ---------------------------------------------------------------------
# Tableau, piège
# ---------------------------------------------------------------------
tableau = {'cols': ['Construction', 'Exemple', 'Ce qu’elle fait'], 'rows': [
  ['action，sujet + 好 + verbe', '你把电话号码给我，我好给你打电话', 'Pour pouvoir ensuite'],
  ['action，好 + verbe', '快点儿吃，吃完了好去看电影', 'La même, sujet évident'],
  ['conseil，moment + 好 + verbe', '早点儿睡，明天好早点儿起床', 'Le but pour plus tard'],
  ['demande，我好 + verbe', '把菜单给我吧，我好先点几个菜', 'Un but pratique et proche'],
  ['为了 + but，action (fiche 328)', '为了学好中文，我每天都看中文电视', 'Le but d’abord'],
  ['为了 + but + 而 + verbe (écrit)', '他为了孩子而放弃了工作', 'À lire ; à l’oral, sans 而'],
  ['为 + but + 而 + verbe (écrit)', '为健康而跑步', 'Titres, slogans'],
  ['等 + fait accompli + 再 + verbe', '等他来了再说', 'Attendre avant de faire'],
  ['等 + sujet + V完 + 再 + verbe', '等我吃完饭再去', 'Finir d’abord'],
  ['等 + fait，sujet + 再 + verbe', '等你到了，我再告诉你', 'Deux sujets : 再 après le second'],
  ['等 + moment + 再 + verbe', '这件事等明天再说吧', 'Remettre à un moment'],
  ['等 + fait + 以后，consigne', '等你到了以后，给我打个电话', 'Quand ce sera fait'],
  ['等 + fait + 了，sujet + 就 + verbe', '等我有钱了，我就去中国旅行', 'Quand…, alors'],
  ['等 + fait + 的时候，⋯已经⋯', '等我到车站的时候，火车已经开了', 'Le temps que (récit)'],
  ['⋯的时候 (fiche 323)', '我到家的时候，天已经黑了', 'Quand, en conversation'],
  ['当 + fait + 的时候，⋯', '当我到家的时候，天已经黑了', 'Lorsque, plus soigné'],
  ['当我第一次 + verbe + 的时候', '当我第一次来中国的时候，一句中文也不会说', 'Ouvrir un souvenir'],
  ['当⋯时 (écrit)', '当你需要帮助时，可以找我', 'À lire ; à l’oral, ⋯的时候'],
  ['等会儿再说', '等会儿再说', 'On en reparle (oral)'],
  ['以后再说吧', '以后再说吧', 'Plus tard (oral)'],
  ['⋯给我发个消息，我好⋯', '你到了给我发个消息，我好下楼接你', 'Que je puisse… (oral)'],
  ['等你有空儿了，⋯', '等你有空儿了，我们一起吃个饭', 'Quand tu auras le temps (oral)'],
]}

piege = {
  'bad': {'hz': '你把电话号码给我，好我给你打电话。', 'py': 'nǐ bǎ diàn huà hào mǎ gěi wǒ, hǎo wǒ gěi nǐ dǎ diàn huà'},
  'good': {'hz': '你把电话号码给我，我好给你打电话。', 'py': 'nǐ bǎ diàn huà hào mǎ gěi wǒ, wǒ hǎo gěi nǐ dǎ diàn huà'},
  'why': 'En français, « pour que » ouvre la proposition, devant le sujet : « pour que je puisse vous appeler ». Le 好 chinois n’est pas une conjonction : il se colle au verbe. Il vient dans la seconde proposition, après le sujet s’il y en a un, juste devant le verbe : 我好给你打电话. Et il n’ouvre jamais la phrase : l’action qui rend le but possible passe toujours d’abord.'}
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
  B([('你', 'nǐ'), ('把电话号码', 'bǎ diàn huà hào mǎ'), ('给我', 'gěi wǒ'), '，', ('我', 'wǒ'), ('好', 'hǎo'), ('给你', 'gěi nǐ'), ('打电话', 'dǎ diàn huà'), '。'], 5, 'Donnez-moi votre numéro, que je puisse vous appeler.'),
  B([('快点儿吃', 'kuài diǎnr chī'), '，', ('吃完了', 'chī wán le'), ('好', 'hǎo'), ('去看电影', 'qù kàn diàn yǐng'), '。'], 3, 'Mange vite, qu’on puisse aller au cinéma après.', reg='oral'),
  B([('早点儿睡', 'zǎo diǎnr shuì'), '，', ('明天', 'míng tiān'), ('好', 'hǎo'), ('早点儿起床', 'zǎo diǎnr qǐ chuáng'), '。'], 3, 'Couche-toi tôt, pour pouvoir te lever tôt demain.'),
  B([('你', 'nǐ'), ('先', 'xiān'), ('告诉我时间', 'gào su wǒ shí jiān'), '，', ('我', 'wǒ'), ('好', 'hǎo'), ('准备一下', 'zhǔn bèi yí xià'), '。'], 5, 'Dites-moi d’abord l’heure, que je puisse me préparer.'),
  B([('把菜单', 'bǎ cài dān'), ('给我吧', 'gěi wǒ ba'), '，', ('我', 'wǒ'), ('好', 'hǎo'), ('先点几个菜', 'xiān diǎn jǐ ge cài'), '。'], 4, 'Passez-moi la carte, que je commande déjà quelques plats.'),
  B([('为了', 'wèi le'), ('学好中文', 'xué hǎo zhōng wén'), '，', ('我', 'wǒ'), ('每天都', 'měi tiān dōu'), ('看中文电视', 'kàn zhōng wén diàn shì'), '。'], 0, 'Pour bien apprendre le chinois, je regarde la télévision chinoise tous les jours.'),
  B([('他', 'tā'), ('为了', 'wèi le'), ('孩子', 'hái zi'), ('而', 'ér'), ('放弃了', 'fàng qì le'), ('工作', 'gōng zuò'), '。'], 3, 'Il a renoncé à son travail pour ses enfants (écrit).'),
  B([('等', 'děng'), ('他', 'tā'), ('来了', 'lái le'), ('再说', 'zài shuō'), '。'], 0, 'Attendons qu’il soit là pour en parler.', reg='oral'),
  B([('等', 'děng'), ('我', 'wǒ'), ('吃完饭', 'chī wán fàn'), ('再', 'zài'), ('去', 'qù'), '。'], 3, 'J’irai quand j’aurai fini de manger.'),
  B([('等', 'děng'), ('你', 'nǐ'), ('到了', 'dào le'), '，', ('我', 'wǒ'), ('再', 'zài'), ('告诉你', 'gào su nǐ'), '。'], 5, 'Je te le dirai quand tu seras arrivé.'),
  B([('这件事', 'zhè jiàn shì'), ('等', 'děng'), ('明天', 'míng tiān'), ('再说吧', 'zài shuō ba'), '。'], 1, 'On reparlera de cette affaire demain.', reg='oral'),
  B([('等', 'děng'), ('你', 'nǐ'), ('到了', 'dào le'), ('以后', 'yǐ hòu'), '，', ('给我', 'gěi wǒ'), ('打个电话', 'dǎ ge diàn huà'), '。'], 0, 'Quand tu seras arrivé, appelle-moi.'),
  B([('等', 'děng'), ('我', 'wǒ'), ('有钱了', 'yǒu qián le'), '，', ('我', 'wǒ'), ('就', 'jiù'), ('去中国旅行', 'qù zhōng guó lǚ xíng'), '。'], 0, 'Quand j’aurai de l’argent, j’irai voyager en Chine.'),
  B([('等', 'děng'), ('我', 'wǒ'), ('到车站', 'dào chē zhàn'), ('的时候', 'de shí hou'), '，', ('火车', 'huǒ chē'), ('已经开了', 'yǐ jīng kāi le'), '。'], 3, 'Le temps que j’arrive à la gare, le train était parti.'),
  B([('当', 'dāng'), ('我', 'wǒ'), ('到家', 'dào jiā'), ('的时候', 'de shí hou'), '，', ('天', 'tiān'), ('已经黑了', 'yǐ jīng hēi le'), '。'], 0, 'Lorsque je suis rentré, il faisait déjà nuit.'),
  B([('当', 'dāng'), ('我', 'wǒ'), ('第一次', 'dì yī cì'), ('来中国', 'lái zhōng guó'), ('的时候', 'de shí hou'), '，', ('一句中文', 'yí jù zhōng wén'), ('也不会说', 'yě bú huì shuō'), '。'], 0, 'La première fois que je suis venu en Chine, je ne savais pas dire un mot de chinois.'),
  B([('等会儿', 'děng huìr'), ('再', 'zài'), ('说', 'shuō'), '。'], 1, 'On en reparle tout à l’heure.', reg='oral'),
  B([('等', 'děng'), ('你', 'nǐ'), ('有空儿了', 'yǒu kòngr le'), '，', ('我们', 'wǒ men'), ('一起', 'yì qǐ'), ('吃个饭', 'chī ge fàn'), '。'], 0, 'Quand tu auras le temps, on ira manger ensemble.', reg='oral'),
]
leurres = ['被', '比', '往', '向', '连', '把', '而是', '随着', '作为', '关于', '按照', '不管']
equiv = [['的时候', '时'], ['等会儿', '等一会儿']]

# ---------------------------------------------------------------------
# Gabarits
# ---------------------------------------------------------------------
gabarits = []

# 1. Écran 1 — demande，我 / 我们 + 好 + verbe
gabarits.append(gab(
  [S('a'), P('，'), S('s'), T('好', 'hǎo'), S('v'), P('。')],
  '…, que … puisse(nt) ….',
  {'s': liste(('我', 'wǒ', 'je'), ('我们', 'wǒ men', 'nous')),
   'a': col(('你把电话号码给我', 'nǐ bǎ diàn huà hào mǎ gěi wǒ', 'donnez-moi votre numéro'), ('你先告诉我时间', 'nǐ xiān gào su wǒ shí jiān', 'dites-moi d’abord l’heure'),
            ('把菜单给我吧', 'bǎ cài dān gěi wǒ ba', 'passez-moi la carte'), ('你把航班号告诉我', 'nǐ bǎ háng bān hào gào su wǒ', 'dites-moi votre numéro de vol'),
            ('你把地址发给我', 'nǐ bǎ dì zhǐ fā gěi wǒ', 'envoyez-moi l’adresse'), ('你早点儿告诉我', 'nǐ zǎo diǎnr gào su wǒ', 'prévenez-moi assez tôt'),
            ('你把护照给我', 'nǐ bǎ hù zhào gěi wǒ', 'donnez-moi votre passeport'), ('你把会议时间发给我', 'nǐ bǎ huì yì shí jiān fā gěi wǒ', 'envoyez-moi l’heure de la réunion'),
            ('把你的想法写下来', 'bǎ nǐ de xiǎng fǎ xiě xià lái', 'notez vos idées'), ('你把钥匙留给我', 'nǐ bǎ yào shi liú gěi wǒ', 'laissez-moi la clé'),
            ('你把要买的东西写下来', 'nǐ bǎ yào mǎi de dōng xi xiě xià lái', 'notez ce qu’il faut acheter'), ('你把照片发给我', 'nǐ bǎ zhào piàn fā gěi wǒ', 'envoyez-moi les photos')),
   'v': col(('给你打电话', 'gěi nǐ dǎ diàn huà', 'vous appeler'), ('准备一下', 'zhǔn bèi yí xià', 'se préparer'),
            ('先点几个菜', 'xiān diǎn jǐ ge cài', 'commander déjà quelques plats'), ('去机场接你', 'qù jī chǎng jiē nǐ', 'aller vous chercher à l’aéroport'),
            ('去接你', 'qù jiē nǐ', 'venir vous chercher'), ('去买票', 'qù mǎi piào', 'acheter les billets'),
            ('帮你订房间', 'bāng nǐ dìng fáng jiān', 'vous réserver une chambre'), ('安排一下', 'ān pái yí xià', 's’organiser'),
            ('跟老板说', 'gēn lǎo bǎn shuō', 'en parler au patron'), ('进去拿东西', 'jìn qù ná dōng xi', 'entrer prendre des affaires'),
            ('去超市买', 'qù chāo shì mǎi', 'aller l’acheter au supermarché'), ('发给大家看', 'fā gěi dà jiā kàn', 'les montrer à tout le monde'))},
  [['a', 'v']], ['s']))

# 2. Écran 1 — conseil，moment + 好 + verbe (sujet évident)
gabarits.append(gab(
  [S('a'), P('，'), S('m'), T('好', 'hǎo'), S('v'), P('。')],
  '…, pour pouvoir … ….',
  {'a': col(('早点儿睡', 'zǎo diǎnr shuì', 'couche-toi tôt'), ('快点儿吃', 'kuài diǎnr chī', 'mange vite'), ('多带点儿钱', 'duō dài diǎnr qián', 'prends un peu plus d’argent'),
            ('今天把作业写完', 'jīn tiān bǎ zuò yè xiě wán', 'finis tes devoirs aujourd’hui'), ('先把菜洗好', 'xiān bǎ cài xǐ hǎo', 'lave d’abord les légumes'), ('多买点儿菜', 'duō mǎi diǎnr cài', 'achète plus de provisions'),
            ('先存点儿钱', 'xiān cún diǎnr qián', 'mets d’abord un peu d’argent de côté'), ('把行李收拾好', 'bǎ xíng li shōu shi hǎo', 'prépare tes bagages'), ('今天把房间打扫干净', 'jīn tiān bǎ fáng jiān dǎ sǎo gān jìng', 'fais le ménage aujourd’hui'),
            ('多学几个词', 'duō xué jǐ ge cí', 'apprends quelques mots de plus'), ('先把票买好', 'xiān bǎ piào mǎi hǎo', 'achète d’abord les billets'), ('把手机充好电', 'bǎ shǒu jī chōng hǎo diàn', 'recharge ton téléphone')),
   'm': col(('明天', 'míng tiān', 'demain'), ('吃完了', 'chī wán le', 'après'), ('到了那儿', 'dào le nàr', 'une fois là-bas'),
            ('明天', 'míng tiān', 'demain'), ('晚上', 'wǎn shang', 'ce soir'), ('周末', 'zhōu mò', 'ce week-end'),
            ('明年', 'míng nián', 'l’an prochain'), ('明天早上', 'míng tiān zǎo shang', 'demain matin'), ('明天', 'míng tiān', 'demain'),
            ('去中国的时候', 'qù zhōng guó de shí hou', 'en Chine'), ('到时候', 'dào shí hou', 'le moment venu'), ('路上', 'lù shang', 'en route')),
   'v': col(('早点儿起床', 'zǎo diǎnr qǐ chuáng', 'te lever tôt'), ('去看电影', 'qù kàn diàn yǐng', 'aller au cinéma'), ('给家人买礼物', 'gěi jiā rén mǎi lǐ wù', 'acheter des cadeaux pour la famille'),
            ('出去玩儿', 'chū qù wánr', 'sortir t’amuser'), ('早点儿做饭', 'zǎo diǎnr zuò fàn', 'faire à manger plus tôt'), ('请朋友来吃饭', 'qǐng péng you lái chī fàn', 'inviter des amis à dîner'),
            ('去中国旅行', 'qù zhōng guó lǚ xíng', 'voyager en Chine'), ('直接出发', 'zhí jiē chū fā', 'partir directement'), ('请朋友来家里', 'qǐng péng you lái jiā lǐ', 'recevoir des amis'),
            ('跟人聊天', 'gēn rén liáo tiān', 'bavarder avec les gens'), ('直接进去', 'zhí jiē jìn qù', 'entrer directement'), ('给家里打电话', 'gěi jiā lǐ dǎ diàn huà', 'appeler la famille'))},
  [['a', 'm', 'v']], []))

# 3. Écran 4 — 等 + fait accompli + 再 + verbe (吧 / 也不迟)
gabarits.append(gab(
  [T('等', 'děng'), S('f'), T('再', 'zài'), S('v'), S('y'), P('。')],
  'Attendons que … pour ….',
  {'y': liste(('吧', 'ba', 'je vous le propose'), ('也不迟', 'yě bù chí', 'il ne sera pas trop tard')),
   'f': col(('他来了', 'tā lái le', 'il soit là'), ('我吃完饭', 'wǒ chī wán fàn', 'j’aie fini de manger'), ('雨停了', 'yǔ tíng le', 'la pluie s’arrête'),
            ('你想好了', 'nǐ xiǎng hǎo le', 'tu aies bien réfléchi'), ('天气暖和了', 'tiān qì nuǎn huo le', 'il fasse plus doux'), ('孩子睡着了', 'hái zi shuì zháo le', 'l’enfant dorme'),
            ('下了班', 'xià le bān', 'la sortie du travail'), ('水开了', 'shuǐ kāi le', 'l’eau bouille'), ('菜凉一点儿', 'cài liáng yì diǎnr', 'le plat refroidisse un peu'),
            ('考完试', 'kǎo wán shì', 'la fin des examens'), ('病好了', 'bìng hǎo le', 'la guérison'), ('人到齐了', 'rén dào qí le', 'tout le monde soit là')),
   'v': col(('说', 'shuō', 'en parler'), ('去', 'qù', 'y aller'), ('走', 'zǒu', 'partir'),
            ('告诉我', 'gào su wǒ', 'me le dire'), ('去爬山', 'qù pá shān', 'aller en montagne'), ('看电视', 'kàn diàn shì', 'regarder la télévision'),
            ('去超市', 'qù chāo shì', 'aller au supermarché'), ('放面条', 'fàng miàn tiáo', 'mettre les nouilles'), ('吃', 'chī', 'manger'),
            ('出去玩儿', 'chū qù wánr', 'sortir s’amuser'), ('去上班', 'qù shàng bān', 'retourner au travail'), ('开始', 'kāi shǐ', 'commencer'))},
  [['f', 'v']], ['y']))

# 4. Écran 4 — 等 + fait，我 / 我们 + 再 + verbe
gabarits.append(gab(
  [T('等', 'děng'), S('f'), P('，'), S('s'), T('再', 'zài'), S('v'), P('。')],
  'Quand …, … … (pas avant).',
  {'s': liste(('我', 'wǒ', 'je'), ('我们', 'wǒ men', 'nous')),
   'f': col(('你到了', 'nǐ dào le', 'tu seras arrivé'), ('他回来了', 'tā huí lái le', 'il sera rentré'), ('你想好了', 'nǐ xiǎng hǎo le', 'tu seras décidé'),
            ('老板同意了', 'lǎo bǎn tóng yì le', 'le patron aura dit oui'), ('你身体好了', 'nǐ shēn tǐ hǎo le', 'tu seras rétabli'), ('孩子放假了', 'hái zi fàng jià le', 'les enfants seront en vacances'),
            ('价格便宜一点儿', 'jià gé pián yi yì diǎnr', 'le prix aura un peu baissé'), ('他下班了', 'tā xià bān le', 'il aura fini le travail'), ('你有空儿了', 'nǐ yǒu kòngr le', 'tu auras le temps'),
            ('天不下雨了', 'tiān bú xià yǔ le', 'il ne pleuvra plus'), ('我把工作做完', 'wǒ bǎ gōng zuò zuò wán', 'j’aurai fini mon travail'), ('菜都上齐了', 'cài dōu shàng qí le', 'tous les plats seront servis')),
   'v': col(('告诉你', 'gào su nǐ', 'te le dire'), ('跟他商量', 'gēn tā shāng liang', 'en discuter avec lui'), ('去买票', 'qù mǎi piào', 'acheter les billets'),
            ('开始做', 'kāi shǐ zuò', 'commencer'), ('带你去爬山', 'dài nǐ qù pá shān', 't’emmener en montagne'), ('去旅行', 'qù lǚ xíng', 'partir en voyage'),
            ('买', 'mǎi', 'acheter'), ('吃饭', 'chī fàn', 'manger'), ('请你吃火锅', 'qǐng nǐ chī huǒ guō', 't’inviter à manger une fondue chinoise'),
            ('出去', 'chū qù', 'sortir'), ('去接你', 'qù jiē nǐ', 'venir te chercher'), ('开始吃', 'kāi shǐ chī', 'commencer à manger'))},
  [['f', 'v']], ['s']))

# 5. Écran 4 — sujet + 等 + moment + 再 + décider (吧)
gabarits.append(gab(
  [S('o'), T('等', 'děng'), S('m'), T('再', 'zài'), S('d'), T('吧', 'ba'), P('。')],
  '…, on … (quand ce sera le moment).',
  {'o': liste(('这件事', 'zhè jiàn shì', 'cette affaire'), ('这个问题', 'zhè ge wèn tí', 'cette question'), ('买房子的事', 'mǎi fáng zi de shì', 'l’achat de la maison')),
   'm': liste(('明天', 'míng tiān', 'demain'), ('下个星期', 'xià ge xīng qī', 'la semaine prochaine'), ('周末', 'zhōu mò', 'ce week-end'),
              ('开完会', 'kāi wán huì', 'après la réunion'), ('他回来', 'tā huí lái', 'à son retour'), ('放假以后', 'fàng jià yǐ hòu', 'après les vacances')),
   'd': liste(('说', 'shuō', 'en reparler'), ('决定', 'jué dìng', 'décider'), ('商量', 'shāng liang', 'en discuter'))},
  [], ['o', 'm', 'd']))

# 6. Écran 5 — 等 + fait + 以后，consigne
gabarits.append(gab(
  [T('等', 'děng'), S('f'), T('以后', 'yǐ hòu'), P('，'), S('c'), P('。')],
  'Quand … sera fait, ….',
  {'f': col(('你到了', 'nǐ dào le', 'tu seras arrivé'), ('你吃完饭', 'nǐ chī wán fàn', 'tu auras fini de manger'), ('你考完试', 'nǐ kǎo wán shì', 'tu auras passé tes examens'),
            ('你下了飞机', 'nǐ xià le fēi jī', 'tu seras descendu de l’avion'), ('雨停了', 'yǔ tíng le', 'la pluie aura cessé'), ('你看完这本书', 'nǐ kàn wán zhè běn shū', 'tu auras fini ce livre'),
            ('客人走了', 'kè rén zǒu le', 'les invités seront partis'), ('你回国', 'nǐ huí guó', 'tu seras rentré dans ton pays'), ('你有了自己的孩子', 'nǐ yǒu le zì jǐ de hái zi', 'tu auras des enfants à toi'),
            ('菜做好了', 'cài zuò hǎo le', 'le repas sera prêt'), ('你找到工作', 'nǐ zhǎo dào gōng zuò', 'tu auras trouvé du travail'), ('我们老了', 'wǒ men lǎo le', 'nous serons vieux')),
   'c': col(('给我打个电话', 'gěi wǒ dǎ ge diàn huà', 'appelle-moi'), ('把碗洗一下', 'bǎ wǎn xǐ yí xià', 'fais la vaisselle'), ('我们一起去旅行', 'wǒ men yì qǐ qù lǚ xíng', 'nous partirons en voyage ensemble'),
            ('先给家里发个消息', 'xiān gěi jiā lǐ fā ge xiāo xi', 'envoie d’abord un message à la famille'), ('我们再出发', 'wǒ men zài chū fā', 'nous partirons'), ('借给我看看', 'jiè gěi wǒ kàn kan', 'prête-le-moi'),
            ('我们一起收拾', 'wǒ men yì qǐ shōu shi', 'nous rangerons ensemble'), ('别忘了给我发照片', 'bié wàng le gěi wǒ fā zhào piàn', 'n’oublie pas de m’envoyer des photos'), ('你就会明白了', 'nǐ jiù huì míng bai le', 'tu comprendras'),
            ('叫我一声', 'jiào wǒ yì shēng', 'appelle-moi'), ('请我们吃饭', 'qǐng wǒ men chī fàn', 'invite-nous au restaurant'), ('一起去海边住', 'yì qǐ qù hǎi biān zhù', 'nous irons vivre au bord de la mer'))},
  [['f', 'c']], []))

# 7. Écran 5 — 等 + fait + 了，我 + 就 / 再 + verbe
gabarits.append(gab(
  [T('等', 'děng'), S('f'), P('，'), T('我', 'wǒ'), S('q'), S('v'), P('。')],
  'Quand …, je ….',
  {'q': liste(('就', 'jiù', 'alors'), ('再', 'zài', 'seulement alors')),
   'f': col(('我有钱了', 'wǒ yǒu qián le', 'j’aurai de l’argent'), ('我退休了', 'wǒ tuì xiū le', 'je serai à la retraite'), ('孩子长大了', 'hái zi zhǎng dà le', 'les enfants seront grands'),
            ('天气暖和了', 'tiān qì nuǎn huo le', 'il fera plus doux'), ('我放假了', 'wǒ fàng jià le', 'je serai en vacances'), ('这个项目结束了', 'zhè ge xiàng mù jié shù le', 'ce projet sera terminé'),
            ('你来了', 'nǐ lái le', 'tu seras là'), ('我学会开车了', 'wǒ xué huì kāi chē le', 'je saurai conduire'), ('我搬家了', 'wǒ bān jiā le', 'j’aurai déménagé'),
            ('工作不忙了', 'gōng zuò bù máng le', 'le travail sera plus calme'), ('我考完试了', 'wǒ kǎo wán shì le', 'j’aurai passé mes examens'), ('爸爸的病好了', 'bà ba de bìng hǎo le', 'papa sera guéri')),
   'v': col(('去中国旅行', 'qù zhōng guó lǚ xíng', 'voyagerai en Chine'), ('回老家住', 'huí lǎo jiā zhù', 'retournerai vivre dans ma ville natale'), ('去学画画儿', 'qù xué huà huàr', 'apprendrai le dessin'),
            ('骑车上班', 'qí chē shàng bān', 'irai au travail à vélo'), ('回家看父母', 'huí jiā kàn fù mǔ', 'rentrerai voir mes parents'), ('休息一个月', 'xiū xi yí ge yuè', 'prendrai un mois de repos'),
            ('告诉你', 'gào su nǐ', 'te le dirai'), ('带你去海边', 'dài nǐ qù hǎi biān', 't’emmènerai à la mer'), ('请你来我家吃饭', 'qǐng nǐ lái wǒ jiā chī fàn', 't’inviterai à dîner chez moi'),
            ('去学游泳', 'qù xué yóu yǒng', 'apprendrai à nager'), ('去看你', 'qù kàn nǐ', 'viendrai te voir'), ('回去上班', 'huí qù shàng bān', 'retournerai au travail'))},
  [['f', 'v']], ['q']))

# 8. Écran 5 — 等 + sujet + fait + 的时候，⋯已经⋯ (récit)
gabarits.append(gab(
  [T('等', 'děng'), S('s'), S('f'), T('的时候', 'de shí hou'), P('，'), S('r'), P('。')],
  'Le temps que … …, ….',
  {'s': liste(('我', 'wǒ', 'je'), ('我们', 'wǒ men', 'nous')),
   'f': col(('赶到车站', 'gǎn dào chē zhàn', 'arrive à la gare'), ('到电影院', 'dào diàn yǐng yuàn', 'arrive au cinéma'), ('回到家', 'huí dào jiā', 'rentre à la maison'),
            ('想起来', 'xiǎng qǐ lái', 'y pense'), ('到饭馆', 'dào fàn guǎn', 'arrive au restaurant'), ('打开电脑', 'dǎ kāi diàn nǎo', 'allume l’ordinateur'),
            ('找到他', 'zhǎo dào tā', 'le trouve'), ('出门', 'chū mén', 'sorte'), ('起床', 'qǐ chuáng', 'se lève'),
            ('走到门口', 'zǒu dào mén kǒu', 'arrive à la porte'), ('排到', 'pái dào', 'arrive au bout de la queue'), ('赶到医院', 'gǎn dào yī yuàn', 'arrive à l’hôpital')),
   'r': col(('火车已经开了', 'huǒ chē yǐ jīng kāi le', 'le train était parti'), ('电影已经开始了', 'diàn yǐng yǐ jīng kāi shǐ le', 'le film avait commencé'), ('孩子们已经睡了', 'hái zi men yǐ jīng shuì le', 'les enfants dormaient déjà'),
            ('商店已经关门了', 'shāng diàn yǐ jīng guān mén le', 'le magasin était fermé'), ('菜已经凉了', 'cài yǐ jīng liáng le', 'les plats avaient refroidi'), ('会议已经结束了', 'huì yì yǐ jīng jié shù le', 'la réunion était finie'),
            ('他已经喝醉了', 'tā yǐ jīng hē zuì le', 'il était déjà ivre'), ('雨已经停了', 'yǔ yǐ jīng tíng le', 'la pluie s’était arrêtée'), ('天已经亮了', 'tiān yǐ jīng liàng le', 'il faisait déjà jour'),
            ('客人已经走了', 'kè rén yǐ jīng zǒu le', 'les invités étaient partis'), ('包子已经卖完了', 'bāo zi yǐ jīng mài wán le', 'il n’y avait plus de brioches'), ('孩子已经出生了', 'hái zi yǐ jīng chū shēng le', 'le bébé était né'))},
  [['f', 'r']], ['s']))

# 9. Écran 6 — 当 + fait + 的时候，⋯
gabarits.append(gab(
  [T('当', 'dāng'), S('f'), T('的时候', 'de shí hou'), P('，'), S('r'), P('。')],
  'Lorsque …, ….',
  {'f': col(('我到家', 'wǒ dào jiā', 'je suis rentré'), ('我第一次来中国', 'wǒ dì yī cì lái zhōng guó', 'je suis venu en Chine la première fois'), ('他知道这个消息', 'tā zhī dào zhè ge xiāo xi', 'il a appris la nouvelle'),
            ('我第一次吃北京烤鸭', 'wǒ dì yī cì chī běi jīng kǎo yā', 'j’ai goûté le canard laqué la première fois'), ('你需要帮助', 'nǐ xū yào bāng zhù', 'vous aurez besoin d’aide'), ('飞机起飞', 'fēi jī qǐ fēi', 'l’avion décolle'),
            ('我看到妈妈', 'wǒ kàn dào mā ma', 'j’ai vu ma mère'), ('我们刚认识', 'wǒ men gāng rèn shi', 'nous nous sommes rencontrés'), ('老师走进教室', 'lǎo shī zǒu jìn jiào shì', 'le professeur est entré en classe'),
            ('他回到老家', 'tā huí dào lǎo jiā', 'il est retourné dans sa ville natale'), ('我听到这首歌', 'wǒ tīng dào zhè shǒu gē', 'j’entends cette chanson'), ('我累', 'wǒ lèi', 'je suis fatigué')),
   'r': col(('天已经黑了', 'tiān yǐ jīng hēi le', 'il faisait déjà nuit'), ('一句中文也不会说', 'yí jù zhōng wén yě bú huì shuō', 'je ne savais pas un mot de chinois'), ('他特别高兴', 'tā tè bié gāo xìng', 'il a été très content'),
            ('我觉得太好吃了', 'wǒ jué de tài hǎo chī le', 'je l’ai trouvé délicieux'), ('可以给我打电话', 'kě yǐ gěi wǒ dǎ diàn huà', 'vous pourrez m’appeler'), ('我有点儿紧张', 'wǒ yǒu diǎnr jǐn zhāng', 'je suis un peu tendu'),
            ('我哭了', 'wǒ kū le', 'j’ai pleuré'), ('她还是个学生', 'tā hái shì ge xué sheng', 'elle était encore étudiante'), ('大家都站了起来', 'dà jiā dōu zhàn le qǐ lái', 'tout le monde s’est levé'),
            ('一切都变了', 'yí qiè dōu biàn le', 'tout avait changé'), ('就会想起大学的生活', 'jiù huì xiǎng qǐ dà xué de shēng huó', 'je repense à mes années d’université'), ('我就听音乐', 'wǒ jiù tīng yīn yuè', 'j’écoute de la musique'))},
  [['f', 'r']], []))

# 10. Écran 7 — ⋯，moment + 再说吧 (oral)
gabarits.append(gab(
  [S('a'), P('，'), S('t'), T('再说吧', 'zài shuō ba'), P('。')],
  '…, on en reparle ….',
  {'a': liste(('别急', 'bié jí', 'pas si vite'), ('这个问题', 'zhè ge wèn tí', 'cette question'), ('我现在很忙', 'wǒ xiàn zài hěn máng', 'je suis très occupé'), ('我们先吃饭', 'wǒ men xiān chī fàn', 'mangeons d’abord')),
   't': liste(('等会儿', 'děng huìr', 'tout à l’heure'), ('以后', 'yǐ hòu', 'plus tard'), ('明天', 'míng tiān', 'demain'), ('等他来了', 'děng tā lái le', 'quand il sera là'),
              ('等你回来', 'děng nǐ huí lái', 'à ton retour'), ('下次', 'xià cì', 'la prochaine fois'), ('等周末', 'děng zhōu mò', 'ce week-end'))},
  [], ['a', 't'], reg='oral'))

# 11. Écran 7 — 你 + moment + 给我发个消息，我好⋯ (oral)
gabarits.append(gab(
  [T('你', 'nǐ'), S('w'), T('给我发个消息', 'gěi wǒ fā ge xiāo xi'), P('，'), T('我好', 'wǒ hǎo'), S('v'), P('。')],
  'Envoie-moi un message …, que je puisse ….',
  {'w': liste(('到了', 'dào le', 'en arrivant'), ('快到的时候', 'kuài dào de shí hou', 'quand tu seras presque là'), ('出门的时候', 'chū mén de shí hou', 'en partant'), ('下班的时候', 'xià bān de shí hou', 'en sortant du travail')),
   'v': liste(('准备一下', 'zhǔn bèi yí xià', 'me préparer'), ('把饭热一下', 'bǎ fàn rè yí xià', 'réchauffer le repas'), ('下楼等你', 'xià lóu děng nǐ', 'descendre t’attendre'))},
  [], ['w', 'v'], reg='oral'))

# ---------------------------------------------------------------------
# Transformations (9), 改错 (8), réemplois (4)
# ---------------------------------------------------------------------
def TR(consigne, de, vers, fr, reg=None):
    d = {'consigne': consigne, 'de': EX(*de), 'vers': {'seg': seg(*vers), 'fr': fr}}
    if reg:
        d['reg'] = reg
    return d

transfo = [
  TR('Dites ce que cela permet, avec 好', ('你把电话号码给我，我可以给你打电话。', 'nǐ bǎ diàn huà hào mǎ gěi wǒ, wǒ kě yǐ gěi nǐ dǎ diàn huà', 'Donnez-moi votre numéro, je pourrai vous appeler.'),
     [('你', 'nǐ'), ('把电话号码', 'bǎ diàn huà hào mǎ'), ('给我', 'gěi wǒ'), '，', ('我', 'wǒ'), ('好', 'hǎo'), ('给你', 'gěi nǐ'), ('打电话', 'dǎ diàn huà'), '。'], 'Donnez-moi votre numéro, que je puisse vous appeler.'),
  TR('Mettez le but après l’action, avec 好', ('为了明天早点儿起床，今天早点儿睡。', 'wèi le míng tiān zǎo diǎnr qǐ chuáng, jīn tiān zǎo diǎnr shuì', 'Pour te lever tôt demain, couche-toi tôt ce soir.'),
     [('今天', 'jīn tiān'), ('早点儿睡', 'zǎo diǎnr shuì'), '，', ('明天', 'míng tiān'), ('好', 'hǎo'), ('早点儿起床', 'zǎo diǎnr qǐ chuáng'), '。'], 'Couche-toi tôt ce soir, pour pouvoir te lever tôt demain.'),
  TR('Dites-le en conversation, sans 而', ('他为了孩子而放弃了工作。', 'tā wèi le hái zi ér fàng qì le gōng zuò', 'Il a renoncé à son travail pour ses enfants.'),
     [('他', 'tā'), ('为了', 'wèi le'), ('孩子', 'hái zi'), '，', ('放弃了', 'fàng qì le'), ('工作', 'gōng zuò'), '。'], 'Il a renoncé à son travail pour ses enfants.', reg='oral'),
  TR('Remettez à plus tard, avec 等⋯再', ('我们现在不说，他来了以后说。', 'wǒ men xiàn zài bù shuō, tā lái le yǐ hòu shuō', 'Nous n’en parlons pas maintenant, nous en parlerons quand il sera là.'),
     [('等', 'děng'), ('他', 'tā'), ('来了', 'lái le'), ('再说', 'zài shuō'), '。'], 'Attendons qu’il soit là pour en parler.', reg='oral'),
  TR('Remettez à plus tard, avec 等⋯再', ('我先吃饭，然后去。', 'wǒ xiān chī fàn, rán hòu qù', 'Je mange d’abord, puis j’y vais.'),
     [('等', 'děng'), ('我', 'wǒ'), ('吃完饭', 'chī wán fàn'), ('再', 'zài'), ('去', 'qù'), '。'], 'J’irai quand j’aurai fini de manger.'),
  TR('Montrez que le fait est à venir, avec 等', ('你到了以后，给我打个电话。', 'nǐ dào le yǐ hòu, gěi wǒ dǎ ge diàn huà', 'Après ton arrivée, appelle-moi.'),
     [('等', 'děng'), ('你', 'nǐ'), ('到了', 'dào le'), ('以后', 'yǐ hòu'), '，', ('给我', 'gěi wǒ'), ('打个电话', 'dǎ ge diàn huà'), '。'], 'Quand tu seras arrivé, appelle-moi.'),
  TR('Dites « le temps que », avec 等⋯的时候', ('我到车站的时候，火车已经开了。', 'wǒ dào chē zhàn de shí hou, huǒ chē yǐ jīng kāi le', 'Quand je suis arrivé à la gare, le train était parti.'),
     [('等', 'děng'), ('我', 'wǒ'), ('到车站', 'dào chē zhàn'), ('的时候', 'de shí hou'), '，', ('火车', 'huǒ chē'), ('已经开了', 'yǐ jīng kāi le'), '。'], 'Le temps que j’arrive à la gare, le train était parti.'),
  TR('Dites-le sur un ton plus soigné, avec 当', ('我第一次来中国的时候，一句中文也不会说。', 'wǒ dì yī cì lái zhōng guó de shí hou, yí jù zhōng wén yě bú huì shuō', 'La première fois que je suis venu en Chine, je ne savais pas un mot de chinois.'),
     [('当', 'dāng'), ('我', 'wǒ'), ('第一次', 'dì yī cì'), ('来中国', 'lái zhōng guó'), ('的时候', 'de shí hou'), '，', ('一句中文', 'yí jù zhōng wén'), ('也不会说', 'yě bú huì shuō'), '。'], 'Lorsque je suis venu en Chine pour la première fois, je ne savais pas un mot de chinois.'),
  TR('Dites-le en conversation', ('当你需要帮助时，可以找我。', 'dāng nǐ xū yào bāng zhù shí, kě yǐ zhǎo wǒ', 'Lorsque vous aurez besoin d’aide, vous pourrez vous adresser à moi.'),
     [('你', 'nǐ'), ('需要帮助', 'xū yào bāng zhù'), ('的时候', 'de shí hou'), '，', ('可以', 'kě yǐ'), ('找我', 'zhǎo wǒ'), '。'], 'Quand tu as besoin d’aide, tu peux venir me voir.', reg='oral'),
]

def FX(toks, bad, bon, why):
    s = seg(*toks)
    assert s[bad]['p']
    return {'seg': s, 'bad': bad, 'bon': bon, 'why': why}

fixes = [
  FX([('你', 'nǐ'), ('把电话号码', 'bǎ diàn huà hào mǎ'), ('给我', 'gěi wǒ'), '，', ('好', 'hǎo'), ('我', 'wǒ'), ('给你', 'gěi nǐ'), ('打电话', 'dǎ diàn huà'), '。'], 4, '你把电话号码给我，我好给你打电话。',
     '好 n’est pas « pour que » : il se place après le sujet, juste devant le verbe.'),
  FX([('好', 'hǎo'), ('明天', 'míng tiān'), ('早点儿起床', 'zǎo diǎnr qǐ chuáng'), '，', ('今天', 'jīn tiān'), ('早点儿睡', 'zǎo diǎnr shuì'), '。'], 0, '今天早点儿睡，明天好早点儿起床。',
     '好 n’ouvre pas la phrase : l’action d’abord, le but ensuite, dans la seconde proposition.'),
  FX([('我', 'wǒ'), ('今天', 'jīn tiān'), ('早点儿睡', 'zǎo diǎnr shuì'), ('为了', 'wèi le'), ('明天', 'míng tiān'), ('早点儿起床', 'zǎo diǎnr qǐ chuáng'), '。'], 3, '我今天早点儿睡，明天好早点儿起床。',
     'Le but vient après l’action : dites 好, dans la seconde proposition. 为了 se met en tête de phrase.'),
  FX([('我们', 'wǒ men'), ('说', 'shuō'), ('等他来了', 'děng tā lái le'), '。'], 2, '等他来了再说。',
     'Ce qu’on attend se dit d’abord, avec 等 ; l’action remise ensuite, avec 再.'),
  FX([('等', 'děng'), ('我', 'wǒ'), ('再', 'zài'), ('吃完饭', 'chī wán fàn'), ('去', 'qù'), '。'], 2, '等我吃完饭再去。',
     '再 se place devant le second verbe, celui de l’action remise.'),
  FX([('你', 'nǐ'), ('到了', 'dào le'), ('等', 'děng'), ('以后', 'yǐ hòu'), '，', ('给我', 'gěi wǒ'), ('打个电话', 'dǎ ge diàn huà'), '。'], 2, '等你到了以后，给我打个电话。',
     '等 ouvre la proposition, devant le sujet ; 以后 la ferme.'),
  FX([('我', 'wǒ'), ('当', 'dāng'), ('到家', 'dào jiā'), ('的时候', 'de shí hou'), '，', ('天', 'tiān'), ('已经黑了', 'yǐ jīng hēi le'), '。'], 1, '当我到家的时候，天已经黑了。',
     '当 se place en tête, devant le sujet.'),
  FX([('当', 'dāng'), ('我', 'wǒ'), ('到家', 'dào jiā'), '，', ('天', 'tiān'), ('已经黑了', 'yǐ jīng hēi le'), '。'], 2, '当我到家的时候，天已经黑了。',
     '当 appelle 的时候 (ou 时 à l’écrit) pour fermer la proposition.'),
]

reemploi = [
  {'q': 'Un ami chinois vient vous voir. Demandez-lui son numéro de vol, pour pouvoir aller le chercher à l’aéroport.',
   'verif': [{'type': 'contient', 'v': '好', 'msg': 'Le but après l’action : 我好⋯'},
             {'type': 'contient', 'v': '接你', 'msg': 'Aller le chercher : 接你.'}],
   'modeles': [EX('你把航班号告诉我，我好去机场接你。', 'nǐ bǎ háng bān hào gào su wǒ, wǒ hǎo qù jī chǎng jiē nǐ', 'Dis-moi ton numéro de vol, que je puisse aller te chercher à l’aéroport.', reg='oral'),
               EX('你把航班号发给我吧，我好去接你。', 'nǐ bǎ háng bān hào fā gěi wǒ ba, wǒ hǎo qù jiē nǐ', 'Envoie-moi ton numéro de vol, que je vienne te chercher.', reg='oral')],
   'criteres': ['La demande d’abord, puis une virgule', '我好 + verbe dans la seconde proposition', 'Pas de 好 devant le sujet']},
  {'q': 'Votre collègue veut décider tout de suite d’un projet. Proposez d’attendre le retour du patron.',
   'verif': [{'type': 'contient', 'v': '等', 'msg': 'Ce qu’on attend : 等⋯'},
             {'type': 'contient', 'v': '再', 'msg': 'L’action remise : 再⋯'}],
   'modeles': [EX('等老板回来再说吧。', 'děng lǎo bǎn huí lái zài shuō ba', 'Attendons le retour du patron pour en parler.', reg='oral'),
               EX('这件事等老板回来了再决定吧。', 'zhè jiàn shì děng lǎo bǎn huí lái le zài jué dìng ba', 'Attendons le retour du patron pour décider.', reg='oral')],
   'criteres': ['等 + ce qu’on attend', '再 devant le verbe de l’action remise', '吧 pour adoucir la proposition']},
  {'q': 'Une amie part en voyage. Demandez-lui de vous appeler quand elle sera arrivée.',
   'verif': [{'type': 'contient', 'v': '等', 'msg': 'Un fait à venir : 等⋯'},
             {'type': 'contient', 'v': '以后', 'msg': 'Fermez la proposition par 以后.'}],
   'modeles': [EX('等你到了以后，给我打个电话。', 'děng nǐ dào le yǐ hòu, gěi wǒ dǎ ge diàn huà', 'Quand tu seras arrivée, appelle-moi.'),
               EX('等你到了以后，给我发个消息吧。', 'děng nǐ dào le yǐ hòu, gěi wǒ fā ge xiāo xi ba', 'Quand tu seras arrivée, envoie-moi un message.')],
   'criteres': ['等 en tête, devant le sujet', '了 après le verbe, puis 以后', 'La demande après la virgule']},
  {'q': 'Racontez, sur un ton soigné, un souvenir de votre premier cours de chinois.',
   'verif': [{'type': 'contient', 'v': '当', 'msg': 'Ouvrez par 当.'},
             {'type': 'contient', 'v': '的时候', 'msg': 'Fermez par 的时候.'}],
   'modeles': [EX('当我第一次上中文课的时候，一句话也听不懂。', 'dāng wǒ dì yī cì shàng zhōng wén kè de shí hou, yí jù huà yě tīng bu dǒng', 'Lors de mon premier cours de chinois, je ne comprenais pas une phrase.'),
               EX('当我第一次上中文课的时候，我觉得中文太难了。', 'dāng wǒ dì yī cì shàng zhōng wén kè de shí hou, wǒ jué de zhōng wén tài nán le', 'Lors de mon premier cours de chinois, j’ai trouvé le chinois très difficile.')],
   'criteres': ['当 en tête, devant le sujet', '的时候 ferme la proposition', 'Ce qui s’est passé après la virgule']},
]

fiche = {
  'id': 'g410', 'hsk': 4, 'fam': 'phrase', 'th': ['projets', 'temps'],
  'title': 'Dans quel but, en attendant quoi : 好, 为了⋯而, 等⋯再, 等⋯以后, 当⋯的时候',
  'resume': 'Dire ce qu’une action permet ensuite (好, dans la seconde proposition) et le distinguer de 为了 ; lire 为了⋯而 ; remettre à plus tard (等⋯再) ; parler d’un fait à venir (等⋯以后, 等⋯就) ou raconter « le temps que » (等⋯的时候) ; dire « lorsque » sur un ton soigné (当⋯的时候) et lire 当⋯时.',
  'hsk3': [],
  'equiv': equiv,
  'steps': steps, 'tableau': tableau, 'piege': piege,
  'voir': ['g328', 'g323'],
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
# Garde-fou : jamais 好 suivi d’un verbe qui en ferait un adjectif lexicalisé (好看, 好听…)
for g in gabarits:
    for s in tirages(g, None):
        h = hz(s)
        for amb in ('好看', '好听', '好喝', '好吃', '好玩', '好用', '好走', '好穿', '好写', '好说', '好找', '好记', '好点', '好不'):
            assert amb not in h or '太好吃' in h, (amb, h)
err = controles(fiche)
assert not err, '\n'.join(err)

if __name__ == '__main__':
    tot = sum(combos(g) for g in gabarits)
    print('g410 — %d écrans, %d gabarits, %d phrases engendrées' % (len(steps), len(gabarits), tot))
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
