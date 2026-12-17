# -*- coding: utf-8 -*-
"""g408 — Doser (HSK 4).
十分 et 更加 (un ton plus soigné que 很 et 更) ; 稍微 + adjectif + 一点儿,
稍微有点儿 + adjectif ; 稍微 + verbe + 一下/一会儿, 稍等 ; 尤其(是) ; 多么⋯啊 ;
厉害 et verbe + 得厉害 ; 够 (够了, 够 + verbe, 够 + adjectif, 够⋯的) ; 全 ;
共 et 仅仅 en reconnaissance.
Rappels d’une ligne : 非常, 特别, 挺⋯的 (g202), 更 (g208), 一点儿 après
l’adjectif (g311), reprise du verbe devant 得 (g302), 有点儿 (g211),
仅仅 (g326), 千万 (g327), 不管多⋯ (g402).
Renvois : g202, g208, g302, g311, g326.
Usage : python3 outils/fiches/g408.py [--banque] [--tout] [--poser]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gram_lib import *

# ---------------------------------------------------------------------
# Écrans
# ---------------------------------------------------------------------
steps = [
  ecran('十分 et 更加 : un ton plus soigné', [
    '<b>十分</b> veut dire « très », « tout à fait », sur un ton plus soigné que 很 ou 非常 : 他<b>十分</b>想家 — <i>sa famille lui manque beaucoup</i>. Il se place devant l’adjectif ou le verbe de sentiment.',
    'Ne le confondez pas avec 十分钟, « dix minutes » : seul, devant un adjectif, 十分 dose. L’image est celle d’un dix sur dix : 这件事<b>十分</b>重要.',
    '<b>更加</b> est la forme longue de 更 (fiche 208) : « encore plus ». Il aime la compagnie des mots de deux syllabes : 我<b>更加</b>喜欢中文了. Devant une seule syllabe, gardez 更 : 更好, 更大.',
    'Le français dit « beaucoup » après le verbe : « elle aime beaucoup cette ville ». Le chinois dose toujours avant : 她<b>十分</b>喜欢这个城市.'],
    [EX('他十分想家。', 'tā shí fēn xiǎng jiā', 'Sa famille lui manque beaucoup.'),
     EX('这件事十分重要。', 'zhè jiàn shì shí fēn zhòng yào', 'Cette affaire est très importante.'),
     EX('我更加喜欢中文了。', 'wǒ gèng jiā xǐ huan zhōng wén le', 'J’aime encore plus le chinois.')],
    {'q': '« Cette affaire est très importante », sur un ton soigné :', 'a': ['这件事十分重要。', '这件事重要十分。'], 'ok': 0,
     'why': '十分 se place devant l’adjectif, comme 很.'}),

  ecran('稍微 + adjectif + 一点儿 : un tout petit peu', [
    '<b>稍微</b> veut dire « légèrement », « un tout petit peu ». Il se place devant l’adjectif, mais il ne suffit pas : il faut <b>一点儿</b> derrière. 这件<b>稍微</b>大<b>一点儿</b> — <i>celui-ci est un tout petit peu plus grand</i>.',
    'Avec 比, rien ne change : vous connaissez 他比我高一点儿 (fiche 311) ; 稍微 réduit encore l’écart. 他比我<b>稍微</b>高<b>一点儿</b>.',
    'Pour une petite gêne, 稍微 va avec <b>有点儿</b>, et tout passe devant : 我<b>稍微有点儿</b>累 — <i>je suis un tout petit peu fatigué</i>.',
    'En français, « un peu » tient en un seul endroit. En chinois, 稍微 annonce une petite quantité, et la phrase doit la donner : 稍微贵<b>一点儿</b> ou 稍微<b>有点儿</b>贵, jamais 稍微贵 seul.'],
    [EX('这件稍微大一点儿。', 'zhè jiàn shāo wēi dà yì diǎnr', 'Celui-ci est un tout petit peu plus grand.'),
     EX('他比我稍微高一点儿。', 'tā bǐ wǒ shāo wēi gāo yì diǎnr', 'Il est un tout petit peu plus grand que moi.'),
     EX('我稍微有点儿累。', 'wǒ shāo wēi yǒu diǎnr lèi', 'Je suis un tout petit peu fatigué.')],
    {'q': '« Celui-ci est légèrement plus cher » :', 'a': ['这个稍微贵一点儿。', '这个稍微贵。'], 'ok': 0,
     'why': '稍微 annonce une petite quantité : il faut 一点儿 derrière l’adjectif.'}),

  ecran('稍微 + verbe + 一下 : juste un instant', [
    'Devant un verbe, même règle : 稍微 appelle une petite quantité derrière. C’est souvent <b>一下</b> : 请<b>稍微</b>等<b>一下</b> — <i>attendez juste un instant, s’il vous plaît</i>.',
    'Ce peut être aussi <b>一会儿</b>, pour la durée, ou <b>一点儿</b>, pour la quantité : 我想<b>稍微</b>休息<b>一会儿</b>. De même : 你<b>稍微</b>吃<b>一点儿</b>吧.',
    'Dans les magasins et au téléphone, 稍微等一下 se raccourcit en <b>稍等</b>. La formule est toute faite, et 一下 devient facultatif : 请<b>稍等</b>.',
    'Le français adoucit par « juste » ou « une petite seconde ». Le chinois encadre le verbe : 稍微 devant, 一下 derrière. 你<b>稍微</b>等我<b>一下</b>.'],
    [EX('请稍微等一下。', 'qǐng shāo wēi děng yí xià', 'Attendez juste un instant, s’il vous plaît.'),
     EX('我想稍微休息一会儿。', 'wǒ xiǎng shāo wēi xiū xi yí huìr', 'J’aimerais me reposer un petit moment.'),
     EX('请稍等。', 'qǐng shāo děng', 'Un instant, je vous prie.')],
    {'q': 'Vous voulez qu’on vous attende une seconde :', 'a': ['你稍微等我一下。', '你稍微等我。'], 'ok': 0,
     'why': 'Derrière le verbe, il faut la petite quantité : 一下, 一会儿 ou 一点儿.'}),

  ecran('尤其 : surtout', [
    '<b>尤其</b> veut dire « surtout », « en particulier ». On parle d’un ensemble, puis on y choisit un élément : 我喜欢吃水果，<b>尤其是</b>西瓜 — <i>j’aime les fruits, surtout la pastèque</i>.',
    'Devant un nom, dites <b>尤其是</b>. Devant un verbe ou un adjectif, <b>尤其</b> suffit : 他喜欢运动，<b>尤其</b>喜欢游泳.',
    'À l’oral, 特别是 et 特别 font le même travail : 我喜欢吃水果，<b>特别是</b>西瓜. 尤其 appuie un peu plus.',
    'Attention à l’autre « surtout », celui des recommandations : « surtout, ne sois pas en retard ». Ce n’est pas 尤其, c’est 千万 (fiche 327) : 千万别迟到！'],
    [EX('我喜欢吃水果，尤其是西瓜。', 'wǒ xǐ huan chī shuǐ guǒ, yóu qí shì xī guā', 'J’aime les fruits, surtout la pastèque.'),
     EX('他喜欢运动，尤其喜欢游泳。', 'tā xǐ huan yùn dòng, yóu qí xǐ huan yóu yǒng', 'Il aime le sport, surtout la natation.'),
     EX('这儿的冬天很冷，尤其是晚上。', 'zhèr de dōng tiān hěn lěng, yóu qí shì wǎn shang', 'Ici, l’hiver est froid, surtout le soir.')],
    {'q': '« Surtout, ne sois pas en retard ! »', 'a': ['千万别迟到！', '尤其别迟到！'], 'ok': 0,
     'why': '尤其 choisit un élément dans un ensemble ; pour une recommandation, c’est 千万.'}),

  ecran('多么⋯啊 : que c’est beau !', [
    '<b>多么</b> sert à s’exclamer. Il se place devant l’adjectif, et <b>啊</b> ferme la phrase : 今天的天气<b>多么</b>好<b>啊</b>！ — <i>qu’il fait beau aujourd’hui !</i>',
    'Pour « quel beau… ! », « quelle jolie… ! », l’adjectif passe devant le nom avec 的 : <b>多么</b>漂亮的花<b>啊</b>！',
    'En conversation, 多 tout court est le plus fréquent : <b>多</b>漂亮<b>啊</b>！ 多么 est plus expressif, un peu littéraire. Le même 多 sert à demander une mesure (fiche 201) : 你多高？ questionne, 他多高啊！ s’exclame.',
    '多么 dose déjà : n’ajoutez ni 很 ni 非常. En français non plus, on ne dit pas « que c’est très beau ! » : 这个孩子<b>多么</b>聪明啊！'],
    [EX('今天的天气多么好啊！', 'jīn tiān de tiān qì duō me hǎo a', 'Qu’il fait beau aujourd’hui !'),
     EX('多么漂亮的花啊！', 'duō me piào liang de huā a', 'Quelles jolies fleurs !'),
     EX('你看，多漂亮啊！', 'nǐ kàn, duō piào liang a', 'Regarde, que c’est joli !', reg='oral')],
    {'q': '« Que cet enfant est intelligent ! »', 'a': ['这个孩子多么聪明啊！', '这个孩子多么很聪明啊！'], 'ok': 0,
     'why': '多么 dose déjà l’adjectif : pas de 很.'}),

  ecran('厉害 : fort, et même trop', [
    'De quelqu’un, <b>厉害</b> dit l’admiration : « fort », « doué ». 你真<b>厉害</b>，会说四种语言 — <i>tu es impressionnant, tu parles quatre langues</i>.',
    'Derrière un verbe et 得, il dit l’intensité : 我头疼得<b>厉害</b> — <i>j’ai très mal à la tête</i>. Il va surtout avec ce qui gêne : la douleur, le bruit, les bouchons. 路上堵得<b>厉害</b>.',
    '厉害 suffit après 得 ; vous entendrez aussi 得很厉害, de même sens. Si le verbe a un objet, il se répète, comme en fiche 302 : 昨天下雨下得<b>厉害</b>.',
    'Le français met « très », « beaucoup » ou « fort » : « il pleut fort ». Le chinois pose le verbe, puis 得, puis le degré : 孩子哭得<b>厉害</b>.'],
    [EX('你真厉害，会说四种语言！', 'nǐ zhēn lì hai, huì shuō sì zhǒng yǔ yán', 'Tu es impressionnant, tu parles quatre langues !', reg='oral'),
     EX('我头疼得厉害。', 'wǒ tóu téng de lì hai', 'J’ai très mal à la tête.'),
     EX('路上堵得厉害。', 'lù shang dǔ de lì hai', 'La circulation est complètement bouchée.')],
    {'q': '« J’ai très mal à la tête » :', 'a': ['我头疼得厉害。', '我头疼很厉害。'], 'ok': 0,
     'why': 'Entre le verbe et le degré, il faut 得 : 疼得厉害.'}),

  ecran('够 : assez, et 够⋯的', [
    '<b>够</b> est un verbe : « suffire ». Ce qui suffit vient devant : 时间<b>不够</b> — <i>il n’y a pas assez de temps</i>. Le français dit « assez de temps » ; le chinois, « le temps suffit ».',
    'Un verbe peut suivre, pour dire à quoi cela suffit, avec ou sans la personne : 这些菜<b>够</b>三个人吃 — <i>il y a assez de plats pour trois</i>.',
    'Devant un adjectif, 够 veut dire « assez », « suffisamment » : 这个房间<b>不够</b>大 — <i>cette chambre n’est pas assez grande</i>.',
    'À l’oral, <b>够</b> + adjectif + <b>的</b> ne mesure plus, il constate un degré élevé : 今天<b>够</b>冷<b>的</b> — <i>il fait drôlement froid</i>. Il s’emploie comme 挺⋯的 (fiche 202), en plus fort ; 真 le renforce : 真够冷的！'],
    [EX('时间不够。', 'shí jiān bú gòu', 'Il n’y a pas assez de temps.'),
     EX('这些菜够三个人吃。', 'zhè xiē cài gòu sān ge rén chī', 'Il y a assez de plats pour trois.'),
     EX('这个房间不够大。', 'zhè ge fáng jiān bú gòu dà', 'Cette chambre n’est pas assez grande.'),
     EX('今天够冷的。', 'jīn tiān gòu lěng de', 'Il fait drôlement froid aujourd’hui.', reg='oral')],
    {'q': '« Je n’ai pas assez d’argent » :', 'a': ['我的钱不够。', '我没有够钱。'], 'ok': 0,
     'why': '够 est un verbe : ce qui manque passe devant, 钱不够.'}),

  ecran('全 : tous, tout ; à lire, 共 et 仅仅', [
    'Devant un verbe, <b>全</b> veut dire « tous », « entièrement », sans exception : 他们<b>全</b>来了 — <i>ils sont tous venus</i>. C’est un 都 plus fort, et les deux se combinent : 他们<b>全都</b>来了.',
    'Devant certains noms, 全 dit l’ensemble entier, sans classificateur : <b>全</b>家, <b>全</b>班, <b>全</b>国. Le verbe garde souvent 都 : <b>全</b>家人都喜欢吃辣的.',
    'À l’écrit, vous lirez <b>共</b> devant un nombre : 全班<b>共</b>三十人. À l’oral, on dit 一共 : 我们班一共三十个人. De même, <b>仅仅</b> (fiche 326), « seulement », devient 只 : 他<b>仅仅</b>学了三个月 se dit 他只学了三个月.',
    'En français, « tous » peut se détacher du verbe : « ils sont venus, tous ». En chinois, 全 a une seule place, juste avant le verbe : 票<b>全</b>卖完了.'],
    [EX('他们全来了。', 'tā men quán lái le', 'Ils sont tous venus.'),
     EX('全家人都喜欢吃辣的。', 'quán jiā rén dōu xǐ huan chī là de', 'Toute la famille aime manger épicé.'),
     EX('全班共三十人。', 'quán bān gòng sān shí rén', 'La classe compte trente personnes en tout.', note='À l’oral : 我们班一共三十个人.'),
     EX('他仅仅学了三个月。', 'tā jǐn jǐn xué le sān ge yuè', 'Il n’a étudié que trois mois.', note='À l’oral : 他只学了三个月.')],
    {'q': '« Ils sont tous venus » :', 'a': ['他们全来了。', '他们来了全。'], 'ok': 0,
     'why': '全 se place juste avant le verbe, comme 都.'}),

  ecran('À l’oral — 真厉害, 稍等, 够了, 够累的', [
    'Le compliment le plus courant tient en deux temps : 你真<b>厉害</b>，这么快就做完了！ — <i>tu es fort, tu as déjà fini !</i>',
    'Pour faire patienter : <b>稍等</b>一下，马上就好 — <i>une petite seconde, c’est presque prêt</i>. Au restaurant, vous l’entendrez sans cesse.',
    'Quand on vous ressert, 够 se répète : <b>够了够了</b>，我吃不完！ — <i>ça suffit, ça suffit, je ne pourrai pas finir !</i>',
    'Pour compatir, 够⋯的 : 你今天<b>够</b>累<b>的</b>，早点儿睡吧 — <i>tu as eu une rude journée, couche-toi tôt</i>.'],
    [EX('你真厉害，这么快就做完了！', 'nǐ zhēn lì hai, zhè me kuài jiù zuò wán le', 'Tu es fort, tu as déjà fini !', reg='oral'),
     EX('稍等一下，马上就好。', 'shāo děng yí xià, mǎ shàng jiù hǎo', 'Une petite seconde, c’est presque prêt.', reg='oral'),
     EX('够了够了，我吃不完！', 'gòu le gòu le, wǒ chī bu wán', 'Ça suffit, ça suffit, je ne pourrai pas finir !', reg='oral'),
     EX('你今天够累的，早点儿睡吧。', 'nǐ jīn tiān gòu lèi de, zǎo diǎnr shuì ba', 'Tu as eu une rude journée, couche-toi tôt.', reg='oral')],
    {'q': 'Votre hôte remplit encore votre bol. Vous l’arrêtez :', 'a': ['够了够了，我吃不完！', '稍等稍等，我吃不完！'], 'ok': 0,
     'why': '够了 dit que cela suffit ; 稍等 demande seulement d’attendre.'},
    reg='oral'),
]

# ---------------------------------------------------------------------
# Tableau, piège
# ---------------------------------------------------------------------
tableau = {'cols': ['Construction', 'Exemple', 'Ce qu’elle fait'], 'rows': [
  ['十分 + adjectif ou verbe', '他十分想家', 'Très, sur un ton soigné'],
  ['更加 + mot de deux syllabes', '我更加喜欢中文了', 'Encore plus'],
  ['稍微 + adjectif + 一点儿', '这件稍微大一点儿', 'Un tout petit peu plus'],
  ['A 比 B + 稍微 + adjectif + 一点儿', '他比我稍微高一点儿', 'Un très petit écart'],
  ['稍微有点儿 + adjectif', '我稍微有点儿累', 'Une petite gêne'],
  ['稍微 + verbe + 一下', '请稍微等一下', 'Juste un instant'],
  ['稍微 + verbe + 一会儿', '我想稍微休息一会儿', 'Un petit moment'],
  ['(请)稍等', '请稍等', 'Formule toute faite'],
  ['ensemble，尤其是 + nom', '我喜欢吃水果，尤其是西瓜', 'Surtout'],
  ['ensemble，尤其 + verbe', '他喜欢运动，尤其喜欢游泳', 'Surtout, devant un verbe'],
  ['千万别 + verbe (fiche 327)', '千万别迟到', '« Surtout, ne… pas »'],
  ['sujet + 多么 + adjectif + 啊', '今天的天气多么好啊', 'L’exclamation'],
  ['多么 + adjectif + 的 + nom + 啊', '多么漂亮的花啊', '« Quel… ! », « quelle… ! »'],
  ['多 + adjectif + 啊', '多漂亮啊', 'La même, en conversation'],
  ['真厉害', '你真厉害', 'L’admiration'],
  ['verbe + 得厉害', '我头疼得厉害', 'L’intensité de ce qui gêne'],
  ['nom + 够 / 不够', '时间不够', 'Suffire, ne pas suffire'],
  ['nom + 够 + verbe', '这些菜够三个人吃', 'Assez pour'],
  ['不够 + adjectif', '这个房间不够大', 'Pas assez'],
  ['够 + adjectif + 的', '今天够冷的', 'Drôlement (oral)'],
  ['全 + verbe', '他们全来了', 'Tous, sans exception'],
  ['全 + nom (+ 都)', '全家人都喜欢吃辣的', 'L’ensemble entier'],
  ['共 + nombre (écrit)', '全班共三十人', 'En tout ; à l’oral, 一共'],
  ['仅仅 + verbe (écrit)', '他仅仅学了三个月', 'Seulement ; à l’oral, 只'],
]}

piege = {
  'bad': {'hz': '这件衣服稍微大。', 'py': 'zhè jiàn yī fu shāo wēi dà'},
  'good': {'hz': '这件衣服稍微大一点儿。', 'py': 'zhè jiàn yī fu shāo wēi dà yì diǎnr'},
  'why': 'En français, « un peu » ou « légèrement » suffit : « ce vêtement est légèrement plus grand ». En chinois, 稍微 ne fait qu’annoncer une petite quantité ; la phrase doit ensuite la dire. Derrière un adjectif, c’est 一点儿 : 稍微大一点儿. Derrière un verbe, c’est 一下 ou 一会儿 : 稍微等一下. Pour une petite gêne, 有点儿 se glisse devant l’adjectif : 稍微有点儿大.'}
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
  B([('他', 'tā'), ('十分', 'shí fēn'), ('想家', 'xiǎng jiā'), '。'], 1, 'Sa famille lui manque beaucoup.'),
  B([('这件事', 'zhè jiàn shì'), ('十分', 'shí fēn'), ('重要', 'zhòng yào'), '。'], 1, 'Cette affaire est très importante.'),
  B([('我', 'wǒ'), ('更加', 'gèng jiā'), ('喜欢', 'xǐ huan'), ('中文', 'zhōng wén'), ('了', 'le'), '。'], 1, 'J’aime encore plus le chinois.'),
  B([('这件', 'zhè jiàn'), ('稍微', 'shāo wēi'), ('大', 'dà'), ('一点儿', 'yì diǎnr'), '。'], 1, 'Celui-ci est un tout petit peu plus grand.'),
  B([('他', 'tā'), ('比我', 'bǐ wǒ'), ('稍微', 'shāo wēi'), ('高', 'gāo'), ('一点儿', 'yì diǎnr'), '。'], 4, 'Il est un tout petit peu plus grand que moi.'),
  B([('我', 'wǒ'), ('稍微', 'shāo wēi'), ('有点儿', 'yǒu diǎnr'), ('累', 'lèi'), '。'], 2, 'Je suis un tout petit peu fatigué.'),
  B([('请', 'qǐng'), ('稍微', 'shāo wēi'), ('等', 'děng'), ('一下', 'yí xià'), '。'], 3, 'Attendez juste un instant, s’il vous plaît.'),
  B([('我', 'wǒ'), ('喜欢', 'xǐ huan'), ('吃水果', 'chī shuǐ guǒ'), '，', ('尤其是', 'yóu qí shì'), ('西瓜', 'xī guā'), '。'], 4, 'J’aime les fruits, surtout la pastèque.'),
  B([('他', 'tā'), ('喜欢', 'xǐ huan'), ('运动', 'yùn dòng'), '，', ('尤其', 'yóu qí'), ('喜欢', 'xǐ huan'), ('游泳', 'yóu yǒng'), '。'], 4, 'Il aime le sport, surtout la natation.'),
  B([('今天的天气', 'jīn tiān de tiān qì'), ('多么', 'duō me'), ('好', 'hǎo'), ('啊', 'a'), '！'], 1, 'Qu’il fait beau aujourd’hui !'),
  B([('多么', 'duō me'), ('漂亮的', 'piào liang de'), ('花', 'huā'), ('啊', 'a'), '！'], 0, 'Quelles jolies fleurs !'),
  B([('我头疼', 'wǒ tóu téng'), ('得', 'de'), ('厉害', 'lì hai'), '。'], 2, 'J’ai très mal à la tête.'),
  B([('你', 'nǐ'), ('真', 'zhēn'), ('厉害', 'lì hai'), '，', ('会说', 'huì shuō'), ('四种语言', 'sì zhǒng yǔ yán'), '！'], 2, 'Tu es impressionnant, tu parles quatre langues !', reg='oral'),
  B([('时间', 'shí jiān'), ('不够', 'bú gòu'), '。'], 1, 'Il n’y a pas assez de temps.'),
  B([('这些菜', 'zhè xiē cài'), ('够', 'gòu'), ('三个人', 'sān ge rén'), ('吃', 'chī'), '。'], 1, 'Il y a assez de plats pour trois.'),
  B([('今天', 'jīn tiān'), ('够', 'gòu'), ('冷的', 'lěng de'), '。'], 1, 'Il fait drôlement froid aujourd’hui.', reg='oral'),
  B([('他们', 'tā men'), ('全', 'quán'), ('来了', 'lái le'), '。'], 1, 'Ils sont tous venus.'),
  B([('全', 'quán'), ('家人', 'jiā rén'), ('都', 'dōu'), ('喜欢', 'xǐ huan'), ('吃辣的', 'chī là de'), '。'], 0, 'Toute la famille aime manger épicé.'),
]
leurres = ['为了', '一边', '把', '从', '关于', '而是', '离', '被', '比', '除了', '给', '由于']
equiv = [['十分', '非常', '特别'], ['更加', '更'], ['尤其是', '特别是'], ['尤其', '特别'], ['多么', '多'], ['全', '都']]

# ---------------------------------------------------------------------
# Gabarits
# ---------------------------------------------------------------------
gabarits = []

# 1. Écran 1 — sujet + 十分 + verbe de sentiment ou adjectif
gabarits.append(gab(
  [S('s'), T('十分', 'shí fēn'), S('v'), P('。')],
  '… … beaucoup, tout à fait.',
  {'s': liste(('他', 'tā', 'il'), ('我同事', 'wǒ tóng shì', 'mon collègue'), ('她丈夫', 'tā zhàng fu', 'son mari')),
   'v': liste(('喜欢这个城市', 'xǐ huan zhè ge chéng shì', 'aimer cette ville'), ('想家', 'xiǎng jiā', 'avoir le mal du pays'),
              ('感谢你的帮助', 'gǎn xiè nǐ de bāng zhù', 'être reconnaissant de ton aide'), ('关心孩子的学习', 'guān xīn hái zi de xué xí', 'se soucier des études des enfants'),
              ('了解北京', 'liǎo jiě běi jīng', 'bien connaître Pékin'), ('相信你', 'xiāng xìn nǐ', 'te faire confiance'),
              ('担心你的身体', 'dān xīn nǐ de shēn tǐ', 's’inquiéter pour ta santé'), ('高兴', 'gāo xìng', 'être content'),
              ('着急', 'zháo jí', 'être inquiet'), ('小心', 'xiǎo xīn', 'être prudent'),
              ('认真', 'rèn zhēn', 'être sérieux'), ('热情', 'rè qíng', 'être chaleureux'))},
  [], ['s', 'v']))

# 2. Écran 1 — 跟⋯相比，sujet + 更加 + deux syllabes + 了
gabarits.append(gab(
  [S('x'), P('，'), S('n'), T('更加', 'gèng jiā'), S('v'), T('了', 'le'), P('。')],
  '…, … encore plus ….',
  {'x': liste(('跟以前相比', 'gēn yǐ qián xiāng bǐ', 'par rapport à avant'), ('跟去年相比', 'gēn qù nián xiāng bǐ', 'par rapport à l’an dernier')),
   'n': col(('这个城市', 'zhè ge chéng shì', 'cette ville'), ('他', 'tā', 'il'), ('我', 'wǒ', 'je'), ('妈妈', 'mā ma', 'maman'),
            ('路上', 'lù shang', 'la route'), ('孩子', 'hái zi', 'l’enfant'), ('我们', 'wǒ men', 'nous'), ('她的房间', 'tā de fáng jiān', 'sa chambre'),
            ('学生们', 'xué sheng men', 'les élèves'), ('坐地铁', 'zuò dì tiě', 'prendre le métro'), ('她', 'tā', 'elle'), ('这条街', 'zhè tiáo jiē', 'cette rue')),
   'v': col(('漂亮', 'piào liang', 'est belle'), ('努力', 'nǔ lì', 'est travailleur'), ('喜欢中文', 'xǐ huan zhōng wén', 'aime le chinois'),
            ('关心我', 'guān xīn wǒ', 'se soucie de moi'), ('安全', 'ān quán', 'est sûre'), ('听话', 'tīng huà', 'est obéissant'),
            ('了解中国', 'liǎo jiě zhōng guó', 'connaissons la Chine'), ('干净', 'gān jìng', 'est propre'), ('认真', 'rèn zhēn', 'sont sérieux'),
            ('方便', 'fāng biàn', 'est pratique'), ('自信', 'zì xìn', 'a confiance en elle'), ('热闹', 'rè nao', 'est animée'))},
  [['n', 'v']], ['x']))

# 3. Écran 2 — X + 稍微 + adjectif + 一点儿 / 一些
gabarits.append(gab(
  [S('n'), T('稍微', 'shāo wēi'), S('a'), S('e'), P('。')],
  '… est un tout petit peu plus ….',
  {'n': col(('这件', 'zhè jiàn', 'celui-ci (vêtement)'), ('那条裤子', 'nà tiáo kù zi', 'ce pantalon-là'), ('这家饭馆', 'zhè jiā fàn guǎn', 'ce restaurant'),
            ('这个菜', 'zhè ge cài', 'ce plat'), ('左边那个', 'zuǒ bian nà ge', 'celui de gauche'), ('我的新家', 'wǒ de xīn jiā', 'mon nouveau logement'),
            ('坐地铁', 'zuò dì tiě', 'prendre le métro'), ('我妹妹', 'wǒ mèi mei', 'ma petite sœur'), ('今天', 'jīn tiān', 'aujourd’hui'),
            ('那双鞋', 'nà shuāng xié', 'cette paire-là'), ('第二个问题', 'dì èr ge wèn tí', 'la deuxième question'), ('这种茶', 'zhè zhǒng chá', 'ce thé')),
   'a': col(('大', 'dà', 'grand'), ('长', 'cháng', 'long'), ('贵', 'guì', 'cher'), ('辣', 'là', 'épicé'), ('小', 'xiǎo', 'petit'), ('远', 'yuǎn', 'loin'),
            ('快', 'kuài', 'rapide'), ('高', 'gāo', 'grande'), ('冷', 'lěng', 'froid'), ('便宜', 'pián yi', 'bon marché'), ('难', 'nán', 'difficile'), ('苦', 'kǔ', 'amer')),
   'e': liste(('一点儿', 'yì diǎnr', 'un peu'), ('一些', 'yì xiē', 'un peu'))},
  [['n', 'a']], ['e']))

# 4. Écran 2 — X + 稍微有点儿 + adjectif，不过⋯
gabarits.append(gab(
  [S('n'), T('稍微', 'shāo wēi'), T('有点儿', 'yǒu diǎnr'), S('a'), P('，'), T('不过', 'bú guò'), S('r'), P('。')],
  '… est un tout petit peu …, mais ….',
  {'n': col(('我', 'wǒ', 'je'), ('这个汤', 'zhè ge tāng', 'cette soupe'), ('房间', 'fáng jiān', 'la chambre'), ('他', 'tā', 'il'),
            ('水', 'shuǐ', 'l’eau'), ('我的头', 'wǒ de tóu', 'ma tête'), ('办签证', 'bàn qiān zhèng', 'faire un visa'), ('那儿', 'nàr', 'là-bas'),
            ('外面', 'wài mian', 'dehors'), ('衣服', 'yī fu', 'le vêtement'), ('路上', 'lù shang', 'la route'), ('裤子', 'kù zi', 'le pantalon')),
   'a': col(('累', 'lèi', 'fatigué'), ('咸', 'xián', 'salée'), ('小', 'xiǎo', 'petite'), ('紧张', 'jǐn zhāng', 'nerveux'),
            ('凉', 'liáng', 'froide'), ('疼', 'téng', 'douloureuse'), ('麻烦', 'má fan', 'compliqué'), ('远', 'yuǎn', 'loin'),
            ('吵', 'chǎo', 'bruyant'), ('湿', 'shī', 'mouillé'), ('堵', 'dǔ', 'bouchée'), ('长', 'cháng', 'long')),
   'r': liste(('还行', 'hái xíng', 'ça va'), ('没关系', 'méi guān xi', 'ce n’est pas grave'))},
  [['n', 'a']], ['r']))

# 5. Écran 3 — 你稍微 + verbe + 一下 / 一会儿，⋯ (oral)
gabarits.append(gab(
  [S('p'), T('稍微', 'shāo wēi'), S('v'), P('，'), S('r'), P('。')],
  '… … juste un instant, ….',
  {'p': liste(('你', 'nǐ', 'tu'), ('您', 'nín', 'vous'), ('你们', 'nǐ men', 'vous (pluriel)')),
   'v': liste(('等一下', 'děng yí xià', 'attendre un instant'), ('等一会儿', 'děng yí huìr', 'attendre un moment'),
              ('坐一会儿', 'zuò yí huìr', 's’asseoir un moment'), ('休息一下', 'xiū xi yí xià', 'se reposer un instant')),
   'r': liste(('我马上就来', 'wǒ mǎ shàng jiù lái', 'j’arrive tout de suite'), ('我马上回来', 'wǒ mǎ shàng huí lái', 'je reviens tout de suite'),
              ('饭马上就好', 'fàn mǎ shàng jiù hǎo', 'le repas est presque prêt'), ('他马上就到', 'tā mǎ shàng jiù dào', 'il arrive dans un instant'))},
  [], ['p', 'v', 'r'], reg='oral'))

# 6. Écran 4 — ensemble，尤其是 / 特别是 + élément
gabarits.append(gab(
  [S('g'), P('，'), S('q'), S('e'), P('。')],
  '…, surtout ….',
  {'q': liste(('尤其是', 'yóu qí shì', 'surtout'), ('特别是', 'tè bié shì', 'surtout')),
   'g': col(('我喜欢吃水果', 'wǒ xǐ huan chī shuǐ guǒ', 'j’aime les fruits'), ('他爱喝茶', 'tā ài hē chá', 'il aime le thé'),
            ('我喜欢看电影', 'wǒ xǐ huan kàn diàn yǐng', 'j’aime le cinéma'), ('这儿的菜很好吃', 'zhèr de cài hěn hǎo chī', 'la cuisine est très bonne ici'),
            ('中文很难', 'zhōng wén hěn nán', 'le chinois est difficile'), ('这儿的冬天很冷', 'zhèr de dōng tiān hěn lěng', 'l’hiver est froid ici'),
            ('同学们都很努力', 'tóng xué men dōu hěn nǔ lì', 'les élèves travaillent tous bien'), ('她喜欢运动', 'tā xǐ huan yùn dòng', 'elle aime le sport'),
            ('地铁上人很多', 'dì tiě shang rén hěn duō', 'il y a du monde dans le métro'), ('他很关心家人', 'tā hěn guān xīn jiā rén', 'il prend soin de sa famille'),
            ('北京很漂亮', 'běi jīng hěn piào liang', 'Pékin est très beau'), ('我的身体不太好', 'wǒ de shēn tǐ bú tài hǎo', 'je ne suis pas en grande forme')),
   'e': col(('西瓜', 'xī guā', 'la pastèque'), ('绿茶', 'lǜ chá', 'le thé vert'), ('法国电影', 'fǎ guó diàn yǐng', 'le cinéma français'),
            ('饺子', 'jiǎo zi', 'les raviolis'), ('汉字', 'hàn zì', 'les caractères'), ('晚上', 'wǎn shang', 'le soir'),
            ('小王', 'xiǎo wáng', 'Xiao Wang'), ('跑步', 'pǎo bù', 'la course à pied'), ('早上', 'zǎo shang', 'le matin'),
            ('他奶奶', 'tā nǎi nai', 'sa grand-mère'), ('秋天', 'qiū tiān', 'en automne'), ('眼睛', 'yǎn jing', 'les yeux'))},
  [['g', 'e']], ['q']))

# 7. Écran 4 — sujet + goût général，尤其 + goût particulier
gabarits.append(gab(
  [S('s'), S('a'), P('，'), T('尤其', 'yóu qí'), S('b'), P('。')],
  '… …, et surtout ….',
  {'s': liste(('他', 'tā', 'il'), ('我姐姐', 'wǒ jiě jie', 'ma grande sœur'), ('我同事', 'wǒ tóng shì', 'mon collègue')),
   'a': col(('喜欢运动', 'xǐ huan yùn dòng', 'aime le sport'), ('爱吃水果', 'ài chī shuǐ guǒ', 'aime les fruits'), ('很怕冷', 'hěn pà lěng', 'est très frileux'),
            ('爱喝茶', 'ài hē chá', 'aime le thé'), ('会做饭', 'huì zuò fàn', 'sait cuisiner'), ('很关心孩子', 'hěn guān xīn hái zi', 'se soucie des enfants'),
            ('很想家', 'hěn xiǎng jiā', 'a le mal du pays'), ('爱听音乐', 'ài tīng yīn yuè', 'aime la musique'), ('喜欢小动物', 'xǐ huan xiǎo dòng wù', 'aime les animaux'),
            ('爱买衣服', 'ài mǎi yī fu', 'aime acheter des vêtements'), ('喜欢看书', 'xǐ huan kàn shū', 'aime lire'), ('喜欢旅行', 'xǐ huan lǚ xíng', 'aime voyager')),
   'b': col(('喜欢游泳', 'xǐ huan yóu yǒng', 'la natation'), ('爱吃西瓜', 'ài chī xī guā', 'la pastèque'), ('怕刮风', 'pà guā fēng', 'craint le vent'),
            ('爱喝绿茶', 'ài hē lǜ chá', 'le thé vert'), ('会做鱼', 'huì zuò yú', 'le poisson'), ('关心他们的学习', 'guān xīn tā men de xué xí', 'de leurs études'),
            ('想妈妈', 'xiǎng mā ma', 'sa mère lui manque'), ('爱听老歌', 'ài tīng lǎo gē', 'les vieilles chansons'), ('喜欢猫', 'xǐ huan māo', 'les chats'),
            ('爱买裙子', 'ài mǎi qún zi', 'des jupes'), ('喜欢看历史书', 'xǐ huan kàn lì shǐ shū', 'les livres d’histoire'), ('喜欢坐火车', 'xǐ huan zuò huǒ chē', 'en train'))},
  [['a', 'b']], ['s']))

# 8. Écran 5 — X + 多么 / 多 + adjectif + 啊！
gabarits.append(gab(
  [S('n'), S('m'), S('a'), T('啊', 'a'), P('！')],
  'Que … est … !',
  {'m': liste(('多么', 'duō me', 'que'), ('多', 'duō', 'que')),
   'n': col(('这个孩子', 'zhè ge hái zi', 'cet enfant'), ('这儿的风景', 'zhèr de fēng jǐng', 'le paysage ici'), ('今天的天气', 'jīn tiān de tiān qì', 'le temps aujourd’hui'),
            ('你的房间', 'nǐ de fáng jiān', 'ta chambre'), ('这个公园', 'zhè ge gōng yuán', 'ce parc'), ('一个人吃饭', 'yí ge rén chī fàn', 'manger seul'),
            ('她的头发', 'tā de tóu fa', 'ses cheveux'), ('学好一门语言', 'xué hǎo yì mén yǔ yán', 'maîtriser une langue'), ('这只小猫', 'zhè zhī xiǎo māo', 'ce chaton'),
            ('这首歌', 'zhè shǒu gē', 'cette chanson'), ('坐地铁', 'zuò dì tiě', 'prendre le métro'), ('老师', 'lǎo shī', 'le professeur')),
   'a': col(('聪明', 'cōng ming', 'intelligent'), ('美', 'měi', 'beau'), ('好', 'hǎo', 'beau'), ('干净', 'gān jìng', 'propre'), ('安静', 'ān jìng', 'calme'),
            ('没意思', 'méi yì si', 'ennuyeux'), ('长', 'cháng', 'longs'), ('不容易', 'bù róng yì', 'difficile'), ('可爱', 'kě ài', 'mignon'),
            ('好听', 'hǎo tīng', 'belle'), ('方便', 'fāng biàn', 'pratique'), ('关心我们', 'guān xīn wǒ men', 'attentif à nous'))},
  [['n', 'a']], ['m']))

# 9. Écran 5 — (这是)多么 + adjectif + 的 + nom + 啊！
gabarits.append(gab(
  [S('x'), S('a'), T('的', 'de'), S('n'), T('啊', 'a'), P('！')],
  'Quel … … !',
  {'x': liste(('多么', 'duō me', 'quel'), ('这是多么', 'zhè shì duō me', 'quel (c’est)')),
   'a': col(('漂亮', 'piào liang', 'joli'), ('可爱', 'kě ài', 'mignon'), ('好', 'hǎo', 'bon'), ('美', 'měi', 'beau'), ('聪明', 'cōng ming', 'intelligent'),
            ('热情', 'rè qíng', 'chaleureux'), ('舒服', 'shū fu', 'confortable'), ('有意思', 'yǒu yì si', 'intéressant'), ('安静', 'ān jìng', 'calme'),
            ('难得', 'nán dé', 'rare'), ('好听', 'hǎo tīng', 'beau'), ('重要', 'zhòng yào', 'important')),
   'n': col(('花', 'huā', 'fleur'), ('孩子', 'hái zi', 'enfant'), ('天气', 'tiān qì', 'temps'), ('地方', 'dì fang', 'endroit'), ('狗', 'gǒu', 'chien'),
            ('人', 'rén', 'personne'), ('床', 'chuáng', 'lit'), ('书', 'shū', 'livre'), ('晚上', 'wǎn shang', 'soirée'),
            ('机会', 'jī huì', 'occasion'), ('名字', 'míng zi', 'prénom'), ('决定', 'jué dìng', 'décision'))},
  [['a', 'n']], ['x']))

# 10. Écran 6 — moment + sujet + verbe + 得厉害
gabarits.append(gab(
  [S('t'), S('s'), S('v'), T('得', 'de'), T('厉害', 'lì hai'), P('。')],
  '…, … très fort.',
  {'t': liste(('今天早上', 'jīn tiān zǎo shang', 'ce matin'), ('昨天晚上', 'zuó tiān wǎn shang', 'hier soir')),
   's': col(('我的头', 'wǒ de tóu', 'ma tête'), ('孩子', 'hái zi', 'l’enfant'), ('路上', 'lù shang', 'sur la route'), ('外面', 'wài mian', 'dehors'),
            ('风', 'fēng', 'le vent'), ('他', 'tā', 'il'), ('我的肚子', 'wǒ de dù zi', 'mon ventre'), ('雨', 'yǔ', 'la pluie'),
            ('我的手', 'wǒ de shǒu', 'mes mains'), ('他的脚', 'tā de jiǎo', 'son pied'), ('她', 'tā', 'elle'), ('那只狗', 'nà zhī gǒu', 'ce chien')),
   'v': col(('疼', 'téng', 'fait mal'), ('咳嗽', 'ké sou', 'tousse'), ('堵', 'dǔ', 'ça bouchonne'), ('吵', 'chǎo', 'c’est bruyant'),
            ('刮', 'guā', 'souffle'), ('烧', 'shāo', 'a de la fièvre'), ('疼', 'téng', 'fait mal'), ('下', 'xià', 'tombe'),
            ('抖', 'dǒu', 'tremblent'), ('肿', 'zhǒng', 'est enflé'), ('哭', 'kū', 'pleure'), ('叫', 'jiào', 'aboie'))},
  [['s', 'v']], ['t']))

# 11. Écran 6 et 9 — X 真厉害，⋯！ (oral)
gabarits.append(gab(
  [S('x'), T('真', 'zhēn'), T('厉害', 'lì hai'), P('，'), S('v'), P('！')],
  '… est vraiment fort : … !',
  {'x': liste(('你', 'nǐ', 'tu'), ('他', 'tā', 'il'), ('你妹妹', 'nǐ mèi mei', 'ta petite sœur')),
   'v': liste(('会说四种语言', 'huì shuō sì zhǒng yǔ yán', 'parler quatre langues'), ('三天就学会了', 'sān tiān jiù xué huì le', 'avoir appris en trois jours'),
              ('一个人做了十个菜', 'yí ge rén zuò le shí ge cài', 'avoir cuisiné seul dix plats'), ('又考了第一名', 'yòu kǎo le dì yī míng', 'avoir encore été premier'),
              ('每天跑十公里', 'měi tiān pǎo shí gōng lǐ', 'courir dix kilomètres par jour'), ('什么都会修', 'shén me dōu huì xiū', 'savoir tout réparer'),
              ('这么快就做完了', 'zhè me kuài jiù zuò wán le', 'avoir déjà fini'), ('记住了这么多生词', 'jì zhù le zhè me duō shēng cí', 'avoir retenu tant de mots'))},
  [], ['x', 'v'], reg='oral'))

# 12. Écran 7 — X + 够 / 不够 + (personne) + verbe
gabarits.append(gab(
  [S('n'), S('q'), S('v'), P('。')],
  '… suffit (ne suffit pas) pour ….',
  {'q': liste(('够', 'gòu', 'suffit pour'), ('不够', 'bú gòu', 'ne suffit pas pour')),
   'n': col(('这些菜', 'zhè xiē cài', 'ces plats'), ('我们的钱', 'wǒ men de qián', 'notre argent'), ('这点儿时间', 'zhè diǎnr shí jiān', 'ce peu de temps'),
            ('这张床', 'zhè zhāng chuáng', 'ce lit'), ('这瓶水', 'zhè píng shuǐ', 'cette bouteille d’eau'), ('这些米', 'zhè xiē mǐ', 'ce riz'),
            ('一个小时', 'yí ge xiǎo shí', 'une heure'), ('两天', 'liǎng tiān', 'deux jours'), ('这些椅子', 'zhè xiē yǐ zi', 'ces chaises'),
            ('这个蛋糕', 'zhè ge dàn gāo', 'ce gâteau'), ('五十块', 'wǔ shí kuài', 'cinquante yuans'), ('这些作业', 'zhè xiē zuò yè', 'ces devoirs')),
   'v': col(('三个人吃', 'sān ge rén chī', 'trois personnes'), ('买两张票', 'mǎi liǎng zhāng piào', 'acheter deux billets'), ('去一趟超市', 'qù yí tàng chāo shì', 'aller au supermarché'),
            ('两个人睡', 'liǎng ge rén shuì', 'deux personnes'), ('喝一天', 'hē yì tiān', 'une journée'), ('吃一个星期', 'chī yí ge xīng qī', 'une semaine'),
            ('做完作业', 'zuò wán zuò yè', 'finir les devoirs'), ('看完这本书', 'kàn wán zhè běn shū', 'finir ce livre'), ('十个人坐', 'shí ge rén zuò', 'dix personnes'),
            ('大家吃', 'dà jiā chī', 'tout le monde'), ('打车回家', 'dǎ chē huí jiā', 'rentrer en taxi'), ('他做一天', 'tā zuò yì tiān', 'l’occuper une journée'))},
  [['n', 'v']], ['q']))

# 13. Écran 7 — X + 够 / 真够 + adjectif + 的 (oral)
gabarits.append(gab(
  [S('n'), S('q'), S('a'), T('的', 'de'), P('。')],
  '… est drôlement ….',
  {'q': liste(('够', 'gòu', 'drôlement'), ('真够', 'zhēn gòu', 'vraiment, drôlement')),
   'n': col(('今天', 'jīn tiān', 'aujourd’hui'), ('这家饭馆', 'zhè jiā fàn guǎn', 'ce restaurant'), ('你最近', 'nǐ zuì jìn', 'toi, ces temps-ci'),
            ('这个菜', 'zhè ge cài', 'ce plat'), ('你家', 'nǐ jiā', 'chez toi'), ('这次考试', 'zhè cì kǎo shì', 'cet examen'),
            ('他', 'tā', 'il'), ('路上', 'lù shang', 'la route'), ('外面', 'wài mian', 'dehors'), ('他说得', 'tā shuō de', 'sa façon de parler'),
            ('他的房间', 'tā de fáng jiān', 'sa chambre'), ('这个箱子', 'zhè ge xiāng zi', 'cette valise')),
   'a': col(('冷', 'lěng', 'froid'), ('贵', 'guì', 'cher'), ('忙', 'máng', 'occupé'), ('辣', 'là', 'épicé'), ('远', 'yuǎn', 'loin'), ('难', 'nán', 'difficile'),
            ('懒', 'lǎn', 'paresseux'), ('堵', 'dǔ', 'bouchée'), ('吵', 'chǎo', 'bruyant'), ('快', 'kuài', 'rapide'), ('乱', 'luàn', 'en désordre'), ('重', 'zhòng', 'lourde'))},
  [['n', 'a']], ['q'], reg='oral'))

# 14. Écran 8 — X + 全 / 全都 + verbe + 了
gabarits.append(gab(
  [S('n'), S('q'), S('v'), T('了', 'le'), P('。')],
  '… … tous, entièrement.',
  {'q': liste(('全', 'quán', 'tous'), ('全都', 'quán dōu', 'tous')),
   'n': col(('他们', 'tā men', 'ils'), ('票', 'piào', 'les billets'), ('我的衣服', 'wǒ de yī fu', 'mes vêtements'), ('作业', 'zuò yè', 'les devoirs'),
            ('钱', 'qián', 'l’argent'), ('生词', 'shēng cí', 'les mots nouveaux'), ('那些照片', 'nà xiē zhào piàn', 'ces photos'), ('朋友们', 'péng you men', 'les amis'),
            ('灯', 'dēng', 'les lumières'), ('杯子', 'bēi zi', 'les verres'), ('菜', 'cài', 'les plats'), ('学生们', 'xué sheng men', 'les élèves')),
   'v': col(('来', 'lái', 'sont venus'), ('卖完', 'mài wán', 'sont vendus'), ('湿', 'shī', 'sont mouillés'), ('做完', 'zuò wán', 'sont finis'),
            ('花完', 'huā wán', 'est dépensé'), ('忘', 'wàng', 'sont oubliés'), ('丢', 'diū', 'sont perdues'), ('走', 'zǒu', 'sont partis'),
            ('关', 'guān', 'sont éteintes'), ('洗干净', 'xǐ gān jìng', 'sont lavés'), ('吃完', 'chī wán', 'sont finis'), ('听懂', 'tīng dǒng', 'ont compris'))},
  [['n', 'v']], ['q']))

# 15. Écran 8 — 全 + nom + 都 + prédicat
gabarits.append(gab(
  [T('全', 'quán'), S('n'), T('都', 'dōu'), S('v'), P('。')],
  'Tout(e) … ….',
  {'n': liste(('家人', 'jiā rén', 'la famille'), ('班同学', 'bān tóng xué', 'la classe'), ('公司的人', 'gōng sī de rén', 'le personnel de l’entreprise')),
   'v': liste(('知道这件事', 'zhī dào zhè jiàn shì', 'être au courant'), ('来了', 'lái le', 'être venu'), ('笑了', 'xiào le', 'avoir ri'),
              ('同意', 'tóng yì', 'être d’accord'), ('在等你', 'zài děng nǐ', 't’attendre'), ('认识他', 'rèn shi tā', 'le connaître'),
              ('很高兴', 'hěn gāo xìng', 'être content'), ('喜欢吃辣的', 'xǐ huan chī là de', 'aimer manger épicé'))},
  [], ['n', 'v']))

# ---------------------------------------------------------------------
# Transformations (9), 改错 (8), réemplois (4)
# ---------------------------------------------------------------------
def TR(consigne, de, vers, fr, reg=None):
    d = {'consigne': consigne, 'de': EX(*de), 'vers': {'seg': seg(*vers), 'fr': fr}}
    if reg:
        d['reg'] = reg
    return d

transfo = [
  TR('Dites-le sur un ton plus soigné, avec 十分', ('他很想家。', 'tā hěn xiǎng jiā', 'Sa famille lui manque.'),
     [('他', 'tā'), ('十分', 'shí fēn'), ('想家', 'xiǎng jiā'), '。'], 'Sa famille lui manque beaucoup.'),
  TR('Réduisez encore l’écart, avec 稍微', ('他比我高一点儿。', 'tā bǐ wǒ gāo yì diǎnr', 'Il est un peu plus grand que moi.'),
     [('他', 'tā'), ('比我', 'bǐ wǒ'), ('稍微', 'shāo wēi'), ('高', 'gāo'), ('一点儿', 'yì diǎnr'), '。'], 'Il est un tout petit peu plus grand que moi.'),
  TR('Adoucissez la demande, avec 稍微', ('请等一下。', 'qǐng děng yí xià', 'Attendez un instant, s’il vous plaît.'),
     [('请', 'qǐng'), ('稍微', 'shāo wēi'), ('等', 'děng'), ('一下', 'yí xià'), '。'], 'Attendez juste un instant, s’il vous plaît.', reg='oral'),
  TR('Reliez les deux goûts avec 尤其', ('他喜欢运动，最喜欢游泳。', 'tā xǐ huan yùn dòng, zuì xǐ huan yóu yǒng', 'Il aime le sport, et plus que tout la natation.'),
     [('他', 'tā'), ('喜欢', 'xǐ huan'), ('运动', 'yùn dòng'), '，', ('尤其', 'yóu qí'), ('喜欢', 'xǐ huan'), ('游泳', 'yóu yǒng'), '。'], 'Il aime le sport, surtout la natation.'),
  TR('Exclamez-vous, avec 多么⋯啊', ('今天的天气很好。', 'jīn tiān de tiān qì hěn hǎo', 'Il fait beau aujourd’hui.'),
     [('今天的天气', 'jīn tiān de tiān qì'), ('多么', 'duō me'), ('好', 'hǎo'), ('啊', 'a'), '！'], 'Qu’il fait beau aujourd’hui !'),
  TR('Dites que c’est intense, avec 得厉害', ('我头很疼。', 'wǒ tóu hěn téng', 'J’ai mal à la tête.'),
     [('我头疼', 'wǒ tóu téng'), ('得', 'de'), ('厉害', 'lì hai'), '。'], 'J’ai très mal à la tête.'),
  TR('Dites-le avec 不够', ('这个房间太小了。', 'zhè ge fáng jiān tài xiǎo le', 'Cette chambre est trop petite.'),
     [('这个房间', 'zhè ge fáng jiān'), ('不够', 'bú gòu'), ('大', 'dà'), '。'], 'Cette chambre n’est pas assez grande.'),
  TR('Dites-le plus fort, entre amis, avec 够⋯的', ('今天挺冷的。', 'jīn tiān tǐng lěng de', 'Il fait plutôt froid aujourd’hui.'),
     [('今天', 'jīn tiān'), ('够', 'gòu'), ('冷的', 'lěng de'), '。'], 'Il fait drôlement froid aujourd’hui.', reg='oral'),
  TR('Remplacez 都 par un mot plus fort', ('他们都来了。', 'tā men dōu lái le', 'Ils sont tous venus.'),
     [('他们', 'tā men'), ('全', 'quán'), ('来了', 'lái le'), '。'], 'Ils sont tous venus, sans exception.'),
]

def FX(toks, bad, bon, why):
    s = seg(*toks)
    assert s[bad]['p']
    return {'seg': s, 'bad': bad, 'bon': bon, 'why': why}

fixes = [
  FX([('这件衣服', 'zhè jiàn yī fu'), ('稍微', 'shāo wēi'), ('大', 'dà'), '。'], 2, '这件衣服稍微大一点儿。',
     '稍微 annonce une petite quantité : ajoutez 一点儿 derrière l’adjectif.'),
  FX([('请', 'qǐng'), ('稍微', 'shāo wēi'), ('等', 'děng'), '。'], 2, '请稍微等一下。',
     'Derrière le verbe, il faut 一下 ou 一会儿. Sans eux, on ne dit que la formule 请稍等.'),
  FX([('这个菜', 'zhè ge cài'), ('稍微', 'shāo wēi'), ('很', 'hěn'), ('辣', 'là'), '。'], 2, '这个菜稍微有点儿辣。',
     '很 et 稍微 se contredisent : avec 稍微, dites 有点儿 devant l’adjectif.'),
  FX([('尤其', 'yóu qí'), ('别', 'bié'), ('迟到', 'chí dào'), '！'], 0, '千万别迟到！',
     'Le « surtout » d’une recommandation se dit 千万 ; 尤其 choisit un élément dans un ensemble.'),
  FX([('多么', 'duō me'), ('很', 'hěn'), ('漂亮的', 'piào liang de'), ('花', 'huā'), ('啊', 'a'), '！'], 1, '多么漂亮的花啊！',
     '多么 dose déjà l’adjectif : 很 est de trop.'),
  FX([('我头疼', 'wǒ tóu téng'), ('很', 'hěn'), ('厉害', 'lì hai'), '。'], 1, '我头疼得厉害。',
     'Le degré se rattache au verbe par 得 : 疼得厉害.'),
  FX([('我', 'wǒ'), ('没有', 'méi yǒu'), ('够', 'gòu'), ('时间', 'shí jiān'), '。'], 2, '我的时间不够。',
     '« Pas assez de temps » : 够 est un verbe, et ce qui manque passe devant lui.'),
  FX([('他们', 'tā men'), ('来了', 'lái le'), ('全', 'quán'), '。'], 2, '他们全来了。',
     '全 se place juste avant le verbe, comme 都.'),
]

reemploi = [
  {'q': 'Dans un magasin, la veste que vous essayez est un peu petite. Demandez-en une très légèrement plus grande.',
   'verif': [{'type': 'contient', 'v': '稍微', 'msg': 'Très légèrement : 稍微 devant l’adjectif.'},
             {'type': 'contient', 'v': '大一点儿', 'msg': 'La petite quantité derrière : 大一点儿.'}],
   'modeles': [EX('这件有点儿小，有没有稍微大一点儿的？', 'zhè jiàn yǒu diǎnr xiǎo, yǒu méi yǒu shāo wēi dà yì diǎnr de', 'Celle-ci est un peu petite, vous en auriez une un tout petit peu plus grande ?', reg='oral'),
               EX('请问，有稍微大一点儿的吗？', 'qǐng wèn, yǒu shāo wēi dà yì diǎnr de ma', 'Excusez-moi, vous avez un tout petit peu plus grand ?', reg='oral')],
   'criteres': ['稍微 devant 大, 一点儿 derrière', '的 pour dire « une plus grande »', 'Une question : 有没有⋯？ ou ⋯吗？']},
  {'q': 'Une amie chinoise vous demande si vous aimez la cuisine chinoise. Répondez, et dites ce que vous aimez surtout.',
   'verif': [{'type': 'contient', 'v': '尤其', 'msg': 'Surtout : 尤其是 devant un nom, 尤其 devant un verbe.'},
             {'type': 'contient', 'v': '喜欢', 'msg': 'Aimer : 喜欢.'}],
   'modeles': [EX('我很喜欢吃中国菜，尤其是饺子。', 'wǒ hěn xǐ huan chī zhōng guó cài, yóu qí shì jiǎo zi', 'J’aime beaucoup la cuisine chinoise, surtout les raviolis.'),
               EX('喜欢啊，尤其喜欢吃辣的。', 'xǐ huan a, yóu qí xǐ huan chī là de', 'Oh oui, surtout quand c’est épicé.', reg='oral')],
   'criteres': ['D’abord l’ensemble, puis l’élément', '是 après 尤其 si un nom suit', 'Pas de 千万 : ce n’est pas une recommandation']},
  {'q': 'Vous appelez votre collègue : vous avez très mal à la tête et vous ne viendrez pas travailler aujourd’hui.',
   'verif': [{'type': 'contient', 'v': '疼得厉害', 'msg': 'La douleur intense : 疼得厉害.'},
             {'type': 'contient', 'v': '今天', 'msg': 'Aujourd’hui : 今天.'}],
   'modeles': [EX('我头疼得厉害，今天不去上班了。', 'wǒ tóu téng de lì hai, jīn tiān bú qù shàng bān le', 'J’ai très mal à la tête, je ne viens pas travailler aujourd’hui.', reg='oral'),
               EX('我今天头疼得厉害，想请一天假。', 'wǒ jīn tiān tóu téng de lì hai, xiǎng qǐng yì tiān jià', 'J’ai très mal à la tête aujourd’hui, je voudrais prendre un jour de congé.')],
   'criteres': ['得 entre 疼 et 厉害', 'Pas de 很 à la place de 得', 'La conséquence ensuite : 不去上班了 ou 请假']},
  {'q': 'Chez des amis chinois, on remplit votre bol pour la troisième fois. Arrêtez votre hôte, gentiment.',
   'verif': [{'type': 'contient', 'v': '够了', 'msg': 'Cela suffit : 够了.'},
             {'type': 'contient', 'v': '吃', 'msg': 'Dites que vous ne pouvez plus manger : 吃.'}],
   'modeles': [EX('够了够了，我吃不完！', 'gòu le gòu le, wǒ chī bu wán', 'Ça suffit, ça suffit, je ne pourrai pas finir !', reg='oral'),
               EX('真的够了，谢谢，太好吃了！', 'zhēn de gòu le, xiè xie, tài hǎo chī le', 'C’est vraiment assez, merci, c’était délicieux !', reg='oral')],
   'criteres': ['够了, répété pour insister gentiment', 'Une raison : 吃不完', 'Un compliment sur la cuisine, si vous voulez']},
]

fiche = {
  'id': 'g408', 'hsk': 4, 'fam': 'phrase', 'th': ['decrire', 'quotidien'],
  'title': 'Doser : 十分, 更加, 稍微, 尤其, 多么, 厉害, 够, 全',
  'resume': 'Monter d’un ton (十分, 更加) ; dire « un tout petit peu », et pourquoi 稍微 appelle toujours 一点儿 ou 一下 ; mettre un élément en avant (尤其是) ; s’exclamer (多么⋯啊) ; admirer ou se plaindre avec 厉害 (你真厉害, 疼得厉害) ; dire que cela suffit, ou que c’est drôlement froid, avec 够 ; dire « tous » avec 全 ; lire 共 et 仅仅.',
  'hsk3': [],
  'equiv': equiv,
  'steps': steps, 'tableau': tableau, 'piege': piege,
  'voir': ['g202', 'g208', 'g302', 'g311', 'g326'],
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
    print('g408 — %d écrans, %d gabarits, %d phrases engendrées' % (len(steps), len(gabarits), tot))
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
