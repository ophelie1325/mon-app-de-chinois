# -*- coding: utf-8 -*-
"""g409 — Situer son propos (HSK 4).
对于 (et quand seul 对 convient : une personne en face) ; 作为 ; 随着 ;
在⋯方面 ; 拿⋯来说 ; 就是说, 也就是说, 这就是说, 那就是说⋯？ ;
与 et 自 en reconnaissance.
Rappels d’une ligne : 对 envers, 对⋯来说 (g328), 在⋯上 (g333),
与⋯相比 (g405), 越来越 (g209), 不如 (g405).
Renvois : g328, g333, g405.
Usage : python3 outils/fiches/g409.py [--banque] [--tout] [--poser]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gram_lib import *

# ---------------------------------------------------------------------
# Écrans
# ---------------------------------------------------------------------
steps = [
  ecran('对于 : quant à, en ce qui concerne', [
    '<b>对于</b> annonce le sujet dont on va parler : « quant à », « en ce qui concerne ». Il ouvre souvent la phrase, suivi d’une virgule : <b>对于</b>这个问题，我们还要再讨论 — <i>cette question, nous devons encore en discuter</i>.',
    'Il peut aussi suivre le sujet, juste avant le verbe : 我<b>对于</b>这件事没有意见 — <i>je n’ai rien contre cette affaire</i>.',
    '对于 est le cousin soigné de 对. Partout où vous dites 对于, vous pouvez dire 对 : 对这个问题，我们还要再讨论. En conversation, 对 est le plus fréquent.',
    'Le français garde volontiers son sujet pour la fin : « il est exigeant sur la nourriture ». Le chinois l’annonce d’abord : <b>对于</b>吃，他要求很高.'],
    [EX('对于这个问题，我们还要再讨论。', 'duì yú zhè ge wèn tí, wǒ men hái yào zài tǎo lùn', 'Cette question, nous devons encore en discuter.'),
     EX('我对于这件事没有意见。', 'wǒ duì yú zhè jiàn shì méi yǒu yì jiàn', 'Je n’ai rien contre cette affaire.'),
     EX('对于吃，他要求很高。', 'duì yú chī, tā yāo qiú hěn gāo', 'Sur la nourriture, il est très exigeant.')],
    {'q': '« Cette question, nous devons encore en discuter » :', 'a': ['对于这个问题，我们还要再讨论。', '这个问题对于，我们还要再讨论。'], 'ok': 0,
     'why': '对于 se place devant le sujet dont on parle, comme une préposition.'}),

  ecran('对, et jamais 对于, pour une personne en face', [
    'L’inverse ne marche pas. Quand 对 veut dire « envers », « avec » quelqu’un — une attitude —, 对于 est impossible : 他<b>对</b>我很好 — <i>il est gentil avec moi</i>. Jamais 他对于我很好.',
    'Même chose quand une action vise quelqu’un : 她<b>对</b>我笑了 — <i>elle m’a souri</i>. 对 dit vers qui l’on se tourne ; 对于 ne le peut pas.',
    'Retenez la règle simple : une personne en face, 对 ; un sujet dont on parle, 对 ou 对于. 老师<b>对</b>学生很严格, mais <b>对于</b>这个计划，大家的看法不一样.',
    'Le français dit « avec » ou « envers » : « il est sévère avec ses enfants ». Le chinois dit 对 : 他<b>对</b>孩子很严格. Et 对⋯来说 (fiche 328) donne un point de vue : c’est encore autre chose.'],
    [EX('他对我很好。', 'tā duì wǒ hěn hǎo', 'Il est gentil avec moi.'),
     EX('她对我笑了。', 'tā duì wǒ xiào le', 'Elle m’a souri.'),
     EX('对于这个计划，大家的看法不一样。', 'duì yú zhè ge jì huà, dà jiā de kàn fǎ bù yí yàng', 'Sur ce projet, les avis divergent.')],
    {'q': '« Il est gentil avec moi » :', 'a': ['他对我很好。', '他对于我很好。'], 'ok': 0,
     'why': 'Une attitude envers une personne se dit avec 对, jamais avec 对于.'}),

  ecran('作为 : en tant que', [
    '<b>作为</b> veut dire « en tant que » : il dit à quel titre on parle ou on agit. <b>作为</b>老师，我应该关心每一个学生 — <i>en tant que professeur, je dois m’occuper de chaque élève</i>.',
    'Le groupe avec 作为 se place en tête, et le sujet qui suit désigne la même personne : <b>作为</b>朋友，我得告诉你 — <i>en ami, je dois te le dire</i>.',
    'Pour une situation, on ajoute souvent 一个 : <b>作为</b>一个外国人，我觉得这儿的生活很方便 — <i>en tant qu’étranger, je trouve la vie ici très pratique</i>.',
    'Attention au « comme » français. Pour un rôle, c’est 作为 ; pour une ressemblance, c’est 像 : 他说话<b>像</b>老师一样 — <i>il parle comme un professeur</i>.'],
    [EX('作为老师，我应该关心每一个学生。', 'zuò wéi lǎo shī, wǒ yīng gāi guān xīn měi yí ge xué sheng', 'En tant que professeur, je dois m’occuper de chaque élève.'),
     EX('作为朋友，我得告诉你。', 'zuò wéi péng you, wǒ děi gào su nǐ', 'En ami, je dois te le dire.', reg='oral'),
     EX('作为一个外国人，我觉得这儿的生活很方便。', 'zuò wéi yí ge wài guó rén, wǒ jué de zhèr de shēng huó hěn fāng biàn', 'En tant qu’étranger, je trouve la vie ici très pratique.')],
    {'q': '« En tant que professeur, je dois m’occuper de chaque élève » :', 'a': ['作为老师，我应该关心每一个学生。', '像老师，我应该关心每一个学生。'], 'ok': 0,
     'why': 'Un rôle se dit avec 作为 ; 像 dit une ressemblance.'}),

  ecran('随着 : à mesure que', [
    '<b>随着</b> lie deux changements : quand l’un avance, l’autre suit. 随着 introduit le premier, la phrase principale dit le second : <b>随着</b>天气变冷，吃火锅的人越来越多了 — <i>à mesure qu’il fait froid, on mange de plus en plus de fondue chinoise</i>.',
    'Après 随着 vient souvent un nom, relié par 的 : <b>随着</b>年龄的增长 — <i>avec l’âge</i>. 随着年龄的增长，他的身体不如以前了.',
    'La seconde partie dit le résultat, souvent avec 越来越 ou 了 : <b>随着</b>经济的发展，人们的生活越来越好了. Une virgule sépare les deux temps.',
    'Le français dit « avec » : « avec le temps, on oublie ». Ce n’est ni 跟 ni 和, qui relient deux noms : <b>随着</b>时间的过去，我们慢慢忘了这件事.'],
    [EX('随着天气变冷，吃火锅的人越来越多了。', 'suí zhe tiān qì biàn lěng, chī huǒ guō de rén yuè lái yuè duō le', 'À mesure qu’il fait froid, on mange de plus en plus de fondue chinoise.'),
     EX('随着年龄的增长，他的身体不如以前了。', 'suí zhe nián líng de zēng zhǎng, tā de shēn tǐ bù rú yǐ qián le', 'Avec l’âge, sa santé n’est plus ce qu’elle était.'),
     EX('随着时间的过去，我们慢慢忘了这件事。', 'suí zhe shí jiān de guò qù, wǒ men màn màn wàng le zhè jiàn shì', 'Avec le temps, nous avons peu à peu oublié cette affaire.')],
    {'q': '« Avec le temps, nous avons peu à peu oublié cette affaire » :', 'a': ['随着时间的过去，我们慢慢忘了这件事。', '跟时间的过去，我们慢慢忘了这件事。'], 'ok': 0,
     'why': '« Avec », quand une chose change au rythme d’une autre, se dit 随着.'}),

  ecran('在⋯方面 : sur le plan de', [
    'Vous connaissez 在⋯上 (fiche 333) : 在学习上. <b>在⋯方面</b> fait le même travail, en insistant sur le domaine : <b>在</b>工作<b>方面</b>，他很有经验 — <i>sur le plan professionnel, il a beaucoup d’expérience</i>.',
    'Le groupe peut suivre le sujet : 我<b>在</b>这<b>方面</b>没有经验 — <i>je n’ai pas d’expérience dans ce domaine</i>. Notez 这方面, sans classificateur.',
    'Pour la nourriture, on dit 吃的方面 : <b>在</b>吃的<b>方面</b>，他很注意. En conversation, 在 tombe souvent : 工作方面还行 — <i>côté travail, ça va</i>.',
    'Le français place volontiers le domaine en fin de phrase : « il a de l’expérience dans ce domaine ». En chinois, il passe toujours avant le verbe : 他<b>在</b>这<b>方面</b>很有经验.'],
    [EX('在工作方面，他很有经验。', 'zài gōng zuò fāng miàn, tā hěn yǒu jīng yàn', 'Sur le plan professionnel, il a beaucoup d’expérience.'),
     EX('我在这方面没有经验。', 'wǒ zài zhè fāng miàn méi yǒu jīng yàn', 'Je n’ai pas d’expérience dans ce domaine.'),
     EX('在吃的方面，他很注意。', 'zài chī de fāng miàn, tā hěn zhù yì', 'Côté alimentation, il fait très attention.'),
     EX('工作方面还行。', 'gōng zuò fāng miàn hái xíng', 'Côté travail, ça va.', reg='oral')],
    {'q': '« Il a beaucoup d’expérience dans ce domaine » :', 'a': ['他在这方面很有经验。', '他很有经验在这方面。'], 'ok': 0,
     'why': 'Le domaine passe avant le verbe, jamais en fin de phrase.'}),

  ecran('拿⋯来说 : prenons l’exemple de', [
    '<b>拿⋯来说</b> introduit un exemple, après une idée générale : 现在的东西越来越贵了，<b>拿</b>水果<b>来说</b>，一斤苹果要十块钱 — <i>tout devient cher : prenez les fruits, une livre de pommes coûte dix yuans</i>.',
    'Ici, 拿 ne veut plus dire « prendre » en main : il présente le cas choisi. L’exemple se glisse entre 拿 et 来说 : <b>拿</b>四川菜<b>来说</b>，特别辣.',
    'Ne le confondez pas avec 对⋯来说 (fiche 328). 对我来说 donne <i>mon</i> point de vue ; <b>拿</b>我<b>来说</b> fait de moi un exemple : 学中文不一定很难，<b>拿</b>我<b>来说</b>，我学了一年就能聊天了.',
    'Le français dit « prenons… », « par exemple, moi… ». En conversation, le chinois ajoute souvent 吧 : <b>拿</b>我<b>来说吧</b>，我从来不吃早饭.'],
    [EX('现在的东西越来越贵了，拿水果来说，一斤苹果要十块钱。', 'xiàn zài de dōng xi yuè lái yuè guì le, ná shuǐ guǒ lái shuō, yì jīn píng guǒ yào shí kuài qián', 'Tout devient cher : prenez les fruits, une livre de pommes coûte dix yuans.'),
     EX('学中文不一定很难，拿我来说，我学了一年就能聊天了。', 'xué zhōng wén bù yí dìng hěn nán, ná wǒ lái shuō, wǒ xué le yì nián jiù néng liáo tiān le', 'Le chinois n’est pas forcément difficile : moi, par exemple, au bout d’un an je pouvais bavarder.'),
     EX('很多人不吃早饭，拿我来说吧，我从来不吃。', 'hěn duō rén bù chī zǎo fàn, ná wǒ lái shuō ba, wǒ cóng lái bù chī', 'Beaucoup de gens ne prennent pas de petit déjeuner : moi, par exemple, jamais.', reg='oral')],
    {'q': 'Vous vous donnez en exemple :', 'a': ['拿我来说，我学了一年就能聊天了。', '对我来说，我学了一年就能聊天了。'], 'ok': 0,
     'why': '拿⋯来说 donne un exemple ; 对⋯来说 donne un point de vue.'}),

  ecran('就是说 : c’est-à-dire', [
    '<b>就是说</b> reformule ce qui précède : « c’est-à-dire », « autrement dit ». 他下个月去中国工作，<b>就是说</b>，我们要找新同事了 — <i>il part travailler en Chine le mois prochain : il nous faut donc un nouveau collègue</i>.',
    '<b>也就是说</b> est la forme la plus courante ; elle tire la conséquence de ce qu’on vient de dire : 明天是星期六，<b>也就是说</b>，我们不用上班.',
    '<b>这就是说</b> reprend ce qui précède sur un ton plus posé, souvent en début de phrase : <b>这就是说</b>，我们得早点儿出发.',
    'En français, « c’est-à-dire » se glisse parfois sans pause. En chinois, la reformulation est encadrée de deux virgules : ⋯，<b>也就是说</b>，⋯'],
    [EX('他下个月去中国工作，就是说，我们要找新同事了。', 'tā xià ge yuè qù zhōng guó gōng zuò, jiù shì shuō, wǒ men yào zhǎo xīn tóng shì le', 'Il part travailler en Chine le mois prochain : il nous faut donc un nouveau collègue.'),
     EX('明天是星期六，也就是说，我们不用上班。', 'míng tiān shì xīng qī liù, yě jiù shì shuō, wǒ men bú yòng shàng bān', 'Demain, c’est samedi : autrement dit, nous ne travaillons pas.'),
     EX('这就是说，我们得早点儿出发。', 'zhè jiù shì shuō, wǒ men děi zǎo diǎnr chū fā', 'Cela veut dire que nous devons partir un peu plus tôt.')],
    {'q': '« Demain, c’est samedi : autrement dit, nous ne travaillons pas » :', 'a': ['明天是星期六，也就是说，我们不用上班。', '明天是星期六，拿星期六来说，我们不用上班。'], 'ok': 0,
     'why': 'Pour reformuler, c’est 也就是说 ; 拿⋯来说 donne un exemple.'}),

  ecran('À lire : 与 et 自', [
    '<b>与</b> est le 和 ou le 跟 de l’écrit : « et », « avec ». Vous le lirez dans les titres : 《战争<b>与</b>和平》, <i>Guerre et Paix</i>. Vous connaissez déjà 与⋯相比 (fiche 405).',
    'Vous le lirez aussi dans 与⋯无关, « sans rapport avec » : 这件事<b>与</b>他无关 — <i>cette affaire ne le concerne pas</i>. À l’oral, on dit 这件事跟他没关系.',
    '<b>自</b> est le 从 de l’écrit : « depuis », « à partir de ». Sur une affiche : 本店<b>自</b>明天起休息三天. À l’oral : 我们从明天开始休息三天.',
    '自 vit encore dans 来<b>自</b>, « venir de », un peu soigné : 他来<b>自</b>法国. En conversation, on dit plutôt 他是从法国来的, ou simplement 他是法国人.'],
    [EX('这件事与他无关。', 'zhè jiàn shì yǔ tā wú guān', 'Cette affaire ne le concerne pas.', note='À l’oral : 这件事跟他没关系.'),
     EX('本店自明天起休息三天。', 'běn diàn zì míng tiān qǐ xiū xi sān tiān', 'Le magasin sera fermé trois jours à partir de demain.', note='À l’oral : 我们从明天开始休息三天.'),
     EX('他来自法国。', 'tā lái zì fǎ guó', 'Il vient de France.', note='À l’oral : 他是从法国来的.')],
    {'q': '« Cette affaire ne le concerne pas », en conversation :', 'a': ['这件事跟他没关系。', '这件事与他无关。'], 'ok': 0,
     'why': '与⋯无关 se lit ; à l’oral, on dit 跟⋯没关系.'}),

  ecran('À l’oral — 对这件事, 作为朋友, 拿我来说吧, 那就是说', [
    'Pour demander un avis, 对 suffit : <b>对</b>这件事，你怎么看？ — <i>et toi, qu’est-ce que tu en penses ?</i>',
    'Pour parler franchement à un proche : <b>作为</b>朋友，我得跟你说实话 — <i>en ami, je dois te dire la vérité</i>.',
    'Pour appuyer une idée sur votre propre cas : <b>拿我来说吧</b>，我每天都自己做饭 — <i>moi, par exemple, je cuisine tous les jours</i>.',
    'Pour vérifier que vous avez compris, la question commence par <b>那就是说</b> : 那就是说，你今天不来了？ — <i>ça veut dire que tu ne viens pas aujourd’hui ?</i>'],
    [EX('对这件事，你怎么看？', 'duì zhè jiàn shì, nǐ zěn me kàn', 'Et toi, qu’est-ce que tu en penses ?', reg='oral'),
     EX('作为朋友，我得跟你说实话。', 'zuò wéi péng you, wǒ děi gēn nǐ shuō shí huà', 'En ami, je dois te dire la vérité.', reg='oral'),
     EX('拿我来说吧，我每天都自己做饭。', 'ná wǒ lái shuō ba, wǒ měi tiān dōu zì jǐ zuò fàn', 'Moi, par exemple, je cuisine tous les jours.', reg='oral'),
     EX('那就是说，你今天不来了？', 'nà jiù shì shuō, nǐ jīn tiān bù lái le', 'Ça veut dire que tu ne viens pas aujourd’hui ?', reg='oral')],
    {'q': 'Votre ami annonce qu’il a un rendez-vous ce soir. Vous vérifiez que vous avez compris :', 'a': ['那就是说，你今天晚上不来了？', '拿你来说，你今天晚上不来了？'], 'ok': 0,
     'why': '那就是说 tire la conséquence et demande confirmation ; 拿⋯来说 donne un exemple.'},
    reg='oral'),
]

# ---------------------------------------------------------------------
# Tableau, piège
# ---------------------------------------------------------------------
tableau = {'cols': ['Construction', 'Exemple', 'Ce qu’elle fait'], 'rows': [
  ['对于 + sujet，phrase', '对于这个问题，我们还要再讨论', 'Quant à, en ce qui concerne'],
  ['sujet + 对于 + sujet + verbe', '我对于这件事没有意见', 'La même, après le sujet'],
  ['对 + sujet，phrase', '对这件事，你怎么看？', 'La même, en conversation'],
  ['personne + 对 + personne + attitude', '他对我很好', 'Envers quelqu’un : jamais 对于'],
  ['personne + 对 + personne + verbe', '她对我笑了', 'L’action visée : jamais 对于'],
  ['对⋯来说 (fiche 328)', '对我来说，这本书太难了', 'Le point de vue'],
  ['作为 + rôle，sujet + verbe', '作为老师，我应该关心每一个学生', 'En tant que'],
  ['作为一个 + nom', '作为一个外国人，我觉得这儿的生活很方便', 'Ma situation'],
  ['像⋯一样', '他说话像老师一样', '« Comme » de ressemblance'],
  ['随着 + changement，résultat', '随着天气变冷，吃火锅的人越来越多了', 'À mesure que'],
  ['随着 + nom + 的 + 增长 / 发展', '随着年龄的增长，他的身体不如以前了', 'Avec (l’âge, le temps…)'],
  ['在 + domaine + 方面，phrase', '在工作方面，他很有经验', 'Sur le plan de'],
  ['sujet + 在这方面 + verbe', '我在这方面没有经验', 'Dans ce domaine'],
  ['在 + domaine + 上 (fiche 333)', '在学习上，他很努力', 'La même idée'],
  ['domaine + 方面 (oral)', '工作方面还行', 'Sans 在, en conversation'],
  ['idée générale，拿 + exemple + 来说，⋯', '现在的东西越来越贵了，拿水果来说⋯', 'Prenons l’exemple de'],
  ['拿我来说吧', '拿我来说吧，我从来不吃早饭', 'Moi, par exemple (oral)'],
  ['phrase，就是说，reformulation', '他下个月去中国工作，就是说⋯', 'C’est-à-dire'],
  ['phrase，也就是说，conséquence', '明天是星期六，也就是说，我们不用上班', 'Autrement dit'],
  ['这就是说，⋯', '这就是说，我们得早点儿出发', 'Cela veut dire (posé)'],
  ['那就是说，⋯？', '那就是说，你今天不来了？', 'Vérifier qu’on a compris'],
  ['与 (écrit)', '这件事与他无关', '和, 跟 ; à l’oral, 跟他没关系'],
  ['自⋯起 (écrit)', '本店自明天起休息三天', 'À partir de ; à l’oral, 从⋯开始'],
  ['来自 + lieu', '他来自法国', 'Venir de ; à l’oral, 是从⋯来的'],
]}

piege = {
  'bad': {'hz': '他对于我很好。', 'py': 'tā duì yú wǒ hěn hǎo'},
  'good': {'hz': '他对我很好。', 'py': 'tā duì wǒ hěn hǎo'},
  'why': 'En français, « à l’égard de » sert aussi bien pour une personne que pour un sujet : « il est gentil à mon égard », « mon avis à l’égard de ce projet ». En chinois, 对于 ne présente qu’un sujet dont on parle : 对于这个计划. Quand une personne est en face — une attitude envers elle, une action qui la vise —, seul 对 convient : 他对我很好, 她对我笑了. Dans le doute, dites 对 : il marche partout.'}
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
  B([('对于', 'duì yú'), ('这个问题', 'zhè ge wèn tí'), '，', ('我们', 'wǒ men'), ('还要', 'hái yào'), ('再讨论', 'zài tǎo lùn'), '。'], 0, 'Cette question, nous devons encore en discuter.'),
  B([('我', 'wǒ'), ('对于', 'duì yú'), ('这件事', 'zhè jiàn shì'), ('没有意见', 'méi yǒu yì jiàn'), '。'], 1, 'Je n’ai rien contre cette affaire.'),
  B([('对于', 'duì yú'), ('孩子的教育', 'hái zi de jiào yù'), '，', ('父母的看法', 'fù mǔ de kàn fǎ'), ('常常', 'cháng cháng'), ('不一样', 'bù yí yàng'), '。'], 0, 'Sur l’éducation des enfants, les parents ont souvent des avis différents.'),
  B([('他', 'tā'), ('对', 'duì'), ('我', 'wǒ'), ('很好', 'hěn hǎo'), '。'], 1, 'Il est gentil avec moi.'),
  B([('她', 'tā'), ('对', 'duì'), ('我', 'wǒ'), ('笑了', 'xiào le'), '。'], 1, 'Elle m’a souri.'),
  B([('作为', 'zuò wéi'), ('老师', 'lǎo shī'), '，', ('我', 'wǒ'), ('应该', 'yīng gāi'), ('关心', 'guān xīn'), ('每一个学生', 'měi yí ge xué sheng'), '。'], 0, 'En tant que professeur, je dois m’occuper de chaque élève.'),
  B([('作为', 'zuò wéi'), ('朋友', 'péng you'), '，', ('我', 'wǒ'), ('得', 'děi'), ('告诉你', 'gào su nǐ'), '。'], 0, 'En ami, je dois te le dire.', reg='oral'),
  B([('作为', 'zuò wéi'), ('一个外国人', 'yí ge wài guó rén'), '，', ('我觉得', 'wǒ jué de'), ('这儿的生活', 'zhèr de shēng huó'), ('很方便', 'hěn fāng biàn'), '。'], 0, 'En tant qu’étranger, je trouve la vie ici très pratique.'),
  B([('随着', 'suí zhe'), ('经济的发展', 'jīng jì de fā zhǎn'), '，', ('人们的生活', 'rén men de shēng huó'), ('越来越好了', 'yuè lái yuè hǎo le'), '。'], 0, 'Avec le développement de l’économie, les gens vivent de mieux en mieux.'),
  B([('随着', 'suí zhe'), ('时间的过去', 'shí jiān de guò qù'), '，', ('我们', 'wǒ men'), ('慢慢', 'màn màn'), ('忘了这件事', 'wàng le zhè jiàn shì'), '。'], 0, 'Avec le temps, nous avons peu à peu oublié cette affaire.'),
  B([('随着', 'suí zhe'), ('年龄的增长', 'nián líng de zēng zhǎng'), '，', ('他的身体', 'tā de shēn tǐ'), ('不如以前了', 'bù rú yǐ qián le'), '。'], 0, 'Avec l’âge, sa santé n’est plus ce qu’elle était.'),
  B([('在', 'zài'), ('工作', 'gōng zuò'), ('方面', 'fāng miàn'), '，', ('他', 'tā'), ('很有经验', 'hěn yǒu jīng yàn'), '。'], 2, 'Sur le plan professionnel, il a beaucoup d’expérience.'),
  B([('我', 'wǒ'), ('在', 'zài'), ('这', 'zhè'), ('方面', 'fāng miàn'), ('没有经验', 'méi yǒu jīng yàn'), '。'], 3, 'Je n’ai pas d’expérience dans ce domaine.'),
  B([('现在的东西', 'xiàn zài de dōng xi'), ('越来越贵了', 'yuè lái yuè guì le'), '，', ('拿', 'ná'), ('水果', 'shuǐ guǒ'), ('来说', 'lái shuō'), '，', ('一斤苹果', 'yì jīn píng guǒ'), ('要十块钱', 'yào shí kuài qián'), '。'], 3, 'Tout devient cher : prenez les fruits, une livre de pommes coûte dix yuans.'),
  B([('拿', 'ná'), ('我', 'wǒ'), ('来说吧', 'lái shuō ba'), '，', ('我', 'wǒ'), ('从来', 'cóng lái'), ('不吃早饭', 'bù chī zǎo fàn'), '。'], 0, 'Moi, par exemple, je ne prends jamais de petit déjeuner.', reg='oral'),
  B([('他', 'tā'), ('下个月', 'xià ge yuè'), ('去中国工作', 'qù zhōng guó gōng zuò'), '，', ('就是说', 'jiù shì shuō'), '，', ('我们', 'wǒ men'), ('要找新同事了', 'yào zhǎo xīn tóng shì le'), '。'], 4, 'Il part travailler en Chine le mois prochain : il nous faut donc un nouveau collègue.'),
  B([('明天', 'míng tiān'), ('是星期六', 'shì xīng qī liù'), '，', ('也就是说', 'yě jiù shì shuō'), '，', ('我们', 'wǒ men'), ('不用上班', 'bú yòng shàng bān'), '。'], 3, 'Demain, c’est samedi : autrement dit, nous ne travaillons pas.'),
  B([('那', 'nà'), ('就是说', 'jiù shì shuō'), '，', ('你', 'nǐ'), ('今天', 'jīn tiān'), ('不来了', 'bù lái le'), '？'], 1, 'Ça veut dire que tu ne viens pas aujourd’hui ?', reg='oral'),
]
leurres = ['被', '比', '离', '往', '一边', '而是', '正在', '甚至', '尽管', '不管', '既然', '虽然']
equiv = [['对于', '对'], ['就是说', '也就是说', '这就是说']]

# ---------------------------------------------------------------------
# Gabarits
# ---------------------------------------------------------------------
gabarits = []

# 1. Écran 1 — 对于 / 对 + sujet，commentaire
gabarits.append(gab(
  [S('q'), S('t'), P('，'), S('c'), P('。')],
  'Quant à …, ….',
  {'q': liste(('对于', 'duì yú', 'quant à'), ('对', 'duì', 'quant à')),
   't': col(('这个问题', 'zhè ge wèn tí', 'cette question'), ('这个计划', 'zhè ge jì huà', 'ce projet'), ('吃的', 'chī de', 'la nourriture'),
            ('孩子的教育', 'hái zi de jiào yù', 'l’éducation des enfants'), ('这件事', 'zhè jiàn shì', 'cette affaire'), ('你的建议', 'nǐ de jiàn yì', 'ta suggestion'),
            ('这次考试的成绩', 'zhè cì kǎo shì de chéng jì', 'les résultats de cet examen'), ('中国菜', 'zhōng guó cài', 'la cuisine chinoise'), ('这个决定', 'zhè ge jué dìng', 'cette décision'),
            ('公司的新规定', 'gōng sī de xīn guī dìng', 'le nouveau règlement de l’entreprise'), ('吃辣的', 'chī là de', 'manger épicé'), ('这家饭馆的菜', 'zhè jiā fàn guǎn de cài', 'la cuisine de ce restaurant')),
   'c': col(('我们还要再讨论', 'wǒ men hái yào zài tǎo lùn', 'nous devons encore en discuter'), ('大家的看法不一样', 'dà jiā de kàn fǎ bù yí yàng', 'les avis divergent'),
            ('他要求很高', 'tā yāo qiú hěn gāo', 'il est très exigeant'), ('父母都很关心', 'fù mǔ dōu hěn guān xīn', 'les parents s’en soucient beaucoup'),
            ('我没有意见', 'wǒ méi yǒu yì jiàn', 'je n’ai rien contre'), ('我们会认真考虑的', 'wǒ men huì rèn zhēn kǎo lǜ de', 'nous l’examinerons sérieusement'),
            ('我很满意', 'wǒ hěn mǎn yì', 'j’en suis très content'), ('我了解得不多', 'wǒ liǎo jiě de bù duō', 'je n’en sais pas grand-chose'),
            ('我们都很支持', 'wǒ men dōu hěn zhī chí', 'nous la soutenons tous'), ('很多人有意见', 'hěn duō rén yǒu yì jiàn', 'beaucoup de gens ne sont pas d’accord'),
            ('我还不太习惯', 'wǒ hái bú tài xí guàn', 'je n’y suis pas encore habitué'), ('大家的评价都很高', 'dà jiā de píng jià dōu hěn gāo', 'tout le monde en dit beaucoup de bien'))},
  [['t', 'c']], ['q']))

# 2. Écran 1 — sujet + 对于 / 对 + sujet + attitude
gabarits.append(gab(
  [S('s'), S('q'), S('t'), S('a'), P('。')],
  '…, sur …, ….',
  {'s': liste(('我', 'wǒ', 'je'), ('我同事', 'wǒ tóng shì', 'mon collègue'), ('他们', 'tā men', 'ils')),
   'q': liste(('对于', 'duì yú', 'quant à'), ('对', 'duì', 'quant à')),
   't': col(('中国历史', 'zhōng guó lì shǐ', 'l’histoire chinoise'), ('这件事', 'zhè jiàn shì', 'cette affaire'), ('这个结果', 'zhè ge jié guǒ', 'ce résultat'),
            ('新的工作', 'xīn de gōng zuò', 'le nouveau travail'), ('网上买东西', 'wǎng shàng mǎi dōng xi', 'les achats en ligne'), ('做饭', 'zuò fàn', 'la cuisine'),
            ('中国茶', 'zhōng guó chá', 'le thé chinois'), ('这个城市', 'zhè ge chéng shì', 'cette ville'), ('吃的', 'chī de', 'la nourriture'),
            ('这个问题', 'zhè ge wèn tí', 'cette question'), ('学中文', 'xué zhōng wén', 'l’apprentissage du chinois'), ('运动', 'yùn dòng', 'le sport')),
   'a': col(('很感兴趣', 'hěn gǎn xìng qù', 'est très intéressé'), ('没有意见', 'méi yǒu yì jiàn', 'n’a rien contre'), ('很满意', 'hěn mǎn yì', 'est très satisfait'),
            ('还不太习惯', 'hái bú tài xí guàn', 'n’est pas encore habitué'), ('不太放心', 'bú tài fàng xīn', 'n’est pas très rassuré'), ('一点儿兴趣也没有', 'yì diǎnr xìng qù yě méi yǒu', 'ne s’y intéresse pas du tout'),
            ('了解得很多', 'liǎo jiě de hěn duō', 'en sait beaucoup'), ('还不太了解', 'hái bú tài liǎo jiě', 'ne la connaît pas encore bien'), ('要求不高', 'yāo qiú bù gāo', 'n’est pas exigeant'),
            ('有不同的看法', 'yǒu bù tóng de kàn fǎ', 'a un autre avis'), ('越来越有信心了', 'yuè lái yuè yǒu xìn xīn le', 'prend de plus en plus confiance'), ('不太感兴趣', 'bú tài gǎn xìng qù', 'ne s’y intéresse guère'))},
  [['t', 'a']], ['s', 'q']))

# 3. Écran 2 — personne + 对 + personne + attitude (jamais 对于)
gabarits.append(gab(
  [S('s'), T('对', 'duì'), S('p'), S('d'), S('a'), P('。')],
  '… est … avec ….',
  {'s': col(('他', 'tā', 'il'), ('老师', 'lǎo shī', 'le professeur'), ('奶奶', 'nǎi nai', 'grand-mère'), ('我的邻居', 'wǒ de lín jū', 'mon voisin'),
            ('经理', 'jīng lǐ', 'le directeur'), ('妈妈', 'mā ma', 'maman'), ('她', 'tā', 'elle'), ('老板', 'lǎo bǎn', 'le patron'),
            ('这儿的人', 'zhèr de rén', 'les gens d’ici'), ('爸爸', 'bà ba', 'papa'), ('服务员', 'fú wù yuán', 'le serveur'), ('医生', 'yī shēng', 'le médecin')),
   'p': col(('我', 'wǒ', 'moi'), ('学生', 'xué sheng', 'les élèves'), ('我们', 'wǒ men', 'nous'), ('我', 'wǒ', 'moi'),
            ('新同事', 'xīn tóng shì', 'les nouveaux collègues'), ('孩子们', 'hái zi men', 'les enfants'), ('同学们', 'tóng xué men', 'ses camarades'), ('员工', 'yuán gōng', 'les employés'),
            ('外国人', 'wài guó rén', 'les étrangers'), ('我弟弟', 'wǒ dì di', 'mon petit frère'), ('客人们', 'kè rén men', 'les clients'), ('病人', 'bìng rén', 'les patients')),
   'd': liste(('很', 'hěn', 'très'), ('特别', 'tè bié', 'particulièrement'), ('一直都很', 'yì zhí dōu hěn', 'toujours très')),
   'a': col(('好', 'hǎo', 'gentil'), ('严格', 'yán gé', 'sévère'), ('好', 'hǎo', 'gentille'), ('热情', 'rè qíng', 'chaleureux'),
            ('客气', 'kè qi', 'courtois'), ('有耐心', 'yǒu nài xīn', 'patiente'), ('热情', 'rè qíng', 'chaleureuse'), ('严格', 'yán gé', 'exigeant'),
            ('友好', 'yǒu hǎo', 'aimables'), ('严格', 'yán gé', 'sévère'), ('热情', 'rè qíng', 'aimable'), ('有耐心', 'yǒu nài xīn', 'patient'))},
  [['s', 'p', 'a']], ['d']))

# 4. Écran 2 — personne + 对我 + action qui vise (jamais 对于)
gabarits.append(gab(
  [S('s'), T('对我', 'duì wǒ'), S('v'), P('。')],
  '… … (vers moi).',
  {'s': liste(('她', 'tā', 'elle'), ('那个孩子', 'nà ge hái zi', 'cet enfant'), ('我的同桌', 'wǒ de tóng zhuō', 'mon voisin de table')),
   'v': liste(('笑了', 'xiào le', 'm’a souri'), ('挥手', 'huī shǒu', 'me fait signe de la main'), ('说了一声谢谢', 'shuō le yì shēng xiè xie', 'm’a dit merci'),
              ('眨眼睛', 'zhǎ yǎn jing', 'me fait un clin d’œil'), ('大声说话', 'dà shēng shuō huà', 'me parle fort'))},
  [], ['s', 'v']))

# 5. Écran 3 — 作为 + rôle，sujet + ce qu’il doit ou fait
gabarits.append(gab(
  [T('作为', 'zuò wéi'), S('r'), P('，'), S('a'), P('。')],
  'En tant que …, ….',
  {'r': col(('老师', 'lǎo shī', 'professeur'), ('学生', 'xué sheng', 'élèves'), ('父母', 'fù mǔ', 'parents'), ('经理', 'jīng lǐ', 'directeur'),
            ('医生', 'yī shēng', 'médecin'), ('中国人', 'zhōng guó rén', 'Chinois'), ('一个外国人', 'yí ge wài guó rén', 'étranger'), ('你的朋友', 'nǐ de péng you', 'ton ami'),
            ('一家饭馆的老板', 'yì jiā fàn guǎn de lǎo bǎn', 'patron de restaurant'), ('班长', 'bān zhǎng', 'déléguée de classe'), ('妈妈', 'mā ma', 'mère'), ('厨师', 'chú shī', 'cuisinier')),
   'a': col(('我应该关心每一个学生', 'wǒ yīng gāi guān xīn měi yí ge xué sheng', 'je dois m’occuper de chaque élève'), ('我们应该认真学习', 'wǒ men yīng gāi rèn zhēn xué xí', 'nous devons étudier sérieusement'),
            ('我们要多陪陪孩子', 'wǒ men yào duō péi pei hái zi', 'nous devons passer plus de temps avec les enfants'), ('他得对公司负责', 'tā děi duì gōng sī fù zé', 'il doit répondre de l’entreprise'),
            ('我得说实话', 'wǒ děi shuō shí huà', 'je dois dire la vérité'), ('他当然会包饺子', 'tā dāng rán huì bāo jiǎo zi', 'il sait bien sûr faire des raviolis'),
            ('我觉得这儿的生活很方便', 'wǒ jué de zhèr de shēng huó hěn fāng biàn', 'je trouve la vie ici très pratique'), ('我得提醒你', 'wǒ děi tí xǐng nǐ', 'je dois te prévenir'),
            ('他每天早上五点就起床', 'tā měi tiān zǎo shang wǔ diǎn jiù qǐ chuáng', 'il se lève à cinq heures tous les matins'), ('她每天都第一个到教室', 'tā měi tiān dōu dì yī ge dào jiào shì', 'elle arrive la première en classe chaque jour'),
            ('她最了解自己的孩子', 'tā zuì liǎo jiě zì jǐ de hái zi', 'elle connaît mieux que personne ses enfants'), ('他每天都要尝很多菜', 'tā měi tiān dōu yào cháng hěn duō cài', 'il goûte beaucoup de plats chaque jour'))},
  [['r', 'a']], []))

# 6. Écran 3 et 9 — 作为朋友，我得⋯ (oral)
gabarits.append(gab(
  [T('作为', 'zuò wéi'), S('x'), P('，'), T('我得', 'wǒ děi'), S('v'), P('。')],
  'En tant que …, je dois ….',
  {'x': liste(('朋友', 'péng you', 'ami'), ('你的朋友', 'nǐ de péng you', 'ton ami'), ('老同学', 'lǎo tóng xué', 'vieux camarade de classe')),
   'v': liste(('跟你说实话', 'gēn nǐ shuō shí huà', 'te dire la vérité'), ('提醒你一句', 'tí xǐng nǐ yí jù', 'te prévenir d’une chose'),
              ('告诉你', 'gào su nǐ', 'te le dire'), ('劝劝你', 'quàn quan nǐ', 'te raisonner un peu'))},
  [], ['x', 'v'], reg='oral'))

# 7. Écran 4 — 随着 + changement，résultat
gabarits.append(gab(
  [T('随着', 'suí zhe'), S('c'), P('，'), S('r'), P('。')],
  'À mesure que …, ….',
  {'c': col(('天气变冷', 'tiān qì biàn lěng', 'il fait froid'), ('天气变热', 'tiān qì biàn rè', 'il fait chaud'), ('年龄的增长', 'nián líng de zēng zhǎng', 'l’âge'),
            ('时间的过去', 'shí jiān de guò qù', 'le temps passe'), ('经济的发展', 'jīng jì de fā zhǎn', 'l’économie se développe'), ('孩子长大', 'hái zi zhǎng dà', 'les enfants grandissent'),
            ('中文水平的提高', 'zhōng wén shuǐ píng de tí gāo', 'son niveau de chinois progresse'), ('手机支付的发展', 'shǒu jī zhī fù de fā zhǎn', 'le paiement par téléphone se répand'), ('春天的到来', 'chūn tiān de dào lái', 'le printemps arrive'),
            ('工作越来越忙', 'gōng zuò yuè lái yuè máng', 'son travail l’occupe de plus en plus'), ('外国游客的增加', 'wài guó yóu kè de zēng jiā', 'les touristes étrangers sont plus nombreux'), ('年纪越来越大', 'nián jì yuè lái yuè dà', 'elle vieillit')),
   'r': col(('吃火锅的人越来越多了', 'chī huǒ guō de rén yuè lái yuè duō le', 'on mange de plus en plus de fondue chinoise'), ('冰淇淋卖得越来越好了', 'bīng qí lín mài de yuè lái yuè hǎo le', 'les glaces se vendent de mieux en mieux'),
            ('他的身体不如以前了', 'tā de shēn tǐ bù rú yǐ qián le', 'sa santé n’est plus ce qu’elle était'), ('我们慢慢忘了这件事', 'wǒ men màn màn wàng le zhè jiàn shì', 'nous avons peu à peu oublié cette affaire'),
            ('人们的生活越来越好了', 'rén men de shēng huó yuè lái yuè hǎo le', 'les gens vivent de mieux en mieux'), ('家里越来越热闹了', 'jiā lǐ yuè lái yuè rè nao le', 'la maison est de plus en plus animée'),
            ('他看的中文书越来越多了', 'tā kàn de zhōng wén shū yuè lái yuè duō le', 'il lit de plus en plus de livres en chinois'), ('用现金的人越来越少了', 'yòng xiàn jīn de rén yuè lái yuè shǎo le', 'de moins en moins de gens paient en espèces'),
            ('公园里的花都开了', 'gōng yuán lǐ de huā dōu kāi le', 'les fleurs du parc ont toutes fleuri'), ('他做饭的时间越来越少了', 'tā zuò fàn de shí jiān yuè lái yuè shǎo le', 'il a de moins en moins de temps pour cuisiner'),
            ('这条街上的饭馆越来越多了', 'zhè tiáo jiē shang de fàn guǎn yuè lái yuè duō le', 'les restaurants se multiplient dans cette rue'), ('奶奶吃得越来越少了', 'nǎi nai chī de yuè lái yuè shǎo le', 'grand-mère mange de moins en moins'))},
  [['c', 'r']], []))

# 8. Écran 5 — 在 + domaine + 方面，sujet + jugement
gabarits.append(gab(
  [T('在', 'zài'), S('d'), T('方面', 'fāng miàn'), P('，'), S('s'), S('j'), P('。')],
  'Sur le plan …, … ….',
  {'s': liste(('他', 'tā', 'il'), ('我姐姐', 'wǒ jiě jie', 'ma grande sœur'), ('我同事', 'wǒ tóng shì', 'mon collègue')),
   'd': col(('工作', 'gōng zuò', 'du travail'), ('学习', 'xué xí', 'des études'), ('吃的', 'chī de', 'de la nourriture'), ('穿的', 'chuān de', 'des vêtements'),
            ('做饭', 'zuò fàn', 'de la cuisine'), ('语言', 'yǔ yán', 'des langues'), ('运动', 'yùn dòng', 'du sport'), ('饮食', 'yǐn shí', 'de l’alimentation'),
            ('花钱', 'huā qián', 'des dépenses'), ('管理', 'guǎn lǐ', 'de la gestion'), ('电脑', 'diàn nǎo', 'de l’informatique'), ('音乐', 'yīn yuè', 'de la musique')),
   'j': col(('很有经验', 'hěn yǒu jīng yàn', 'a beaucoup d’expérience'), ('很努力', 'hěn nǔ lì', 'travaille dur'), ('要求很高', 'yāo qiú hěn gāo', 'est très exigeant'), ('很随便', 'hěn suí biàn', 'ne fait pas attention'),
            ('是个高手', 'shì ge gāo shǒu', 'est un as'), ('特别厉害', 'tè bié lì hai', 'est très fort'), ('不太行', 'bú tài xíng', 'n’est pas très doué'), ('很注意', 'hěn zhù yì', 'fait très attention'),
            ('很小心', 'hěn xiǎo xīn', 'est très prudent'), ('没什么经验', 'méi shén me jīng yàn', 'n’a guère d’expérience'), ('什么都懂', 'shén me dōu dǒng', 's’y connaît en tout'), ('很有研究', 'hěn yǒu yán jiū', 's’y connaît très bien'))},
  [['d', 'j']], ['s']))

# 9. Écran 5 — sujet + 在这方面 / 在很多方面 + verbe
gabarits.append(gab(
  [S('s'), T('在', 'zài'), S('m'), S('e'), P('。')],
  '…, dans … domaine(s), ….',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('我们公司', 'wǒ men gōng sī', 'notre entreprise')),
   'm': liste(('这方面', 'zhè fāng miàn', 'ce domaine'), ('很多方面', 'hěn duō fāng miàn', 'beaucoup de domaines')),
   'e': liste(('没有经验', 'méi yǒu jīng yàn', 'n’a pas d’expérience'), ('还要多学习', 'hái yào duō xué xí', 'a encore beaucoup à apprendre'),
              ('做得很好', 'zuò de hěn hǎo', 'fait du bon travail'), ('比别人强', 'bǐ bié rén qiáng', 'fait mieux que les autres'))},
  [], ['s', 'm', 'e']))

# 10. Écran 6 — idée générale，拿 + exemple + 来说(吧)，précision
gabarits.append(gab(
  [S('g'), P('，'), T('拿', 'ná'), S('x'), S('k'), P('，'), S('e'), P('。')],
  '…, prenez …, ….',
  {'k': liste(('来说', 'lái shuō', 'par exemple'), ('来说吧', 'lái shuō ba', 'par exemple')),
   'g': col(('现在的东西越来越贵了', 'xiàn zài de dōng xi yuè lái yuè guì le', 'tout devient cher'), ('中国各地的菜不一样', 'zhōng guó gè dì de cài bù yí yàng', 'chaque région de Chine a sa cuisine'),
            ('学中文不一定很难', 'xué zhōng wén bù yí dìng hěn nán', 'le chinois n’est pas forcément difficile'), ('这儿的交通很方便', 'zhèr de jiāo tōng hěn fāng biàn', 'les transports sont pratiques ici'),
            ('很多年轻人不吃早饭', 'hěn duō nián qīng rén bù chī zǎo fàn', 'beaucoup de jeunes sautent le petit déjeuner'), ('他很会做饭', 'tā hěn huì zuò fàn', 'il cuisine très bien'),
            ('我们班的同学都很努力', 'wǒ men bān de tóng xué dōu hěn nǔ lì', 'tous les élèves de la classe travaillent dur'), ('这个城市的冬天很冷', 'zhè ge chéng shì de dōng tiān hěn lěng', 'l’hiver est froid dans cette ville'),
            ('网上买东西很方便', 'wǎng shàng mǎi dōng xi hěn fāng biàn', 'acheter en ligne est pratique'), ('每个国家吃饭的习惯不一样', 'měi ge guó jiā chī fàn de xí guàn bù yí yàng', 'chaque pays a ses habitudes à table'),
            ('这家饭馆的菜都很便宜', 'zhè jiā fàn guǎn de cài dōu hěn pián yi', 'tout est bon marché dans ce restaurant'), ('他的爱好很多', 'tā de ài hào hěn duō', 'il a beaucoup de passe-temps')),
   'x': col(('水果', 'shuǐ guǒ', 'les fruits'), ('四川菜', 'sì chuān cài', 'la cuisine du Sichuan'), ('我', 'wǒ', 'moi'), ('地铁', 'dì tiě', 'le métro'),
            ('我弟弟', 'wǒ dì di', 'mon petit frère'), ('饺子', 'jiǎo zi', 'les raviolis'), ('我同桌', 'wǒ tóng zhuō', 'mon voisin de table'), ('去年', 'qù nián', 'l’an dernier'),
            ('买菜', 'mǎi cài', 'les courses'), ('早饭', 'zǎo fàn', 'le petit déjeuner'), ('牛肉面', 'niú ròu miàn', 'les nouilles au bœuf'), ('运动', 'yùn dòng', 'le sport')),
   'e': col(('一斤苹果要十块钱', 'yì jīn píng guǒ yào shí kuài qián', 'une livre de pommes coûte dix yuans'), ('特别辣', 'tè bié là', 'elle est très épicée'),
            ('我学了一年就能聊天了', 'wǒ xué le yì nián jiù néng liáo tiān le', 'au bout d’un an je pouvais bavarder'), ('五分钟就有一趟', 'wǔ fēn zhōng jiù yǒu yí tàng', 'il passe toutes les cinq minutes'),
            ('他从来不吃', 'tā cóng lái bù chī', 'il n’en prend jamais'), ('他一个小时能包一百个', 'tā yí ge xiǎo shí néng bāo yì bǎi ge', 'il en fait cent en une heure'),
            ('他每天学习到十二点', 'tā měi tiān xué xí dào shí èr diǎn', 'il étudie jusqu’à minuit chaque jour'), ('一月下了好几次大雪', 'yī yuè xià le hǎo jǐ cì dà xuě', 'il a beaucoup neigé en janvier'),
            ('半个小时就送到家了', 'bàn ge xiǎo shí jiù sòng dào jiā le', 'tout est livré en une demi-heure'), ('中国人常常喝粥', 'zhōng guó rén cháng cháng hē zhōu', 'les Chinois prennent souvent de la bouillie de riz'),
            ('一碗才十五块', 'yì wǎn cái shí wǔ kuài', 'le bol ne coûte que quinze yuans'), ('他每个周末都去游泳', 'tā měi ge zhōu mò dōu qù yóu yǒng', 'il va nager tous les week-ends'))},
  [['g', 'x', 'e']], ['k']))

# 11. Écran 7 — phrase，就是说 / 也就是说，reformulation
gabarits.append(gab(
  [S('a'), P('，'), S('q'), P('，'), S('b'), P('。')],
  '…, autrement dit, ….',
  {'q': liste(('就是说', 'jiù shì shuō', 'c’est-à-dire'), ('也就是说', 'yě jiù shì shuō', 'autrement dit')),
   'a': col(('他下个月去中国工作', 'tā xià ge yuè qù zhōng guó gōng zuò', 'il part travailler en Chine le mois prochain'), ('这家店晚上不营业', 'zhè jiā diàn wǎn shang bù yíng yè', 'ce magasin ferme le soir'),
            ('我们早上八点出发', 'wǒ men zǎo shang bā diǎn chū fā', 'nous partons à huit heures'), ('这个菜不放肉', 'zhè ge cài bú fàng ròu', 'ce plat est sans viande'),
            ('他已经吃过午饭了', 'tā yǐ jīng chī guo wǔ fàn le', 'il a déjà déjeuné'), ('机票卖完了', 'jī piào mài wán le', 'les billets d’avion sont épuisés'),
            ('医生让他少吃糖', 'yī shēng ràng tā shǎo chī táng', 'le médecin lui a dit de manger moins de sucre'), ('她是我妈妈的妹妹', 'tā shì wǒ mā ma de mèi mei', 'c’est la petite sœur de ma mère'),
            ('会议改到星期五了', 'huì yì gǎi dào xīng qī wǔ le', 'la réunion est reportée à vendredi'), ('他不喝酒也不抽烟', 'tā bù hē jiǔ yě bù chōu yān', 'il ne boit pas et ne fume pas'),
            ('这件事老板已经同意了', 'zhè jiàn shì lǎo bǎn yǐ jīng tóng yì le', 'le patron a déjà donné son accord'), ('明天是星期六', 'míng tiān shì xīng qī liù', 'demain, c’est samedi')),
   'b': col(('我们要找新同事了', 'wǒ men yào zhǎo xīn tóng shì le', 'il nous faut un nouveau collègue'), ('我们得早点儿去', 'wǒ men děi zǎo diǎnr qù', 'nous devons y aller tôt'),
            ('七点半就得起床', 'qī diǎn bàn jiù děi qǐ chuáng', 'il faut se lever à sept heures et demie'), ('是素菜', 'shì sù cài', 'c’est un plat végétarien'),
            ('不用等他了', 'bú yòng děng tā le', 'inutile de l’attendre'), ('我们得坐火车去了', 'wǒ men děi zuò huǒ chē qù le', 'nous devrons y aller en train'),
            ('他不能多吃蛋糕了', 'tā bù néng duō chī dàn gāo le', 'il ne peut plus manger beaucoup de gâteaux'), ('她是我阿姨', 'tā shì wǒ ā yí', 'c’est ma tante'),
            ('我们还有两天时间准备', 'wǒ men hái yǒu liǎng tiān shí jiān zhǔn bèi', 'nous avons encore deux jours pour nous préparer'), ('他很注意身体', 'tā hěn zhù yì shēn tǐ', 'il prend soin de sa santé'),
            ('我们可以开始了', 'wǒ men kě yǐ kāi shǐ le', 'nous pouvons commencer'), ('我们不用上班', 'wǒ men bú yòng shàng bān', 'nous ne travaillons pas'))},
  [['a', 'b']], ['q']))

# 12. Écran 7 et 9 — 那就是说 / 也就是说，⋯？ (oral)
gabarits.append(gab(
  [S('q'), P('，'), S('c'), P('？')],
  'Ça veut dire que … ?',
  {'q': liste(('那就是说', 'nà jiù shì shuō', 'ça veut dire que'), ('也就是说', 'yě jiù shì shuō', 'autrement dit')),
   'c': liste(('你今天不来了', 'nǐ jīn tiān bù lái le', 'tu ne viens pas aujourd’hui'), ('我们得重新开始', 'wǒ men děi chóng xīn kāi shǐ', 'nous devons tout recommencer'),
              ('晚饭你不回家吃了', 'wǎn fàn nǐ bù huí jiā chī le', 'tu ne dînes pas à la maison'), ('我们明天不用上课了', 'wǒ men míng tiān bú yòng shàng kè le', 'nous n’avons pas cours demain'),
              ('你同意了', 'nǐ tóng yì le', 'tu es d’accord'), ('这个周末你没空儿', 'zhè ge zhōu mò nǐ méi kòngr', 'tu n’es pas libre ce week-end'),
              ('我们得换个饭馆了', 'wǒ men děi huàn ge fàn guǎn le', 'il faut changer de restaurant'), ('票已经卖完了', 'piào yǐ jīng mài wán le', 'les billets sont déjà épuisés'))},
  [], ['q', 'c'], reg='oral'))

# ---------------------------------------------------------------------
# Transformations (9), 改错 (8), réemplois (4)
# ---------------------------------------------------------------------
def TR(consigne, de, vers, fr, reg=None):
    d = {'consigne': consigne, 'de': EX(*de), 'vers': {'seg': seg(*vers), 'fr': fr}}
    if reg:
        d['reg'] = reg
    return d

transfo = [
  TR('Dites-le sur un ton plus soigné, avec 对于', ('对这个问题，我们还要再讨论。', 'duì zhè ge wèn tí, wǒ men hái yào zài tǎo lùn', 'Cette question, nous devons encore en discuter.'),
     [('对于', 'duì yú'), ('这个问题', 'zhè ge wèn tí'), '，', ('我们', 'wǒ men'), ('还要', 'hái yào'), ('再讨论', 'zài tǎo lùn'), '。'], 'Cette question, nous devons encore en discuter.'),
  TR('Annoncez d’abord le sujet, avec 对于', ('我对这件事没有意见。', 'wǒ duì zhè jiàn shì méi yǒu yì jiàn', 'Je n’ai rien contre cette affaire.'),
     [('对于', 'duì yú'), ('这件事', 'zhè jiàn shì'), '，', ('我', 'wǒ'), ('没有意见', 'méi yǒu yì jiàn'), '。'], 'Quant à cette affaire, je n’ai rien contre.'),
  TR('Dites à quel titre vous parlez, avec 作为', ('我是老师，我应该关心每一个学生。', 'wǒ shì lǎo shī, wǒ yīng gāi guān xīn měi yí ge xué sheng', 'Je suis professeur, je dois m’occuper de chaque élève.'),
     [('作为', 'zuò wéi'), ('老师', 'lǎo shī'), '，', ('我', 'wǒ'), ('应该', 'yīng gāi'), ('关心', 'guān xīn'), ('每一个学生', 'měi yí ge xué sheng'), '。'], 'En tant que professeur, je dois m’occuper de chaque élève.'),
  TR('Liez les deux changements avec 随着', ('天气变冷了，吃火锅的人越来越多了。', 'tiān qì biàn lěng le, chī huǒ guō de rén yuè lái yuè duō le', 'Il fait froid, on mange de plus en plus de fondue chinoise.'),
     [('随着', 'suí zhe'), ('天气变冷', 'tiān qì biàn lěng'), '，', ('吃火锅的人', 'chī huǒ guō de rén'), ('越来越多了', 'yuè lái yuè duō le'), '。'], 'À mesure qu’il fait froid, on mange de plus en plus de fondue chinoise.'),
  TR('Insistez sur le domaine, avec 在⋯方面', ('他在工作上很有经验。', 'tā zài gōng zuò shàng hěn yǒu jīng yàn', 'Dans son travail, il a beaucoup d’expérience.'),
     [('他', 'tā'), ('在', 'zài'), ('工作', 'gōng zuò'), ('方面', 'fāng miàn'), ('很有经验', 'hěn yǒu jīng yàn'), '。'], 'Sur le plan professionnel, il a beaucoup d’expérience.'),
  TR('Donnez votre cas en exemple, avec 拿⋯来说', ('学中文不一定很难，比如我，学了一年就能聊天了。', 'xué zhōng wén bù yí dìng hěn nán, bǐ rú wǒ, xué le yì nián jiù néng liáo tiān le', 'Le chinois n’est pas forcément difficile : moi, par exemple, au bout d’un an je pouvais bavarder.'),
     [('学中文', 'xué zhōng wén'), ('不一定', 'bù yí dìng'), ('很难', 'hěn nán'), '，', ('拿', 'ná'), ('我', 'wǒ'), ('来说', 'lái shuō'), '，', ('我', 'wǒ'), ('学了一年', 'xué le yì nián'), ('就能聊天了', 'jiù néng liáo tiān le'), '。'], 'Le chinois n’est pas forcément difficile : prenez mon cas, au bout d’un an je pouvais bavarder.'),
  TR('Reformulez avec 也就是说', ('他下个月去中国工作，所以我们要找新同事了。', 'tā xià ge yuè qù zhōng guó gōng zuò, suǒ yǐ wǒ men yào zhǎo xīn tóng shì le', 'Il part travailler en Chine le mois prochain, donc il nous faut un nouveau collègue.'),
     [('他', 'tā'), ('下个月', 'xià ge yuè'), ('去中国工作', 'qù zhōng guó gōng zuò'), '，', ('也就是说', 'yě jiù shì shuō'), '，', ('我们', 'wǒ men'), ('要找新同事了', 'yào zhǎo xīn tóng shì le'), '。'], 'Il part travailler en Chine le mois prochain : autrement dit, il nous faut un nouveau collègue.'),
  TR('Vérifiez que vous avez compris, avec 那就是说', ('你今天不来了吗？', 'nǐ jīn tiān bù lái le ma', 'Tu ne viens pas aujourd’hui ?'),
     [('那', 'nà'), ('就是说', 'jiù shì shuō'), '，', ('你', 'nǐ'), ('今天', 'jīn tiān'), ('不来了', 'bù lái le'), '？'], 'Ça veut dire que tu ne viens pas aujourd’hui ?', reg='oral'),
  TR('Dites-le en conversation', ('这件事与他无关。', 'zhè jiàn shì yǔ tā wú guān', 'Cette affaire ne le concerne pas.'),
     [('这件事', 'zhè jiàn shì'), ('跟', 'gēn'), ('他', 'tā'), ('没关系', 'méi guān xi'), '。'], 'Cette affaire ne le concerne pas.', reg='oral'),
]

def FX(toks, bad, bon, why):
    s = seg(*toks)
    assert s[bad]['p']
    return {'seg': s, 'bad': bad, 'bon': bon, 'why': why}

fixes = [
  FX([('他', 'tā'), ('对于', 'duì yú'), ('我', 'wǒ'), ('很好', 'hěn hǎo'), '。'], 1, '他对我很好。',
     'Une attitude envers une personne se dit avec 对 ; 对于 ne présente qu’un sujet dont on parle.'),
  FX([('她', 'tā'), ('对于', 'duì yú'), ('我', 'wǒ'), ('笑了', 'xiào le'), '。'], 1, '她对我笑了。',
     'Une action tournée vers quelqu’un se dit avec 对, jamais avec 对于.'),
  FX([('经理', 'jīng lǐ'), ('对于', 'duì yú'), ('新同事', 'xīn tóng shì'), ('很客气', 'hěn kè qi'), '。'], 1, '经理对新同事很客气。',
     'Des collègues en face, une attitude envers eux : c’est 对.'),
  FX([('像', 'xiàng'), ('老师', 'lǎo shī'), '，', ('我', 'wǒ'), ('应该', 'yīng gāi'), ('关心', 'guān xīn'), ('每一个学生', 'měi yí ge xué sheng'), '。'], 0, '作为老师，我应该关心每一个学生。',
     '« En tant que » se dit 作为 ; 像 dit une ressemblance.'),
  FX([('跟', 'gēn'), ('时间的过去', 'shí jiān de guò qù'), '，', ('我们', 'wǒ men'), ('慢慢', 'màn màn'), ('忘了这件事', 'wàng le zhè jiàn shì'), '。'], 0, '随着时间的过去，我们慢慢忘了这件事。',
     '« Avec le temps » se dit 随着 : 跟 relie deux noms, il ne suit pas un changement.'),
  FX([('吃火锅的人', 'chī huǒ guō de rén'), ('越来越多了', 'yuè lái yuè duō le'), ('随着', 'suí zhe'), ('天气变冷', 'tiān qì biàn lěng'), '。'], 2, '随着天气变冷，吃火锅的人越来越多了。',
     '随着 ouvre la phrase : le changement d’abord, le résultat ensuite.'),
  FX([('他', 'tā'), ('很有经验', 'hěn yǒu jīng yàn'), ('在这方面', 'zài zhè fāng miàn'), '。'], 2, '他在这方面很有经验。',
     'Le domaine passe avant le verbe, jamais en fin de phrase comme en français.'),
  FX([('学中文', 'xué zhōng wén'), ('不一定', 'bù yí dìng'), ('很难', 'hěn nán'), '，', ('对', 'duì'), ('我', 'wǒ'), ('来说', 'lái shuō'), '，', ('我', 'wǒ'), ('学了一年', 'xué le yì nián'), ('就能聊天了', 'jiù néng liáo tiān le'), '。'], 4, '学中文不一定很难，拿我来说，我学了一年就能聊天了。',
     'Vous vous donnez en exemple : c’est 拿我来说. 对我来说 donnerait votre point de vue.'),
]

reemploi = [
  {'q': 'Au travail, on discute d’un nouveau projet. Donnez votre avis en annonçant d’abord le sujet.',
   'verif': [{'type': 'contient', 'v': '对于', 'msg': 'Le sujet d’abord : 对于 en tête.'},
             {'type': 'contient', 'v': '计划', 'msg': 'Le projet : 计划.'}],
   'modeles': [EX('对于这个计划，我没有意见。', 'duì yú zhè ge jì huà, wǒ méi yǒu yì jiàn', 'Quant à ce projet, je n’ai rien contre.'),
               EX('对于这个计划，我有不同的看法。', 'duì yú zhè ge jì huà, wǒ yǒu bù tóng de kàn fǎ', 'Sur ce projet, j’ai un autre avis.')],
   'criteres': ['对于 + le sujet, puis une virgule', 'Votre avis ensuite : 没有意见, 有不同的看法, 很支持…', 'Pas de 对于 devant une personne']},
  {'q': 'Un ami chinois s’étonne que vous cuisiniez si bien. Répondez qu’en tant que Français, vous aimez faire la cuisine.',
   'verif': [{'type': 'contient', 'v': '作为', 'msg': 'En tant que : 作为.'},
             {'type': 'contient', 'v': '法国人', 'msg': 'Français : 法国人.'}],
   'modeles': [EX('作为法国人，我从小就喜欢做饭。', 'zuò wéi fǎ guó rén, wǒ cóng xiǎo jiù xǐ huan zuò fàn', 'En tant que Français, j’aime cuisiner depuis tout petit.', reg='oral'),
               EX('作为一个法国人，我当然喜欢做饭！', 'zuò wéi yí ge fǎ guó rén, wǒ dāng rán xǐ huan zuò fàn', 'Je suis français, alors bien sûr que j’aime cuisiner !', reg='oral')],
   'criteres': ['作为 en tête, puis une virgule', 'Le sujet qui suit est vous : 我', 'Pas de 像 : ce n’est pas une ressemblance']},
  {'q': 'Une amie se plaint que tout augmente. Approuvez et donnez un exemple tiré du marché.',
   'verif': [{'type': 'contient', 'v': '拿', 'msg': 'L’exemple s’ouvre par 拿.'},
             {'type': 'contient', 'v': '来说', 'msg': 'Et se ferme par 来说.'}],
   'modeles': [EX('是啊，拿水果来说，一斤苹果要十块钱。', 'shì a, ná shuǐ guǒ lái shuō, yì jīn píng guǒ yào shí kuài qián', 'Oui, prends les fruits : une livre de pommes coûte dix yuans.', reg='oral'),
               EX('对，拿牛肉来说，比去年贵多了。', 'duì, ná niú ròu lái shuō, bǐ qù nián guì duō le', 'Oui, prends le bœuf : il est bien plus cher que l’an dernier.', reg='oral')],
   'criteres': ['L’exemple entre 拿 et 来说', 'Une précision chiffrée ou une comparaison ensuite', 'Pas de 对⋯来说 : vous donnez un exemple, pas un point de vue']},
  {'q': 'Votre collègue vous annonce que la réunion de demain matin est annulée. Vérifiez que vous avez compris : vous n’avez donc pas besoin de venir tôt.',
   'verif': [{'type': 'contient', 'v': '就是说', 'msg': 'Ça veut dire que : 那就是说 ou 也就是说.'},
             {'type': 'contient', 'v': '？', 'msg': 'C’est une question : terminez par ？'}],
   'modeles': [EX('那就是说，我明天不用早来了？', 'nà jiù shì shuō, wǒ míng tiān bú yòng zǎo lái le', 'Ça veut dire que je n’ai pas besoin de venir tôt demain ?', reg='oral'),
               EX('也就是说，明天早上我们不开会了？', 'yě jiù shì shuō, míng tiān zǎo shang wǒ men bù kāi huì le', 'Autrement dit, on n’a pas de réunion demain matin ?', reg='oral')],
   'criteres': ['那就是说 ou 也就是说 en tête, puis une virgule', 'La conséquence que vous avez comprise', 'Un point d’interrogation : vous demandez confirmation']},
]

fiche = {
  'id': 'g409', 'hsk': 4, 'fam': 'phrase', 'th': ['avis', 'nourriture'],
  'title': 'Situer son propos : 对于, 作为, 随着, 在⋯方面, 拿⋯来说, 就是说',
  'resume': 'Annoncer de quoi l’on parle (对于), et savoir quand seul 对 convient ; dire à quel titre on parle (作为) ; lier deux changements (随着) ; situer un domaine (在⋯方面) ; donner un exemple (拿⋯来说) ; reformuler ou vérifier qu’on a compris (就是说, 也就是说, 那就是说) ; lire 与 et 自.',
  'hsk3': [],
  'equiv': equiv,
  'steps': steps, 'tableau': tableau, 'piege': piege,
  'voir': ['g328', 'g333', 'g405'],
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
    print('g409 — %d écrans, %d gabarits, %d phrases engendrées' % (len(steps), len(gabarits), tot))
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
