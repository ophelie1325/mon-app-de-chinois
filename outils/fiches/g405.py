# -*- coding: utf-8 -*-
"""g405 — Comparer encore (HSK 4).
A 不如 B (sans adjectif, puis + qualité) ; 不如 + action (… 吧) et 还不如 ;
跟/和……相比 (与……相比 en reconnaissance) ; 一 + classificateur + 比 + 一 +
classificateur (一天比一天, 一年比一年, 一次比一次 ; 一个比一个) ; à l’oral,
跟……比起来, 还不如……呢, 不如……吧.
Rappels d’une ligne : 没有 (g208), 越来越 et l’écart après l’adjectif (g311).
Renvois : g208, g311.
Usage : python3 outils/fiches/g405.py [--banque] [--tout] [--poser]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gram_lib import *

# ---------------------------------------------------------------------
# Écrans
# ---------------------------------------------------------------------
steps = [
  ecran('不如 : « ne vaut pas »', [
    '<b>不如</b> veut dire « ne vaut pas », « n’est pas aussi bien que » : 我的中文<b>不如</b>他的 — <i>mon chinois ne vaut pas le sien</i>.',
    'L’ordre est celui de 比 : A + 不如 + B. Mais c’est B qui l’emporte : 外卖<b>不如</b>自己做的 — <i>les plats livrés ne valent pas ce qu’on fait soi-même</i>.',
    'Sans adjectif, 不如 juge en bloc : B est meilleur, sans dire en quoi. Le français dit « ne pas valoir » ou « ne pas arriver à la cheville » : 说实话，我<b>不如</b>他.',
    'Le mot se lit <i>bù rú</i> : 如 est au deuxième ton, 不 garde donc son quatrième ton. 这次考试<b>不如</b>上次 — <i>cet examen s’est moins bien passé que le précédent</i>.'],
    [EX('我的中文不如他的。', 'wǒ de Zhōng wén bù rú tā de', 'Mon chinois ne vaut pas le sien.'),
     EX('外卖不如自己做的。', 'wài mài bù rú zì jǐ zuò de', 'Les plats livrés ne valent pas ce qu’on fait soi-même.'),
     EX('说实话，我不如他。', 'shuō shí huà, wǒ bù rú tā', 'À vrai dire, je ne lui arrive pas à la cheville.')],
    {'q': '外卖不如自己做的 veut dire :', 'a': ['ce qu’on fait soi-même est meilleur', 'les plats livrés sont meilleurs'], 'ok': 0,
     'why': '不如 donne l’avantage au second terme : B l’emporte.'}),

  ecran('不如 + adjectif : la qualité qui manque', [
    'Ajoutez un adjectif pour dire en quoi B l’emporte : 这家饭馆<b>不如</b>那家好吃 — <i>ce restaurant est moins bon que l’autre</i>.',
    'L’adjectif nomme une qualité, ce qu’on souhaite : 好吃, 方便, 干净, 便宜. 坐公共汽车<b>不如</b>坐地铁快 — <i>le bus est moins rapide que le métro</i>.',
    'Pour un défaut, revenez à <b>没有</b> (fiche 208), qui accepte tous les adjectifs : 我的房间<b>没有</b>你的脏 — <i>ma chambre est moins sale que la tienne</i>. 不如 regrette un manque, il ne mesure pas un défaut.',
    'Comme avec 比, l’adjectif reste seul : ni 很 devant, ni 得多 derrière. On dit 我<b>不如</b>他高, jamais 我不如他很高.'],
    [EX('这家饭馆不如那家好吃。', 'zhè jiā fàn guǎn bù rú nà jiā hǎo chī', 'Ce restaurant est moins bon que l’autre.'),
     EX('坐公共汽车不如坐地铁快。', 'zuò gōng gòng qì chē bù rú zuò dì tiě kuài', 'Le bus est moins rapide que le métro.'),
     EX('我的房间没有你的脏。', 'wǒ de fáng jiān méi yǒu nǐ de zāng', 'Ma chambre est moins sale que la tienne.',
        note='Un défaut : 没有, pas 不如.')],
    {'q': 'Pour « ma chambre est moins sale que la tienne » :', 'a': ['我的房间没有你的脏。', '我的房间不如你的脏。'], 'ok': 0,
     'why': '脏 nomme un défaut : 不如 ne va qu’avec une qualité. 没有 accepte tous les adjectifs.'}),

  ecran('Mieux vaut : 不如 + action, 还不如', [
    'Devant une action, 不如 propose une meilleure solution : 下雨了，我们<b>不如</b>打车吧 — <i>il pleut, on ferait mieux de prendre un taxi</i>. 吧 adoucit la proposition.',
    'Le premier terme reste sous-entendu : plutôt que de faire ainsi, mieux vaut… Le français dit « autant… » ou « on ferait mieux de… » : 太晚了，<b>不如</b>明天再去吧.',
    '<b>还不如</b> ajoute le dépit : même la solution modeste vaut mieux. 外卖这么贵，<b>还不如</b>自己做呢 — <i>à ce prix-là, autant cuisiner soi-même</i>. 呢 termine souvent la phrase.',
    'Avec un adjectif, 还不如 dit « encore moins bien que » : 打车<b>还不如</b>走路快 — <i>en taxi, on va encore moins vite qu’à pied</i>.'],
    [EX('下雨了，我们不如打车吧。', 'xià yǔ le, wǒ men bù rú dǎ chē ba', 'Il pleut, on ferait mieux de prendre un taxi.'),
     EX('外卖这么贵，还不如自己做呢。', 'wài mài zhè me guì, hái bù rú zì jǐ zuò ne', 'À ce prix-là, autant cuisiner soi-même.'),
     EX('打车还不如走路快。', 'dǎ chē hái bù rú zǒu lù kuài', 'En taxi, on va encore moins vite qu’à pied.')],
    {'q': '太晚了，不如明天再去吧 veut dire :', 'a': ['il est tard, mieux vaut y aller demain', 'il est tard, et demain ce sera pire'], 'ok': 0,
     'why': 'Devant une action, 不如 propose la meilleure solution.'}),

  ecran('Par rapport à : 跟⋯相比', [
    '<b>跟</b> + X + <b>相比</b> ouvre la phrase et pose le point de comparaison : <b>跟</b>去年<b>相比</b>，今年冷多了 — <i>par rapport à l’an dernier, il fait bien plus froid cette année</i>.',
    'La suite ne reprend pas 比 : l’adjectif suffit, avec l’écart derrière (多了, 一点儿) ou 更 devant. 跟北京<b>相比</b>，上海更暖和.',
    '<b>和</b> remplace 跟 sans rien changer : <b>和</b>以前<b>相比</b>，现在的手机便宜多了. À l’écrit, vous lirez aussi 与⋯相比 : le même tour, en plus soutenu.',
    'Le français place « par rapport à… » où il veut, souvent à la fin. Le chinois le met d’abord, la conclusion suit : 跟大城市相比，小城市的生活安静多了.'],
    [EX('跟去年相比，今年冷多了。', 'gēn qù nián xiāng bǐ, jīn nián lěng duō le', 'Par rapport à l’an dernier, il fait bien plus froid cette année.'),
     EX('跟北京相比，上海更暖和。', 'gēn Běi jīng xiāng bǐ, Shàng hǎi gèng nuǎn huo', 'Par rapport à Pékin, Shanghai est plus doux.'),
     EX('和以前相比，现在的手机便宜多了。', 'hé yǐ qián xiāng bǐ, xiàn zài de shǒu jī pián yi duō le', 'Par rapport à avant, les téléphones sont bien moins chers.'),
     EX('与去年相比，今年的游客更多。', 'yǔ qù nián xiāng bǐ, jīn nián de yóu kè gèng duō', 'Par rapport à l’an dernier, les touristes sont plus nombreux cette année.',
        note='Écrit soutenu, à lire. À l’oral : 跟去年相比.')],
    {'q': 'Quelle phrase est correcte ?', 'a': ['跟去年相比，今年冷多了。', '跟去年相比，今年比去年冷多了。'], 'ok': 0,
     'why': '跟⋯相比 a déjà posé le point de comparaison : la suite ne reprend pas 比.'}),

  ecran('Jour après jour : 一天比一天', [
    '<b>一天比一天</b> + adjectif dit un changement qui avance par étapes : 天气<b>一天比一天</b>冷了 — <i>il fait de plus en plus froid, jour après jour</i>.',
    'Le moule est fixe : 一 + unité + 比 + 一 + unité, puis l’adjectif seul. Avec l’année : 房租<b>一年比一年</b>贵了. 一 suit la règle habituelle : <i>yì tiān</i>, <i>yì nián</i>, mais <i>yí cì</i>.',
    'Vous connaissez 越来越 (fiche 311). 一天比一天 insiste sur le rythme, une étape après l’autre. Pas de 很 devant l’adjectif : 一天比一天很冷 est fautif.',
    'Pour des occasions qui se suivent, prenez <b>一次比一次</b> : 他做的菜<b>一次比一次</b>好吃 — <i>sa cuisine s’améliore à chaque fois</i>. Le 了 final, fréquent, marque le changement.'],
    [EX('天气一天比一天冷了。', 'tiān qì yì tiān bǐ yì tiān lěng le', 'Il fait de plus en plus froid, jour après jour.'),
     EX('房租一年比一年贵了。', 'fáng zū yì nián bǐ yì nián guì le', 'Les loyers augmentent d’année en année.'),
     EX('他做的菜一次比一次好吃。', 'tā zuò de cài yí cì bǐ yí cì hǎo chī', 'Sa cuisine s’améliore à chaque fois.')],
    {'q': 'Quelle phrase est correcte ?', 'a': ['天气一天比一天冷了。', '天气一天比一天很冷了。'], 'ok': 0,
     'why': '比 porte déjà le degré : l’adjectif reste seul, sans 很.'}),

  ecran('Tous plus … les uns que les autres : 一个比一个', [
    'Avec le classificateur d’un nom, le même moule compare les membres d’un groupe : 他的孩子<b>一个比一个</b>聪明 — <i>ses enfants sont plus intelligents les uns que les autres</i>.',
    'Prenez le classificateur du nom, comme d’habitude : 菜 prend 道, d’où 这家店的菜<b>一道比一道</b>好吃 ; 衣服 prend 件, d’où 她的衣服<b>一件比一件</b>漂亮.',
    'Ce n’est pas un classement : chaque membre a la qualité, tous autant les uns que les autres. 这条街的饭馆<b>一家比一家</b>贵 — <i>les restaurants de cette rue sont tous plus chers les uns que les autres</i>.',
    'Le groupe se place en tête, l’adjectif reste seul, et 了 n’est pas nécessaire : on constate, rien ne change. 这些问题一个比一个难.'],
    [EX('他的孩子一个比一个聪明。', 'tā de hái zi yí ge bǐ yí ge cōng ming', 'Ses enfants sont plus intelligents les uns que les autres.'),
     EX('这家店的菜一道比一道好吃。', 'zhè jiā diàn de cài yí dào bǐ yí dào hǎo chī', 'Dans ce restaurant, les plats sont meilleurs les uns que les autres.'),
     EX('这条街的饭馆一家比一家贵。', 'zhè tiáo jiē de fàn guǎn yì jiā bǐ yì jiā guì', 'Les restaurants de cette rue sont tous plus chers les uns que les autres.')],
    {'q': '这些问题一个比一个难 veut dire :', 'a': ['ces questions sont toutes difficiles, plus les unes que les autres', 'les questions deviennent plus difficiles avec le temps'], 'ok': 0,
     'why': '一个比一个 compare les membres d’un groupe ; c’est 一天比一天 qui suit le temps.'}),

  ecran('À l’oral — 跟⋯比起来, 还不如⋯呢, 不如⋯吧', [
    'En conversation, 跟⋯相比 devient souvent <b>跟</b>⋯<b>比起来</b> : <b>跟</b>你<b>比起来</b>，我差远了 — <i>à côté de toi, je ne suis pas à la hauteur</i>.',
    'Le dépit tient en une phrase courte, avec 呢 : 这<b>还不如</b>不去<b>呢</b>！ — <i>on aurait mieux fait de ne pas y aller !</i>',
    'La proposition tombe d’un souffle, souvent sans sujet : <b>不如</b>叫外卖<b>吧</b>？ — <i>et si on commandait à manger ?</i>',
    '一个比一个 sert aussi à s’exclamer : 你们<b>一个比一个</b>能吃！ — <i>vous mangez tous plus les uns que les autres !</i>'],
    [EX('跟你比起来，我差远了。', 'gēn nǐ bǐ qǐ lái, wǒ chà yuǎn le', 'À côté de toi, je ne suis pas à la hauteur.', reg='oral'),
     EX('这还不如不去呢！', 'zhè hái bù rú bú qù ne', 'On aurait mieux fait de ne pas y aller !', reg='oral'),
     EX('不如叫外卖吧？', 'bù rú jiào wài mài ba', 'Et si on commandait à manger ?', reg='oral'),
     EX('你们一个比一个能吃！', 'nǐ men yí ge bǐ yí ge néng chī', 'Vous mangez tous plus les uns que les autres !', reg='oral')],
    {'q': 'Un ami cuisine bien mieux que vous. Vous le reconnaissez :', 'a': ['跟你比起来，我差远了。', '你比起来，我差远了。'], 'ok': 0,
     'why': '比起来 garde 跟 devant le terme de comparaison.'},
    reg='oral'),
]

# ---------------------------------------------------------------------
# Tableau, piège
# ---------------------------------------------------------------------
tableau = {'cols': ['Construction', 'Exemple', 'Ce qu’elle fait'], 'rows': [
  ['A 不如 B', '我的中文不如他的', 'B l’emporte, sans dire en quoi'],
  ['A 不如 B', '外卖不如自己做的', 'Ne pas valoir'],
  ['A 不如 B + qualité', '这家饭馆不如那家好吃', 'Moins bon : B l’emporte'],
  ['A 不如 B + qualité', '坐公共汽车不如坐地铁快', 'Moins rapide'],
  ['不如 + adjectif seul', '我不如他高', 'Ni 很, ni 得多'],
  ['A 没有 B + défaut (fiche 208)', '我的房间没有你的脏', 'Un défaut : 没有, pas 不如'],
  ['不如 + action + 吧', '下雨了，我们不如打车吧', 'On ferait mieux de'],
  ['不如 + action + 吧', '太晚了，不如明天再去吧', 'Proposer autre chose'],
  ['…，还不如 + action + 呢', '外卖这么贵，还不如自己做呢', 'Autant…'],
  ['A 还不如 B + qualité', '打车还不如走路快', 'Encore moins bien que'],
  ['跟 X 相比，… + adjectif + 多了', '跟去年相比，今年冷多了', 'Par rapport à'],
  ['跟 X 相比，… 更 + adjectif', '跟北京相比，上海更暖和', '更 devant l’adjectif'],
  ['和 X 相比，…', '和以前相比，现在的手机便宜多了', '和 = 跟'],
  ['与 X 相比 (écrit)', '与去年相比，今年的游客更多', 'À lire ; à l’oral, 跟'],
  ['跟 X 比起来，… (oral)', '跟你比起来，我差远了', 'À côté de'],
  ['一天比一天 + adjectif + 了', '天气一天比一天冷了', 'Jour après jour'],
  ['一年比一年 + adjectif + 了', '房租一年比一年贵了', 'Année après année'],
  ['一次比一次 + adjectif', '他做的菜一次比一次好吃', 'À chaque fois'],
  ['越来越 + adjectif + 了 (fiche 311)', '天气越来越冷了', 'De plus en plus, sans étapes'],
  ['一个比一个 + adjectif', '他的孩子一个比一个聪明', 'Tous plus … les uns que les autres'],
  ['一道比一道 + adjectif', '这家店的菜一道比一道好吃', 'Le classificateur du nom'],
  ['一家比一家 + adjectif', '这条街的饭馆一家比一家贵', 'Tous, sans exception'],
  ['你们一个比一个 … ！ (oral)', '你们一个比一个能吃！', 'S’exclamer'],
  ['这还不如 … 呢！ (oral)', '这还不如不去呢！', 'Le dépit'],
]}

piege = {
  'bad': {'hz': '我的房间不如你的脏。', 'py': 'wǒ de fáng jiān bù rú nǐ de zāng'},
  'good': {'hz': '我的房间没有你的脏。', 'py': 'wǒ de fáng jiān méi yǒu nǐ de zāng'},
  'why': 'Le français met « moins » devant n’importe quel adjectif : « moins propre », « moins sale ». 不如 ne marche pas ainsi : il veut dire « ne vaut pas », et l’adjectif qui suit nomme la qualité qui vous manque. Un défaut comme 脏 ne se « vaut » pas. Prenez 没有, qui accepte tous les adjectifs : 我的房间没有你的脏. Ou retournez la phrase vers la qualité : 你的房间不如我的干净.'}
assert_py(piege['bad']['hz'], piege['bad']['py']); assert_py(piege['good']['hz'], piege['good']['py'])
lectures(piege['bad']['hz'], piege['bad']['py']); lectures(piege['good']['hz'], piege['good']['py'])
lectures('你的房间不如我的干净', 'nǐ de fáng jiān bù rú wǒ de gān jìng')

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
  B([('我的中文', 'wǒ de Zhōng wén'), ('不如', 'bù rú'), ('他的', 'tā de'), '。'], 1, 'Mon chinois ne vaut pas le sien.'),
  B([('外卖', 'wài mài'), ('不如', 'bù rú'), ('自己做的', 'zì jǐ zuò de'), '。'], 1, 'Les plats livrés ne valent pas ce qu’on fait soi-même.'),
  B([('说实话', 'shuō shí huà'), '，', ('我', 'wǒ'), ('不如', 'bù rú'), ('他', 'tā'), '。'], 3, 'À vrai dire, je ne lui arrive pas à la cheville.'),
  B([('这家饭馆', 'zhè jiā fàn guǎn'), ('不如', 'bù rú'), ('那家', 'nà jiā'), ('好吃', 'hǎo chī'), '。'], 1, 'Ce restaurant est moins bon que l’autre.'),
  B([('坐公共汽车', 'zuò gōng gòng qì chē'), ('不如', 'bù rú'), ('坐地铁', 'zuò dì tiě'), ('快', 'kuài'), '。'], 1, 'Le bus est moins rapide que le métro.'),
  B([('我的房间', 'wǒ de fáng jiān'), ('没有', 'méi yǒu'), ('你的', 'nǐ de'), ('脏', 'zāng'), '。'], 1, 'Ma chambre est moins sale que la tienne.'),
  B([('下雨了', 'xià yǔ le'), '，', ('我们', 'wǒ men'), ('不如', 'bù rú'), ('打车', 'dǎ chē'), ('吧', 'ba'), '。'], 3, 'Il pleut, on ferait mieux de prendre un taxi.'),
  B([('太晚了', 'tài wǎn le'), '，', ('不如', 'bù rú'), ('明天', 'míng tiān'), ('再去', 'zài qù'), ('吧', 'ba'), '。'], 2, 'Il est tard, mieux vaut y aller demain.'),
  B([('外卖', 'wài mài'), ('这么贵', 'zhè me guì'), '，', ('还不如', 'hái bù rú'), ('自己做', 'zì jǐ zuò'), ('呢', 'ne'), '。'], 3, 'À ce prix-là, autant cuisiner soi-même.'),
  B([('打车', 'dǎ chē'), ('还不如', 'hái bù rú'), ('走路', 'zǒu lù'), ('快', 'kuài'), '。'], 1, 'En taxi, on va encore moins vite qu’à pied.'),
  B([('跟', 'gēn'), ('去年', 'qù nián'), ('相比', 'xiāng bǐ'), '，', ('今年', 'jīn nián'), ('冷多了', 'lěng duō le'), '。'], 2, 'Par rapport à l’an dernier, il fait bien plus froid cette année.'),
  B([('跟', 'gēn'), ('北京', 'Běi jīng'), ('相比', 'xiāng bǐ'), '，', ('上海', 'Shàng hǎi'), ('更', 'gèng'), ('暖和', 'nuǎn huo'), '。'], 0, 'Par rapport à Pékin, Shanghai est plus doux.'),
  B([('和', 'hé'), ('以前', 'yǐ qián'), ('相比', 'xiāng bǐ'), '，', ('现在的手机', 'xiàn zài de shǒu jī'), ('便宜多了', 'pián yi duō le'), '。'], 2, 'Par rapport à avant, les téléphones sont bien moins chers.'),
  B([('天气', 'tiān qì'), ('一天', 'yì tiān'), ('比', 'bǐ'), ('一天', 'yì tiān'), ('冷了', 'lěng le'), '。'], 2, 'Il fait de plus en plus froid, jour après jour.'),
  B([('房租', 'fáng zū'), ('一年', 'yì nián'), ('比', 'bǐ'), ('一年', 'yì nián'), ('贵了', 'guì le'), '。'], 2, 'Les loyers augmentent d’année en année.'),
  B([('他做的菜', 'tā zuò de cài'), ('一次', 'yí cì'), ('比', 'bǐ'), ('一次', 'yí cì'), ('好吃', 'hǎo chī'), '。'], 2, 'Sa cuisine s’améliore à chaque fois.'),
  B([('他的孩子', 'tā de hái zi'), ('一个', 'yí ge'), ('比', 'bǐ'), ('一个', 'yí ge'), ('聪明', 'cōng ming'), '。'], 2, 'Ses enfants sont plus intelligents les uns que les autres.'),
  B([('跟', 'gēn'), ('你', 'nǐ'), ('比起来', 'bǐ qǐ lái'), '，', ('我', 'wǒ'), ('差远了', 'chà yuǎn le'), '。'], 2, 'À côté de toi, je ne suis pas à la hauteur.', reg='oral'),
]
leurres = ['为了', '一边', '把', '被', '往', '向', '关于', '而是', '离', '虽然', '因为', '从']
equiv = [['跟', '和']]

# ---------------------------------------------------------------------
# Gabarits
# ---------------------------------------------------------------------
gabarits = []
PREF3 = liste(('其实', 'qí shí', 'en fait'), ('我觉得', 'wǒ jué de', 'je trouve que'), ('大家都说', 'dà jiā dōu shuō', 'tout le monde dit que'))
PREF2 = liste(('其实', 'qí shí', 'en fait'), ('我觉得', 'wǒ jué de', 'je trouve que'))

# 1. Écran 1 — A 不如 B (sans adjectif)
gabarits.append(gab(
  [S('x'), S('a'), T('不如', 'bù rú'), S('b'), P('。')],
  '… : … ne vaut pas ….',
  {'x': PREF3,
   'a': col(('我的中文', 'wǒ de Zhōng wén', 'mon chinois'), ('我做的菜', 'wǒ zuò de cài', 'ma cuisine'),
            ('这个手机', 'zhè ge shǒu jī', 'ce téléphone'), ('坐公共汽车', 'zuò gōng gòng qì chē', 'le bus'),
            ('这家的饺子', 'zhè jiā de jiǎo zi', 'les raviolis d’ici'), ('我', 'wǒ', 'moi'),
            ('今年的生意', 'jīn nián de shēng yi', 'les affaires cette année'), ('这次考试', 'zhè cì kǎo shì', 'cet examen'),
            ('外卖', 'wài mài', 'les plats livrés'), ('新来的老师', 'xīn lái de lǎo shī', 'le nouveau professeur'),
            ('网上买的衣服', 'wǎng shang mǎi de yī fu', 'les vêtements achetés en ligne'), ('冬天去', 'dōng tiān qù', 'y aller en hiver')),
   'b': col(('他的', 'tā de', 'le sien'), ('我妈妈做的', 'wǒ mā ma zuò de', 'celle de ma mère'),
            ('我以前那个', 'wǒ yǐ qián nà ge', 'mon ancien'), ('坐地铁', 'zuò dì tiě', 'le métro'),
            ('那家的', 'nà jiā de', 'ceux d’en face'), ('他', 'tā', 'lui'),
            ('去年', 'qù nián', 'l’an dernier'), ('上次', 'shàng cì', 'le précédent'),
            ('自己做的', 'zì jǐ zuò de', 'ce qu’on fait soi-même'), ('以前那个', 'yǐ qián nà ge', 'l’ancien'),
            ('商店里买的', 'shāng diàn lǐ mǎi de', 'ceux du magasin'), ('夏天去', 'xià tiān qù', 'y aller en été'))},
  [['a', 'b']], ['x']))

# 2. Écran 2 — A 不如 B + qualité
gabarits.append(gab(
  [S('x'), S('a'), T('不如', 'bù rú'), S('b'), S('j'), P('。')],
  '… : … est moins … que ….',
  {'x': PREF2,
   'a': col(('这家饭馆', 'zhè jiā fàn guǎn', 'ce restaurant'), ('你的房间', 'nǐ de fáng jiān', 'ta chambre'),
            ('今天的天气', 'jīn tiān de tiān qì', 'le temps aujourd’hui'), ('这个手机', 'zhè ge shǒu jī', 'ce téléphone'),
            ('北方的冬天', 'běi fāng de dōng tiān', 'l’hiver dans le Nord'), ('网上的衣服', 'wǎng shang de yī fu', 'les vêtements en ligne'),
            ('这条路', 'zhè tiáo lù', 'cette route'), ('这个小区', 'zhè ge xiǎo qū', 'cette résidence'),
            ('我弟弟', 'wǒ dì di', 'mon petit frère'), ('这里的咖啡', 'zhè lǐ de kā fēi', 'le café d’ici'),
            ('坐火车', 'zuò huǒ chē', 'le train'), ('这家超市', 'zhè jiā chāo shì', 'ce supermarché')),
   'b': col(('那家', 'nà jiā', 'l’autre'), ('我的', 'wǒ de', 'la mienne'),
            ('昨天', 'zuó tiān', 'hier'), ('那个', 'nà ge', 'l’autre'),
            ('南方', 'nán fāng', 'le Sud'), ('商店里的', 'shāng diàn lǐ de', 'ceux du magasin'),
            ('那条', 'nà tiáo', 'l’autre'), ('那个', 'nà ge', 'l’autre'),
            ('我', 'wǒ', 'moi'), ('那家店的', 'nà jiā diàn de', 'celui de l’autre café'),
            ('坐飞机', 'zuò fēi jī', 'l’avion'), ('那家', 'nà jiā', 'l’autre')),
   'j': col(('好吃', 'hǎo chī', 'bon'), ('干净', 'gān jìng', 'propre'),
            ('好', 'hǎo', 'beau'), ('好用', 'hǎo yòng', 'pratique'),
            ('暖和', 'nuǎn huo', 'doux'), ('好看', 'hǎo kàn', 'joli'),
            ('好走', 'hǎo zǒu', 'facile à prendre'), ('安静', 'ān jìng', 'calme'),
            ('高', 'gāo', 'grand'), ('好喝', 'hǎo hē', 'bon'),
            ('方便', 'fāng biàn', 'pratique'), ('便宜', 'pián yi', 'bon marché'))},
  [['a', 'b', 'j']], ['x']))

# 3. Écran 2 — A 没有 B + défaut (le recours quand 不如 est exclu)
gabarits.append(gab(
  [S('x'), S('a'), T('没有', 'méi yǒu'), S('b'), S('j'), P('。')],
  '… : … est moins … que … (un défaut : 没有).',
  {'x': PREF2,
   'a': col(('我的房间', 'wǒ de fáng jiān', 'ma chambre'), ('这家饭馆', 'zhè jiā fàn guǎn', 'ce restaurant'),
            ('今天', 'jīn tiān', 'aujourd’hui'), ('这道题', 'zhè dào tí', 'cet exercice'),
            ('这里', 'zhè lǐ', 'ici'), ('这个菜', 'zhè ge cài', 'ce plat'),
            ('坐地铁', 'zuò dì tiě', 'le métro'), ('我家', 'wǒ jiā', 'chez moi'),
            ('今天的工作', 'jīn tiān de gōng zuò', 'le travail aujourd’hui'), ('这条路', 'zhè tiáo lù', 'cette route'),
            ('北京的夏天', 'Běi jīng de xià tiān', 'l’été à Pékin'), ('这件事', 'zhè jiàn shì', 'cette affaire')),
   'b': col(('你的', 'nǐ de', 'la tienne'), ('那家', 'nà jiā', 'l’autre'),
            ('昨天', 'zuó tiān', 'hier'), ('那道', 'nà dào', 'l’autre'),
            ('市中心', 'shì zhōng xīn', 'le centre-ville'), ('那个', 'nà ge', 'l’autre'),
            ('坐公共汽车', 'zuò gōng gòng qì chē', 'le bus'), ('你家', 'nǐ jiā', 'chez toi'),
            ('昨天', 'zuó tiān', 'hier'), ('那条', 'nà tiáo', 'l’autre'),
            ('上海', 'Shàng hǎi', 'Shanghai'), ('你想的', 'nǐ xiǎng de', 'ce que tu crois')),
   'j': col(('脏', 'zāng', 'sale'), ('贵', 'guì', 'cher'),
            ('冷', 'lěng', 'froid'), ('难', 'nán', 'difficile'),
            ('吵', 'chǎo', 'bruyant'), ('辣', 'là', 'épicé'),
            ('挤', 'jǐ', 'bondé'), ('远', 'yuǎn', 'loin'),
            ('累', 'lèi', 'fatigant'), ('堵', 'dǔ', 'embouteillé'),
            ('热', 'rè', 'chaud'), ('麻烦', 'má fan', 'compliqué'))},
  [['a', 'b', 'j']], ['x']))

# 4. Écran 3 — A 还不如 B + qualité 呢！ (oral)
gabarits.append(gab(
  [S('x'), P('，'), S('a'), T('还不如', 'hái bù rú'), S('b'), S('j'), T('呢', 'ne'), P('！')],
  '…, … est encore moins … que … !',
  {'x': liste(('说实话', 'shuō shí huà', 'à vrai dire'), ('你看', 'nǐ kàn', 'tu vois'), ('我跟你说', 'wǒ gēn nǐ shuō', 'je te dis')),
   'a': col(('打车', 'dǎ chē', 'le taxi'), ('这家的饺子', 'zhè jiā de jiǎo zi', 'les raviolis d’ici'),
            ('新手机', 'xīn shǒu jī', 'le nouveau téléphone'), ('这个酒店', 'zhè ge jiǔ diàn', 'cet hôtel'),
            ('房间里', 'fáng jiān lǐ', 'la pièce'), ('他的中文', 'tā de Zhōng wén', 'son chinois'),
            ('那部电影', 'nà bù diàn yǐng', 'ce film'), ('地铁', 'dì tiě', 'le métro'),
            ('大饭馆的菜', 'dà fàn guǎn de cài', 'la cuisine des grands restaurants'), ('新买的电脑', 'xīn mǎi de diàn nǎo', 'l’ordinateur neuf'),
            ('这里的水果', 'zhè lǐ de shuǐ guǒ', 'les fruits d’ici'), ('这家的服务', 'zhè jiā de fú wù', 'le service ici')),
   'b': col(('走路', 'zǒu lù', 'la marche'), ('我做的', 'wǒ zuò de', 'les miens'),
            ('旧的', 'jiù de', 'l’ancien'), ('我们家', 'wǒ men jiā', 'chez nous'),
            ('外面', 'wài miàn', 'dehors'), ('我女儿的', 'wǒ nǚ ér de', 'celui de ma fille'),
            ('电视剧', 'diàn shì jù', 'une série'), ('公共汽车', 'gōng gòng qì chē', 'le bus'),
            ('路边小店的', 'lù biān xiǎo diàn de', 'celle des petites échoppes'), ('旧的', 'jiù de', 'l’ancien'),
            ('我们那儿的', 'wǒ men nàr de', 'ceux de chez nous'), ('那家', 'nà jiā', 'en face')),
   'j': col(('快', 'kuài', 'rapide'), ('好吃', 'hǎo chī', 'bon'),
            ('好用', 'hǎo yòng', 'pratique'), ('舒服', 'shū fu', 'confortable'),
            ('暖和', 'nuǎn huo', 'doux'), ('好', 'hǎo', 'bon'),
            ('好看', 'hǎo kàn', 'intéressant'), ('方便', 'fāng biàn', 'pratique'),
            ('好吃', 'hǎo chī', 'bonne'), ('快', 'kuài', 'rapide'),
            ('新鲜', 'xīn xiān', 'frais'), ('好', 'hǎo', 'bon'))},
  [['a', 'b', 'j']], ['x'], reg='oral'))

# 5. Écran 3 — situation，还不如 + action + 呢！ (oral)
gabarits.append(gab(
  [S('a'), P('，'), T('还不如', 'hái bù rú'), S('v'), T('呢', 'ne'), P('！')],
  '…, autant … !',
  {'a': col(('外卖这么贵', 'wài mài zhè me guì', 'les plats livrés sont si chers'), ('路上这么堵', 'lù shang zhè me dǔ', 'ça bouchonne tellement'),
            ('等这么久', 'děng zhè me jiǔ', 'attendre si longtemps'), ('这么难吃', 'zhè me nán chī', 'c’est si mauvais'),
            ('电影这么无聊', 'diàn yǐng zhè me wú liáo', 'le film est si ennuyeux'), ('排这么长的队', 'pái zhè me cháng de duì', 'faire une queue si longue'),
            ('修手机这么贵', 'xiū shǒu jī zhè me guì', 'réparer le téléphone coûte si cher'), ('天天加班', 'tiān tiān jiā bān', 'des heures supplémentaires tous les jours'),
            ('出去吃这么麻烦', 'chū qù chī zhè me má fan', 'sortir manger est si compliqué'), ('这么晚了', 'zhè me wǎn le', 'il est si tard'),
            ('跟他说没用', 'gēn tā shuō méi yòng', 'lui en parler ne sert à rien'), ('雨这么大', 'yǔ zhè me dà', 'il pleut si fort')),
   'v': col(('自己做', 'zì jǐ zuò', 'cuisiner soi-même'), ('走路去', 'zǒu lù qù', 'y aller à pied'),
            ('坐地铁', 'zuò dì tiě', 'prendre le métro'), ('不吃', 'bù chī', 'ne pas manger'),
            ('在家睡觉', 'zài jiā shuì jiào', 'dormir à la maison'), ('换一家', 'huàn yì jiā', 'aller ailleurs'),
            ('买个新的', 'mǎi ge xīn de', 'en acheter un neuf'), ('换个工作', 'huàn ge gōng zuò', 'changer de travail'),
            ('在家吃', 'zài jiā chī', 'manger à la maison'), ('明天再去', 'míng tiān zài qù', 'y aller demain'),
            ('不说', 'bù shuō', 'ne rien dire'), ('在家休息', 'zài jiā xiū xi', 'se reposer à la maison'))},
  [['a', 'v']], [], reg='oral'))

# 6. Écran 3 — situation，我们 + 不如 + action + 吧
gabarits.append(gab(
  [S('a'), P('，'), S('s'), T('不如', 'bù rú'), S('v'), T('吧', 'ba'), P('。')],
  '…, … ferait mieux de ….',
  {'s': liste(('我们', 'wǒ men', 'nous'), ('咱们', 'zán men', 'nous')),
   'a': col(('下雨了', 'xià yǔ le', 'il pleut'), ('太晚了', 'tài wǎn le', 'il est trop tard'),
            ('饭馆人太多', 'fàn guǎn rén tài duō', 'il y a trop de monde au restaurant'), ('这里太吵了', 'zhè lǐ tài chǎo le', 'c’est trop bruyant ici'),
            ('路上这么堵', 'lù shang zhè me dǔ', 'ça bouchonne tellement'), ('你这么累', 'nǐ zhè me lèi', 'tu es si fatigué'),
            ('菜太多了', 'cài tài duō le', 'il y a trop de plats'), ('天气这么好', 'tiān qì zhè me hǎo', 'il fait si beau'),
            ('电影票卖完了', 'diàn yǐng piào mài wán le', 'il n’y a plus de places de cinéma'), ('等了半天了', 'děng le bàn tiān le', 'on attend depuis une éternité'),
            ('超市关门了', 'chāo shì guān mén le', 'le supermarché est fermé'), ('周末没事', 'zhōu mò méi shì', 'le week-end est libre')),
   'v': col(('打车', 'dǎ chē', 'prendre un taxi'), ('明天再去', 'míng tiān zài qù', 'y aller demain'),
            ('换一家', 'huàn yì jiā', 'aller ailleurs'), ('去外面说', 'qù wài miàn shuō', 'parler dehors'),
            ('坐地铁', 'zuò dì tiě', 'prendre le métro'), ('先休息一下', 'xiān xiū xi yí xià', 'se reposer un peu d’abord'),
            ('打包', 'dǎ bāo', 'emporter les restes'), ('出去走走', 'chū qù zǒu zou', 'aller se promener'),
            ('去喝咖啡', 'qù hē kā fēi', 'aller boire un café'), ('先走', 'xiān zǒu', 'partir'),
            ('叫外卖', 'jiào wài mài', 'commander à manger'), ('一起包饺子', 'yì qǐ bāo jiǎo zi', 'faire des raviolis ensemble'))},
  [['a', 'v']], ['s']))

# 7. Écran 4 — 跟/和 + X + 相比，Y + adjectif + écart
gabarits.append(gab(
  [S('p'), S('x'), T('相比', 'xiāng bǐ'), P('，'), S('y'), S('j'), P('。')],
  'Par rapport à …, … est ….',
  {'p': liste(('跟', 'gēn', 'avec'), ('和', 'hé', 'avec')),
   'x': col(('去年', 'qù nián', 'l’an dernier'), ('北京', 'Běi jīng', 'Pékin'),
            ('以前', 'yǐ qián', 'avant'), ('大城市', 'dà chéng shì', 'les grandes villes'),
            ('上个月', 'shàng ge yuè', 'le mois dernier'), ('坐火车', 'zuò huǒ chē', 'le train'),
            ('刚来的时候', 'gāng lái de shí hou', 'son arrivée'), ('我小时候', 'wǒ xiǎo shí hou', 'mon enfance'),
            ('外卖', 'wài mài', 'les plats livrés'), ('那家饭馆', 'nà jiā fàn guǎn', 'l’autre restaurant'),
            ('网上', 'wǎng shang', 'internet'), ('第一次', 'dì yī cì', 'la première fois')),
   'y': col(('今年的冬天', 'jīn nián de dōng tiān', 'l’hiver de cette année'), ('上海', 'Shàng hǎi', 'Shanghai'),
            ('现在的手机', 'xiàn zài de shǒu jī', 'les téléphones d’aujourd’hui'), ('小城市的生活', 'xiǎo chéng shì de shēng huó', 'la vie en petite ville'),
            ('我这个月', 'wǒ zhè ge yuè', 'moi, ce mois-ci'), ('坐飞机', 'zuò fēi jī', 'l’avion'),
            ('他的中文', 'tā de Zhōng wén', 'son chinois'), ('现在的孩子', 'xiàn zài de hái zi', 'les enfants d’aujourd’hui'),
            ('自己做的饭', 'zì jǐ zuò de fàn', 'la cuisine maison'), ('这家', 'zhè jiā', 'celui-ci'),
            ('商店里的衣服', 'shāng diàn lǐ de yī fu', 'les vêtements en magasin'), ('这次考试', 'zhè cì kǎo shì', 'cet examen')),
   'j': col(('冷多了', 'lěng duō le', 'bien plus froid'), ('暖和一点儿', 'nuǎn huo yì diǎnr', 'un peu plus doux'),
            ('便宜多了', 'pián yi duō le', 'bien moins cher'), ('安静多了', 'ān jìng duō le', 'bien plus calme'),
            ('忙多了', 'máng duō le', 'bien plus occupé'), ('快多了', 'kuài duō le', 'bien plus rapide'),
            ('好多了', 'hǎo duō le', 'bien meilleur'), ('幸福多了', 'xìng fú duō le', 'bien plus heureux'),
            ('健康多了', 'jiàn kāng duō le', 'bien plus saine'), ('好吃一点儿', 'hǎo chī yì diǎnr', 'un peu meilleur'),
            ('贵一点儿', 'guì yì diǎnr', 'un peu plus chers'), ('容易多了', 'róng yì duō le', 'bien plus facile'))},
  [['x', 'y', 'j']], ['p']))

# 8. Écran 5 — sujet + 一天比一天 / 一年比一年 / 一次比一次 + adjectif + 了
gabarits.append(gab(
  [S('x'), S('s'), S('u'), T('比', 'bǐ'), S('u'), S('j'), T('了', 'le'), P('。')],
  '… : … devient plus … à chaque étape.',
  {'x': liste(('我觉得', 'wǒ jué de', 'je trouve que'), ('我发现', 'wǒ fā xiàn', 'je remarque que'), ('大家都说', 'dà jiā dōu shuō', 'tout le monde dit que')),
   's': col(('天气', 'tiān qì', 'le temps'), ('我的中文', 'wǒ de Zhōng wén', 'mon chinois'),
            ('房租', 'fáng zū', 'le loyer'), ('孩子', 'hái zi', 'l’enfant'),
            ('他做的菜', 'tā zuò de cài', 'sa cuisine'), ('生活', 'shēng huó', 'la vie'),
            ('白天', 'bái tiān', 'les journées'), ('这里的人', 'zhè lǐ de rén', 'les gens d’ici'),
            ('他的成绩', 'tā de chéng jì', 'ses résultats'), ('水果', 'shuǐ guǒ', 'les fruits'),
            ('她写的字', 'tā xiě de zì', 'son écriture'), ('奶奶的身体', 'nǎi nai de shēn tǐ', 'la santé de grand-mère')),
   'u': col(('一天', 'yì tiān', 'jour après jour'), ('一天', 'yì tiān', 'jour après jour'),
            ('一年', 'yì nián', 'année après année'), ('一天', 'yì tiān', 'jour après jour'),
            ('一次', 'yí cì', 'à chaque fois'), ('一年', 'yì nián', 'année après année'),
            ('一天', 'yì tiān', 'jour après jour'), ('一年', 'yì nián', 'année après année'),
            ('一次', 'yí cì', 'à chaque fois'), ('一天', 'yì tiān', 'jour après jour'),
            ('一次', 'yí cì', 'à chaque fois'), ('一天', 'yì tiān', 'jour après jour')),
   'j': col(('冷', 'lěng', 'froid'), ('流利', 'liú lì', 'fluide'),
            ('贵', 'guì', 'cher'), ('大', 'dà', 'grand'),
            ('好吃', 'hǎo chī', 'bonne'), ('方便', 'fāng biàn', 'pratique'),
            ('短', 'duǎn', 'courtes'), ('多', 'duō', 'nombreux'),
            ('好', 'hǎo', 'bons'), ('便宜', 'pián yi', 'bon marché'),
            ('漂亮', 'piào liang', 'belle'), ('好', 'hǎo', 'bonne'))},
  [['s', 'u', 'j']], ['x']))

# 9. Écran 6 — groupe + 一个比一个 (classificateur du nom) + adjectif
gabarits.append(gab(
  [S('x'), S('n'), S('u'), T('比', 'bǐ'), S('u'), S('j'), P('。')],
  '… : … sont tous plus … les uns que les autres.',
  {'x': liste(('我觉得', 'wǒ jué de', 'je trouve que'), ('大家都说', 'dà jiā dōu shuō', 'tout le monde dit que')),
   'n': col(('他的孩子', 'tā de hái zi', 'ses enfants'), ('这家店的菜', 'zhè jiā diàn de cài', 'les plats de ce restaurant'),
            ('这条街的饭馆', 'zhè tiáo jiē de fàn guǎn', 'les restaurants de cette rue'), ('她买的衣服', 'tā mǎi de yī fu', 'les vêtements qu’elle achète'),
            ('这些照片', 'zhè xiē zhào piàn', 'ces photos'), ('他唱的歌', 'tā chàng de gē', 'les chansons qu’il chante'),
            ('这些问题', 'zhè xiē wèn tí', 'ces questions'), ('我们班的学生', 'wǒ men bān de xué sheng', 'les élèves de notre classe'),
            ('这里的房子', 'zhè lǐ de fáng zi', 'les logements d’ici'), ('他写的书', 'tā xiě de shū', 'ses livres'),
            ('今天买的西瓜', 'jīn tiān mǎi de xī guā', 'les pastèques d’aujourd’hui'), ('新来的同事', 'xīn lái de tóng shì', 'les nouveaux collègues')),
   'u': col(('一个', 'yí ge', 'un'), ('一道', 'yí dào', 'un'),
            ('一家', 'yì jiā', 'un'), ('一件', 'yí jiàn', 'un'),
            ('一张', 'yì zhāng', 'une'), ('一首', 'yì shǒu', 'une'),
            ('一个', 'yí ge', 'une'), ('一个', 'yí ge', 'un'),
            ('一套', 'yí tào', 'un'), ('一本', 'yì běn', 'un'),
            ('一个', 'yí ge', 'une'), ('一个', 'yí ge', 'un')),
   'j': col(('聪明', 'cōng ming', 'intelligents'), ('好吃', 'hǎo chī', 'bons'),
            ('贵', 'guì', 'chers'), ('漂亮', 'piào liang', 'beaux'),
            ('好看', 'hǎo kàn', 'belles'), ('好听', 'hǎo tīng', 'belles'),
            ('难', 'nán', 'difficiles'), ('认真', 'rèn zhēn', 'sérieux'),
            ('大', 'dà', 'grands'), ('有意思', 'yǒu yì si', 'intéressants'),
            ('甜', 'tián', 'sucrées'), ('年轻', 'nián qīng', 'jeunes'))},
  [['n', 'u', 'j']], ['x']))

# 10. Écran 7 — 跟 X 比起来，Y … (oral)
gabarits.append(gab(
  [T('跟', 'gēn'), S('x'), T('比起来', 'bǐ qǐ lái'), P('，'), S('y'), S('j'), P('。')],
  'À côté de …, … ….',
  {'x': col(('你', 'nǐ', 'toi'), ('昨天', 'zuó tiān', 'hier'),
            ('北京', 'Běi jīng', 'Pékin'), ('以前', 'yǐ qián', 'avant'),
            ('我妈做的', 'wǒ mā zuò de', 'ce que fait ma mère'), ('他哥哥', 'tā gē ge', 'son grand frère'),
            ('坐地铁', 'zuò dì tiě', 'le métro'), ('去年夏天', 'qù nián xià tiān', 'l’été dernier'),
            ('上次', 'shàng cì', 'la dernière fois'), ('法国菜', 'Fǎ guó cài', 'la cuisine française'),
            ('大城市', 'dà chéng shì', 'les grandes villes'), ('你的房间', 'nǐ de fáng jiān', 'ta chambre')),
   'y': col(('我', 'wǒ', 'moi'), ('今天', 'jīn tiān', 'aujourd’hui'),
            ('这儿', 'zhèr', 'ici'), ('现在', 'xiàn zài', 'maintenant'),
            ('这个', 'zhè ge', 'ça'), ('他', 'tā', 'lui'),
            ('打车', 'dǎ chē', 'le taxi'), ('今年', 'jīn nián', 'cette année'),
            ('这次的菜', 'zhè cì de cài', 'les plats cette fois'), ('中国菜', 'Zhōng guó cài', 'la cuisine chinoise'),
            ('我们这儿', 'wǒ men zhèr', 'chez nous'), ('我的', 'wǒ de', 'la mienne')),
   'j': col(('差远了', 'chà yuǎn le', 'ne fais pas le poids'), ('好多了', 'hǎo duō le', 'ça va bien mieux'),
            ('便宜多了', 'pián yi duō le', 'c’est bien moins cher'), ('方便多了', 'fāng biàn duō le', 'c’est bien plus pratique'),
            ('差远了', 'chà yuǎn le', 'ne fait pas le poids'), ('高多了', 'gāo duō le', 'est bien plus grand'),
            ('贵多了', 'guì duō le', 'est bien plus cher'), ('热多了', 'rè duō le', 'il fait bien plus chaud'),
            ('好吃多了', 'hǎo chī duō le', 'sont bien meilleurs'), ('辣多了', 'là duō le', 'est bien plus épicée'),
            ('安静多了', 'ān jìng duō le', 'c’est bien plus calme'), ('乱多了', 'luàn duō le', 'est bien plus en désordre'))},
  [['x', 'y', 'j']], [], reg='oral'))

# ---------------------------------------------------------------------
# Transformations (9), 改错 (8), réemplois (4)
# ---------------------------------------------------------------------
def TR(consigne, de, vers, fr, reg=None):
    d = {'consigne': consigne, 'de': EX(*de), 'vers': {'seg': seg(*vers), 'fr': fr}}
    if reg:
        d['reg'] = reg
    return d

transfo = [
  TR('Retournez la phrase avec 不如', ('那家饭馆比这家好吃。', 'nà jiā fàn guǎn bǐ zhè jiā hǎo chī', 'L’autre restaurant est meilleur que celui-ci.'),
     [('这家饭馆', 'zhè jiā fàn guǎn'), ('不如', 'bù rú'), ('那家', 'nà jiā'), ('好吃', 'hǎo chī'), '。'], 'Ce restaurant est moins bon que l’autre.'),
  TR('Remplacez 没有 par 不如 : 快 est une qualité', ('坐公共汽车没有坐地铁快。', 'zuò gōng gòng qì chē méi yǒu zuò dì tiě kuài', 'Le bus est moins rapide que le métro.'),
     [('坐公共汽车', 'zuò gōng gòng qì chē'), ('不如', 'bù rú'), ('坐地铁', 'zuò dì tiě'), ('快', 'kuài'), '。'], 'Le bus est moins rapide que le métro.'),
  TR('Dites-le avec le défaut, 脏 : 不如 cède la place à 没有', ('你的房间不如我的干净。', 'nǐ de fáng jiān bù rú wǒ de gān jìng', 'Ta chambre est moins propre que la mienne.'),
     [('我的房间', 'wǒ de fáng jiān'), ('没有', 'méi yǒu'), ('你的', 'nǐ de'), ('脏', 'zāng'), '。'], 'Ma chambre est moins sale que la tienne.'),
  TR('Proposez mieux, avec 不如⋯吧', ('下雨了，我们打车吧。', 'xià yǔ le, wǒ men dǎ chē ba', 'Il pleut, prenons un taxi.'),
     [('下雨了', 'xià yǔ le'), '，', ('我们', 'wǒ men'), ('不如', 'bù rú'), ('打车', 'dǎ chē'), ('吧', 'ba'), '。'], 'Il pleut, on ferait mieux de prendre un taxi.'),
  TR('Ajoutez le dépit avec 还不如⋯呢', ('外卖这么贵，我们自己做吧。', 'wài mài zhè me guì, wǒ men zì jǐ zuò ba', 'Les plats livrés sont si chers, cuisinons nous-mêmes.'),
     [('外卖', 'wài mài'), ('这么贵', 'zhè me guì'), '，', ('还不如', 'hái bù rú'), ('自己做', 'zì jǐ zuò'), ('呢', 'ne'), '。'], 'À ce prix-là, autant cuisiner soi-même.', reg='oral'),
  TR('Posez le point de comparaison en tête, avec 跟⋯相比', ('今年比去年冷多了。', 'jīn nián bǐ qù nián lěng duō le', 'Il fait bien plus froid cette année que l’an dernier.'),
     [('跟', 'gēn'), ('去年', 'qù nián'), ('相比', 'xiāng bǐ'), '，', ('今年', 'jīn nián'), ('冷多了', 'lěng duō le'), '。'], 'Par rapport à l’an dernier, il fait bien plus froid cette année.'),
  TR('Dites-le comme à l’oral, avec 比起来', ('跟你相比，我差远了。', 'gēn nǐ xiāng bǐ, wǒ chà yuǎn le', 'Par rapport à toi, je ne fais pas le poids.'),
     [('跟', 'gēn'), ('你', 'nǐ'), ('比起来', 'bǐ qǐ lái'), '，', ('我', 'wǒ'), ('差远了', 'chà yuǎn le'), '。'], 'À côté de toi, je ne suis pas à la hauteur.', reg='oral'),
  TR('Marquez le rythme, jour après jour, avec 一天比一天', ('天气越来越冷了。', 'tiān qì yuè lái yuè lěng le', 'Il fait de plus en plus froid.'),
     [('天气', 'tiān qì'), ('一天', 'yì tiān'), ('比', 'bǐ'), ('一天', 'yì tiān'), ('冷了', 'lěng le'), '。'], 'Il fait de plus en plus froid, jour après jour.'),
  TR('Dites « plus intelligents les uns que les autres » avec 一个比一个', ('他的孩子都很聪明。', 'tā de hái zi dōu hěn cōng ming', 'Ses enfants sont tous très intelligents.'),
     [('他的孩子', 'tā de hái zi'), ('一个', 'yí ge'), ('比', 'bǐ'), ('一个', 'yí ge'), ('聪明', 'cōng ming'), '。'], 'Ses enfants sont plus intelligents les uns que les autres.'),
]

def FX(toks, bad, bon, why):
    s = seg(*toks)
    assert s[bad]['p']
    return {'seg': s, 'bad': bad, 'bon': bon, 'why': why}

fixes = [
  FX([('我的房间', 'wǒ de fáng jiān'), ('不如', 'bù rú'), ('你的', 'nǐ de'), ('脏', 'zāng'), '。'], 1, '我的房间没有你的脏。',
     '脏 est un défaut : 不如 ne va qu’avec une qualité. Prenez 没有 : 我的房间没有你的脏.'),
  FX([('我', 'wǒ'), ('不如', 'bù rú'), ('他', 'tā'), ('很高', 'hěn gāo'), '。'], 3, '我不如他高。',
     '不如, comme 比, porte le degré : pas de 很 devant l’adjectif.'),
  FX([('这家饭馆', 'zhè jiā fàn guǎn'), ('不如', 'bù rú'), ('那家', 'nà jiā'), ('好吃', 'hǎo chī'), ('得多', 'de duō'), '。'], 4, '这家饭馆不如那家好吃。',
     '不如 ne mesure pas l’écart : 得多 et 一点儿 restent avec 比.'),
  FX([('跟', 'gēn'), ('去年', 'qù nián'), ('相比', 'xiāng bǐ'), '，', ('今年', 'jīn nián'), ('比去年', 'bǐ qù nián'), ('冷多了', 'lěng duō le'), '。'], 5, '跟去年相比，今年冷多了。',
     '跟⋯相比 a déjà posé le point de comparaison : ne le répétez pas avec 比.'),
  FX([('天气', 'tiān qì'), ('冷', 'lěng'), ('一天比一天', 'yì tiān bǐ yì tiān'), ('了', 'le'), '。'], 2, '天气一天比一天冷了。',
     'Le moule se place devant l’adjectif, comme 越来越 : 天气一天比一天冷了.'),
  FX([('天气', 'tiān qì'), ('一天比一天', 'yì tiān bǐ yì tiān'), ('越来越', 'yuè lái yuè'), ('冷了', 'lěng le'), '。'], 2, '天气一天比一天冷了。',
     'Deux moules pour une même idée : gardez l’un ou l’autre, 一天比一天冷了 ou 越来越冷了.'),
  FX([('他的孩子', 'tā de hái zi'), ('一个比一个', 'yí ge bǐ yí ge'), ('很聪明', 'hěn cōng ming'), '。'], 2, '他的孩子一个比一个聪明。',
     '比 porte déjà le degré : l’adjectif reste seul, sans 很.'),
  FX([('比起来', 'bǐ qǐ lái'), ('你', 'nǐ'), '，', ('我', 'wǒ'), ('差远了', 'chà yuǎn le'), '。'], 0, '跟你比起来，我差远了。',
     'Le terme de comparaison se place entre 跟 et 比起来 : 跟你比起来.'),
]

reemploi = [
  {'q': 'Un ami vous demande si le nouveau restaurant de votre quartier est bon. Vous le trouvez moins bon que l’ancien.',
   'verif': [{'type': 'contient', 'v': '不如', 'msg': 'Ce qui ne vaut pas l’autre : 不如.'},
             {'type': 'absent', 'v': '难吃', 'msg': '不如 appelle une qualité : 好吃, pas 难吃.'}],
   'modeles': [EX('新开的饭馆不如以前那家好吃。', 'xīn kāi de fàn guǎn bù rú yǐ qián nà jiā hǎo chī', 'Le nouveau restaurant est moins bon que l’ancien.'),
               EX('说实话，这家不如那家。', 'shuō shí huà, zhè jiā bù rú nà jiā', 'À vrai dire, celui-ci ne vaut pas l’autre.', reg='oral')],
   'criteres': ['A 不如 B : B l’emporte', 'Une qualité après B : 好吃, pas 难吃', 'Ni 很 ni 得多']},
  {'q': 'Une collègue chinoise vous demande comment est la vie à Paris par rapport à Pékin. Comparez un point.',
   'verif': [{'type': 'contient', 'v': '相比', 'msg': 'Le point de comparaison : 跟⋯相比.'},
             {'type': 'un_parmi', 'v': ['跟', '和'], 'msg': '相比 s’ouvre par 跟 ou 和.'}],
   'modeles': [EX('跟北京相比，巴黎的地铁方便多了。', 'gēn Běi jīng xiāng bǐ, Bā lí de dì tiě fāng biàn duō le', 'Par rapport à Pékin, le métro de Paris est bien plus pratique.'),
               EX('和北京相比，巴黎的房租贵一点儿。', 'hé Běi jīng xiāng bǐ, Bā lí de fáng zū guì yì diǎnr', 'Par rapport à Pékin, les loyers à Paris sont un peu plus chers.')],
   'criteres': ['跟 ou 和 + ville + 相比, en tête', 'Pas de second 比 dans la suite', 'L’écart après l’adjectif : 多了, 一点儿']},
  {'q': 'Vous écrivez à un ami : depuis votre arrivée en Chine, votre chinois progresse, ou bien le froid s’installe. Dites un de ces changements.',
   'verif': [{'type': 'un_parmi', 'v': ['一天比一天', '一年比一年', '一次比一次'], 'msg': 'Le rythme du changement : 一天比一天.'}],
   'modeles': [EX('我的中文一天比一天好了。', 'wǒ de Zhōng wén yì tiān bǐ yì tiān hǎo le', 'Mon chinois s’améliore de jour en jour.'),
               EX('这里的天气一天比一天冷了。', 'zhè lǐ de tiān qì yì tiān bǐ yì tiān lěng le', 'Ici, il fait de plus en plus froid, jour après jour.')],
   'criteres': ['一天比一天 devant l’adjectif', 'L’adjectif seul, sans 很', '了 en fin de phrase']},
  {'q': 'Vous attendez le bus depuis une demi-heure avec une amie. Proposez autre chose.',
   'verif': [{'type': 'contient', 'v': '不如', 'msg': 'La meilleure solution : 不如.'},
             {'type': 'un_parmi', 'v': ['吧', '呢'], 'msg': '吧 pour proposer, 呢 pour le dépit.'}],
   'modeles': [EX('等了半天了，我们不如打车吧。', 'děng le bàn tiān le, wǒ men bù rú dǎ chē ba', 'On attend depuis une éternité, on ferait mieux de prendre un taxi.', reg='oral'),
               EX('还不如走路去呢！', 'hái bù rú zǒu lù qù ne', 'Autant y aller à pied !', reg='oral')],
   'criteres': ['不如 devant l’action proposée', '吧 pour proposer, ou 还不如⋯呢 pour le dépit', 'Le sujet 我们 peut tomber']},
]

fiche = {
  'id': 'g405', 'hsk': 4, 'fam': 'phrase', 'th': ['avis', 'nourriture'],
  'title': 'Comparer encore : 不如, 跟⋯相比, 一天比一天, 一个比一个',
  'resume': 'Dire qu’une chose ne vaut pas l’autre (外卖不如自己做的), en quoi (这家饭馆不如那家好吃) et quand 不如 cède la place à 没有 ; proposer mieux (不如打车吧, 还不如自己做呢) ; poser le point de comparaison en tête (跟去年相比 ; à l’oral, 跟你比起来) ; dire un changement par étapes (一天比一天冷了) et un groupe où chacun excelle (一个比一个聪明).',
  'hsk3': [],
  'equiv': equiv,
  'steps': steps, 'tableau': tableau, 'piege': piege,
  'voir': ['g208', 'g311'],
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
    print('g405 — %d écrans, %d gabarits, %d phrases engendrées' % (len(steps), len(gabarits), tot))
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
