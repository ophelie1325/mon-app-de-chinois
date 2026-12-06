# -*- coding: utf-8 -*-
"""g404 — Insister (HSK 4).
连…都/也 (sujet, objet, verbe), 连…，更… et 更别说 ; 甚至 ; double négation
(不得不, 没有…不, 不会不) ; question rhétorique par interrogatif (谁不知道？,
哪儿, 怎么会) ; 再也不 / 再也没 ; 怎么也/都 + forme potentielle négative.
Rappels d’une ligne : 一…也不 et 什么都不 (g322), 难道 (g327), 不是…吗 (g330),
得 děi (g319), 只好 (g327), forme potentielle (g310).
Renvois : g322, g327, g330.
Usage : python3 outils/fiches/g404.py [--banque] [--tout] [--poser]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gram_lib import *

# ---------------------------------------------------------------------
# Écrans
# ---------------------------------------------------------------------
steps = [
  ecran('Même lui : 连⋯都, 连⋯也', [
    '<b>连</b>⋯<b>都</b>⋯ met en avant le cas le plus inattendu : 这个<b>连</b>小孩<b>都</b>知道 — <i>même un enfant sait ça</i>. Si l’enfant le sait, tout le monde le sait.',
    '连 se place devant ce qu’il souligne, et 都 ou 也 suit, juste avant le verbe : <b>连</b>老师<b>也</b>不知道. 都 et 也 se valent ; 也 se rencontre surtout avec une négation.',
    'Le français dit « même » et le pose où il veut : « même le professeur ne sait pas ». Le chinois encadre : 连 devant, 都 après. Sans 都 ni 也, la phrase boite : 连老师不知道 est fautif.',
    'Choisissez bien l’élément : le plus petit, le plus facile, le plus proche. 他太忙了，<b>连</b>饭<b>都</b>没吃 — <i>il était si occupé qu’il n’a même pas mangé</i>.'],
    [EX('这个连小孩都知道。', 'zhè ge lián xiǎo hái dōu zhī dào', 'Même un enfant sait ça.'),
     EX('连老师也不知道。', 'lián lǎo shī yě bù zhī dào', 'Même le professeur ne le sait pas.'),
     EX('他太忙了，连饭都没吃。', 'tā tài máng le, lián fàn dōu méi chī', 'Il était si occupé qu’il n’a même pas mangé.')],
    {'q': 'Quelle phrase est correcte ?', 'a': ['连老师都不知道。', '连老师不知道。'], 'ok': 0,
     'why': '连 réclame 都 ou 也, juste devant le verbe.'}),

  ecran('Tout passe devant le verbe', [
    'Quand 连 porte sur l’objet, l’objet quitte sa place et passe devant le verbe : 我<b>连</b>他的名字<b>都</b>忘了 — <i>j’ai même oublié son nom</i>.',
    'Avec 一 + classificateur, c’est le moule de la fiche 322, renforcé : 他<b>连</b>一句中文<b>也</b>不会说 — <i>il ne sait même pas dire une phrase de chinois</i>.',
    '连 peut aussi porter sur le verbe lui-même : 他<b>连</b>看<b>都</b>没看 — <i>il n’a même pas regardé</i>. Le verbe se dit deux fois : seul après 连, puis nié.',
    'Le sujet reste en tête, devant 连 : 我连他的名字都忘了. Le français place « même » après le verbe ; le chinois fait tout passer devant.'],
    [EX('我连他的名字都忘了。', 'wǒ lián tā de míng zi dōu wàng le', 'J’ai même oublié son nom.'),
     EX('他连一句中文也不会说。', 'tā lián yí jù Zhōng wén yě bú huì shuō', 'Il ne sait même pas dire une phrase de chinois.'),
     EX('他连看都没看。', 'tā lián kàn dōu méi kàn', 'Il n’a même pas regardé.')],
    {'q': '« Il n’a même pas dit merci » se dit :', 'a': ['他连谢谢都没说。', '他没说连谢谢。'], 'ok': 0,
     'why': '连 et ce qu’il souligne passent devant le verbe, avec 都.'}),

  ecran('À plus forte raison : 连⋯，更⋯ et 更别说', [
    '连 ouvre souvent un raisonnement : si même le cas le plus favorable échoue, les autres échouent à plus forte raison. La suite prend <b>更</b> : <b>连</b>老师<b>都</b>不知道，我<b>更</b>不知道了.',
    '更 se place après le sujet, devant le verbe ou l’adjectif. Le 了 final dit que la conclusion s’impose : 我更不知道了.',
    'Le tour figé <b>更别说</b>⋯<b>了</b> veut dire « sans parler de… » : 我<b>连</b>饭<b>都</b>不会做，<b>更别说</b>做中国菜了.',
    'Le français dit « alors moi, encore moins » ou « sans parler de… ». Le chinois garde l’ordre : d’abord le cas extrême avec 连, ensuite la conclusion : 他连走路都觉得累，<b>更别说</b>跑步了.'],
    [EX('连老师都不知道，我更不知道了。', 'lián lǎo shī dōu bù zhī dào, wǒ gèng bù zhī dào le', 'Si même le professeur ne le sait pas, moi encore moins.'),
     EX('我连饭都不会做，更别说做中国菜了。', 'wǒ lián fàn dōu bú huì zuò, gèng bié shuō zuò Zhōng guó cài le', 'Je ne sais même pas faire à manger, alors la cuisine chinoise…'),
     EX('他连走路都觉得累，更别说跑步了。', 'tā lián zǒu lù dōu jué de lèi, gèng bié shuō pǎo bù le', 'Même marcher le fatigue, sans parler de courir.')],
    {'q': '连老师都不知道，我更不知道了 veut dire :', 'a': ['si le professeur ne le sait pas, moi encore moins', 'le professeur en sait plus que moi sur tout'], 'ok': 0,
     'why': '连 pose le cas extrême ; 更 tire la conclusion pour les autres.'}),

  ecran('Aller jusqu’à : 甚至', [
    '<b>甚至</b> ajoute le dernier élément, le plus fort : 他很忙，<b>甚至</b>周末也要工作 — <i>il est très occupé, il travaille même le week-end</i>.',
    'Dans une liste, il se place devant le dernier terme : 大人、孩子，<b>甚至</b>爷爷奶奶都爱吃这个菜. Le français dit « et même », « jusqu’à ».',
    '甚至 se suffit à lui-même : 他<b>甚至</b>不知道我的名字. 连, lui, réclame toujours 都 ou 也.',
    'Les deux se combinent volontiers : 他<b>甚至连</b>一个电话<b>都</b>没打 — <i>il n’a même pas passé un coup de fil</i>. 甚至 annonce, 连⋯都 encadre.'],
    [EX('他很忙，甚至周末也要工作。', 'tā hěn máng, shèn zhì zhōu mò yě yào gōng zuò', 'Il est très occupé, il travaille même le week-end.'),
     EX('大人、孩子，甚至爷爷奶奶都爱吃这个菜。', 'dà rén, hái zi, shèn zhì yé ye nǎi nai dōu ài chī zhè ge cài', 'Les adultes, les enfants, et même les grands-parents adorent ce plat.'),
     EX('他甚至连一个电话都没打。', 'tā shèn zhì lián yí ge diàn huà dōu méi dǎ', 'Il n’a même pas passé un coup de fil.')],
    {'q': 'Lequel peut s’employer sans 都 ni 也 ?', 'a': ['甚至', '连'], 'ok': 0,
     'why': '甚至 se suffit à lui-même ; 连 appelle toujours 都 ou 也.'}),

  ecran('Deux négations qui insistent : 不得不, 没有⋯不, 不会不', [
    '<b>不得不</b> réunit deux négations, « ne pas pouvoir ne pas » : c’est la contrainte. 雨太大了，我们<b>不得不</b>回家 — <i>il pleuvait trop, nous avons dû rentrer</i>. C’est plus fort que 得 (fiche 319) ou 只好 (fiche 327).',
    'Le dernier 不 suit la règle habituelle : 不得<b>不</b>去 se lit <i>bù dé bú qù</i>. Pour « ne pas être obligé de », dites 不用 : 你不用来.',
    '<b>没有</b> + nom + <b>不</b> + verbe veut dire « tous, sans exception » : <b>没有</b>人<b>不</b>喜欢她 — <i>tout le monde l’aime</i>. C’est plus fort que 大家都喜欢她.',
    '<b>不会不</b> dit la quasi-certitude : 他答应了，<b>不会不</b>来的 — <i>il a promis, il viendra forcément</i>. Le français connaît le procédé (« personne qui ne l’aime »), mais l’emploie peu. Retenez : deux négations font une affirmation renforcée, jamais une négation.'],
    [EX('雨太大了，我们不得不回家。', 'yǔ tài dà le, wǒ men bù dé bù huí jiā', 'Il pleuvait trop, nous avons dû rentrer.'),
     EX('没有人不喜欢她。', 'méi yǒu rén bù xǐ huan tā', 'Tout le monde l’aime.'),
     EX('他答应了，不会不来的。', 'tā dā ying le, bú huì bù lái de', 'Il a promis, il viendra forcément.')],
    {'q': '没有人不喜欢她 veut dire :', 'a': ['tout le monde l’aime', 'personne ne l’aime'], 'ok': 0,
     'why': 'Les deux négations ne s’annulent pas en un « non » : elles renforcent le « oui ».'}),

  ecran('La question qui affirme : 谁不知道？', [
    'Vous avez vu 难道⋯吗 (fiche 327) et 不是⋯吗 (fiche 330). Les mots interrogatifs font la même chose : <b>谁</b>不知道？ — <i>qui ne le sait pas ?</i> Autrement dit, tout le monde le sait.',
    'Retournez la phrase pour trouver le sens. <b>谁</b> + négation veut dire « tout le monde » ; <b>谁</b> sans négation veut dire « personne » : <b>谁</b>想加班啊？ — <i>qui a envie de faire des heures supplémentaires ?</i>',
    '<b>哪儿</b> nie une chose : 我<b>哪儿</b>有时间？ — <i>je n’ai pas le temps, voyons</i>. <b>怎么会</b>⋯<b>呢</b> nie une possibilité : 我<b>怎么会</b>忘<b>呢</b>？ — <i>comment pourrais-je oublier ?</i>',
    'Ces questions n’attendent pas de réponse. Le mot interrogatif porte l’accent, et 啊 ou 呢 termine souvent la phrase ; 吗, lui, ne s’ajoute jamais : 谁不知道吗 est fautif.'],
    [EX('谁不知道？', 'shéi bù zhī dào', 'Tout le monde le sait.'),
     EX('谁想加班啊？', 'shéi xiǎng jiā bān a', 'Personne n’a envie de faire des heures supplémentaires.'),
     EX('我哪儿有时间？', 'wǒ nǎr yǒu shí jiān', 'Je n’ai pas le temps, voyons.'),
     EX('我怎么会忘呢？', 'wǒ zěn me huì wàng ne', 'Comment pourrais-je oublier ?')],
    {'q': '我哪儿有时间？ veut dire :', 'a': ['je n’ai pas le temps du tout', 'je cherche un moment libre'], 'ok': 0,
     'why': 'La question affirmative nie : 哪儿 écarte toute possibilité.'}),

  ecran('Plus jamais : 再也不, 再也没', [
    '<b>再也不</b> + verbe annonce une décision pour l’avenir : 我<b>再也不</b>去那家饭馆了 — <i>je ne retournerai plus jamais dans ce restaurant</i>. La phrase finit presque toujours par 了.',
    '<b>再也没</b> + verbe constate un fait passé, souvent avec 过 : 他走了以后，<b>再也没</b>回来过 — <i>après son départ, il n’est jamais revenu</i>.',
    'L’ordre est fixe : 再 + 也 + négation, après le sujet. Le français place « plus jamais » autour du verbe ; le chinois le met devant : 我<b>再也不</b>喝酒了.',
    '不 regarde l’avenir, 没 le passé : la même règle qu’ailleurs. 再也不回来过 est donc fautif ; dites 再也没回来过.'],
    [EX('我再也不去那家饭馆了。', 'wǒ zài yě bú qù nà jiā fàn guǎn le', 'Je ne retournerai plus jamais dans ce restaurant.'),
     EX('他走了以后，再也没回来过。', 'tā zǒu le yǐ hòu, zài yě méi huí lái guo', 'Après son départ, il n’est jamais revenu.'),
     EX('我再也不喝酒了。', 'wǒ zài yě bù hē jiǔ le', 'Je ne boirai plus jamais d’alcool.')],
    {'q': '« Depuis, je ne l’ai plus jamais revu » se dit :', 'a': ['后来我再也没见过他。', '后来我再也不见过他。'], 'ok': 0,
     'why': 'Un fait passé, avec 过 : 再也没.'}),

  ecran('Impossible, malgré tout : 怎么也, 怎么都', [
    'Vous connaissez 什么都不, 谁都不 (fiche 322). Avec <b>怎么</b>, le moule dit l’échec malgré tous les efforts : 我<b>怎么也</b>睡不着 — <i>impossible de m’endormir</i>.',
    'Le verbe prend souvent la forme potentielle négative (fiche 310) : 找不到, 记不住, 打不开. 钥匙我<b>怎么都</b>找不到 — <i>j’ai beau chercher, je ne trouve pas mes clés</i>.',
    'Avec 不 + verbe, il dit le refus obstiné : 他<b>怎么也</b>不同意 — <i>il ne veut rien savoir</i>.',
    'Le français dit « j’ai beau…, impossible de… » ou « pas moyen de… ». 也 et 都 se valent ; ce dont on parle se place souvent en tête, devant le sujet : 这个字我怎么也记不住.'],
    [EX('我怎么也睡不着。', 'wǒ zěn me yě shuì bu zháo', 'Impossible de m’endormir.'),
     EX('钥匙我怎么都找不到。', 'yào shi wǒ zěn me dōu zhǎo bu dào', 'J’ai beau chercher, je ne trouve pas mes clés.'),
     EX('他怎么也不同意。', 'tā zěn me yě bù tóng yì', 'Il ne veut rien savoir.')],
    {'q': '我怎么也睡不着 veut dire :', 'a': ['j’ai beau essayer, je n’arrive pas à dormir', 'je ne sais pas comment on dort'], 'ok': 0,
     'why': '怎么也 + forme potentielle négative : l’échec malgré les efforts.'}),

  ecran('À l’oral — 你连⋯都⋯？, 谁知道啊, 再也不⋯了', [
    'En conversation, 连⋯都 sert à s’étonner ou à s’indigner : 你<b>连</b>这个<b>都</b>不知道？ — <i>tu ne sais même pas ça ?</i>',
    'La question qui affirme se lance avec 啊 : <b>谁知道啊</b>！ — <i>qu’est-ce que j’en sais !</i> Littéralement, « qui le sait ? ».',
    'Après une mauvaise expérience, la phrase tombe d’un bloc, souvent sans sujet : <b>再也不</b>来了！ — <i>plus jamais !</i>',
    'Pour la contrainte, l’oral préfère souvent <b>没办法</b> à 不得不 : 没办法，只能加班 — <i>pas le choix, il faut faire des heures supplémentaires</i>.'],
    [EX('你连这个都不知道？', 'nǐ lián zhè ge dōu bù zhī dào', 'Tu ne sais même pas ça ?', reg='oral'),
     EX('谁知道啊！', 'shéi zhī dào a', 'Qu’est-ce que j’en sais !', reg='oral'),
     EX('再也不来了！', 'zài yě bù lái le', 'Plus jamais je ne reviens !', reg='oral'),
     EX('没办法，只能加班。', 'méi bàn fǎ, zhǐ néng jiā bān', 'Pas le choix, il faut faire des heures supplémentaires.', reg='oral')],
    {'q': 'Votre ami ignore une chose évidente. Vous vous étonnez :', 'a': ['你连这个都不知道？', '你甚至这个不知道？'], 'ok': 0,
     'why': '连⋯都 encadre la chose évidente ; 甚至 seul ne fait pas passer l’objet devant le verbe.'},
    reg='oral'),
]

# ---------------------------------------------------------------------
# Tableau, piège
# ---------------------------------------------------------------------
tableau = {'cols': ['Construction', 'Exemple', 'Ce qu’elle fait'], 'rows': [
  ['连 + sujet + 都 + verbe', '这个连小孩都知道', 'Même le cas le plus improbable'],
  ['连 + sujet + 也 + négation', '连老师也不知道', '也, surtout avec une négation'],
  ['Sujet + 连 + objet + 都 + verbe', '我连他的名字都忘了', 'L’objet passe devant le verbe'],
  ['连 + 一 + classificateur + nom + 也 + négation', '他连一句中文也不会说', 'Pas même un (fiche 322)'],
  ['连 + verbe + 都 + 没 + verbe', '他连看都没看', 'Pas même l’action'],
  ['连 A 都 …，B 更 … 了', '连老师都不知道，我更不知道了', 'À plus forte raison'],
  ['…，更别说 B 了', '我连饭都不会做，更别说做中国菜了', 'Sans parler de…'],
  ['…，甚至 + verbe', '他很忙，甚至周末也要工作', 'Jusqu’à'],
  ['A、B，甚至 C 都 …', '大人、孩子，甚至爷爷奶奶都爱吃这个菜', 'Le dernier, le plus fort'],
  ['甚至连 … 都 …', '他甚至连一个电话都没打', '甚至 annonce, 连⋯都 encadre'],
  ['不得不 + verbe', '雨太大了，我们不得不回家', 'Être obligé de'],
  ['没有人不 + verbe', '没有人不喜欢她', 'Tout le monde'],
  ['没有 + 一 + classificateur + 不 …', '我们班没有一个人不知道', 'Sans exception'],
  ['不会不 + verbe + 的', '他答应了，不会不来的', 'Forcément'],
  ['谁不 + verbe？', '谁不知道？', 'Tout le monde'],
  ['谁 + verbe + 啊？', '谁想加班啊？', 'Personne'],
  ['哪儿 + verbe？', '我哪儿有时间？', 'Nier une chose'],
  ['怎么会 … 呢？', '我怎么会忘呢？', 'Nier une possibilité'],
  ['难道 … 吗？ (fiche 327)', '难道你不知道吗？', 'S’étonner'],
  ['再也不 … 了', '我再也不去那家饭馆了', 'Plus jamais : une décision'],
  ['再也没 … 过', '他走了以后，再也没回来过', 'Plus jamais : un constat'],
  ['怎么也 + forme potentielle négative', '我怎么也睡不着', 'Impossible, malgré tout'],
  ['Thème + sujet + 怎么都 …', '钥匙我怎么都找不到', 'Ce dont on parle, en tête'],
  ['怎么也不 + verbe', '他怎么也不同意', 'Le refus obstiné'],
  ['你连 … 都 …？ (oral)', '你连这个都不知道？', 'S’étonner, s’indigner'],
  ['谁知道啊！ (oral)', '谁知道啊！', 'Qu’est-ce que j’en sais !'],
]}

piege = {
  'bad': {'hz': '他不会说连一句中文。', 'py': 'tā bú huì shuō lián yí jù Zhōng wén'},
  'good': {'hz': '他连一句中文也不会说。', 'py': 'tā lián yí jù Zhōng wén yě bú huì shuō'},
  'why': 'Le français place « même » après le verbe : « il ne sait même pas dire une phrase de chinois ». Le chinois fait l’inverse : 连 et ce qu’il souligne passent devant le verbe, et 也 ou 都 les rejoint juste avant la négation. Après le verbe, 连 ne se dit jamais : 他连一句中文也不会说.'}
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
  B([('这个', 'zhè ge'), ('连', 'lián'), ('小孩', 'xiǎo hái'), ('都', 'dōu'), ('知道', 'zhī dào'), '。'], 3, 'Même un enfant sait ça.'),
  B([('连', 'lián'), ('老师', 'lǎo shī'), ('也', 'yě'), ('不知道', 'bù zhī dào'), '。'], 2, 'Même le professeur ne le sait pas.'),
  B([('他', 'tā'), ('太忙了', 'tài máng le'), '，', ('连', 'lián'), ('饭', 'fàn'), ('都', 'dōu'), ('没吃', 'méi chī'), '。'], 5, 'Il était si occupé qu’il n’a même pas mangé.'),
  B([('我', 'wǒ'), ('连', 'lián'), ('他的名字', 'tā de míng zi'), ('都', 'dōu'), ('忘了', 'wàng le'), '。'], 3, 'J’ai même oublié son nom.'),
  B([('他', 'tā'), ('连', 'lián'), ('一句中文', 'yí jù Zhōng wén'), ('也', 'yě'), ('不会说', 'bú huì shuō'), '。'], 3, 'Il ne sait même pas dire une phrase de chinois.'),
  B([('他', 'tā'), ('连', 'lián'), ('看', 'kàn'), ('都', 'dōu'), ('没看', 'méi kàn'), '。'], 1, 'Il n’a même pas regardé.'),
  B([('连', 'lián'), ('老师', 'lǎo shī'), ('都', 'dōu'), ('不知道', 'bù zhī dào'), '，', ('我', 'wǒ'), ('更', 'gèng'), ('不知道了', 'bù zhī dào le'), '。'], 6, 'Si même le professeur ne le sait pas, moi encore moins.'),
  B([('我', 'wǒ'), ('连', 'lián'), ('饭', 'fàn'), ('都', 'dōu'), ('不会做', 'bú huì zuò'), '，', ('更别说', 'gèng bié shuō'), ('做中国菜了', 'zuò Zhōng guó cài le'), '。'], 6, 'Je ne sais même pas faire à manger, alors la cuisine chinoise…'),
  B([('他', 'tā'), ('很忙', 'hěn máng'), '，', ('甚至', 'shèn zhì'), ('周末', 'zhōu mò'), ('也要工作', 'yě yào gōng zuò'), '。'], 3, 'Il est très occupé, il travaille même le week-end.'),
  B([('他', 'tā'), ('甚至', 'shèn zhì'), ('连', 'lián'), ('一个电话', 'yí ge diàn huà'), ('都', 'dōu'), ('没打', 'méi dǎ'), '。'], 2, 'Il n’a même pas passé un coup de fil.'),
  B([('雨', 'yǔ'), ('太大了', 'tài dà le'), '，', ('我们', 'wǒ men'), ('不得不', 'bù dé bù'), ('回家', 'huí jiā'), '。'], 4, 'Il pleuvait trop, nous avons dû rentrer.'),
  B([('没有', 'méi yǒu'), ('人', 'rén'), ('不喜欢', 'bù xǐ huan'), ('她', 'tā'), '。'], 0, 'Tout le monde l’aime.'),
  B([('他', 'tā'), ('答应了', 'dā ying le'), '，', ('不会', 'bú huì'), ('不来', 'bù lái'), ('的', 'de'), '。'], 3, 'Il a promis, il viendra forcément.'),
  B([('谁', 'shéi'), ('不知道', 'bù zhī dào'), '？'], 0, 'Tout le monde le sait.'),
  B([('我', 'wǒ'), ('哪儿', 'nǎr'), ('有', 'yǒu'), ('时间', 'shí jiān'), '？'], 1, 'Je n’ai pas le temps, voyons.'),
  B([('我', 'wǒ'), ('再', 'zài'), ('也', 'yě'), ('不去', 'bú qù'), ('那家饭馆了', 'nà jiā fàn guǎn le'), '。'], 2, 'Je ne retournerai plus jamais dans ce restaurant.'),
  B([('钥匙', 'yào shi'), ('我', 'wǒ'), ('怎么', 'zěn me'), ('也', 'yě'), ('找不到', 'zhǎo bu dào'), '。'], 2, 'J’ai beau chercher, je ne trouve pas mes clés.'),
  B([('你', 'nǐ'), ('连', 'lián'), ('这个', 'zhè ge'), ('都', 'dōu'), ('不知道', 'bù zhī dào'), '？'], 1, 'Tu ne sais même pas ça ?', reg='oral'),
]
leurres = ['为了', '一边', '把', '被', '比', '的', '跟', '往', '向', '关于', '而是', '离']
equiv = [['都', '也']]

# ---------------------------------------------------------------------
# Gabarits
# ---------------------------------------------------------------------
gabarits = []

# 1. Écran 1 — thème + 连 + personne + 都/也 + verbe
gabarits.append(gab(
  [S('t'), T('连', 'lián'), S('a'), S('d'), S('b'), P('。')],
  '…, même … ….',
  {'d': liste(('都', 'dōu', 'même'), ('也', 'yě', 'même')),
   't': col(('这个字', 'zhè ge zì', 'ce caractère'), ('这个菜', 'zhè ge cài', 'ce plat'),
            ('这个问题', 'zhè ge wèn tí', 'cette question'), ('这件事', 'zhè jiàn shì', 'cette affaire'),
            ('这首歌', 'zhè shǒu gē', 'cette chanson'), ('这么简单的题', 'zhè me jiǎn dān de tí', 'un exercice aussi simple'),
            ('这家饭馆', 'zhè jiā fàn guǎn', 'ce restaurant'), ('那个地方', 'nà ge dì fang', 'cet endroit'),
            ('这种手机', 'zhè zhǒng shǒu jī', 'ce genre de téléphone'), ('这本书', 'zhè běn shū', 'ce livre'),
            ('这个消息', 'zhè ge xiāo xi', 'cette nouvelle'), ('这个游戏', 'zhè ge yóu xì', 'ce jeu')),
   'a': col(('小孩', 'xiǎo hái', 'un enfant'), ('我爸爸', 'wǒ bà ba', 'mon père'),
            ('老师', 'lǎo shī', 'le professeur'), ('他妈妈', 'tā mā ma', 'sa mère'),
            ('我奶奶', 'wǒ nǎi nai', 'ma grand-mère'), ('我弟弟', 'wǒ dì di', 'mon petit frère'),
            ('外国人', 'wài guó rén', 'les étrangers'), ('出租车司机', 'chū zū chē sī jī', 'les chauffeurs de taxi'),
            ('我爷爷', 'wǒ yé ye', 'mon grand-père'), ('中国人', 'Zhōng guó rén', 'les Chinois'),
            ('老板', 'lǎo bǎn', 'le patron'), ('我妈妈', 'wǒ mā ma', 'ma mère')),
   'b': col(('认识', 'rèn shi', 'le connaît'), ('会做', 'huì zuò', 'sait le faire'),
            ('回答不了', 'huí dá bu liǎo', 'ne sait pas y répondre'), ('不知道', 'bù zhī dào', 'ne le sait pas'),
            ('会唱', 'huì chàng', 'sait la chanter'), ('会做', 'huì zuò', 'sait le faire'),
            ('知道', 'zhī dào', 'le connaissent'), ('找不到', 'zhǎo bu dào', 'ne le trouvent pas'),
            ('会用', 'huì yòng', 'sait s’en servir'), ('看不懂', 'kàn bu dǒng', 'ne le comprennent pas'),
            ('不知道', 'bù zhī dào', 'ne la connaît pas'), ('会玩儿', 'huì wánr', 'sait y jouer'))},
  [['t', 'a', 'b']], ['d']))

# 2. Écran 2 — sujet + 连 + 一 + classificateur + nom + 也/都 + négation + verbe
gabarits.append(gab(
  [S('s'), T('连', 'lián'), S('o'), S('d'), S('v'), P('。')],
  '… n’a même pas ….',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('她', 'tā', 'elle')),
   'd': liste(('也', 'yě', 'même'), ('都', 'dōu', 'même')),
   'o': col(('一句话', 'yí jù huà', 'un mot'), ('一口水', 'yì kǒu shuǐ', 'une gorgée d’eau'),
            ('一个电话', 'yí ge diàn huà', 'un coup de fil'), ('一句中文', 'yí jù Zhōng wén', 'une phrase de chinois'),
            ('一分钱', 'yì fēn qián', 'un centime'), ('一个朋友', 'yí ge péng you', 'un ami'),
            ('一本书', 'yì běn shū', 'un livre'), ('一顿饭', 'yí dùn fàn', 'un repas'),
            ('一个汉字', 'yí ge Hàn zì', 'un caractère'), ('一天', 'yì tiān', 'un jour'),
            ('一次', 'yí cì', 'une fois'), ('一张照片', 'yì zhāng zhào piàn', 'une photo')),
   'v': col(('没说', 'méi shuō', 'dire'), ('没喝', 'méi hē', 'boire'),
            ('没打', 'méi dǎ', 'passer'), ('不会说', 'bú huì shuō', 'savoir dire'),
            ('没有', 'méi yǒu', 'avoir'), ('没有', 'méi yǒu', 'avoir'),
            ('没看过', 'méi kàn guo', 'lire'), ('没吃', 'méi chī', 'prendre'),
            ('不认识', 'bú rèn shi', 'connaître'), ('没休息', 'méi xiū xi', 'se reposer'),
            ('没来过', 'méi lái guo', 'venir'), ('没拍', 'méi pāi', 'prendre'))},
  [['o', 'v']], ['s', 'd']))

# 3. Écran 2 — sujet + 连 + verbe + 都 + 没 + verbe
gabarits.append(gab(
  [S('s'), T('连', 'lián'), S('v'), T('都', 'dōu'), S('n'), P('。')],
  '… n’a même pas ….',
  {'s': liste(('他', 'tā', 'il'), ('她', 'tā', 'elle'), ('我', 'wǒ', 'je')),
   'v': col(('看', 'kàn', 'regarder'), ('问', 'wèn', 'demander'),
            ('想', 'xiǎng', 'réfléchir'), ('试', 'shì', 'essayer'),
            ('尝', 'cháng', 'goûter'), ('听', 'tīng', 'écouter'),
            ('动', 'dòng', 'bouger'), ('等', 'děng', 'attendre'),
            ('碰', 'pèng', 'toucher'), ('笑', 'xiào', 'sourire'),
            ('停', 'tíng', 's’arrêter'), ('哭', 'kū', 'pleurer')),
   'n': col(('没看', 'méi kàn', 'regardé'), ('没问', 'méi wèn', 'demandé'),
            ('没想', 'méi xiǎng', 'réfléchi'), ('没试', 'méi shì', 'essayé'),
            ('没尝', 'méi cháng', 'goûté'), ('没听', 'méi tīng', 'écouté'),
            ('没动', 'méi dòng', 'bougé'), ('没等', 'méi děng', 'attendu'),
            ('没碰', 'méi pèng', 'touché'), ('没笑', 'méi xiào', 'souri'),
            ('没停', 'méi tíng', 'arrêté'), ('没哭', 'méi kū', 'pleuré'))},
  [['v', 'n']], ['s']))

# 4. Écran 3 — sujet + 连 A 都 B，更别说 C 了
gabarits.append(gab(
  [S('s'), T('连', 'lián'), S('a'), T('都', 'dōu'), S('b'), P('，'), T('更别说', 'gèng bié shuō'), S('c'), T('了', 'le'), P('。')],
  '… ne … même pas …, sans parler de ….',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('她', 'tā', 'elle')),
   'a': col(('饭', 'fàn', 'à manger'), ('英语', 'Yīng yǔ', 'anglais'),
            ('走路', 'zǒu lù', 'marcher'), ('自行车', 'zì xíng chē', 'le vélo'),
            ('拼音', 'pīn yīn', 'le pinyin'), ('一百块', 'yì bǎi kuài', 'cent yuans'),
            ('鸡蛋', 'jī dàn', 'un œuf'), ('周末', 'zhōu mò', 'le week-end'),
            ('早饭', 'zǎo fàn', 'le petit déjeuner'), ('手机', 'shǒu jī', 'un téléphone'),
            ('一公里', 'yì gōng lǐ', 'un kilomètre'), ('字', 'zì', 'les caractères')),
   'b': col(('不会做', 'bú huì zuò', 'ne pas savoir faire'), ('不会说', 'bú huì shuō', 'ne pas parler'),
            ('觉得累', 'jué de lèi', 'trouver fatigant'), ('不会骑', 'bú huì qí', 'ne pas savoir faire de'),
            ('不会', 'bú huì', 'ne pas connaître'), ('没有', 'méi yǒu', 'ne pas avoir'),
            ('不会煮', 'bú huì zhǔ', 'ne pas savoir cuire'), ('要工作', 'yào gōng zuò', 'devoir travailler'),
            ('没时间吃', 'méi shí jiān chī', 'ne pas avoir le temps de prendre'), ('不会用', 'bú huì yòng', 'ne pas savoir utiliser'),
            ('跑不了', 'pǎo bu liǎo', 'ne pas pouvoir courir'), ('写不好', 'xiě bu hǎo', 'mal écrire')),
   'c': col(('做中国菜', 'zuò Zhōng guó cài', 'la cuisine chinoise'), ('中文', 'Zhōng wén', 'le chinois'),
            ('跑步', 'pǎo bù', 'courir'), ('开车', 'kāi chē', 'conduire'),
            ('汉字', 'Hàn zì', 'les caractères'), ('一千块', 'yì qiān kuài', 'mille yuans'),
            ('做蛋糕', 'zuò dàn gāo', 'faire un gâteau'), ('休假', 'xiū jià', 'prendre des congés'),
            ('运动', 'yùn dòng', 'faire du sport'), ('电脑', 'diàn nǎo', 'un ordinateur'),
            ('十公里', 'shí gōng lǐ', 'dix kilomètres'), ('写文章', 'xiě wén zhāng', 'écrire un texte'))},
  [['a', 'b', 'c']], ['s']))

# 5. Écran 4 — sujet + constat，甚至 + le plus fort
gabarits.append(gab(
  [S('s'), S('a'), P('，'), T('甚至', 'shèn zhì'), S('b'), P('。')],
  '… …, et même ….',
  {'s': liste(('他', 'tā', 'il'), ('她', 'tā', 'elle')),
   'a': col(('很忙', 'hěn máng', 'est très occupé'), ('太累了', 'tài lèi le', 'est épuisé'),
            ('很生气', 'hěn shēng qì', 'est très fâché'), ('很爱吃中国菜', 'hěn ài chī Zhōng guó cài', 'adore la cuisine chinoise'),
            ('中文很好', 'Zhōng wén hěn hǎo', 'parle très bien chinois'), ('很紧张', 'hěn jǐn zhāng', 'est très stressé'),
            ('很省钱', 'hěn shěng qián', 'est très économe'), ('很害怕', 'hěn hài pà', 'a très peur'),
            ('工作很认真', 'gōng zuò hěn rèn zhēn', 'travaille très sérieusement'), ('每天都运动', 'měi tiān dōu yùn dòng', 'fait du sport tous les jours'),
            ('很热情', 'hěn rè qíng', 'est très accueillant'), ('对我很好', 'duì wǒ hěn hǎo', 'est très gentil avec moi')),
   'b': col(('周末也要工作', 'zhōu mò yě yào gōng zuò', 'travaille le week-end'), ('饭都不想吃', 'fàn dōu bù xiǎng chī', 'n’a pas envie de manger'),
            ('不想跟我说话', 'bù xiǎng gēn wǒ shuō huà', 'ne veut plus me parler'), ('自己学会了包饺子', 'zì jǐ xué huì le bāo jiǎo zi', 'a appris à faire des raviolis'),
            ('能看懂中国电影', 'néng kàn dǒng Zhōng guó diàn yǐng', 'comprend les films chinois'), ('一晚上都没睡', 'yì wǎn shang dōu méi shuì', 'n’a pas dormi de la nuit'),
            ('从来不坐出租车', 'cóng lái bú zuò chū zū chē', 'ne prend jamais le taxi'), ('哭了', 'kū le', 'a pleuré'),
            ('生病了也来上班', 'shēng bìng le yě lái shàng bān', 'vient travailler malade'), ('下雨天也去跑步', 'xià yǔ tiān yě qù pǎo bù', 'court sous la pluie'),
            ('请我去家里吃饭', 'qǐng wǒ qù jiā lǐ chī fàn', 'm’a invité à dîner chez lui'), ('帮我找到了工作', 'bāng wǒ zhǎo dào le gōng zuò', 'm’a aidé à trouver du travail'))},
  [['a', 'b']], ['s']))

# 6. Écran 5 — situation，sujet + 不得 + 不 V (le second 不 porté par la liste)
gabarits.append(gab(
  [S('a'), P('，'), S('s'), T('不得', 'bù dé'), S('v'), P('。')],
  '…, … a dû ….',
  {'s': liste(('我', 'wǒ', 'je'), ('我们', 'wǒ men', 'nous'), ('他', 'tā', 'il')),
   'a': col(('雨太大了', 'yǔ tài dà le', 'il pleuvait trop'), ('工作没做完', 'gōng zuò méi zuò wán', 'le travail n’était pas fini'),
            ('车坏了', 'chē huài le', 'la voiture était en panne'), ('钱不够', 'qián bú gòu', 'l’argent manquait'),
            ('房租太贵', 'fáng zū tài guì', 'le loyer était trop cher'), ('下大雪了', 'xià dà xuě le', 'il neigeait beaucoup'),
            ('飞机晚点了', 'fēi jī wǎn diǎn le', 'l’avion avait du retard'), ('公司要求大家都去', 'gōng sī yāo qiú dà jiā dōu qù', 'l’entreprise exigeait que tout le monde y aille'),
            ('没有地铁了', 'méi yǒu dì tiě le', 'il n’y avait plus de métro'), ('饭馆都关门了', 'fàn guǎn dōu guān mén le', 'les restaurants étaient fermés'),
            ('孩子病了', 'hái zi bìng le', 'l’enfant était malade'), ('电脑坏了', 'diàn nǎo huài le', 'l’ordinateur était en panne')),
   'v': col(('不回家', 'bù huí jiā', 'rentrer'), ('不加班', 'bù jiā bān', 'faire des heures supplémentaires'),
            ('不走路去', 'bù zǒu lù qù', 'y aller à pied'), ('不借钱', 'bú jiè qián', 'emprunter'),
            ('不搬家', 'bù bān jiā', 'déménager'), ('不在家工作', 'bú zài jiā gōng zuò', 'travailler à la maison'),
            ('不多等几个小时', 'bù duō děng jǐ ge xiǎo shí', 'attendre quelques heures de plus'), ('不去', 'bú qù', 'y aller'),
            ('不打车', 'bù dǎ chē', 'prendre un taxi'), ('不自己做饭', 'bú zì jǐ zuò fàn', 'cuisiner soi-même'),
            ('不早点儿回家', 'bù zǎo diǎnr huí jiā', 'rentrer plus tôt'), ('不买新的', 'bù mǎi xīn de', 'en acheter un neuf'))},
  [['a', 'v']], ['s']))

# 7. Écran 5 — thème + 没有 + nom + 不 V (tous, sans exception)
gabarits.append(gab(
  [S('t'), T('没有', 'méi yǒu'), S('n'), S('v'), P('。')],
  '… : tous, sans exception, ….',
  {'t': col(('我们班', 'wǒ men bān', 'dans notre classe'), ('这里', 'zhè lǐ', 'ici'),
            ('公司里', 'gōng sī lǐ', 'au bureau'), ('这家店的菜', 'zhè jiā diàn de cài', 'les plats de ce restaurant'),
            ('他的学生', 'tā de xué sheng', 'ses élèves'), ('这些衣服', 'zhè xiē yī fu', 'ces vêtements'),
            ('在中国', 'zài Zhōng guó', 'en Chine'), ('这个城市', 'zhè ge chéng shì', 'dans cette ville'),
            ('我们家', 'wǒ men jiā', 'chez nous'), ('他做的菜', 'tā zuò de cài', 'les plats qu’il fait'),
            ('这次考试', 'zhè cì kǎo shì', 'à cet examen'), ('这些书', 'zhè xiē shū', 'ces livres')),
   'n': col(('一个人', 'yí ge rén', 'une seule personne'), ('人', 'rén', 'personne'),
            ('人', 'rén', 'personne'), ('一个', 'yí ge', 'un seul'),
            ('一个', 'yí ge', 'un seul'), ('一件', 'yí jiàn', 'un seul'),
            ('人', 'rén', 'personne'), ('一个地方', 'yí ge dì fang', 'un seul endroit'),
            ('人', 'rén', 'personne'), ('一个', 'yí ge', 'un seul'),
            ('一个学生', 'yí ge xué sheng', 'un seul élève'), ('一本', 'yì běn', 'un seul')),
   'v': col(('不知道', 'bù zhī dào', 'le savent'), ('不认识他', 'bú rèn shi tā', 'le connaissent'),
            ('不喜欢她', 'bù xǐ huan tā', 'l’apprécient'), ('不好吃', 'bù hǎo chī', 'sont bons'),
            ('不怕他', 'bú pà tā', 'le craignent'), ('不贵', 'bú guì', 'sont chers'),
            ('不知道这首歌', 'bù zhī dào zhè shǒu gē', 'connaissent cette chanson'), ('不堵车', 'bù dǔ chē', 'est embouteillé'),
            ('不爱吃饺子', 'bú ài chī jiǎo zi', 'adorent les raviolis'), ('不辣', 'bú là', 'sont épicés'),
            ('不紧张', 'bù jǐn zhāng', 'étaient stressés'), ('他没看过', 'tā méi kàn guo', 'il les a tous lus'))},
  [['t', 'n', 'v']], []))

# 8. Écran 5 — sujet + raison，不会 + 不 V + 的 (quasi-certitude)
gabarits.append(gab(
  [S('s'), S('a'), P('，'), T('不会', 'bú huì'), S('v'), T('的', 'de'), P('。')],
  '… …, … forcément.',
  {'s': liste(('他', 'tā', 'il'), ('她', 'tā', 'elle')),
   'a': col(('答应了', 'dā ying le', 'a promis'), ('最喜欢吃饺子', 'zuì xǐ huan chī jiǎo zi', 'adore les raviolis'),
            ('是你的好朋友', 'shì nǐ de hǎo péng you', 'est ton ami'), ('那么认真', 'nà me rèn zhēn', 'est si sérieux'),
            ('知道明天考试', 'zhī dào míng tiān kǎo shì', 'sait que l’examen est demain'), ('是医生', 'shì yī shēng', 'est médecin'),
            ('在北京住了十年', 'zài Běi jīng zhù le shí nián', 'a vécu dix ans à Pékin'), ('很爱干净', 'hěn ài gān jìng', 'est très soigneux'),
            ('是老师', 'shì lǎo shī', 'est professeur'), ('每天都看手机', 'měi tiān dōu kàn shǒu jī', 'regarde son téléphone tous les jours'),
            ('那么爱你', 'nà me ài nǐ', 't’aime tant'), ('最喜欢热闹', 'zuì xǐ huan rè nao', 'adore l’animation')),
   'v': col(('不来', 'bù lái', 'viendra'), ('不吃', 'bù chī', 'en mangera'),
            ('不帮你', 'bù bāng nǐ', 't’aidera'), ('不准备', 'bù zhǔn bèi', 'se préparera'),
            ('不复习', 'bú fù xí', 'révisera'), ('不知道', 'bù zhī dào', 'le sait'),
            ('不认识路', 'bú rèn shi lù', 'connaît le chemin'), ('不洗手', 'bù xǐ shǒu', 'se lavera les mains'),
            ('不懂', 'bù dǒng', 'comprend'), ('不回你的短信', 'bù huí nǐ de duǎn xìn', 'répondra à ton message'),
            ('不管你', 'bù guǎn nǐ', 's’occupera de toi'), ('不参加', 'bù cān jiā', 'participera'))},
  [['a', 'v']], ['s']))

# 9. Écran 6 — constat，谁 + verbe + 啊？ (oral)
gabarits.append(gab(
  [S('a'), P('，'), T('谁', 'shéi'), S('v'), T('啊', 'a'), P('？')],
  '…, qui … ? (tout le monde, ou personne)',
  {'a': col(('这么简单', 'zhè me jiǎn dān', 'c’est si simple'), ('明天放假', 'míng tiān fàng jià', 'demain, c’est congé'),
            ('这首歌这么有名', 'zhè shǒu gē zhè me yǒu míng', 'cette chanson est si connue'), ('天天加班', 'tiān tiān jiā bān', 'des heures supplémentaires tous les jours'),
            ('外面这么冷', 'wài mian zhè me lěng', 'il fait si froid dehors'), ('放假的时候', 'fàng jià de shí hou', 'pendant les vacances'),
            ('这么贵', 'zhè me guì', 'c’est si cher'), ('饺子这么好吃', 'jiǎo zi zhè me hǎo chī', 'les raviolis sont si bons'),
            ('他人那么好', 'tā rén nà me hǎo', 'il est si gentil'), ('菜这么辣', 'cài zhè me là', 'c’est si épicé'),
            ('路上这么堵', 'lù shang zhè me dǔ', 'ça bouchonne tellement'), ('字写得这么乱', 'zì xiě de zhè me luàn', 'c’est si mal écrit')),
   'v': col(('不会', 'bú huì', 'ne sait pas faire'), ('不高兴', 'bù gāo xìng', 'n’est pas content'),
            ('不知道', 'bù zhī dào', 'ne la connaît pas'), ('不累', 'bú lèi', 'n’est pas fatigué'),
            ('想出去', 'xiǎng chū qù', 'a envie de sortir'), ('想工作', 'xiǎng gōng zuò', 'a envie de travailler'),
            ('买得起', 'mǎi de qǐ', 'peut se l’offrir'), ('不爱吃', 'bú ài chī', 'ne les aime pas'),
            ('不喜欢他', 'bù xǐ huan tā', 'ne l’aime pas'), ('吃得下', 'chī de xià', 'peut le manger'),
            ('不迟到', 'bù chí dào', 'n’arrive pas en retard'), ('看得懂', 'kàn de dǒng', 'peut le lire'))},
  [['a', 'v']], [], reg='oral'))

# 10. Écran 6 — sujet + 哪儿 / 怎么会 … ？ (oral)
gabarits.append(gab(
  [S('s'), S('v'), P('？')],
  '… ? (question qui nie)',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('她', 'tā', 'elle')),
   'v': liste(('哪儿有时间', 'nǎr yǒu shí jiān', 'où trouver le temps'), ('哪儿有钱', 'nǎr yǒu qián', 'où trouver l’argent'),
              ('哪儿知道', 'nǎr zhī dào', 'comment savoir'), ('哪儿会做饭', 'nǎr huì zuò fàn', 'savoir cuisiner, vraiment'),
              ('哪儿吃得了这么多', 'nǎr chī de liǎo zhè me duō', 'manger autant, vraiment'), ('哪儿说过这句话', 'nǎr shuō guo zhè jù huà', 'avoir dit ça, vraiment'),
              ('怎么会忘呢', 'zěn me huì wàng ne', 'comment oublier'), ('怎么会不知道呢', 'zěn me huì bù zhī dào ne', 'comment l’ignorer'),
              ('怎么会生你的气呢', 'zěn me huì shēng nǐ de qì ne', 'comment t’en vouloir'), ('怎么会骗你呢', 'zěn me huì piàn nǐ ne', 'comment te mentir'),
              ('怎么会不喜欢呢', 'zěn me huì bù xǐ huan ne', 'comment ne pas aimer'), ('怎么能这么说呢', 'zěn me néng zhè me shuō ne', 'comment dire une chose pareille'))},
  [], ['s', 'v'], reg='oral'))

# 11. Écran 7 — sujet + 再也 + 不 V + 了 (décision)
gabarits.append(gab(
  [S('s'), T('再也', 'zài yě'), S('v'), T('了', 'le'), P('。')],
  '… ne … plus jamais.',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('她', 'tā', 'elle')),
   'v': liste(('不去那家饭馆', 'bú qù nà jiā fàn guǎn', 'aller dans ce restaurant'), ('不喝酒', 'bù hē jiǔ', 'boire d’alcool'),
              ('不相信别人', 'bù xiāng xìn bié rén', 'faire confiance aux autres'), ('不抽烟', 'bù chōu yān', 'fumer'),
              ('不迟到', 'bù chí dào', 'être en retard'), ('不睡这么晚', 'bú shuì zhè me wǎn', 'se coucher si tard'),
              ('不跟那个人说话', 'bù gēn nà ge rén shuō huà', 'parler à cette personne'), ('不借钱给别人', 'bú jiè qián gěi bié rén', 'prêter d’argent'),
              ('不一个人去', 'bù yí ge rén qù', 'y aller seul'), ('不吃这么多', 'bù chī zhè me duō', 'manger autant'),
              ('不在网上买衣服', 'bú zài wǎng shang mǎi yī fu', 'acheter de vêtements en ligne'), ('不坐夜车', 'bú zuò yè chē', 'prendre le train de nuit'))},
  [], ['s', 'v']))

# 12. Écran 7 — depuis …，sujet + 再也没 + V 过 (constat)
gabarits.append(gab(
  [S('a'), P('，'), S('s'), T('再也没', 'zài yě méi'), S('v'), P('。')],
  '…, … n’a plus jamais ….',
  {'a': col(('那年夏天以后', 'nà nián xià tiān yǐ hòu', 'après cet été-là'), ('毕业以后', 'bì yè yǐ hòu', 'après nos études'),
            ('上次生病以后', 'shàng cì shēng bìng yǐ hòu', 'depuis sa dernière maladie'), ('他搬家以后', 'tā bān jiā yǐ hòu', 'depuis qu’il a déménagé'),
            ('那次吵架以后', 'nà cì chǎo jià yǐ hòu', 'depuis cette dispute'), ('那次以后', 'nà cì yǐ hòu', 'depuis ce jour-là'),
            ('离开中国以后', 'lí kāi Zhōng guó yǐ hòu', 'depuis qu’il a quitté la Chine'), ('结婚以后', 'jié hūn yǐ hòu', 'depuis son mariage'),
            ('那个周末以后', 'nà ge zhōu mò yǐ hòu', 'depuis ce week-end-là'), ('换了工作以后', 'huàn le gōng zuò yǐ hòu', 'depuis qu’il a changé de travail'),
            ('孩子出生以后', 'hái zi chū shēng yǐ hòu', 'depuis la naissance du bébé'), ('那次考试以后', 'nà cì kǎo shì yǐ hòu', 'depuis cet examen')),
   's': col(('我', 'wǒ', 'je'), ('我们', 'wǒ men', 'nous'),
            ('他', 'tā', 'il'), ('我', 'wǒ', 'je'),
            ('她', 'tā', 'elle'), ('我', 'wǒ', 'je'),
            ('他', 'tā', 'il'), ('她', 'tā', 'elle'),
            ('我们', 'wǒ men', 'nous'), ('他', 'tā', 'il'),
            ('我们', 'wǒ men', 'nous'), ('他', 'tā', 'il')),
   'v': col(('见过他', 'jiàn guo tā', 'le revoir'), ('联系过', 'lián xì guo', 'se donner de nouvelles'),
            ('抽过烟', 'chōu guo yān', 'fumer'), ('去过那条街', 'qù guo nà tiáo jiē', 'aller dans cette rue'),
            ('跟我说过话', 'gēn wǒ shuō guo huà', 'me parler'), ('吃过生鱼', 'chī guo shēng yú', 'manger de poisson cru'),
            ('说过中文', 'shuō guo Zhōng wén', 'parler chinois'), ('工作过', 'gōng zuò guo', 'travailler'),
            ('一起吃过饭', 'yì qǐ chī guo fàn', 'dîner ensemble'), ('加过班', 'jiā guo bān', 'faire d’heures supplémentaires'),
            ('看过电影', 'kàn guo diàn yǐng', 'aller au cinéma'), ('迟到过', 'chí dào guo', 'être en retard'))},
  [['a', 's', 'v']], []))

# 13. Écran 8 — thème + sujet + 怎么 + 也/都 + forme potentielle négative
gabarits.append(gab(
  [S('t'), S('s'), T('怎么', 'zěn me'), S('d'), S('v'), P('。')],
  '…, … a beau essayer, impossible de ….',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('她', 'tā', 'elle')),
   'd': liste(('也', 'yě', 'malgré tout'), ('都', 'dōu', 'malgré tout')),
   't': col(('钥匙', 'yào shi', 'les clés'), ('这个字', 'zhè ge zì', 'ce caractère'),
            ('门', 'mén', 'la porte'), ('那个人的名字', 'nà ge rén de míng zi', 'le nom de cette personne'),
            ('这道题', 'zhè dào tí', 'cet exercice'), ('这个菜', 'zhè ge cài', 'ce plat'),
            ('这些衣服', 'zhè xiē yī fu', 'ces vêtements'), ('这个箱子', 'zhè ge xiāng zi', 'cette valise'),
            ('这么多菜', 'zhè me duō cài', 'tous ces plats'), ('医院的电话', 'yī yuàn de diàn huà', 'le numéro de l’hôpital'),
            ('晚上', 'wǎn shang', 'le soir'), ('这首歌', 'zhè shǒu gē', 'cette chanson')),
   'v': col(('找不到', 'zhǎo bu dào', 'les trouver'), ('记不住', 'jì bu zhù', 's’en souvenir'),
            ('打不开', 'dǎ bu kāi', 'l’ouvrir'), ('想不起来', 'xiǎng bu qǐ lái', 'se le rappeler'),
            ('做不出来', 'zuò bu chū lái', 'le résoudre'), ('做不好', 'zuò bu hǎo', 'le réussir'),
            ('洗不干净', 'xǐ bu gān jìng', 'les laver correctement'), ('拿不动', 'ná bu dòng', 'la porter'),
            ('吃不完', 'chī bu wán', 'les finir'), ('打不通', 'dǎ bu tōng', 'l’avoir au téléphone'),
            ('睡不着', 'shuì bu zháo', 's’endormir'), ('学不会', 'xué bu huì', 'l’apprendre'))},
  [['t', 'v']], ['s', 'd']))

# 14. Écran 9 — 你连 … 都 … ？ (oral : s’étonner, s’indigner)
gabarits.append(gab(
  [T('你', 'nǐ'), T('连', 'lián'), S('o'), T('都', 'dōu'), S('v'), P('？')],
  'Tu ne … même pas … ?',
  {'o': col(('这个', 'zhè ge', 'ça'), ('饭', 'fàn', 'à manger'),
            ('一个电话', 'yí ge diàn huà', 'un coup de fil'), ('自己的生日', 'zì jǐ de shēng rì', 'ton propre anniversaire'),
            ('这么简单的字', 'zhè me jiǎn dān de zì', 'un caractère aussi simple'), ('谢谢', 'xiè xie', 'merci'),
            ('碗', 'wǎn', 'la vaisselle'), ('他的名字', 'tā de míng zi', 'son nom'),
            ('早饭', 'zǎo fàn', 'de petit déjeuner'), ('一句话', 'yí jù huà', 'un mot'),
            ('家', 'jiā', 'à la maison'), ('门', 'mén', 'la porte')),
   'v': col(('不知道', 'bù zhī dào', 'savoir'), ('不会做', 'bú huì zuò', 'savoir faire'),
            ('不打', 'bù dǎ', 'passer'), ('忘了', 'wàng le', 'oublier'),
            ('不认识', 'bú rèn shi', 'reconnaître'), ('不说', 'bù shuō', 'dire'),
            ('不洗', 'bù xǐ', 'faire'), ('不记得', 'bú jì de', 'se rappeler'),
            ('没吃', 'méi chī', 'prendre'), ('不想说', 'bù xiǎng shuō', 'vouloir dire'),
            ('不回', 'bù huí', 'rentrer'), ('没关', 'méi guān', 'fermer'))},
  [['o', 'v']], [], reg='oral'))

# ---------------------------------------------------------------------
# Transformations (9), 改错 (8), réemplois (4)
# ---------------------------------------------------------------------
def TR(consigne, de, vers, fr, reg=None):
    d = {'consigne': consigne, 'de': EX(*de), 'vers': {'seg': seg(*vers), 'fr': fr}}
    if reg:
        d['reg'] = reg
    return d

transfo = [
  TR('Insistez sur l’enfant avec 连⋯都', ('小孩也知道这个。', 'xiǎo hái yě zhī dào zhè ge', 'Les enfants aussi savent ça.'),
     [('这个', 'zhè ge'), ('连', 'lián'), ('小孩', 'xiǎo hái'), ('都', 'dōu'), ('知道', 'zhī dào'), '。'], 'Même un enfant sait ça.'),
  TR('Dites « pas même un mot » avec 连⋯也', ('他没说话。', 'tā méi shuō huà', 'Il n’a pas parlé.'),
     [('他', 'tā'), ('连', 'lián'), ('一句话', 'yí jù huà'), ('也', 'yě'), ('没说', 'méi shuō'), '。'], 'Il n’a même pas dit un mot.'),
  TR('Ajoutez « sans parler de… » avec 更别说', ('我不会做饭，也不会做中国菜。', 'wǒ bú huì zuò fàn, yě bú huì zuò Zhōng guó cài', 'Je ne sais pas faire à manger, ni la cuisine chinoise.'),
     [('我', 'wǒ'), ('连', 'lián'), ('饭', 'fàn'), ('都', 'dōu'), ('不会做', 'bú huì zuò'), '，', ('更别说', 'gèng bié shuō'), ('做中国菜了', 'zuò Zhōng guó cài le'), '。'], 'Je ne sais même pas faire à manger, alors la cuisine chinoise…'),
  TR('Poussez jusqu’au plus fort avec 甚至', ('他很忙，周末也要工作。', 'tā hěn máng, zhōu mò yě yào gōng zuò', 'Il est très occupé, il travaille aussi le week-end.'),
     [('他', 'tā'), ('很忙', 'hěn máng'), '，', ('甚至', 'shèn zhì'), ('周末', 'zhōu mò'), ('也要工作', 'yě yào gōng zuò'), '。'], 'Il est très occupé, il travaille même le week-end.'),
  TR('Dites la contrainte avec 不得不', ('雨太大了，我们只好回家。', 'yǔ tài dà le, wǒ men zhǐ hǎo huí jiā', 'Il pleuvait trop, nous avons préféré rentrer.'),
     [('雨', 'yǔ'), ('太大了', 'tài dà le'), '，', ('我们', 'wǒ men'), ('不得不', 'bù dé bù'), ('回家', 'huí jiā'), '。'], 'Il pleuvait trop, nous avons dû rentrer.'),
  TR('Dites-le avec deux négations : 没有⋯不', ('大家都喜欢她。', 'dà jiā dōu xǐ huan tā', 'Tout le monde l’aime.'),
     [('没有', 'méi yǒu'), ('人', 'rén'), ('不喜欢', 'bù xǐ huan'), ('她', 'tā'), '。'], 'Il n’y a personne qui ne l’aime pas.'),
  TR('Répondez par une question, avec 谁', ('大家都知道。', 'dà jiā dōu zhī dào', 'Tout le monde le sait.'),
     [('谁', 'shéi'), ('不知道', 'bù zhī dào'), ('啊', 'a'), '？'], 'Qui ne le sait pas ?', reg='oral'),
  TR('Dites « plus jamais » avec 再也不', ('我以后不去那家饭馆了。', 'wǒ yǐ hòu bú qù nà jiā fàn guǎn le', 'Je n’irai plus dans ce restaurant.'),
     [('我', 'wǒ'), ('再', 'zài'), ('也', 'yě'), ('不去', 'bú qù'), ('那家饭馆了', 'nà jiā fàn guǎn le'), '。'], 'Je ne retournerai plus jamais dans ce restaurant.'),
  TR('Dites « j’ai beau chercher » avec 怎么也', ('我找了很久，可是没找到钥匙。', 'wǒ zhǎo le hěn jiǔ, kě shì méi zhǎo dào yào shi', 'J’ai cherché longtemps, mais je n’ai pas trouvé les clés.'),
     [('钥匙', 'yào shi'), ('我', 'wǒ'), ('怎么', 'zěn me'), ('也', 'yě'), ('找不到', 'zhǎo bu dào'), '。'], 'J’ai beau chercher, je ne trouve pas mes clés.'),
]

def FX(toks, bad, bon, why):
    s = seg(*toks)
    assert s[bad]['p']
    return {'seg': s, 'bad': bad, 'bon': bon, 'why': why}

fixes = [
  FX([('我', 'wǒ'), ('忘了', 'wàng le'), ('连', 'lián'), ('他的名字', 'tā de míng zi'), '。'], 2, '我连他的名字都忘了。',
     '连 et ce qu’il souligne passent devant le verbe, avec 都 : 我连他的名字都忘了.'),
  FX([('连', 'lián'), ('老师', 'lǎo shī'), ('不知道', 'bù zhī dào'), '。'], 2, '连老师都不知道。',
     '连 réclame 都 ou 也 juste devant le verbe : 连老师都不知道.'),
  FX([('我', 'wǒ'), ('不得', 'bù dé'), ('去', 'qù'), '。'], 1, '我不得不去。',
     '不得 seul veut dire « il est interdit de » (不得吸烟). Pour « être obligé de », gardez les deux négations : 不得不去.'),
  FX([('没有', 'méi yǒu'), ('不', 'bù'), ('人', 'rén'), ('喜欢她', 'xǐ huan tā'), '。'], 1, '没有人不喜欢她。',
     '不 nie le verbe : il se place juste devant lui, après 人.'),
  FX([('谁', 'shéi'), ('不知道', 'bù zhī dào'), ('吗', 'ma'), '？'], 2, '谁不知道？',
     '谁 fait déjà la question : 吗 ne s’ajoute pas. À l’oral, on dit plutôt 谁不知道啊？'),
  FX([('我', 'wǒ'), ('不去', 'bú qù'), ('再也', 'zài yě'), ('那家饭馆了', 'nà jiā fàn guǎn le'), '。'], 2, '我再也不去那家饭馆了。',
     '再也 se place devant la négation, juste après le sujet : 我再也不去.'),
  FX([('他', 'tā'), ('走了以后', 'zǒu le yǐ hòu'), '，', ('再也', 'zài yě'), ('不', 'bù'), ('回来过', 'huí lái guo'), '。'], 4, '他走了以后，再也没回来过。',
     'Un fait passé, avec 过, demande 没 : 再也没回来过. 再也不 regarde l’avenir.'),
  FX([('我', 'wǒ'), ('怎么', 'zěn me'), ('也', 'yě'), ('不找到', 'bù zhǎo dào'), '。'], 3, '我怎么也找不到。',
     'Le moule appelle la forme potentielle : 找不到, « ne pas arriver à trouver ».'),
]

reemploi = [
  {'q': 'Une collègue vous demande si votre nouveau voisin est sympathique. Vous ne connaissez même pas son nom.',
   'verif': [{'type': 'contient', 'v': '连', 'msg': 'Le cas extrême s’annonce par 连.'},
             {'type': 'un_parmi', 'v': ['都', '也'], 'msg': '连 réclame 都 ou 也 devant le verbe.'}],
   'modeles': [EX('我连他的名字都不知道。', 'wǒ lián tā de míng zi dōu bù zhī dào', 'Je ne connais même pas son nom.'),
               EX('不知道，我连他叫什么也不知道。', 'bù zhī dào, wǒ lián tā jiào shén me yě bù zhī dào', 'Aucune idée, je ne sais même pas comment il s’appelle.', reg='oral')],
   'criteres': ['连 devant ce que vous soulignez', '都 ou 也 juste devant la négation', 'Le nom passe devant le verbe']},
  {'q': 'Expliquez à un ami pourquoi vous avez manqué son dîner hier : le travail n’était pas fini, vous avez dû rester au bureau.',
   'verif': [{'type': 'contient', 'v': '不得不', 'msg': 'La contrainte : 不得不.'}],
   'modeles': [EX('工作没做完，我不得不留在公司加班。', 'gōng zuò méi zuò wán, wǒ bù dé bù liú zài gōng sī jiā bān', 'Le travail n’était pas fini, j’ai dû rester au bureau.'),
               EX('对不起，昨天我不得不加班。', 'duì bu qǐ, zuó tiān wǒ bù dé bù jiā bān', 'Désolé, hier j’ai dû faire des heures supplémentaires.')],
   'criteres': ['La raison d’abord', '不得不 après le sujet, devant le verbe', 'Pas de 不用, qui dirait le contraire']},
  {'q': 'Un ami vous propose de retourner dans le restaurant où vous avez été malade. Vous refusez net.',
   'verif': [{'type': 'contient', 'v': '再也', 'msg': '« Plus jamais » : 再也.'},
             {'type': 'un_parmi', 'v': ['不', '没'], 'msg': 'La négation suit 再也.'}],
   'modeles': [EX('我再也不去那家饭馆了！', 'wǒ zài yě bú qù nà jiā fàn guǎn le', 'Je ne remettrai plus jamais les pieds dans ce restaurant !', reg='oral'),
               EX('那次以后，我再也没去过。', 'nà cì yǐ hòu, wǒ zài yě méi qù guo', 'Depuis ce jour-là, je n’y suis jamais retourné.')],
   'criteres': ['再也 juste après le sujet', '不 pour la décision, 没 pour le constat', '了 en fin de phrase avec 不']},
  {'q': 'Un ami vous demande de l’aider à déménager ce week-end, mais vous êtes débordé. Répondez par une question qui affirme.',
   'verif': [{'type': 'un_parmi', 'v': ['哪儿', '谁', '怎么'], 'msg': 'Un mot interrogatif fait la question rhétorique.'},
             {'type': 'absent', 'v': '吗', 'msg': 'Pas de 吗 : le mot interrogatif suffit.'}],
   'modeles': [EX('这个周末我要加班，哪儿有时间啊？', 'zhè ge zhōu mò wǒ yào jiā bān, nǎr yǒu shí jiān a', 'Ce week-end, je travaille : où veux-tu que je trouve le temps ?', reg='oral'),
               EX('对不起，我最近太忙了，哪儿有时间？', 'duì bu qǐ, wǒ zuì jìn tài máng le, nǎr yǒu shí jiān', 'Désolé, je suis débordé ces temps-ci, je n’ai pas le temps, voyons.')],
   'criteres': ['Un mot interrogatif : 哪儿, 谁 ou 怎么', 'Pas de 吗', '啊 en fin de phrase, si vous voulez']},
]

fiche = {
  'id': 'g404', 'hsk': 4, 'fam': 'phrase', 'th': ['avis', 'travail'],
  'title': 'Insister : 连⋯都, 甚至, 不得不, 没有⋯不, 谁不知道, 再也不, 怎么也',
  'resume': 'Souligner le cas le plus inattendu (这个连小孩都知道 ; 连⋯，更⋯ ; 更别说), aller jusqu’au plus fort (甚至), insister par deux négations (不得不, 没有人不, 不会不), affirmer par une question (谁不知道？, 我哪儿有时间？), dire « plus jamais » (再也不, 再也没) et « impossible, malgré tout » (我怎么也睡不着).',
  'hsk3': [],
  'equiv': equiv,
  'steps': steps, 'tableau': tableau, 'piege': piege,
  'voir': ['g322', 'g327', 'g330'],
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
    print('g404 — %d écrans, %d gabarits, %d phrases engendrées' % (len(steps), len(gabarits), tot))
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
