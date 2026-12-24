# -*- coding: utf-8 -*-
"""g212 — Habitudes et enchaînement des actions (HSK 2).
Fiche ajoutée au programme le 19 décembre 2026 pour la leçon 4 (Loisirs,
habitudes, quotidien, HSK 2) : 经常 et 常, 有时候, 每⋯都, 次 (一个星期两次),
已经⋯了, V1 再 V2, V1 了就 V2 (HSK 3 : exception voulue, en production).
先⋯再, 然后, 以后 en une ligne de reconnaissance (fiches 321 et 323).
Rappels d’une ligne : 每 (g326), 次 après 过 (g304), verbes qui se coupent
(g325), 再 « encore une fois » et 还没 (g206), 了 (g303), 一⋯就 (g323).
Mots et structures d’appui : HSK 1 ou 2 seulement.
Usage : python3 outils/fiches/g212.py [--banque] [--tout] [--poser]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gram_lib import *

# ---------------------------------------------------------------------
# Écrans
# ---------------------------------------------------------------------
steps = [
  ecran('经常 : souvent, devant le verbe', [
    'Pour dire qu’une chose revient souvent, on place <b>经常</b> devant le verbe : 我<b>经常</b>跑步 — <i>je cours souvent</i>.',
    'En français, « souvent » vient après le verbe : « je cours souvent ». En chinois, jamais : 我跑步经常 est impossible. L’ordre est toujours <b>sujet + 经常 + verbe</b>.',
    'Un moment de la journée ou de la semaine se place avant 经常 : 他晚上<b>经常</b>看电视 — <i>le soir, il regarde souvent la télévision</i>.',
    'On dit aussi <b>常</b>, plus court, surtout à la négation : 我<b>不常</b>喝咖啡 — <i>je ne bois pas souvent de café</i>.'],
    [EX('我经常跑步。', 'wǒ jīng cháng pǎo bù', 'Je cours souvent.'),
     EX('他晚上经常看电视。', 'tā wǎn shang jīng cháng kàn diàn shì', 'Le soir, il regarde souvent la télévision.'),
     EX('我不常喝咖啡。', 'wǒ bù cháng hē kā fēi', 'Je ne bois pas souvent de café.')],
    {'q': '« Je nage souvent » se dit :', 'a': ['我游泳经常。', '我经常游泳。'], 'ok': 1,
     'why': '经常 se place devant le verbe, jamais après.'}),

  ecran('有时候 : parfois', [
    '<b>有时候</b> dit qu’une chose arrive de temps en temps, sans régularité : 我<b>有时候</b>坐地铁 — <i>je prends parfois le métro</i>.',
    'Il se place devant le verbe, comme 经常, ou bien en tête de phrase : <b>有时候</b>我也做饭 — <i>parfois, je fais aussi la cuisine</i>.',
    'Répété, il oppose deux habitudes : 我<b>有时候</b>走路去上班，<b>有时候</b>坐地铁 — <i>tantôt je vais au travail à pied, tantôt en métro</i>.',
    'Du plus fréquent au moins fréquent : 每天, 经常, 有时候, 不常. À l’écrit, vous lirez aussi <b>有时</b>, plus court : 他有时也来.'],
    [EX('我有时候坐地铁。', 'wǒ yǒu shí hou zuò dì tiě', 'Je prends parfois le métro.'),
     EX('有时候我也做饭。', 'yǒu shí hou wǒ yě zuò fàn', 'Parfois, je fais aussi la cuisine.'),
     EX('我有时候走路去上班，有时候坐地铁。', 'wǒ yǒu shí hou zǒu lù qù shàng bān, yǒu shí hou zuò dì tiě', 'Tantôt je vais au travail à pied, tantôt en métro.')],
    {'q': '« Tantôt elle cuisine, tantôt elle mange dehors » :', 'a': ['她有时候做饭，有时候在外面吃。', '她做饭有时候，在外面吃有时候。'], 'ok': 0,
     'why': '有时候 se place devant chaque verbe.'}),

  ecran('每⋯都 : tous les jours, chaque semaine', [
    '<b>每</b> veut dire « chaque » : <b>每</b>天, <b>每</b>个星期, <b>每</b>个月. Il appelle <b>都</b> devant le verbe : 我<b>每</b>天<b>都</b>跑步 — <i>je cours tous les jours</i>.',
    'Le français dit « tous les jours » et s’arrête là. Le chinois redit la totalité avec 都. 我每天跑步 s’entend, mais 我每天<b>都</b>跑步 est la forme attendue (fiche 326 pour 每 avec d’autres mots).',
    '天 et 年 se passent de classificateur : 每天, 每年. Les autres le gardent : 我<b>每个</b>星期六<b>都</b>去游泳 — <i>je vais nager tous les samedis</i>.',
    'Le moment de la journée suit 每天, et la négation vient après 都 : 他每天早上<b>都不</b>吃早饭 — <i>il ne prend jamais de petit-déjeuner</i>.'],
    [EX('我每天都跑步。', 'wǒ měi tiān dōu pǎo bù', 'Je cours tous les jours.'),
     EX('我每个星期六都去游泳。', 'wǒ měi ge xīng qī liù dōu qù yóu yǒng', 'Je vais nager tous les samedis.'),
     EX('他每天早上都不吃早饭。', 'tā měi tiān zǎo shang dōu bù chī zǎo fàn', 'Il ne prend jamais de petit-déjeuner.')],
    {'q': 'Laquelle est la forme attendue ?', 'a': ['我每天都喝茶。', '我都每天喝茶。'], 'ok': 0,
     'why': '每天 vient d’abord, puis 都 juste devant le verbe.'}),

  ecran('次 : deux fois par semaine', [
    'Pour compter les fois, on dit <b>次</b> : 两<b>次</b>, 三<b>次</b>. La période se place devant le verbe, le nombre de fois après : 我<b>一个星期</b>跑<b>两次</b> — <i>je cours deux fois par semaine</i>.',
    'Le français garde « deux fois par semaine » en bloc, à la fin. Le chinois le coupe en deux : 我跑两次一个星期 est impossible.',
    'Si le verbe a un objet, le compte se glisse devant lui : 他一个月看<b>两次</b>电影 — <i>il va au cinéma deux fois par mois</i>. Dans un verbe qui se coupe, il se met au milieu : 一个星期游<b>三次</b>泳 (fiche 325).',
    'Pour demander : 你一个星期跑<b>几次</b>？ Le ton de 一 change devant 个 et devant 次 : 一个星期 <i>yí ge</i>, 一次 <i>yí cì</i>.'],
    [EX('我一个星期跑两次。', 'wǒ yí ge xīng qī pǎo liǎng cì', 'Je cours deux fois par semaine.'),
     EX('他一个月看两次电影。', 'tā yí ge yuè kàn liǎng cì diàn yǐng', 'Il va au cinéma deux fois par mois.'),
     EX('你一个星期跑几次？', 'nǐ yí ge xīng qī pǎo jǐ cì', 'Tu cours combien de fois par semaine ?')],
    {'q': '« Je nage trois fois par semaine » :', 'a': ['我游泳三次一个星期。', '我一个星期游三次泳。'], 'ok': 1,
     'why': 'La période devant le verbe ; le compte entre 游 et 泳.'}),

  ecran('已经⋯了 : c’est déjà fait', [
    '<b>已经</b> dit qu’une chose est déjà faite. Il se place devant le verbe, et la phrase se ferme par <b>了</b> : 他<b>已经</b>走<b>了</b> — <i>il est déjà parti</i>.',
    'Avec une heure, 已经 dit où l’on en est : 十一点我<b>已经</b>睡觉<b>了</b> — <i>à onze heures, je dors déjà</i>. Le français met le présent ; le chinois garde 了, car le changement a eu lieu (fiche 303).',
    'Devant une heure ou un jour, 已经 dit que le temps a passé : <b>已经</b>十点<b>了</b> — <i>il est déjà dix heures</i>.',
    'Le contraire est <b>还没</b> (fiche 206), et le 了 tombe : 他还没起床<b>呢</b> — <i>il n’est pas encore levé</i>.'],
    [EX('他已经走了。', 'tā yǐ jīng zǒu le', 'Il est déjà parti.'),
     EX('十一点我已经睡觉了。', 'shí yī diǎn wǒ yǐ jīng shuì jiào le', 'À onze heures, je dors déjà.'),
     EX('已经十点了，他还没起床呢。', 'yǐ jīng shí diǎn le, tā hái méi qǐ chuáng ne', 'Il est déjà dix heures, et il n’est pas encore levé.')],
    {'q': '« Il est déjà rentré » :', 'a': ['他已经回家了。', '他已经回家。'], 'ok': 0,
     'why': '已经 appelle 了 en fin de phrase.'}),

  ecran('V1 再 V2 : seulement après', [
    'Pour deux actions à venir, <b>再</b> se place devant la seconde : elle n’aura lieu qu’une fois la première finie. 我们吃了饭<b>再</b>走 — <i>on partira après avoir mangé</i>.',
    'La première action prend souvent 了 : 吃<b>了</b>饭, 下<b>了</b>班. Ce 了 veut dire « une fois fini », même pour demain : 明天我下<b>了</b>班<b>再</b>去.',
    'Vous connaissez 再 au sens d’« encore une fois » (fiche 206) : 请再说一遍. Ici, il veut dire « pas avant ». Dans les deux cas, il regarde vers l’avenir.',
    'À reconnaître seulement : <b>先⋯再</b> (fiche 321), <b>然后</b> et <b>⋯以后</b> (fiche 323) disent aussi l’ordre des actions : 我先洗衣服，然后做饭.'],
    [EX('我们吃了饭再走。', 'wǒ men chī le fàn zài zǒu', 'On partira après avoir mangé.'),
     EX('明天我下了班再去。', 'míng tiān wǒ xià le bān zài qù', 'Demain, j’irai après le travail.'),
     EX('我先洗衣服，然后做饭。', 'wǒ xiān xǐ yī fu, rán hòu zuò fàn', 'Je fais d’abord la lessive, ensuite la cuisine.', note='À reconnaître : fiches 321 et 323.')],
    {'q': 'Où se place 再 ?', 'a': ['我们吃了饭再走。', '我们再吃了饭走。'], 'ok': 0,
     'why': '再 se place devant la seconde action.'}),

  ecran('V1 了就 V2 : aussitôt après', [
    '<b>了⋯就</b> enchaîne deux actions sans attente : la seconde suit tout de suite la première. 我下了班<b>就</b>回家 — <i>après le travail, je rentre directement</i>.',
    '了 suit le premier verbe ; 就 se place devant le second, après le sujet s’il y en a un : 下了班，我<b>就</b>回家. Jamais 就我回家.',
    'Le moule dit une habitude : 她起了床<b>就</b>跑步. Pour un fait passé, un second 了 ferme la phrase : 他吃了饭<b>就</b>走<b>了</b> — <i>il est parti tout de suite après manger</i>.',
    'Dans un verbe qui se coupe, 了 se glisse au milieu : 下<b>了</b>班, 起<b>了</b>床, 吃<b>了</b>饭. On entend aussi 下班了就回家 : c’est juste également.'],
    [EX('我下了班就回家。', 'wǒ xià le bān jiù huí jiā', 'Après le travail, je rentre directement.'),
     EX('她起了床就跑步。', 'tā qǐ le chuáng jiù pǎo bù', 'Elle court dès qu’elle est levée.'),
     EX('他吃了饭就走了。', 'tā chī le fàn jiù zǒu le', 'Il est parti tout de suite après manger.')],
    {'q': 'Laquelle est correcte ?', 'a': ['我下了班，就我回家。', '我下了班就回家。'], 'ok': 1,
     'why': '就 se place devant le verbe, jamais devant le sujet.'}),

  ecran('就 ou 再 ?', [
    'Les deux relient une première action à une seconde. <b>就</b> dit que la seconde suit aussitôt : 我吃了饭<b>就</b>走 — <i>je pars dès que j’ai mangé</i>.',
    '<b>再</b> dit qu’elle attendra la fin de la première : 我吃了饭<b>再</b>走 — <i>je partirai, mais pas avant d’avoir mangé</i>. Le français dit « après » dans les deux cas ; le chinois choisit.',
    'Pour un fait passé, seul 就 convient : 昨天他下了班<b>就</b>回家了. 再 ne parle que de ce qui reste à faire : 昨天他下了班再回家了 est impossible.',
    'Vous connaissez aussi 一⋯就 (fiche 323), qui insiste sur « dès que » : 我一到家就给你打电话.'],
    [EX('我吃了饭就走。', 'wǒ chī le fàn jiù zǒu', 'Je pars dès que j’ai mangé.'),
     EX('我吃了饭再走。', 'wǒ chī le fàn zài zǒu', 'Je partirai, mais pas avant d’avoir mangé.'),
     EX('昨天他下了班就回家了。', 'zuó tiān tā xià le bān jiù huí jiā le', 'Hier, il est rentré directement après le travail.')],
    {'q': 'Hier, après le cours, elle est rentrée directement :', 'a': ['她下了课就回家了。', '她下了课再回家了。'], 'ok': 0,
     'why': 'Un fait passé : 就. 再 ne parle que de l’avenir.'}),

  ecran('À l’oral — 有时候吧, 两三次, 还没呢, 了就过来', [
    'Pour répondre à « tu le fais souvent ? », un mot suffit : <b>经常！</b> ou, plus vague, <b>有时候吧</b>. Le 吧 adoucit : <i>ça m’arrive, disons</i>.',
    'Une fréquence approximative se dit avec deux chiffres qui se suivent : 一个月<b>一两次</b>, 一个星期<b>两三次</b>吧 — <i>deux ou trois fois par semaine, à peu près</i>.',
    'À la question 你吃饭了吗？, la réponse courte est <b>吃了</b>, ou bien <b>还没呢</b> — <i>pas encore</i>.',
    'Pour promettre de faire vite : 我买了菜<b>就</b>给你打电话！ — <i>je t’appelle dès que j’ai fait les courses</i>.'],
    [EX('有时候吧。', 'yǒu shí hou ba', 'Ça m’arrive, disons.', reg='oral'),
     EX('一个星期两三次吧。', 'yí ge xīng qī liǎng sān cì ba', 'Deux ou trois fois par semaine, à peu près.', reg='oral'),
     EX('还没呢。', 'hái méi ne', 'Pas encore.', reg='oral'),
     EX('我买了菜就给你打电话！', 'wǒ mǎi le cài jiù gěi nǐ dǎ diàn huà', 'Je t’appelle dès que j’ai fait les courses !', reg='oral')],
    {'q': 'Une amie vous demande si vous avez mangé. Pas encore :', 'a': ['还没呢。', '已经没吃。'], 'ok': 0,
     'why': '« Pas encore » se dit 还没 ; 呢 le rend naturel.'},
    reg='oral'),
]

# ---------------------------------------------------------------------
# Tableau, piège
# ---------------------------------------------------------------------
tableau = {'cols': ['Construction', 'Exemple', 'Ce qu’elle dit'], 'rows': [
  ['经常 + verbe', '我经常跑步', 'Souvent'],
  ['moment + 经常 + verbe', '他晚上经常看电视', 'Le moment d’abord'],
  ['不常 + verbe', '我不常喝咖啡', 'Pas souvent'],
  ['有时候 + verbe', '我有时候坐地铁', 'Parfois'],
  ['有时候 en tête', '有时候我也做饭', 'Parfois, en tête'],
  ['有时候 …，有时候 …', '我有时候走路去上班，有时候坐地铁', 'Tantôt…, tantôt…'],
  ['每天 + 都 + verbe', '我每天都跑步', 'Tous les jours'],
  ['每个星期六 + 都', '我每个星期六都去游泳', 'Chaque samedi'],
  ['每天 + 都不', '他每天早上都不吃早饭', 'Jamais, pas un jour'],
  ['période + verbe + N 次', '我一个星期跑两次', 'N fois par…'],
  ['période + verbe + N 次 + objet', '他一个月看两次电影', 'Le compte avant l’objet'],
  ['verbe qui se coupe', '一个星期游三次泳', 'Le compte au milieu'],
  ['几次 ?', '你一个星期跑几次？', 'Combien de fois ?'],
  ['已经 + verbe + 了', '他已经走了', 'Déjà fait'],
  ['heure + 已经 … 了', '十一点我已经睡觉了', 'À telle heure, déjà'],
  ['已经 + heure + 了', '已经十点了', 'Il est déjà…'],
  ['还没 … 呢 (fiche 206)', '他还没起床呢', 'Pas encore'],
  ['V1 了 + objet + 再 + V2', '我们吃了饭再走', 'Seulement après'],
  ['V1 了 + objet + 就 + V2', '我下了班就回家', 'Aussitôt après'],
  ['… 就 … 了 (passé)', '他吃了饭就走了', 'Aussitôt, au passé'],
  ['先 …，然后 … (à reconnaître)', '我先洗衣服，然后做饭', 'D’abord, ensuite'],
  ['有时候吧 (oral)', '有时候吧', 'Ça m’arrive'],
  ['一两次, 两三次 (oral)', '一个星期两三次吧', 'À peu près'],
  ['还没呢 (oral)', '还没呢', 'Pas encore'],
]}

piege = {
  'bad': {'hz': '我跑步经常。', 'py': 'wǒ pǎo bù jīng cháng'},
  'good': {'hz': '我经常跑步。', 'py': 'wǒ jīng cháng pǎo bù'},
  'why': 'Le français place « souvent », « parfois », « tous les jours » après le verbe : « je cours souvent ». En chinois, la fréquence passe devant le verbe : 我经常跑步, 我有时候跑步, 我每天都跑步 — et 每天 appelle 都. Seul le nombre de fois reste derrière : 我一个星期跑两次. Un repère : « à quelle fréquence » devant le verbe, « combien de fois » derrière.'}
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

JC, YS, DOU, YJ, ZAI, JIU = ('经常', 'jīng cháng'), ('有时候', 'yǒu shí hou'), ('都', 'dōu'), ('已经', 'yǐ jīng'), ('再', 'zài'), ('就', 'jiù')
banque = [
  B([('我', 'wǒ'), JC, ('跑步', 'pǎo bù'), '。'], 1, 'Je cours souvent.'),
  B([('他', 'tā'), ('晚上', 'wǎn shang'), JC, ('看电视', 'kàn diàn shì'), '。'], 2, 'Le soir, il regarde souvent la télévision.'),
  B([('我', 'wǒ'), ('不常', 'bù cháng'), ('喝咖啡', 'hē kā fēi'), '。'], 1, 'Je ne bois pas souvent de café.'),
  B([('我', 'wǒ'), YS, ('坐地铁', 'zuò dì tiě'), '。'], 1, 'Je prends parfois le métro.'),
  B([('我', 'wǒ'), YS, ('走路', 'zǒu lù'), ('去上班', 'qù shàng bān'), '，', YS, ('坐地铁', 'zuò dì tiě'), '。'], 1, 'Tantôt je vais au travail à pied, tantôt en métro.'),
  B([('我', 'wǒ'), ('每天', 'měi tiān'), DOU, ('跑步', 'pǎo bù'), '。'], 2, 'Je cours tous les jours.'),
  B([('他', 'tā'), ('每天早上', 'měi tiān zǎo shang'), DOU, ('喝咖啡', 'hē kā fēi'), '。'], 2, 'Il boit du café tous les matins.'),
  B([('我', 'wǒ'), ('每个星期六', 'měi ge xīng qī liù'), DOU, ('去游泳', 'qù yóu yǒng'), '。'], 2, 'Je vais nager tous les samedis.'),
  B([('我', 'wǒ'), ('一个星期', 'yí ge xīng qī'), ('跑', 'pǎo'), ('两次', 'liǎng cì'), '。'], 3, 'Je cours deux fois par semaine.'),
  B([('他', 'tā'), ('一个月', 'yí ge yuè'), ('看', 'kàn'), ('两次', 'liǎng cì'), ('电影', 'diàn yǐng'), '。'], 3, 'Il va au cinéma deux fois par mois.'),
  B([('他', 'tā'), ('一个星期', 'yí ge xīng qī'), ('游', 'yóu'), ('三次', 'sān cì'), ('泳', 'yǒng'), '。'], 3, 'Il nage trois fois par semaine.'),
  B([('他', 'tā'), YJ, ('走', 'zǒu'), ('了', 'le'), '。'], 1, 'Il est déjà parti.'),
  B([('十一点', 'shí yī diǎn'), ('我', 'wǒ'), YJ, ('睡觉', 'shuì jiào'), ('了', 'le'), '。'], 2, 'À onze heures, je dors déjà.'),
  B([YJ, ('十点', 'shí diǎn'), ('了', 'le'), '，', ('他', 'tā'), ('还没', 'hái méi'), ('起床', 'qǐ chuáng'), ('呢', 'ne'), '。'], 0, 'Il est déjà dix heures, et il n’est pas encore levé.'),
  B([('我们', 'wǒ men'), ('吃了饭', 'chī le fàn'), ZAI, ('走', 'zǒu'), '。'], 2, 'On partira après avoir mangé.'),
  B([('明天', 'míng tiān'), ('我', 'wǒ'), ('下了班', 'xià le bān'), ZAI, ('去', 'qù'), '。'], 3, 'Demain, j’irai après le travail.'),
  B([('我', 'wǒ'), ('下了班', 'xià le bān'), JIU, ('回家', 'huí jiā'), '。'], 2, 'Après le travail, je rentre directement.'),
  B([('他', 'tā'), ('吃了饭', 'chī le fàn'), JIU, ('走了', 'zǒu le'), '。'], 2, 'Il est parti tout de suite après manger.'),
]
leurres = ['的', '把', '被', '比', '往', '向', '和', '从', '吗', '给', '跟', '对']
equiv = [['经常', '常'], ['有时候', '有时']]

# ---------------------------------------------------------------------
# Gabarits
# ---------------------------------------------------------------------
gabarits = []
SUJ = liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('她', 'tā', 'elle'), ('我朋友', 'wǒ péng you', 'mon ami'), ('我哥哥', 'wǒ gē ge', 'mon grand frère'))
SUJ4 = liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('她', 'tā', 'elle'), ('我哥哥', 'wǒ gē ge', 'mon grand frère'))

# 1. moment + 经常 + verbe
gabarits.append(gab([S('q'), S('t'), T('经常', 'jīng cháng'), S('v'), P('。')], '… … souvent ….',
  {'q': SUJ,
   't': col(('晚上', 'wǎn shang', 'le soir'), ('早上', 'zǎo shang', 'le matin'), ('星期六', 'xīng qī liù', 'le samedi'),
            ('星期天', 'xīng qī tiān', 'le dimanche'), ('晚上', 'wǎn shang', 'le soir'), ('中午', 'zhōng wǔ', 'à midi'),
            ('下午', 'xià wǔ', 'l’après-midi'), ('早上', 'zǎo shang', 'le matin'), ('晚上', 'wǎn shang', 'le soir'),
            ('星期六', 'xīng qī liù', 'le samedi'), ('星期天', 'xīng qī tiān', 'le dimanche'), ('星期五晚上', 'xīng qī wǔ wǎn shang', 'le vendredi soir')),
   'v': col(('看电视', 'kàn diàn shì', 'regarder la télévision'), ('喝咖啡', 'hē kā fēi', 'boire du café'), ('去超市', 'qù chāo shì', 'aller au supermarché'),
            ('去看爷爷奶奶', 'qù kàn yé ye nǎi nai', 'aller voir ses grands-parents'), ('上网', 'shàng wǎng', 'aller sur Internet'), ('在外面吃饭', 'zài wài miàn chī fàn', 'manger dehors'),
            ('喝茶', 'hē chá', 'boire du thé'), ('跑步', 'pǎo bù', 'courir'), ('看书', 'kàn shū', 'lire'),
            ('踢足球', 'tī zú qiú', 'jouer au foot'), ('打篮球', 'dǎ lán qiú', 'jouer au basket'), ('去跳舞', 'qù tiào wǔ', 'aller danser'))},
  [['t', 'v']], ['q']))
# 2. 有时候…，有时候…
gabarits.append(gab([S('q'), T('有时候', 'yǒu shí hou'), S('a'), P('，'), T('有时候', 'yǒu shí hou'), S('b'), P('。')], '… : tantôt …, tantôt ….',
  {'q': SUJ,
   'a': col(('走路去上班', 'zǒu lù qù shàng bān', 'aller au travail à pied'), ('在家做饭', 'zài jiā zuò fàn', 'cuisiner à la maison'), ('看电视', 'kàn diàn shì', 'regarder la télévision'),
            ('喝茶', 'hē chá', 'boire du thé'), ('跑步', 'pǎo bù', 'courir'), ('打篮球', 'dǎ lán qiú', 'jouer au basket'),
            ('一个人吃饭', 'yí ge rén chī fàn', 'manger seul'), ('在家休息', 'zài jiā xiū xi', 'se reposer à la maison'), ('去超市买东西', 'qù chāo shì mǎi dōng xi', 'faire ses achats au supermarché'),
            ('看中文书', 'kàn Zhōng wén shū', 'lire des livres en chinois'), ('听中文歌', 'tīng Zhōng wén gē', 'écouter des chansons chinoises'), ('吃米饭', 'chī mǐ fàn', 'manger du riz')),
   'b': col(('坐地铁', 'zuò dì tiě', 'prendre le métro'), ('在外面吃', 'zài wài miàn chī', 'manger dehors'), ('上网', 'shàng wǎng', 'aller sur Internet'),
            ('喝咖啡', 'hē kā fēi', 'boire du café'), ('游泳', 'yóu yǒng', 'nager'), ('踢足球', 'tī zú qiú', 'jouer au foot'),
            ('跟同学一起吃饭', 'gēn tóng xué yì qǐ chī fàn', 'manger avec des camarades'), ('出去玩', 'chū qù wán', 'sortir s’amuser'), ('在网上买东西', 'zài wǎng shàng mǎi dōng xi', 'acheter en ligne'),
            ('看中文电影', 'kàn Zhōng wén diàn yǐng', 'regarder des films chinois'), ('看中文电视', 'kàn Zhōng wén diàn shì', 'regarder la télévision chinoise'), ('吃面包', 'chī miàn bāo', 'manger du pain'))},
  [['a', 'b']], ['q']))
# 3. 每⋯都
gabarits.append(gab([S('q'), S('t'), T('都', 'dōu'), S('v'), P('。')], '… … : …, sans exception.',
  {'q': SUJ,
   't': col(('每天早上', 'měi tiān zǎo shang', 'tous les matins'), ('每天晚上', 'měi tiān wǎn shang', 'tous les soirs'), ('每个星期六', 'měi ge xīng qī liù', 'tous les samedis'),
            ('每个星期天', 'měi ge xīng qī tiān', 'tous les dimanches'), ('每个月', 'měi ge yuè', 'tous les mois'), ('每年', 'měi nián', 'tous les ans'),
            ('每天', 'měi tiān', 'tous les jours'), ('每天中午', 'měi tiān zhōng wǔ', 'tous les midis'), ('每个星期五', 'měi ge xīng qī wǔ', 'tous les vendredis'),
            ('每天', 'měi tiān', 'tous les jours'), ('每个星期一', 'měi ge xīng qī yī', 'tous les lundis'), ('每天早上', 'měi tiān zǎo shang', 'tous les matins')),
   'v': col(('喝咖啡', 'hē kā fēi', 'boire du café'), ('看书', 'kàn shū', 'lire'), ('去游泳', 'qù yóu yǒng', 'aller nager'),
            ('去看爷爷奶奶', 'qù kàn yé ye nǎi nai', 'aller voir ses grands-parents'), ('去看电影', 'qù kàn diàn yǐng', 'aller au cinéma'), ('去中国', 'qù Zhōng guó', 'aller en Chine'),
            ('走路去上班', 'zǒu lù qù shàng bān', 'aller au travail à pied'), ('在外面吃饭', 'zài wài miàn chī fàn', 'manger dehors'), ('给妈妈打电话', 'gěi mā ma dǎ diàn huà', 'appeler sa mère'),
            ('学汉字', 'xué Hàn zì', 'apprendre des caractères'), ('去超市', 'qù chāo shì', 'aller au supermarché'), ('七点起床', 'qī diǎn qǐ chuáng', 'se lever à sept heures'))},
  [['t', 'v']], ['q']))
# 4. période + verbe + N 次 (+ objet)
gabarits.append(gab([S('q'), S('t'), S('v'), P('。')], '… … : tant de fois, ….',
  {'q': SUJ,
   't': col(('一个星期', 'yí ge xīng qī', 'par semaine'), ('一个星期', 'yí ge xīng qī', 'par semaine'), ('一个星期', 'yí ge xīng qī', 'par semaine'),
            ('一个星期', 'yí ge xīng qī', 'par semaine'), ('一个月', 'yí ge yuè', 'par mois'), ('一个星期', 'yí ge xīng qī', 'par semaine'),
            ('一个星期', 'yí ge xīng qī', 'par semaine'), ('一个星期', 'yí ge xīng qī', 'par semaine'), ('一个月', 'yí ge yuè', 'par mois'),
            ('一个星期', 'yí ge xīng qī', 'par semaine'), ('一年', 'yì nián', 'par an'), ('一个月', 'yí ge yuè', 'par mois')),
   'v': col(('游两次泳', 'yóu liǎng cì yǒng', 'nager deux fois'), ('跳三次舞', 'tiào sān cì wǔ', 'danser trois fois'), ('打两次篮球', 'dǎ liǎng cì lán qiú', 'jouer deux fois au basket'),
            ('踢一次足球', 'tī yí cì zú qiú', 'jouer une fois au foot'), ('看两次电影', 'kàn liǎng cì diàn yǐng', 'aller deux fois au cinéma'), ('去一次超市', 'qù yí cì chāo shì', 'aller une fois au supermarché'),
            ('给妈妈打三次电话', 'gěi mā ma dǎ sān cì diàn huà', 'appeler sa mère trois fois'), ('洗两次衣服', 'xǐ liǎng cì yī fu', 'faire deux fois la lessive'), ('去两次饭馆', 'qù liǎng cì fàn guǎn', 'aller deux fois au restaurant'),
            ('上三次中文课', 'shàng sān cì Zhōng wén kè', 'avoir trois cours de chinois'), ('去两次北京', 'qù liǎng cì Běi jīng', 'aller deux fois à Pékin'), ('回一次家', 'huí yí cì jiā', 'rentrer une fois chez ses parents'))},
  [['t', 'v']], ['q']))
# 5. heure + 已经 … 了
gabarits.append(gab([S('t'), S('q'), T('已经', 'yǐ jīng'), S('v'), T('了', 'le'), P('。')], 'À …, … : déjà ….',
  {'q': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('她', 'tā', 'elle'), ('我朋友', 'wǒ péng you', 'mon ami')),
   't': col(('十一点', 'shí yī diǎn', 'onze heures'), ('八点', 'bā diǎn', 'huit heures'), ('七点', 'qī diǎn', 'sept heures'),
            ('九点', 'jiǔ diǎn', 'neuf heures'), ('六点', 'liù diǎn', 'six heures'), ('晚上十点', 'wǎn shang shí diǎn', 'dix heures du soir'),
            ('三点', 'sān diǎn', 'trois heures'), ('五点', 'wǔ diǎn', 'cinq heures'), ('七点半', 'qī diǎn bàn', 'sept heures et demie'),
            ('十点', 'shí diǎn', 'dix heures'), ('九点半', 'jiǔ diǎn bàn', 'neuf heures et demie'), ('十二点半', 'shí èr diǎn bàn', 'midi et demi')),
   'v': col(('睡觉', 'shuì jiào', 'dormir'), ('出门', 'chū mén', 'être sorti'), ('起床', 'qǐ chuáng', 'être levé'),
            ('到公司', 'dào gōng sī', 'être au bureau'), ('下班', 'xià bān', 'avoir fini le travail'), ('回家', 'huí jiā', 'être rentré'),
            ('下课', 'xià kè', 'avoir fini les cours'), ('做好饭', 'zuò hǎo fàn', 'avoir préparé le repas'), ('吃完早饭', 'chī wán zǎo fàn', 'avoir fini le petit-déjeuner'),
            ('到北京', 'dào Běi jīng', 'être arrivé à Pékin'), ('上课', 'shàng kè', 'être en cours'), ('吃完午饭', 'chī wán wǔ fàn', 'avoir fini de déjeuner'))},
  [['t', 'v']], ['q']))
# 6. 已经 + heure + 了，… 还没 … 呢
gabarits.append(gab([T('已经', 'yǐ jīng'), S('t'), T('了', 'le'), P('，'), S('q'), T('还没', 'hái méi'), S('v'), T('呢', 'ne'), P('。')], 'Il est déjà …, et … n’a pas encore ….',
  {'q': liste(('他', 'tā', 'il'), ('她', 'tā', 'elle'), ('我弟弟', 'wǒ dì di', 'mon petit frère'), ('我女儿', 'wǒ nǚ ér', 'ma fille')),
   't': col(('十点', 'shí diǎn', 'dix heures'), ('九点', 'jiǔ diǎn', 'neuf heures'), ('十一点', 'shí yī diǎn', 'onze heures'),
            ('八点', 'bā diǎn', 'huit heures'), ('晚上十点', 'wǎn shang shí diǎn', 'dix heures du soir'), ('三点', 'sān diǎn', 'trois heures'),
            ('七点', 'qī diǎn', 'sept heures'), ('星期五', 'xīng qī wǔ', 'vendredi'), ('八点半', 'bā diǎn bàn', 'huit heures et demie'),
            ('六点', 'liù diǎn', 'six heures'), ('十二点', 'shí èr diǎn', 'midi'), ('两点', 'liǎng diǎn', 'deux heures')),
   'v': col(('起床', 'qǐ chuáng', 'se lever'), ('来', 'lái', 'arriver'), ('睡觉', 'shuì jiào', 'se coucher'),
            ('出门', 'chū mén', 'sortir'), ('回家', 'huí jiā', 'rentrer'), ('吃午饭', 'chī wǔ fàn', 'déjeuner'),
            ('下班', 'xià bān', 'finir le travail'), ('给我打电话', 'gěi wǒ dǎ diàn huà', 'm’appeler'), ('到', 'dào', 'arriver'),
            ('做饭', 'zuò fàn', 'préparer le repas'), ('吃早饭', 'chī zǎo fàn', 'prendre son petit-déjeuner'), ('下课', 'xià kè', 'finir les cours'))},
  [['t', 'v']], ['q']))
# 7. V1 了 O 再 V2 吧
gabarits.append(gab([S('q'), S('a'), T('再', 'zài'), S('b'), T('吧', 'ba'), P('。')], '… : d’abord …, ensuite seulement ….',
  {'q': liste(('我们', 'wǒ men', 'nous'), ('你', 'nǐ', 'tu'), ('你们', 'nǐ men', 'vous')),
   'a': col(('吃了饭', 'chī le fàn', 'manger'), ('下了班', 'xià le bān', 'finir le travail'), ('下了课', 'xià le kè', 'finir les cours'),
            ('喝了茶', 'hē le chá', 'boire le thé'), ('吃了早饭', 'chī le zǎo fàn', 'prendre le petit-déjeuner'), ('到了家', 'dào le jiā', 'arriver à la maison'),
            ('看了电影', 'kàn le diàn yǐng', 'voir le film'), ('买了菜', 'mǎi le cài', 'faire les courses'), ('吃了午饭', 'chī le wǔ fàn', 'déjeuner'),
            ('看了天气', 'kàn le tiān qì', 'regarder la météo'), ('问了妈妈', 'wèn le mā ma', 'demander à maman'), ('洗了衣服', 'xǐ le yī fu', 'faire la lessive')),
   'b': col(('走', 'zǒu', 'partir'), ('去', 'qù', 'y aller'), ('回家', 'huí jiā', 'rentrer'),
            ('走', 'zǒu', 'partir'), ('出门', 'chū mén', 'sortir'), ('给妈妈打电话', 'gěi mā ma dǎ diàn huà', 'appeler maman'),
            ('吃饭', 'chī fàn', 'manger'), ('回家', 'huí jiā', 'rentrer'), ('去超市', 'qù chāo shì', 'aller au supermarché'),
            ('出门', 'chū mén', 'sortir'), ('去', 'qù', 'y aller'), ('出去玩', 'chū qù wán', 'sortir s’amuser'))},
  [['a', 'b']], ['q']))
# 8. V1 了 O 就 V2 (habitude)
gabarits.append(gab([S('q'), S('a'), T('就', 'jiù'), S('b'), P('。')], '… : … et aussitôt ….',
  {'q': SUJ,
   'a': col(('下了班', 'xià le bān', 'finir le travail'), ('起了床', 'qǐ le chuáng', 'se lever'), ('吃了早饭', 'chī le zǎo fàn', 'prendre le petit-déjeuner'),
            ('下了课', 'xià le kè', 'finir les cours'), ('吃了晚饭', 'chī le wǎn fàn', 'dîner'), ('到了家', 'dào le jiā', 'arriver à la maison'),
            ('起了床', 'qǐ le chuáng', 'se lever'), ('吃了午饭', 'chī le wǔ fàn', 'déjeuner'), ('下了班', 'xià le bān', 'finir le travail'),
            ('到了公司', 'dào le gōng sī', 'arriver au bureau'), ('吃了晚饭', 'chī le wǎn fàn', 'dîner'), ('下了课', 'xià le kè', 'finir les cours')),
   'b': col(('回家', 'huí jiā', 'rentrer'), ('跑步', 'pǎo bù', 'courir'), ('出门', 'chū mén', 'sortir'),
            ('去游泳', 'qù yóu yǒng', 'aller nager'), ('看电视', 'kàn diàn shì', 'regarder la télévision'), ('做饭', 'zuò fàn', 'préparer le repas'),
            ('喝一杯水', 'hē yì bēi shuǐ', 'boire un verre d’eau'), ('睡一会儿', 'shuì yí huìr', 'faire une petite sieste'), ('去跳舞', 'qù tiào wǔ', 'aller danser'),
            ('喝咖啡', 'hē kā fēi', 'boire un café'), ('出去走走', 'chū qù zǒu zou', 'sortir marcher un peu'), ('回家写汉字', 'huí jiā xiě Hàn zì', 'rentrer écrire des caractères'))},
  [['a', 'b']], ['q']))
# 9. V1 了 O 就 V2 了 (passé)
gabarits.append(gab([S('t'), S('q'), S('a'), T('就', 'jiù'), S('b'), T('了', 'le'), P('。')], '…, … : … et aussitôt ….',
  {'t': liste(('昨天', 'zuó tiān', 'hier'), ('那天', 'nà tiān', 'ce jour-là')),
   'q': liste(('他', 'tā', 'il'), ('她', 'tā', 'elle'), ('我朋友', 'wǒ péng you', 'mon ami')),
   'a': col(('吃了饭', 'chī le fàn', 'manger'), ('下了班', 'xià le bān', 'finir le travail'), ('下了课', 'xià le kè', 'finir les cours'),
            ('到了家', 'dào le jiā', 'arriver à la maison'), ('买了菜', 'mǎi le cài', 'faire les courses'), ('看了电影', 'kàn le diàn yǐng', 'voir le film'),
            ('吃了早饭', 'chī le zǎo fàn', 'prendre le petit-déjeuner'), ('喝了茶', 'hē le chá', 'boire le thé'), ('到了北京', 'dào le Běi jīng', 'arriver à Pékin'),
            ('起了床', 'qǐ le chuáng', 'se lever'), ('吃了药', 'chī le yào', 'prendre le médicament'), ('洗了衣服', 'xǐ le yī fu', 'faire la lessive')),
   'b': col(('走', 'zǒu', 'partir'), ('回家', 'huí jiā', 'rentrer'), ('去超市', 'qù chāo shì', 'aller au supermarché'),
            ('做饭', 'zuò fàn', 'préparer le repas'), ('回家', 'huí jiā', 'rentrer'), ('去吃饭', 'qù chī fàn', 'aller manger'),
            ('出门', 'chū mén', 'sortir'), ('走', 'zǒu', 'partir'), ('给妈妈打电话', 'gěi mā ma dǎ diàn huà', 'appeler sa mère'),
            ('去跑步', 'qù pǎo bù', 'aller courir'), ('睡觉', 'shuì jiào', 'se coucher'), ('出去玩', 'chū qù wán', 'sortir s’amuser'))},
  [['a', 'b']], ['t', 'q']))
# 10. oral : 你经常…吗？——…吧。
gabarits.append(gab([T('你', 'nǐ'), T('经常', 'jīng cháng'), S('a'), T('吗', 'ma'), P('？'), P('——'), S('r'), T('吧', 'ba'), P('。')], '— Tu … souvent ? — …, disons.',
  {'a': liste(('游泳', 'yóu yǒng', 'nager'), ('看电影', 'kàn diàn yǐng', 'aller au cinéma'), ('喝咖啡', 'hē kā fēi', 'boire du café'),
              ('跳舞', 'tiào wǔ', 'danser'), ('打篮球', 'dǎ lán qiú', 'jouer au basket'), ('踢足球', 'tī zú qiú', 'jouer au foot'),
              ('做饭', 'zuò fàn', 'cuisiner'), ('去超市', 'qù chāo shì', 'aller au supermarché'), ('去饭馆', 'qù fàn guǎn', 'aller au restaurant'),
              ('给妈妈打电话', 'gěi mā ma dǎ diàn huà', 'appeler ta mère'), ('坐出租车', 'zuò chū zū chē', 'prendre le taxi'), ('跑步', 'pǎo bù', 'courir')),
   'r': liste(('有时候', 'yǒu shí hou', 'ça m’arrive'), ('一个星期一两次', 'yí ge xīng qī yì liǎng cì', 'une ou deux fois par semaine'),
              ('一个星期两三次', 'yí ge xīng qī liǎng sān cì', 'deux ou trois fois par semaine'), ('一个月一两次', 'yí ge yuè yì liǎng cì', 'une ou deux fois par mois'),
              ('一个月两三次', 'yí ge yuè liǎng sān cì', 'deux ou trois fois par mois'))},
  [], ['a', 'r'], reg='oral'))
# 11. oral : …，我 V1 了 O 就 …！
gabarits.append(gab([S('d'), P('，'), T('我', 'wǒ'), S('a'), T('就', 'jiù'), S('b'), P('！')], '…, je … et aussitôt je ….',
  {'d': liste(('好的', 'hǎo de', 'd’accord'), ('等一下', 'děng yí xià', 'attends un peu')),
   'a': liste(('下了班', 'xià le bān', 'finir le travail'), ('吃了饭', 'chī le fàn', 'manger'), ('下了课', 'xià le kè', 'finir les cours'),
              ('买了菜', 'mǎi le cài', 'faire les courses'), ('洗了衣服', 'xǐ le yī fu', 'faire la lessive')),
   'b': liste(('过来', 'guò lái', 'venir'), ('给你打电话', 'gěi nǐ dǎ diàn huà', 't’appeler'), ('去找你', 'qù zhǎo nǐ', 'aller te retrouver'))},
  [], ['d', 'a', 'b'], reg='oral'))
# 12. 不常…，…
gabarits.append(gab([S('q'), T('不常', 'bù cháng'), S('a'), P('，'), S('b'), P('。')], '… ne … pas souvent : ….',
  {'q': SUJ4,
   'a': col(('喝咖啡', 'hē kā fēi', 'boire du café'), ('看电影', 'kàn diàn yǐng', 'aller au cinéma'), ('打篮球', 'dǎ lán qiú', 'jouer au basket'),
            ('游泳', 'yóu yǒng', 'nager'), ('做饭', 'zuò fàn', 'cuisiner'), ('去饭馆', 'qù fàn guǎn', 'aller au restaurant'),
            ('喝茶', 'hē chá', 'boire du thé'), ('坐出租车', 'zuò chū zū chē', 'prendre le taxi'), ('踢足球', 'tī zú qiú', 'jouer au foot'),
            ('跳舞', 'tiào wǔ', 'danser'), ('看电视', 'kàn diàn shì', 'regarder la télévision'), ('给爷爷打电话', 'gěi yé ye dǎ diàn huà', 'appeler son grand-père')),
   'b': col(('一个星期喝一两次', 'yí ge xīng qī hē yì liǎng cì', 'une ou deux fois par semaine'), ('一个月看一次', 'yí ge yuè kàn yí cì', 'une fois par mois'), ('一个月打一两次', 'yí ge yuè dǎ yì liǎng cì', 'une ou deux fois par mois'),
            ('一个月游一次', 'yí ge yuè yóu yí cì', 'une fois par mois'), ('一个星期做两三次', 'yí ge xīng qī zuò liǎng sān cì', 'deux ou trois fois par semaine'), ('一个月去一两次', 'yí ge yuè qù yì liǎng cì', 'une ou deux fois par mois'),
            ('有时候喝一点儿', 'yǒu shí hou hē yì diǎnr', 'parfois un peu'), ('一个月坐一两次', 'yí ge yuè zuò yì liǎng cì', 'une ou deux fois par mois'), ('一年踢两三次', 'yì nián tī liǎng sān cì', 'deux ou trois fois par an'),
            ('一年跳一两次', 'yì nián tiào yì liǎng cì', 'une ou deux fois par an'), ('有时候看一会儿', 'yǒu shí hou kàn yí huìr', 'parfois un moment'), ('一个月打一次', 'yí ge yuè dǎ yí cì', 'une fois par mois'))},
  [['a', 'b']], ['q']))

# ---------------------------------------------------------------------
# Transformations, 改错, réemplois
# ---------------------------------------------------------------------
def TR(consigne, de, vers, fr, reg=None):
    d = {'consigne': consigne, 'de': EX(*de), 'vers': {'seg': seg(*vers), 'fr': fr}}
    if reg:
        d['reg'] = reg
    return d

transfo = [
  TR('Ajoutez « souvent »', ('我跑步。', 'wǒ pǎo bù', 'Je cours.'),
     [('我', 'wǒ'), JC, ('跑步', 'pǎo bù'), '。'], 'Je cours souvent.'),
  TR('Ajoutez « souvent » après le moment', ('他晚上看电视。', 'tā wǎn shang kàn diàn shì', 'Le soir, il regarde la télévision.'),
     [('他', 'tā'), ('晚上', 'wǎn shang'), JC, ('看电视', 'kàn diàn shì'), '。'], 'Le soir, il regarde souvent la télévision.'),
  TR('Dites « tous les jours », avec 都', ('我喝茶。', 'wǒ hē chá', 'Je bois du thé.'),
     [('我', 'wǒ'), ('每天', 'měi tiān'), DOU, ('喝茶', 'hē chá'), '。'], 'Je bois du thé tous les jours.'),
  TR('Opposez les deux habitudes avec 有时候', ('我走路去上班。我坐地铁。', 'wǒ zǒu lù qù shàng bān. wǒ zuò dì tiě', 'Je vais au travail à pied. Je prends le métro.'),
     [('我', 'wǒ'), YS, ('走路', 'zǒu lù'), ('去上班', 'qù shàng bān'), '，', YS, ('坐地铁', 'zuò dì tiě'), '。'], 'Tantôt je vais au travail à pied, tantôt en métro.'),
  TR('Dites « deux fois par semaine »', ('我打篮球。', 'wǒ dǎ lán qiú', 'Je joue au basket.'),
     [('我', 'wǒ'), ('一个星期', 'yí ge xīng qī'), ('打', 'dǎ'), ('两次', 'liǎng cì'), ('篮球', 'lán qiú'), '。'], 'Je joue au basket deux fois par semaine.'),
  TR('Répondez : il est déjà parti', ('他走了吗？', 'tā zǒu le ma', 'Il est parti ?'),
     [('他', 'tā'), YJ, ('走', 'zǒu'), ('了', 'le'), '。'], 'Il est déjà parti.'),
  TR('Reliez avec 再 : d’abord manger', ('我们吃饭。我们走。', 'wǒ men chī fàn. wǒ men zǒu', 'Nous mangeons. Nous partons.'),
     [('我们', 'wǒ men'), ('吃了饭', 'chī le fàn'), ZAI, ('走', 'zǒu'), '。'], 'On partira après avoir mangé.'),
  TR('Reliez avec 了⋯就 : aussitôt', ('我下班。我回家。', 'wǒ xià bān. wǒ huí jiā', 'Je finis le travail. Je rentre.'),
     [('我', 'wǒ'), ('下了班', 'xià le bān'), JIU, ('回家', 'huí jiā'), '。'], 'Après le travail, je rentre directement.'),
  TR('Répondez comme à l’oral : pas encore', ('你吃饭了吗？', 'nǐ chī fàn le ma', 'Tu as mangé ?'),
     [('还没', 'hái méi'), ('呢', 'ne'), '。'], 'Pas encore.', reg='oral'),
]

def FX(toks, bad, bon, why):
    s = seg(*toks)
    assert s[bad]['p']
    return {'seg': s, 'bad': bad, 'bon': bon, 'why': why}

fixes = [
  FX([('我', 'wǒ'), ('跑步', 'pǎo bù'), ('经常', 'jīng cháng'), '。'], 2, '我经常跑步。',
     '经常 se place devant le verbe, jamais après : 我经常跑步.'),
  FX([('我', 'wǒ'), ('都每天', 'dōu měi tiān'), ('跑步', 'pǎo bù'), '。'], 1, '我每天都跑步。',
     '每天 vient d’abord, puis 都 juste devant le verbe.'),
  FX([('她', 'tā'), ('做饭有时候', 'zuò fàn yǒu shí hou'), '，', YS, ('在外面吃', 'zài wài miàn chī'), '。'], 1, '她有时候做饭，有时候在外面吃。',
     '有时候 se place devant le verbe, dans chaque partie.'),
  FX([('我', 'wǒ'), ('跑', 'pǎo'), ('两次一个星期', 'liǎng cì yí ge xīng qī'), '。'], 2, '我一个星期跑两次。',
     'La période passe devant le verbe ; seul le nombre de fois reste derrière.'),
  FX([('他', 'tā'), YJ, ('走', 'zǒu'), '。'], 2, '他已经走了。',
     '已经 appelle 了 en fin de phrase : 他已经走了.'),
  FX([('我们', 'wǒ men'), ('吃了饭', 'chī le fàn'), ('走再', 'zǒu zài'), '。'], 2, '我们吃了饭再走。',
     '再 se place devant la seconde action : 再走.'),
  FX([('我', 'wǒ'), ('下了班', 'xià le bān'), '，', ('就我', 'jiù wǒ'), ('回家', 'huí jiā'), '。'], 3, '我下了班就回家。',
     '就 se place devant le verbe, jamais devant le sujet.'),
  FX([('昨天', 'zuó tiān'), ('他', 'tā'), ('下了班', 'xià le bān'), ZAI, ('回家了', 'huí jiā le'), '。'], 3, '昨天他下了班就回家了。',
     'Un fait passé : 就. 再 ne parle que de ce qui reste à faire.'),
]

reemploi = [
  {'q': 'Un ami chinois vous demande ce que vous faites le soir. Dites une chose que vous faites souvent, et une autre que vous faites parfois.',
   'verif': [{'type': 'contient', 'v': '经常', 'msg': 'Ce que vous faites souvent : 经常 devant le verbe.'},
             {'type': 'contient', 'v': '有时候', 'msg': 'Ce que vous faites parfois : 有时候.'}],
   'modeles': [EX('我晚上经常看书，有时候看电视。', 'wǒ wǎn shang jīng cháng kàn shū, yǒu shí hou kàn diàn shì', 'Le soir, je lis souvent, et parfois je regarde la télévision.'),
               EX('我晚上经常上网，有时候给朋友打电话。', 'wǒ wǎn shang jīng cháng shàng wǎng, yǒu shí hou gěi péng you dǎ diàn huà', 'Le soir, je vais souvent sur Internet, et parfois j’appelle des amis.')],
   'criteres': ['晚上 avant 经常', '经常 et 有时候 devant le verbe', 'Le sujet dit une seule fois']},
  {'q': 'Dites combien de fois par semaine ou par mois vous faites du sport.',
   'verif': [{'type': 'contient', 'v': '次', 'msg': 'Le nombre de fois : 两次, 三次…'},
             {'type': 'un_parmi', 'v': ['一个星期', '一个月'], 'msg': 'La période devant le verbe : 一个星期, 一个月.'}],
   'modeles': [EX('我一个星期游两次泳。', 'wǒ yí ge xīng qī yóu liǎng cì yǒng', 'Je nage deux fois par semaine.'),
               EX('我一个月打一两次篮球。', 'wǒ yí ge yuè dǎ yì liǎng cì lán qiú', 'Je joue au basket une ou deux fois par mois.')],
   'criteres': ['La période devant le verbe', 'Le nombre de fois après le verbe, avant l’objet']},
  {'q': 'Racontez ce que vous faites, d’habitude, juste après le travail ou les cours.',
   'verif': [{'type': 'contient', 'v': '了', 'msg': 'Le premier verbe prend 了 : 下了班, 下了课.'},
             {'type': 'contient', 'v': '就', 'msg': 'La seconde action suit aussitôt : 就.'}],
   'modeles': [EX('我下了班就回家。', 'wǒ xià le bān jiù huí jiā', 'Après le travail, je rentre directement.'),
               EX('我下了课就去游泳。', 'wǒ xià le kè jiù qù yóu yǒng', 'Après les cours, je vais tout de suite nager.')],
   'criteres': ['了 après le premier verbe', '就 devant le second verbe', 'Le sujet devant, une seule fois']},
  {'q': 'Une amie veut partir tout de suite. Proposez-lui de manger d’abord.',
   'verif': [{'type': 'contient', 'v': '再', 'msg': 'Seulement après : 再 devant la seconde action.'},
             {'type': 'contient', 'v': '吃了饭', 'msg': 'D’abord manger : 吃了饭.'}],
   'modeles': [EX('吃了饭再走吧！', 'chī le fàn zài zǒu ba', 'Mange d’abord, tu partiras après !', reg='oral'),
               EX('别现在走，吃了饭再走吧。', 'bié xiàn zài zǒu, chī le fàn zài zǒu ba', 'Ne pars pas maintenant, mange d’abord.', reg='oral')],
   'criteres': ['吃了饭 d’abord', '再 devant 走', '吧 pour adoucir la proposition']},
]

fiche = {
  'id': 'g212', 'hsk': 2, 'fam': 'phrase', 'th': ['quotidien', 'temps'],
  'title': 'Habitudes et enchaînement des actions : 经常, 有时候, 每⋯都, 次, 已经, 再, 了就',
  'resume': 'Dire à quelle fréquence on fait les choses : souvent (经常, 常), parfois (有时候), tous les jours (每天都), deux fois par semaine (一个星期两次) ; dire qu’une chose est déjà faite (已经⋯了) ; enchaîner deux actions : 吃了饭再走 (seulement après), 下了班就回家 (aussitôt). La fréquence se place devant le verbe, le nombre de fois derrière. 先⋯然后, à reconnaître.',
  'hsk3': [],
  'equiv': equiv,
  'steps': steps, 'tableau': tableau, 'piege': piege,
  'voir': ['g206', 'g303', 'g321', 'g323', 'g326'],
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
# Garde-fous : jamais 每天 + 了就 (都 attendu ; voir écran 3), jamais 再 dans un récit au passé,
# jamais la fréquence après le verbe.
for g in gabarits:
    for s in tirages(g, None):
        h = hz(s)
        assert not ('每' in h and '就' in h), h
        assert not (('昨天' in h or '那天' in h) and '再' in h), h
        assert not re.search('(跑步|游泳|看电视|喝咖啡)(经常|有时候)', h), h
err = controles(fiche)
assert not err, '\n'.join(err)

if __name__ == '__main__':
    tot = sum(combos(g) for g in gabarits)
    print('g212 — %d écrans, %d gabarits, %d phrases engendrées' % (len(steps), len(gabarits), tot))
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
