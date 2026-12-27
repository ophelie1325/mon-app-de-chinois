# -*- coding: utf-8 -*-
"""g213 — Ce qui est possible : 可能 (HSK 2).
Fiche ajoutée au programme le 19 décembre 2026 (audit de grammaire HSK 2 à 6).
Points : 可能 devant le verbe (他可能不来), 可能 en tête de phrase (et 可能是
devant un nom), 很可能 (avec 有可能 et 不太可能), 不可能, 可能⋯了.
Piège : 可能 dit la probabilité, 可以 la permission, 能 ce qui est faisable ;
« peut-être » ne se traduit pas par 可以.
Renvois seulement : 会 de prédiction et 能/可以 (g203), 一定 et 是不可能的 (g333),
也许 (g407). 了 de changement : g303. 已经⋯了 : g212.
Mots et structures d’appui : HSK 1 ou 2 seulement.
Usage : python3 outils/fiches/g213.py [--banque] [--tout] [--poser]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gram_lib import *

# ---------------------------------------------------------------------
# Écrans
# ---------------------------------------------------------------------
steps = [
  ecran('可能 : peut-être, devant le verbe', [
    'Pour dire qu’une chose est probable, sans en être sûr, on place <b>可能</b> devant le verbe : 他<b>可能</b>在家 — <i>il est peut-être chez lui</i>.',
    'En français, « peut-être » se promène dans la phrase : « il est peut-être chez lui », « il est chez lui, peut-être ». En chinois, 可能 suit le sujet et précède le verbe : 他在家可能 est impossible.',
    'Le moment se place avant 可能 : 他明天<b>可能</b>来 — <i>il viendra peut-être demain</i>. Pour la météo, pas de sujet : 明天<b>可能</b>下雨.',
    'La négation vient après 可能 : 他明天<b>可能不</b>来 — <i>il ne viendra peut-être pas demain</i>. Vous doutez, et vous penchez pour le non.'],
    [EX('他可能在家。', 'tā kě néng zài jiā', 'Il est peut-être chez lui.'),
     EX('明天可能下雨。', 'míng tiān kě néng xià yǔ', 'Il va peut-être pleuvoir demain.'),
     EX('他明天可能不来。', 'tā míng tiān kě néng bù lái', 'Il ne viendra peut-être pas demain.')],
    {'q': '« Il est peut-être au bureau » :', 'a': ['他可能在公司。', '他在公司可能。'], 'ok': 0,
     'why': '可能 se place devant le verbe, jamais en fin de phrase.'}),

  ecran('可能 en tête de phrase, et 可能是', [
    '可能 peut aussi ouvrir la phrase, devant le sujet, comme « peut-être que » : <b>可能</b>他不知道 — <i>peut-être qu’il ne sait pas</i>.',
    'Le sens ne change pas : 他可能不知道 et 可能他不知道 se valent. En tête, 可能 porte sur toute la phrase ; on l’entend beaucoup à l’oral.',
    'Devant un nom, on dit <b>可能是</b> : ——谁的电话？——<b>可能是</b>我妈妈 — <i>c’est peut-être ma mère</i>.',
    'Ce 是 est obligatoire : 这<b>可能是</b>他的手机 — <i>c’est peut-être son téléphone</i>. 这可能他的手机 est impossible, et 这是可能他的手机 aussi : 可能 passe devant 是.'],
    [EX('可能他不知道。', 'kě néng tā bù zhī dào', 'Peut-être qu’il ne sait pas.'),
     EX('这可能是他的手机。', 'zhè kě néng shì tā de shǒu jī', 'C’est peut-être son téléphone.'),
     EX('谁的电话？——可能是我妈妈。', 'shéi de diàn huà? — kě néng shì wǒ mā ma', 'C’est qui, au téléphone ? — C’est peut-être ma mère.')],
    {'q': '« C’est peut-être son livre » :', 'a': ['这可能是他的书。', '这可能他的书。'], 'ok': 0,
     'why': 'Devant un nom, 可能 appelle 是.'}),

  ecran('很可能, 有可能, 不太可能', [
    '可能 est aussi un adjectif : il accepte 很 devant lui. <b>很可能</b> dit que c’est probable : 明天<b>很可能</b>下雨 — <i>il va sans doute pleuvoir demain</i>.',
    '<b>有可能</b> dit « c’est possible », sans pencher d’un côté : 他<b>有可能</b>已经走了 — <i>il est possible qu’il soit déjà parti</i>.',
    '<b>不太可能</b> dit qu’on y croit peu : 他<b>不太可能</b>来 — <i>ça m’étonnerait qu’il vienne</i>. Le 不 de 不太 se lit au deuxième ton : <i>bú tài</i>.',
    'Le français change de mot à chaque degré : « sans doute », « il se peut », « ça m’étonnerait ». Le chinois garde 可能 et change ce qu’il met devant : 很, 有, 不太.'],
    [EX('明天很可能下雨。', 'míng tiān hěn kě néng xià yǔ', 'Il va sans doute pleuvoir demain.'),
     EX('他有可能已经走了。', 'tā yǒu kě néng yǐ jīng zǒu le', 'Il est possible qu’il soit déjà parti.'),
     EX('他不太可能来。', 'tā bú tài kě néng lái', 'Ça m’étonnerait qu’il vienne.')],
    {'q': '« Ça m’étonnerait qu’elle vienne » :', 'a': ['她不太可能来。', '她很可能来。'], 'ok': 0,
     'why': '不太可能 : on y croit peu. 很可能 dit au contraire que c’est probable.'}),

  ecran('可能不 ou 不可能 ?', [
    '<b>不可能</b> veut dire « impossible » : 他<b>不可能</b>知道 — <i>il ne peut pas le savoir</i>. Vous ne doutez plus, vous excluez.',
    'La place du 不 change tout. 他<b>可能不</b>来 : <i>il ne viendra peut-être pas</i>. 他<b>不可能</b>来 : <i>il est impossible qu’il vienne</i>.',
    'On donne souvent la raison juste après : 她<b>不可能</b>在家，今天要上班 — <i>elle ne peut pas être chez elle, elle travaille aujourd’hui</i>.',
    'Devant 可, qui est au troisième ton, 不 garde son quatrième ton : <i>bù kě néng</i>. Pour affirmer calmement, vous connaissez 这是不可能的 (fiche 333).'],
    [EX('他不可能知道。', 'tā bù kě néng zhī dào', 'Il ne peut pas le savoir.'),
     EX('他可能不来。', 'tā kě néng bù lái', 'Il ne viendra peut-être pas.'),
     EX('她不可能在家，今天要上班。', 'tā bù kě néng zài jiā, jīn tiān yào shàng bān', 'Elle ne peut pas être chez elle : elle travaille aujourd’hui.')],
    {'q': '« Il est impossible qu’il le sache » :', 'a': ['他可能不知道。', '他不可能知道。'], 'ok': 1,
     'why': '不可能 exclut ; 可能不 doute seulement.'}),

  ecran('可能⋯了 : une supposition sur ce qui a changé', [
    'Avec 了 en fin de phrase, 可能 suppose qu’une chose a déjà eu lieu : 他<b>可能</b>已经走<b>了</b> — <i>il est peut-être déjà parti</i>.',
    'On s’en sert pour deviner à partir de ce qu’on voit : 他没接电话，<b>可能</b>睡觉<b>了</b> — <i>il ne répond pas, il est peut-être couché</i>.',
    '可能不⋯了 annonce un changement de programme : 他<b>可能不来了</b> — <i>finalement, il ne viendra peut-être pas</i>. Sans 了, 他可能不来 ne dit pas que le projet a changé (fiche 303).',
    'Le français dit « finalement » ou « en fin de compte ». Le chinois n’a besoin que du 了 final : 我今天晚上<b>可能不去了</b>.'],
    [EX('他可能已经走了。', 'tā kě néng yǐ jīng zǒu le', 'Il est peut-être déjà parti.'),
     EX('他没接电话，可能睡觉了。', 'tā méi jiē diàn huà, kě néng shuì jiào le', 'Il ne répond pas, il est peut-être couché.'),
     EX('他可能不来了。', 'tā kě néng bù lái le', 'Finalement, il ne viendra peut-être pas.')],
    {'q': '« Finalement, elle ne viendra peut-être pas » :', 'a': ['她可能不来了。', '她不可能来。'], 'ok': 0,
     'why': '了 en fin de phrase dit le changement de programme ; 不可能 dirait que c’est impossible.'}),

  ecran('可能, 可以 ou 能 ?', [
    'Trois mots, trois questions. <b>可能</b> : est-ce probable ? <b>可以</b> : est-ce permis ? <b>能</b> : est-ce faisable ? Pour 可以 et 能, voyez la fiche 203.',
    'Le français dit « pouvoir » dans les trois cas : « il peut pleuvoir », « vous pouvez entrer », « je peux venir ». Le chinois choisit : 明天<b>可能</b>下雨, 你<b>可以</b>进来, 我明天<b>能</b>来.',
    '« Peut-être » ne se traduit jamais par 可以 : 他可以在家 dit qu’il a le droit de rester chez lui. Pour deviner où il est, c’est 他<b>可能</b>在家.',
    'Un repère : si « peut-être » ou « il se peut que » convient en français, c’est 可能. 明天可以下雨 est impossible : personne ne donne la permission à la pluie.'],
    [EX('明天可能下雨。', 'míng tiān kě néng xià yǔ', 'Il va peut-être pleuvoir demain.'),
     EX('你可以进来。', 'nǐ kě yǐ jìn lái', 'Vous pouvez entrer.'),
     EX('我明天能来。', 'wǒ míng tiān néng lái', 'Demain, je peux venir.')],
    {'q': '« Elle est peut-être malade » :', 'a': ['她可以生病了。', '她可能生病了。'], 'ok': 1,
     'why': '« Peut-être » : 可能. 可以 dit une permission.'}),

  ecran('Du plus sûr au moins sûr', [
    'Vous connaissez d’autres mots du probable. Du plus sûr au moins sûr : <b>一定</b> (fiche 333), <b>很可能</b>, <b>可能</b>, <b>不一定</b>, <b>不太可能</b>, <b>不可能</b>.',
    '<b>会</b> annonce aussi ce qui va arriver (fiche 203) : 明天<b>会</b>下雨 — <i>il pleuvra demain</i>. 会 prédit ; 可能 laisse la place au doute.',
    '<b>也许</b> (fiche 407) veut dire « peut-être », comme 可能, mais il n’est qu’adverbe : 很可能 se dit, 很也许 non.',
    'Le 一 de 一定 se lit au deuxième ton, devant 定 : <i>yí dìng</i>. 不一定 veut dire « pas forcément » : 他<b>不一定</b>在家.'],
    [EX('他一定会来。', 'tā yí dìng huì lái', 'Il viendra sûrement.', note='Rappel : fiche 333.'),
     EX('明天会下雨。', 'míng tiān huì xià yǔ', 'Il pleuvra demain.', note='Rappel : fiche 203.'),
     EX('他不一定在家。', 'tā bù yí dìng zài jiā', 'Il n’est pas forcément chez lui.')],
    {'q': 'Laquelle est la plus sûre ?', 'a': ['他很可能来。', '他一定会来。'], 'ok': 1,
     'why': '一定 dit la certitude ; 很可能, une forte probabilité.'}),

  ecran('À l’oral — 可能吧, 有可能, 不可能！, 怎么可能？', [
    'Pour répondre sans vous engager : <b>可能吧</b>. Le 吧 adoucit : ——他会来吗？——<b>可能吧</b> — <i>peut-être, oui</i>.',
    '<b>有可能</b>, tout seul, répond « c’est possible ». <b>不太可能吧</b> veut dire <i>ça m’étonnerait</i>.',
    '<b>不可能！</b> rejette net. Plus vif encore : <b>怎么可能？</b> — <i>comment ce serait possible ?</i>, c’est-à-dire « pas question que ce soit vrai ».',
    'La réplique s’enchaîne souvent avec la raison : <b>不可能！</b>他的包还在这儿 — <i>impossible, son sac est encore là</i>.'],
    [EX('他会来吗？——可能吧。', 'tā huì lái ma? — kě néng ba', 'Il va venir ? — Peut-être, oui.', reg='oral'),
     EX('不太可能吧。', 'bú tài kě néng ba', 'Ça m’étonnerait.', reg='oral'),
     EX('怎么可能？', 'zěn me kě néng', 'Comment ce serait possible ?', reg='oral'),
     EX('不可能！他的包还在这儿。', 'bù kě néng! tā de bāo hái zài zhèr', 'Impossible ! Son sac est encore là.', reg='oral')],
    {'q': 'Une amie vous dit que votre restaurant préféré a fermé. Vous n’y croyez pas du tout :', 'a': ['怎么可能？', '可以吗？'], 'ok': 0,
     'why': '怎么可能 rejette une nouvelle qu’on juge impossible.'},
    reg='oral'),
]

# ---------------------------------------------------------------------
# Tableau, piège
# ---------------------------------------------------------------------
tableau = {'cols': ['Construction', 'Exemple', 'Ce qu’elle dit'], 'rows': [
  ['sujet + 可能 + verbe', '他可能在家', 'Peut-être'],
  ['moment + 可能 + verbe', '明天可能下雨', 'Peut-être, à tel moment'],
  ['可能 + 不 + verbe', '他明天可能不来', 'Peut-être pas'],
  ['可能 en tête', '可能他不知道', 'Peut-être que…'],
  ['可能是 + nom', '这可能是他的手机', 'C’est peut-être…'],
  ['——谁？——可能是…', '可能是我妈妈', 'Une supposition sur une personne'],
  ['很可能 + verbe', '明天很可能下雨', 'Sans doute'],
  ['有可能 + verbe', '他有可能已经走了', 'C’est possible'],
  ['不太可能 + verbe', '他不太可能来', 'Ça m’étonnerait'],
  ['不可能 + verbe', '他不可能知道', 'Impossible'],
  ['不可能…，raison', '她不可能在家，今天要上班', 'Impossible, et pourquoi'],
  ['可能 + 已经 … 了', '他可能已经走了', 'C’est peut-être déjà fait'],
  ['constat，可能 … 了', '他没接电话，可能睡觉了', 'Deviner à partir d’un indice'],
  ['可能不 … 了', '他可能不来了', 'Changement de programme'],
  ['可能 + adjectif', '这家饭馆可能很贵', 'Une qualité probable'],
  ['可以 (fiche 203)', '你可以进来', 'Permis'],
  ['能 (fiche 203)', '我明天能来', 'Faisable'],
  ['会 (fiche 203)', '明天会下雨', 'Prédiction'],
  ['一定 (fiche 333)', '他一定会来', 'Sûrement'],
  ['不一定', '他不一定在家', 'Pas forcément'],
  ['可能吧 (oral)', '可能吧', 'Peut-être, oui'],
  ['不太可能吧 (oral)', '不太可能吧', 'Ça m’étonnerait'],
  ['不可能！ (oral)', '不可能！', 'Impossible !'],
  ['怎么可能？ (oral)', '怎么可能？', 'Pas question que ce soit vrai'],
]}

piege = {
  'bad': {'hz': '明天可以下雨。', 'py': 'míng tiān kě yǐ xià yǔ'},
  'good': {'hz': '明天可能下雨。', 'py': 'míng tiān kě néng xià yǔ'},
  'why': 'Le français dit « il peut pleuvoir demain », et ce « peut » fait penser à 可以. Mais 可以 dit une permission : personne ne permet à la pluie de tomber. Pour une probabilité, c’est 可能 : 明天可能下雨, 他可能在家. 能 dit ce qui est faisable : 我明天能来. Un repère : si « peut-être » ou « il se peut que » convient en français, c’est 可能.'}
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

KN = ('可能', 'kě néng')
banque = [
  B([('他', 'tā'), KN, ('在家', 'zài jiā'), '。'], 1, 'Il est peut-être chez lui.'),
  B([('明天', 'míng tiān'), KN, ('下雨', 'xià yǔ'), '。'], 1, 'Il va peut-être pleuvoir demain.'),
  B([('他', 'tā'), ('明天', 'míng tiān'), KN, ('不来', 'bù lái'), '。'], 2, 'Il ne viendra peut-être pas demain.'),
  B([('我', 'wǒ'), ('今天晚上', 'jīn tiān wǎn shang'), KN, ('不去', 'bú qù'), '。'], 2, 'Ce soir, je n’irai peut-être pas.'),
  B([('他', 'tā'), ('现在', 'xiàn zài'), KN, ('在睡觉', 'zài shuì jiào'), '。'], 2, 'En ce moment, il dort peut-être.'),
  B([('这', 'zhè'), KN, ('是', 'shì'), ('他的手机', 'tā de shǒu jī'), '。'], 2, 'C’est peut-être son téléphone.'),
  B([('我', 'wǒ'), ('星期六', 'xīng qī liù'), KN, ('去', 'qù'), '。'], 2, 'J’irai peut-être samedi.'),
  B([('明天', 'míng tiān'), ('很', 'hěn'), KN, ('下雨', 'xià yǔ'), '。'], 1, 'Il va sans doute pleuvoir demain.'),
  B([('他', 'tā'), ('不太', 'bú tài'), KN, ('来', 'lái'), '。'], 1, 'Ça m’étonnerait qu’il vienne.'),
  B([('他', 'tā'), ('有', 'yǒu'), KN, ('已经', 'yǐ jīng'), ('走了', 'zǒu le'), '。'], 1, 'Il est possible qu’il soit déjà parti.'),
  B([('他', 'tā'), ('不可能', 'bù kě néng'), ('知道', 'zhī dào'), '。'], 1, 'Il ne peut pas le savoir.'),
  B([('她', 'tā'), ('不', 'bù'), KN, ('在家', 'zài jiā'), '，', ('今天', 'jīn tiān'), ('要上班', 'yào shàng bān'), '。'], 1, 'Elle ne peut pas être chez elle : elle travaille aujourd’hui.'),
  B([('他', 'tā'), KN, ('已经', 'yǐ jīng'), ('走', 'zǒu'), ('了', 'le'), '。'], 1, 'Il est peut-être déjà parti.'),
  B([('她', 'tā'), KN, ('不来了', 'bù lái le'), '。'], 1, 'Finalement, elle ne viendra peut-être pas.'),
  B([('他', 'tā'), ('没接电话', 'méi jiē diàn huà'), '，', KN, ('睡觉了', 'shuì jiào le'), '。'], 3, 'Il ne répond pas, il est peut-être couché.'),
  B([('她', 'tā'), KN, ('生病了', 'shēng bìng le'), '。'], 1, 'Elle est peut-être malade.'),
  B([('你', 'nǐ'), ('可以', 'kě yǐ'), ('进来', 'jìn lái'), '。'], 1, 'Vous pouvez entrer.'),
  B([('不太', 'bú tài'), KN, ('吧', 'ba'), '。'], 1, 'Ça m’étonnerait.', reg='oral'),
]
leurres = ['的', '把', '被', '比', '往', '向', '和', '从', '吗', '给', '着', '地']
equiv = []

# ---------------------------------------------------------------------
# Gabarits
# ---------------------------------------------------------------------
gabarits = []
SUJ = liste(('他', 'tā', 'il'), ('她', 'tā', 'elle'), ('我朋友', 'wǒ péng you', 'mon ami'), ('我哥哥', 'wǒ gē ge', 'mon grand frère'))

# 1. 现在 + 可能 + 在 …
gabarits.append(gab([S('q'), T('现在', 'xiàn zài'), T('可能', 'kě néng'), S('v'), P('。')], '… : en ce moment, peut-être ….',
  {'q': SUJ,
   'v': liste(('在家', 'zài jiā', 'être à la maison'), ('在公司', 'zài gōng sī', 'être au bureau'), ('在睡觉', 'zài shuì jiào', 'dormir'),
              ('在开会', 'zài kāi huì', 'être en réunion'), ('在吃饭', 'zài chī fàn', 'manger'), ('在路上', 'zài lù shang', 'être en route'),
              ('在超市', 'zài chāo shì', 'être au supermarché'), ('在打电话', 'zài dǎ diàn huà', 'être au téléphone'), ('在洗衣服', 'zài xǐ yī fu', 'faire la lessive'),
              ('在做饭', 'zài zuò fàn', 'faire la cuisine'), ('在看书', 'zài kàn shū', 'lire'), ('在跑步', 'zài pǎo bù', 'courir'))},
  [], ['q', 'v']))
# 2. sujet + moment + 可能 + 不 …
gabarits.append(gab([S('q'), S('t'), T('可能', 'kě néng'), S('v'), P('。')], '… : à tel moment, peut-être pas ….',
  {'q': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('她', 'tā', 'elle'), ('我朋友', 'wǒ péng you', 'mon ami')),
   't': liste(('明天', 'míng tiān', 'demain'), ('今天晚上', 'jīn tiān wǎn shang', 'ce soir'), ('星期六', 'xīng qī liù', 'samedi'),
              ('下个星期', 'xià ge xīng qī', 'la semaine prochaine'), ('星期天', 'xīng qī tiān', 'dimanche')),
   'v': liste(('不来', 'bù lái', 'ne pas venir'), ('不去', 'bú qù', 'ne pas y aller'), ('不回家', 'bù huí jiā', 'ne pas rentrer'),
              ('不上班', 'bú shàng bān', 'ne pas travailler'), ('不去公司', 'bú qù gōng sī', 'ne pas aller au bureau'), ('不在家吃饭', 'bú zài jiā chī fàn', 'ne pas manger à la maison'),
              ('不出门', 'bù chū mén', 'ne pas sortir'), ('不去超市', 'bú qù chāo shì', 'ne pas aller au supermarché'))},
  [], ['q', 't', 'v']))
# 3. 可能 en tête : 可能 + sujet + …
gabarits.append(gab([T('可能', 'kě néng'), S('q'), S('v'), P('。')], 'Peut-être que … ….',
  {'q': liste(('他', 'tā', 'il'), ('她', 'tā', 'elle'), ('我朋友', 'wǒ péng you', 'mon ami'), ('老师', 'lǎo shī', 'le professeur')),
   'v': liste(('不知道', 'bù zhī dào', 'ne pas savoir'), ('没听见', 'méi tīng jiàn', 'ne pas avoir entendu'), ('忘了', 'wàng le', 'avoir oublié'),
              ('没看见', 'méi kàn jiàn', 'ne pas avoir vu'), ('不在家', 'bú zài jiā', 'ne pas être chez lui'), ('还没起床', 'hái méi qǐ chuáng', 'ne pas être encore levé'),
              ('不想去', 'bù xiǎng qù', 'ne pas vouloir y aller'), ('太累了', 'tài lèi le', 'être trop fatigué'), ('没时间', 'méi shí jiān', 'ne pas avoir le temps'),
              ('生病了', 'shēng bìng le', 'être malade'), ('还在路上', 'hái zài lù shang', 'être encore en route'), ('不喜欢', 'bù xǐ huan', 'ne pas aimer ça'))},
  [], ['q', 'v']))
# 4. 这可能是 X 的 N
gabarits.append(gab([T('这', 'zhè'), T('可能', 'kě néng'), T('是', 'shì'), S('x'), S('n'), P('。')], 'C’est peut-être … de ….',
  {'x': liste(('他的', 'tā de', 'son'), ('她的', 'tā de', 'son'), ('老师的', 'lǎo shī de', 'du professeur'),
              ('我哥哥的', 'wǒ gē ge de', 'de mon grand frère'), ('我同学的', 'wǒ tóng xué de', 'de mon camarade'), ('那个学生的', 'nà ge xué sheng de', 'de cet étudiant')),
   'n': liste(('手机', 'shǒu jī', 'téléphone'), ('书', 'shū', 'livre'), ('杯子', 'bēi zi', 'tasse'), ('电脑', 'diàn nǎo', 'ordinateur'),
              ('包', 'bāo', 'sac'), ('钱包', 'qián bāo', 'portefeuille'), ('笔', 'bǐ', 'stylo'), ('衣服', 'yī fu', 'vêtement'),
              ('自行车', 'zì xíng chē', 'vélo'))},
  [], ['x', 'n']))
# 5. oral : 谁的电话？——可能是 …
gabarits.append(gab([T('谁的电话', 'shéi de diàn huà'), P('？'), P('——'), S('d'), T('是', 'shì'), S('x'), P('。')], '— C’est qui, au téléphone ? — …',
  {'d': liste(('可能', 'kě néng', 'peut-être'), ('很可能', 'hěn kě néng', 'sans doute')),
   'x': liste(('我妈妈', 'wǒ mā ma', 'ma mère'), ('我哥哥', 'wǒ gē ge', 'mon grand frère'), ('我姐姐', 'wǒ jiě jie', 'ma grande sœur'),
              ('我的老师', 'wǒ de lǎo shī', 'mon professeur'), ('我同学', 'wǒ tóng xué', 'mon camarade'), ('我男朋友', 'wǒ nán péng you', 'mon petit ami'),
              ('我爸爸', 'wǒ bà ba', 'mon père'), ('医院', 'yī yuàn', 'l’hôpital'), ('我奶奶', 'wǒ nǎi nai', 'ma grand-mère'))},
  [], ['d', 'x'], reg='oral'))
# 6. moment + 很可能 / 有可能 / 不太可能 + météo
gabarits.append(gab([S('t'), S('d'), S('w'), P('。')], '… : il est plus ou moins probable que ….',
  {'t': liste(('明天', 'míng tiān', 'demain'), ('今天下午', 'jīn tiān xià wǔ', 'cet après-midi'), ('今天晚上', 'jīn tiān wǎn shang', 'ce soir'),
              ('明天上午', 'míng tiān shàng wǔ', 'demain matin'), ('星期六', 'xīng qī liù', 'samedi')),
   'd': liste(('很可能', 'hěn kě néng', 'sans doute'), ('有可能', 'yǒu kě néng', 'il est possible'), ('不太可能', 'bú tài kě néng', 'il est peu probable')),
   'w': liste(('下雨', 'xià yǔ', 'pleuvoir'), ('下雪', 'xià xuě', 'neiger'), ('很冷', 'hěn lěng', 'faire très froid'),
              ('很热', 'hěn rè', 'faire très chaud'), ('下大雨', 'xià dà yǔ', 'pleuvoir fort'))},
  [], ['t', 'd', 'w']))
# 7. 不可能 …，raison
gabarits.append(gab([S('q'), T('不可能', 'bù kě néng'), S('a'), P('，'), S('b'), P('。')], '… ne peut pas …, puisque ….',
  {'q': SUJ,
   'a': col(('在家', 'zài jiā', 'être à la maison'), ('走了', 'zǒu le', 'être parti'), ('知道', 'zhī dào', 'le savoir'),
            ('生病了', 'shēng bìng le', 'être malade'), ('睡觉了', 'shuì jiào le', 'être couché'), ('去中国了', 'qù Zhōng guó le', 'être parti en Chine'),
            ('吃完了', 'chī wán le', 'avoir tout mangé'), ('到家了', 'dào jiā le', 'être déjà rentré'), ('会开车', 'huì kāi chē', 'savoir conduire'),
            ('买', 'mǎi', 'l’acheter'), ('喝了酒', 'hē le jiǔ', 'avoir bu de l’alcool'), ('在学校', 'zài xué xiào', 'être à l’école')),
   'b': col(('今天要上班', 'jīn tiān yào shàng bān', 'il travaille aujourd’hui'), ('包还在这儿', 'bāo hái zài zhèr', 'le sac est encore là'), ('我没告诉别人', 'wǒ méi gào su bié rén', 'je ne l’ai dit à personne'),
            ('刚才还在跑步', 'gāng cái hái zài pǎo bù', 'il courait tout à l’heure'), ('现在才八点', 'xiàn zài cái bā diǎn', 'il n’est que huit heures'), ('今天早上还在公司', 'jīn tiān zǎo shang hái zài gōng sī', 'il était au bureau ce matin'),
            ('菜还很多', 'cài hái hěn duō', 'il reste beaucoup de plats'), ('刚走', 'gāng zǒu', 'il vient de partir'), ('还没学呢', 'hái méi xué ne', 'il n’a pas encore appris'),
            ('太贵了', 'tài guì le', 'c’est trop cher'), ('还要开车', 'hái yào kāi chē', 'il doit encore conduire'), ('今天放假', 'jīn tiān fàng jià', 'c’est un jour de congé'))},
  [['a', 'b']], ['q']))
# 8. constat，可能 … (了)
gabarits.append(gab([S('o'), P('，'), T('可能', 'kě néng'), S('v'), P('。')], '… : peut-être que ….',
  {'o': col(('他没接电话', 'tā méi jiē diàn huà', 'il ne répond pas'), ('她家的灯没开', 'tā jiā de dēng méi kāi', 'chez elle, la lumière est éteinte'), ('他今天没来上班', 'tā jīn tiān méi lái shàng bān', 'il n’est pas venu travailler'),
            ('饭馆没开门', 'fàn guǎn méi kāi mén', 'le restaurant n’a pas ouvert'), ('他的车不在这儿', 'tā de chē bú zài zhèr', 'sa voiture n’est plus là'), ('她一直不说话', 'tā yì zhí bù shuō huà', 'elle ne dit rien'),
            ('他买了很多菜', 'tā mǎi le hěn duō cài', 'il a acheté beaucoup de provisions'), ('她今天很累', 'tā jīn tiān hěn lèi', 'elle est très fatiguée'), ('孩子哭了', 'hái zi kū le', 'l’enfant pleure'),
            ('他不吃饭', 'tā bù chī fàn', 'il ne mange pas'), ('门开着', 'mén kāi zhe', 'la porte est ouverte'), ('老师没来', 'lǎo shī méi lái', 'le professeur n’est pas venu')),
   'v': col(('已经睡觉了', 'yǐ jīng shuì jiào le', 'il est déjà couché'), ('还没回来', 'hái méi huí lái', 'elle n’est pas encore rentrée'), ('生病了', 'shēng bìng le', 'il est malade'),
            ('今天休息', 'jīn tiān xiū xi', 'il est fermé aujourd’hui'), ('已经走了', 'yǐ jīng zǒu le', 'il est déjà parti'), ('不高兴了', 'bù gāo xìng le', 'elle est fâchée'),
            ('要请朋友吃饭', 'yào qǐng péng you chī fàn', 'il va inviter des amis'), ('昨天晚上没睡好', 'zuó tiān wǎn shang méi shuì hǎo', 'elle a mal dormi cette nuit'), ('饿了', 'è le', 'il a faim'),
            ('不舒服', 'bù shū fu', 'il ne se sent pas bien'), ('有人在家', 'yǒu rén zài jiā', 'il y a quelqu’un'), ('今天不上课了', 'jīn tiān bú shàng kè le', 'il n’y a pas cours aujourd’hui'))},
  [['o', 'v']], []))
# 9. oral : 对不起，我 … 可能不 … 了，…
gabarits.append(gab([T('对不起', 'duì bu qǐ'), P('，'), T('我', 'wǒ'), S('t'), T('可能', 'kě néng'), S('v'), T('了', 'le'), P('，'), S('r'), P('。')], 'Désolé, … je ne vais peut-être pas …, finalement : ….',
  {'t': liste(('今天晚上', 'jīn tiān wǎn shang', 'ce soir'), ('明天', 'míng tiān', 'demain'), ('星期六', 'xīng qī liù', 'samedi')),
   'v': col(('不去', 'bú qù', 'y aller'), ('不过去', 'bú guò qù', 'passer'), ('不回来吃饭', 'bù huí lái chī fàn', 'rentrer manger'),
            ('不来上课', 'bù lái shàng kè', 'venir en cours'), ('不跟你们去', 'bù gēn nǐ men qù', 'venir avec vous'), ('不去看电影', 'bú qù kàn diàn yǐng', 'aller au cinéma'),
            ('不出去', 'bù chū qù', 'sortir'), ('不去跑步', 'bú qù pǎo bù', 'aller courir'), ('不去吃饭', 'bú qù chī fàn', 'aller manger'),
            ('不去超市', 'bú qù chāo shì', 'aller au supermarché'), ('不来找你', 'bù lái zhǎo nǐ', 'venir te voir'), ('不去公司', 'bú qù gōng sī', 'aller au bureau')),
   'r': col(('有点儿累', 'yǒu diǎnr lèi', 'je suis un peu fatigué'), ('我妈妈要来', 'wǒ mā ma yào lái', 'ma mère va venir'), ('要工作到很晚', 'yào gōng zuò dào hěn wǎn', 'je vais travailler tard'),
            ('我生病了', 'wǒ shēng bìng le', 'je suis malade'), ('我爸爸要来', 'wǒ bà ba yào lái', 'mon père va venir'), ('我没时间', 'wǒ méi shí jiān', 'je n’ai pas le temps'),
            ('天气不好', 'tiān qì bù hǎo', 'il fait mauvais'), ('太冷了', 'tài lěng le', 'il fait trop froid'), ('我还要上班', 'wǒ hái yào shàng bān', 'je dois encore travailler'),
            ('家里还有菜', 'jiā li hái yǒu cài', 'il reste à manger à la maison'), ('有点儿忙', 'yǒu diǎnr máng', 'je suis un peu occupé'), ('我要在家工作', 'wǒ yào zài jiā gōng zuò', 'je dois travailler à la maison'))},
  [['v', 'r']], ['t'], reg='oral'))
# 10. oral : —— …。——不可能！/怎么可能！…
gabarits.append(gab([S('c'), P('。'), P('——'), S('r'), P('！'), S('b'), P('。')], '— …. — … ! ….',
  {'c': col(('他已经走了', 'tā yǐ jīng zǒu le', 'il est déjà parti'), ('那个饭馆关门了', 'nà ge fàn guǎn guān mén le', 'ce restaurant a fermé'), ('她不会说中文', 'tā bú huì shuō Zhōng wén', 'elle ne parle pas chinois'),
            ('他生病了', 'tā shēng bìng le', 'il est malade'), ('明天要下雪', 'míng tiān yào xià xuě', 'il va neiger demain'), ('我的手机没了', 'wǒ de shǒu jī méi le', 'je n’ai plus mon téléphone'),
            ('这本书是他写的', 'zhè běn shū shì tā xiě de', 'c’est lui qui a écrit ce livre'), ('他已经到北京了', 'tā yǐ jīng dào Běi jīng le', 'il est déjà arrivé à Pékin'), ('他是你哥哥', 'tā shì nǐ gē ge', 'c’est ton grand frère'),
            ('我们老师二十岁', 'wǒ men lǎo shī èr shí suì', 'notre professeur a vingt ans'), ('他每天都喝咖啡', 'tā měi tiān dōu hē kā fēi', 'il boit du café tous les jours'), ('你的钱包在我这儿', 'nǐ de qián bāo zài wǒ zhèr', 'ton portefeuille est chez moi')),
   'r': liste(('不可能', 'bù kě néng', 'impossible'), ('怎么可能', 'zěn me kě néng', 'pas question')),
   'b': col(('他的包还在这儿', 'tā de bāo hái zài zhèr', 'son sac est encore là'), ('我昨天还去了', 'wǒ zuó tiān hái qù le', 'j’y suis encore allé hier'), ('她在北京住了十年', 'tā zài Běi jīng zhù le shí nián', 'elle a vécu dix ans à Pékin'),
            ('我刚才还看见他跑步', 'wǒ gāng cái hái kàn jiàn tā pǎo bù', 'je viens de le voir courir'), ('现在是七月', 'xiàn zài shì qī yuè', 'on est en juillet'), ('你刚才还在用', 'nǐ gāng cái hái zài yòng', 'tu t’en servais tout à l’heure'),
            ('他不会写汉字', 'tā bú huì xiě Hàn zì', 'il ne sait pas écrire les caractères'), ('他一个小时以前才走', 'tā yí ge xiǎo shí yǐ qián cái zǒu', 'il n’est parti qu’il y a une heure'), ('我没有哥哥', 'wǒ méi yǒu gē ge', 'je n’ai pas de grand frère'),
            ('她的孩子都上大学了', 'tā de hái zi dōu shàng dà xué le', 'ses enfants sont déjà à l’université'), ('我没看见他喝过', 'wǒ méi kàn jiàn tā hē guo', 'je ne l’en ai jamais vu boire'), ('我的钱包在包里', 'wǒ de qián bāo zài bāo lǐ', 'mon portefeuille est dans mon sac'))},
  [['c', 'b']], ['r'], reg='oral'))
# 11. oral : … 会 … 吗？——可能吧 / 有可能 / …
gabarits.append(gab([S('q'), T('会', 'huì'), S('v'), T('吗', 'ma'), P('？'), P('——'), S('r'), P('。')], '— Est-ce que … va … ? — ….',
  {'q': liste(('他', 'tā', 'il'), ('她', 'tā', 'elle'), ('你朋友', 'nǐ péng you', 'ton ami'), ('老师', 'lǎo shī', 'le professeur')),
   'v': liste(('来', 'lái', 'venir'), ('给你打电话', 'gěi nǐ dǎ diàn huà', 't’appeler'), ('跟我们一起去', 'gēn wǒ men yì qǐ qù', 'venir avec nous'),
              ('喜欢这个礼物', 'xǐ huan zhè ge lǐ wù', 'aimer ce cadeau'), ('记得我', 'jì de wǒ', 'se souvenir de moi'), ('生气', 'shēng qì', 'se fâcher')),
   'r': liste(('可能吧', 'kě néng ba', 'peut-être, oui'), ('有可能', 'yǒu kě néng', 'c’est possible'), ('很可能', 'hěn kě néng', 'sans doute'),
              ('不太可能吧', 'bú tài kě néng ba', 'ça m’étonnerait'))},
  [], ['q', 'v', 'r'], reg='oral'))
# 12. nourriture : … 可能 + adjectif，…
gabarits.append(gab([S('n'), T('可能', 'kě néng'), S('a'), P('，'), S('b'), P('。')], '… est peut-être … : ….',
  {'n': col(('这家饭馆', 'zhè jiā fàn guǎn', 'ce restaurant'), ('这个菜', 'zhè ge cài', 'ce plat'), ('这个面包', 'zhè ge miàn bāo', 'ce pain'),
            ('这杯咖啡', 'zhè bēi kā fēi', 'ce café'), ('这杯牛奶', 'zhè bēi niú nǎi', 'ce verre de lait'), ('那家饭馆', 'nà jiā fàn guǎn', 'ce restaurant-là'),
            ('这些水果', 'zhè xiē shuǐ guǒ', 'ces fruits'), ('这个饭馆', 'zhè ge fàn guǎn', 'ce restaurant'), ('这些饺子', 'zhè xiē jiǎo zi', 'ces raviolis'),
            ('这碗米饭', 'zhè wǎn mǐ fàn', 'ce bol de riz'), ('这些菜', 'zhè xiē cài', 'ces provisions'), ('这家商店', 'zhè jiā shāng diàn', 'ce magasin')),
   'a': col(('很贵', 'hěn guì', 'très cher'), ('不太好吃', 'bú tài hǎo chī', 'pas très bon'), ('坏了', 'huài le', 'abîmé'),
            ('太热了', 'tài rè le', 'trop chaud'), ('坏了', 'huài le', 'tourné'), ('人很多', 'rén hěn duō', 'bondé'),
            ('不便宜', 'bù pián yi', 'pas bon marché'), ('今天不开门', 'jīn tiān bù kāi mén', 'fermé aujourd’hui'), ('不够', 'bú gòu', 'pas assez'),
            ('太多了', 'tài duō le', 'trop copieux'), ('不够四个人吃', 'bú gòu sì ge rén chī', 'pas assez pour quatre'), ('没有牛奶了', 'méi yǒu niú nǎi le', 'en rupture de lait')),
   'b': col(('我们在家吃吧', 'wǒ men zài jiā chī ba', 'mangeons à la maison'), ('我们点别的吧', 'wǒ men diǎn bié de ba', 'commandons autre chose'), ('别吃了', 'bié chī le', 'ne le mange pas'),
            ('你等一下再喝', 'nǐ děng yí xià zài hē', 'attends un peu pour le boire'), ('别喝了', 'bié hē le', 'ne le bois pas'), ('我们早点儿去', 'wǒ men zǎo diǎnr qù', 'allons-y tôt'),
            ('我们少买一点儿', 'wǒ men shǎo mǎi yì diǎnr', 'achetons-en moins'), ('我们先打个电话问问', 'wǒ men xiān dǎ ge diàn huà wèn wen', 'appelons d’abord pour demander'), ('我们再做一点儿吧', 'wǒ men zài zuò yì diǎnr ba', 'faisons-en encore un peu'),
            ('我吃不完', 'wǒ chī bu wán', 'je ne pourrai pas le finir'), ('再买一点儿吧', 'zài mǎi yì diǎnr ba', 'achetons-en encore un peu'), ('我们去别的地方买吧', 'wǒ men qù bié de dì fang mǎi ba', 'allons en acheter ailleurs'))},
  [['n', 'a', 'b']], []))

# ---------------------------------------------------------------------
# Transformations, 改错, réemplois
# ---------------------------------------------------------------------
def TR(consigne, de, vers, fr, reg=None):
    d = {'consigne': consigne, 'de': EX(*de), 'vers': {'seg': seg(*vers), 'fr': fr}}
    if reg:
        d['reg'] = reg
    return d

transfo = [
  TR('Ajoutez « peut-être »', ('他在家。', 'tā zài jiā', 'Il est chez lui.'),
     [('他', 'tā'), KN, ('在家', 'zài jiā'), '。'], 'Il est peut-être chez lui.'),
  TR('Dites « peut-être pas »', ('他明天来。', 'tā míng tiān lái', 'Il vient demain.'),
     [('他', 'tā'), ('明天', 'míng tiān'), KN, ('不来', 'bù lái'), '。'], 'Il ne viendra peut-être pas demain.'),
  TR('Mettez 可能 en tête de phrase', ('他可能不知道。', 'tā kě néng bù zhī dào', 'Il ne sait peut-être pas.'),
     [KN, ('他', 'tā'), ('不知道', 'bù zhī dào'), '。'], 'Peut-être qu’il ne sait pas.'),
  TR('Dites que c’est peut-être son téléphone', ('这是他的手机。', 'zhè shì tā de shǒu jī', 'C’est son téléphone.'),
     [('这', 'zhè'), KN, ('是', 'shì'), ('他的手机', 'tā de shǒu jī'), '。'], 'C’est peut-être son téléphone.'),
  TR('Dites que c’est probable, avec 很', ('明天下雨。', 'míng tiān xià yǔ', 'Il pleut demain.'),
     [('明天', 'míng tiān'), ('很', 'hěn'), KN, ('下雨', 'xià yǔ'), '。'], 'Il va sans doute pleuvoir demain.'),
  TR('Dites que c’est impossible', ('他知道。', 'tā zhī dào', 'Il le sait.'),
     [('他', 'tā'), ('不可能', 'bù kě néng'), ('知道', 'zhī dào'), '。'], 'Il ne peut pas le savoir.'),
  TR('Faites une supposition : il est peut-être déjà parti', ('他走了。', 'tā zǒu le', 'Il est parti.'),
     [('他', 'tā'), KN, ('已经', 'yǐ jīng'), ('走', 'zǒu'), ('了', 'le'), '。'], 'Il est peut-être déjà parti.'),
  TR('Annoncez un changement de programme', ('她不来。', 'tā bù lái', 'Elle ne vient pas.'),
     [('她', 'tā'), KN, ('不来了', 'bù lái le'), '。'], 'Finalement, elle ne viendra peut-être pas.'),
  TR('Répondez comme à l’oral, sans vous engager', ('他会来吗？', 'tā huì lái ma', 'Il va venir ?'),
     [KN, ('吧', 'ba'), '。'], 'Peut-être, oui.', reg='oral'),
]

def FX(toks, bad, bon, why):
    s = seg(*toks)
    assert s[bad]['p']
    return {'seg': s, 'bad': bad, 'bon': bon, 'why': why}

fixes = [
  FX([('他', 'tā'), ('在家', 'zài jiā'), ('可能', 'kě néng'), '。'], 2, '他可能在家。',
     '可能 se place devant le verbe, jamais en fin de phrase : 他可能在家.'),
  FX([('明天', 'míng tiān'), ('可以', 'kě yǐ'), ('下雨', 'xià yǔ'), '。'], 1, '明天可能下雨。',
     'Une probabilité : 可能. 可以 dit une permission.'),
  FX([('这', 'zhè'), ('可能', 'kě néng'), ('他的手机', 'tā de shǒu jī'), '。'], 1, '这可能是他的手机。',
     'Devant un nom, 可能 appelle 是 : 可能是.'),
  FX([('她', 'tā'), ('可以', 'kě yǐ'), ('生病了', 'shēng bìng le'), '。'], 1, '她可能生病了。',
     '« Peut-être » se dit 可能, jamais 可以.'),
  FX([('他', 'tā'), ('可能', 'kě néng'), ('来不', 'lái bu'), '。'], 2, '他可能不来。',
     'La négation 不 se place devant le verbe : 可能不来.'),
  FX([('他', 'tā'), ('可能', 'kě néng'), ('已经', 'yǐ jīng'), ('走', 'zǒu'), '。'], 3, '他可能已经走了。',
     '已经 appelle 了 en fin de phrase : 已经走了.'),
  FX([('可能', 'kě néng'), ('下雨明天', 'xià yǔ míng tiān'), '。'], 1, '明天可能下雨。',
     'Le moment se place en tête, avant 可能 et le verbe.'),
  FX([('这是', 'zhè shì'), ('可能', 'kě néng'), ('他的', 'tā de'), '。'], 0, '这可能是他的。',
     '可能 passe devant 是 : 这可能是他的.'),
]

reemploi = [
  {'q': 'Un ami vous demande si vous venez dîner samedi. Vous hésitez : répondez avec 可能.',
   'verif': [{'type': 'contient', 'v': '可能', 'msg': 'Le doute : 可能 devant le verbe.'}],
   'modeles': [EX('我星期六可能去。', 'wǒ xīng qī liù kě néng qù', 'J’irai peut-être samedi.'),
               EX('我可能去，也可能不去。', 'wǒ kě néng qù, yě kě néng bú qù', 'J’irai peut-être, ou peut-être pas.')],
   'criteres': ['可能 après le sujet, devant le verbe', '不 après 可能 pour « peut-être pas »']},
  {'q': 'Votre collègue ne répond pas au téléphone. Faites une supposition sur ce qui s’est passé.',
   'verif': [{'type': 'contient', 'v': '可能', 'msg': 'La supposition : 可能.'},
             {'type': 'contient', 'v': '了', 'msg': 'Une chose qui a déjà eu lieu : 了 en fin de phrase.'}],
   'modeles': [EX('他可能已经下班了。', 'tā kě néng yǐ jīng xià bān le', 'Il a peut-être déjà fini sa journée.'),
               EX('他没接电话，可能已经回家了。', 'tā méi jiē diàn huà, kě néng yǐ jīng huí jiā le', 'Il ne répond pas, il est peut-être déjà rentré.')],
   'criteres': ['可能 devant le verbe', '已经⋯了 pour ce qui est déjà fait']},
  {'q': 'On vous dit qu’un ami est parti en voyage, mais vous l’avez vu ce matin. Dites que c’est impossible.',
   'verif': [{'type': 'contient', 'v': '不可能', 'msg': 'L’impossible : 不可能.'}],
   'modeles': [EX('不可能！我今天早上还看见他了。', 'bù kě néng! wǒ jīn tiān zǎo shang hái kàn jiàn tā le', 'Impossible ! Je l’ai encore vu ce matin.', reg='oral'),
               EX('他不可能走了，今天早上他还在公司。', 'tā bù kě néng zǒu le, jīn tiān zǎo shang tā hái zài gōng sī', 'Il ne peut pas être parti : ce matin, il était encore au bureau.')],
   'criteres': ['不 devant 可能', 'La raison juste après']},
  {'q': 'Dites, avec 很可能, le temps qu’il fera sans doute demain.',
   'verif': [{'type': 'contient', 'v': '很可能', 'msg': 'Une forte probabilité : 很可能.'},
             {'type': 'contient', 'v': '明天', 'msg': 'Le moment : 明天, en tête.'}],
   'modeles': [EX('明天很可能下雨。', 'míng tiān hěn kě néng xià yǔ', 'Il va sans doute pleuvoir demain.'),
               EX('明天很可能很冷，多穿点儿衣服。', 'míng tiān hěn kě néng hěn lěng, duō chuān diǎnr yī fu', 'Demain, il fera sans doute très froid : couvrez-vous bien.')],
   'criteres': ['明天 en tête', '很可能 devant le verbe ou l’adjectif']},
]

fiche = {
  'id': 'g213', 'hsk': 2, 'fam': 'verbe', 'th': ['avis', 'quotidien'],
  'title': 'Ce qui est possible : 可能, 很可能, 不可能',
  'resume': 'Dire qu’une chose est probable sans en être sûr : 可能 devant le verbe (他可能不来) ou en tête de phrase (可能他不知道), 可能是 devant un nom. Doser : 很可能, 有可能, 不太可能 ; exclure : 不可能. Deviner ce qui a changé : 他可能已经走了, 他可能不来了. « Peut-être » se dit 可能, jamais 可以 (permission) ni 能 (ce qui est faisable).',
  'hsk3': [],
  'equiv': equiv,
  'steps': steps, 'tableau': tableau, 'piege': piege,
  'voir': ['g203', 'g204', 'g303', 'g333', 'g407'],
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
# Garde-fous : jamais 可以 ni 能 pour une probabilité dans les gabarits ; 可能 jamais après le verbe
# en fin de phrase ; 也许 et 一定 en renvoi seulement (aucun gabarit).
for g in gabarits:
    for s in tirages(g, None):
        h = hz(s)
        assert '可以' not in h and '也许' not in h and '一定' not in h, h
        assert not re.search('可能[。？！]', h) or re.search('(不可能|怎么可能|有可能|很可能|可能吧)', h), h
err = controles(fiche)
assert not err, '\n'.join(err)

if __name__ == '__main__':
    tot = sum(combos(g) for g in gabarits)
    print('g213 — %d écrans, %d gabarits, %d phrases engendrées' % (len(steps), len(gabarits), tot))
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
