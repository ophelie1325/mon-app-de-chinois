# -*- coding: utf-8 -*-
"""g411 — 把 et factitif, deuxième passage (HSK 4).
把 + O + V一V / V了V ; 把 + O + V了 (la chose disparaît) ; 把 + O + V (了) +
nombre de fois ou durée ; 把 + O + circonstant + V (好好, 轻轻, 都, 往前) ;
表扬 / 批评 + personne + ce qu’elle a fait ; 选⋯当 (请, 让⋯当) ;
使 + 人 / pronom + état, et 让人 à l’oral ; 将 = 把 écrit (reconnaissance) ;
écran oral.
Rappels d’une ligne : verbe jamais nu, négation devant 把 (g307) ; 让, 使 (g320) ;
将 du futur (g406).
Renvois : g307, g320, g318, g406.
Usage : python3 outils/fiches/g411.py [--banque] [--tout] [--poser]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gram_lib import *

# ---------------------------------------------------------------------
# Écrans
# ---------------------------------------------------------------------
steps = [
  ecran('把 + verbe redoublé : un petit coup', [
    'Vous savez que le verbe de 把 ne reste jamais nu (fiche 307). Un verbe redoublé suffit à le fermer : 你把房间<b>收拾收拾</b>吧 — <i>rangez un peu la chambre</i>. Le redoublement dit une action brève, sans grand effort (fiche 318).',
    'Avec un verbe d’une syllabe, on glisse 一 au milieu : 你把桌子<b>擦一擦</b> — <i>donnez un coup d’éponge sur la table</i>. Ce 一 se lit sans ton : <i>cā yi cā</i>.',
    'Pour une action passée, 了 se place entre les deux verbes : 他把桌子<b>擦了擦</b>，然后坐下来吃饭. On ne dit jamais 擦擦了.',
    'Le français dit « un coup de », « un peu » : passer un coup de balai. Le chinois redouble le verbe, et 把 garde l’objet devant : 你把地<b>扫一扫</b>.'],
    [EX('你把房间收拾收拾吧。', 'nǐ bǎ fáng jiān shōu shi shōu shi ba', 'Rangez un peu la chambre.', reg='oral'),
     EX('你把桌子擦一擦。', 'nǐ bǎ zhuō zi cā yi cā', 'Donnez un coup d’éponge sur la table.'),
     EX('他把桌子擦了擦，然后坐下来吃饭。', 'tā bǎ zhuō zi cā le cā, rán hòu zuò xià lái chī fàn', 'Il a donné un coup d’éponge sur la table, puis s’est assis pour manger.')],
    {'q': '« Rangez un peu la chambre » :', 'a': ['你把房间收拾收拾吧。', '你把房间收拾吧。'], 'ok': 0,
     'why': 'Le verbe de 把 ne reste pas nu : le redoublement le ferme.'}),

  ecran('把 + verbe + 了 : la chose disparaît', [
    'Certains verbes font disparaître l’objet : on le mange, on le vend, on le jette, on l’oublie. Avec eux, un simple 了 ferme la phrase : 我把那辆旧车<b>卖了</b> — <i>j’ai vendu la vieille voiture</i>.',
    'Ils sont peu nombreux et très fréquents : 吃, 喝, 卖, 扔, 忘, 丢, 删, 关. 我把那个人的名字<b>忘了</b> — <i>j’ai oublié le nom de cette personne</i>.',
    'À l’impératif, ce 了 est très courant : 把药<b>吃了</b>！ — <i>prenez votre médicament !</i> Il veut dire « que ce soit fait, et qu’on n’en parle plus ».',
    'Avec un verbe qui ne fait pas disparaître l’objet, le chinois préfère un résultat : 我把这本书看<b>完</b>了. Le français, lui, se contente du passé composé : « j’ai lu ce livre ».'],
    [EX('我把那辆旧车卖了。', 'wǒ bǎ nà liàng jiù chē mài le', 'J’ai vendu la vieille voiture.'),
     EX('我把那个人的名字忘了。', 'wǒ bǎ nà ge rén de míng zi wàng le', 'J’ai oublié le nom de cette personne.'),
     EX('把药吃了！', 'bǎ yào chī le', 'Prenez votre médicament !', reg='oral')],
    {'q': '« Prenez votre médicament ! » :', 'a': ['把药吃了！', '把药吃！'], 'ok': 0,
     'why': '吃 seul laisse le verbe nu ; 了 ferme la phrase.'}),

  ecran('把 + verbe + nombre de fois ou durée', [
    'Le verbe de 把 peut aussi se fermer sur un nombre de fois : 我把课文读了<b>三遍</b> — <i>j’ai lu le texte trois fois</i>. 遍 compte les passages du début à la fin.',
    'C’est très courant pour un travail refait : 他把这个句子说了<b>好几遍</b> — <i>il a répété cette phrase plusieurs fois</i>. 我把房间打扫了<b>一遍</b>.',
    'Une durée se place au même endroit, derrière le verbe. C’est la langue des recettes : 把面条煮<b>三分钟</b> — <i>faites cuire les nouilles trois minutes</i>.',
    'Le français place le nombre où il veut : « trois fois, j’ai lu ce texte ». En chinois, il suit le verbe, et l’objet reste devant avec 把 : 我把课文读了三遍, jamais 我把三遍课文读了.'],
    [EX('我把课文读了三遍。', 'wǒ bǎ kè wén dú le sān biàn', 'J’ai lu le texte trois fois.'),
     EX('他把这个句子说了好几遍。', 'tā bǎ zhè ge jù zi shuō le hǎo jǐ biàn', 'Il a répété cette phrase plusieurs fois.'),
     EX('我把房间打扫了一遍。', 'wǒ bǎ fáng jiān dǎ sǎo le yí biàn', 'J’ai fait le ménage dans la chambre.'),
     EX('把面条煮三分钟。', 'bǎ miàn tiáo zhǔ sān fēn zhōng', 'Faites cuire les nouilles trois minutes.')],
    {'q': '« J’ai lu le texte trois fois » :', 'a': ['我把课文读了三遍。', '我把三遍课文读了。'], 'ok': 0,
     'why': 'Le nombre de fois suit le verbe ; l’objet reste devant, avec 把.'}),

  ecran('把 + objet + manière + verbe', [
    'Un adverbe de manière se glisse entre l’objet et le verbe : 把衣服<b>好好</b>洗一洗 — <i>lavez bien ces vêtements</i>. 把门<b>轻轻</b>关上 — <i>fermez doucement la porte</i>.',
    '都 se place au même endroit, car il compte les éléments de l’objet : 我把作业<b>都</b>写完了 — <i>j’ai fini tous mes devoirs</i>.',
    'La direction aussi, avec 往 : 请把椅子<b>往前</b>拉一点儿 — <i>avancez un peu votre chaise</i>. 往前, 往后, 往左, 往右 viennent juste devant le verbe.',
    'Le français place l’adverbe après le verbe : « lavez-les bien ». Le chinois le met devant le verbe, après l’objet. La négation et les auxiliaires, eux, restent devant 把 (fiche 307) : 我<b>没</b>把作业写完.'],
    [EX('把衣服好好洗一洗。', 'bǎ yī fu hǎo hǎo xǐ yi xǐ', 'Lavez bien ces vêtements.'),
     EX('把门轻轻关上。', 'bǎ mén qīng qīng guān shang', 'Fermez doucement la porte.'),
     EX('我把作业都写完了。', 'wǒ bǎ zuò yè dōu xiě wán le', 'J’ai fini tous mes devoirs.'),
     EX('请把椅子往前拉一点儿。', 'qǐng bǎ yǐ zi wǎng qián lā yì diǎnr', 'Avancez un peu votre chaise, s’il vous plaît.')],
    {'q': '« Lavez bien ces vêtements » :', 'a': ['把衣服好好洗一洗。', '把衣服洗一洗好好。'], 'ok': 0,
     'why': 'L’adverbe de manière vient devant le verbe, après l’objet.'}),

  ecran('表扬, 批评 + personne + ce qu’elle a fait', [
    '<b>表扬</b> (féliciter) et <b>批评</b> (reprocher, critiquer) prennent la personne, puis ce qu’elle a fait, sans aucun mot entre les deux : 老师<b>表扬</b>他作业写得好 — <i>le professeur l’a félicité pour ses devoirs</i>.',
    '批评 se construit de la même façon : 经理<b>批评</b>他上班迟到 — <i>le directeur lui a reproché d’arriver en retard</i>. 妈妈<b>批评</b>我不听话.',
    'C’est le moule de 让 (fiche 320) : une personne au milieu, deux verbes de part et d’autre. Mais ici, la personne a déjà agi ; la suite dit pourquoi on la félicite ou on la blâme. 谢谢你帮我 suit le même ordre.',
    'Le français dit « féliciter quelqu’un <i>pour</i> », « reprocher à quelqu’un <i>de</i> ». Le chinois n’a ni « pour » ni « de » : 表扬他作业写得好, jamais 表扬他为了作业写得好.'],
    [EX('老师表扬他作业写得好。', 'lǎo shī biǎo yáng tā zuò yè xiě de hǎo', 'Le professeur l’a félicité pour ses devoirs.'),
     EX('经理批评他上班迟到。', 'jīng lǐ pī píng tā shàng bān chí dào', 'Le directeur lui a reproché d’arriver en retard.'),
     EX('妈妈批评我不听话。', 'mā ma pī píng wǒ bù tīng huà', 'Maman m’a grondé parce que je n’obéissais pas.'),
     EX('谢谢你帮我。', 'xiè xie nǐ bāng wǒ', 'Merci de m’avoir aidé.', reg='oral')],
    {'q': '« Le directeur lui a reproché d’arriver en retard » :', 'a': ['经理批评他上班迟到。', '经理批评他为了上班迟到。'], 'ok': 0,
     'why': 'Ni « pour » ni « de » : la personne, puis ce qu’elle a fait.'}),

  ecran('选⋯当 : choisir quelqu’un comme', [
    '<b>选</b> (choisir, élire) prend la personne, puis <b>当</b> et le rôle : 大家<b>选</b>他<b>当</b>班长 — <i>tout le monde l’a élu délégué de classe</i>. 他 est celui qu’on choisit, et celui qui sera délégué.',
    '当 se lit <i>dāng</i>, premier ton : « servir de », « faire office de ». Le même moule marche avec 请 : 我们<b>请</b>她<b>当</b>翻译 — <i>nous lui avons demandé de servir d’interprète</i>.',
    'Avec 让, on désigne sans élire : 老师<b>让</b>我<b>当</b>组长 — <i>le professeur m’a nommé chef de groupe</i>. Avec 选, on choisit parmi plusieurs : 公司<b>选</b>她<b>当</b>代表.',
    'Le français dit « élire quelqu’un président », ou « le choisir <i>comme</i> chef ». Le chinois ne traduit pas « comme » : il met 当 devant le rôle. Jamais 选他班长, ni 选他作为班长 en conversation.'],
    [EX('大家选他当班长。', 'dà jiā xuǎn tā dāng bān zhǎng', 'Tout le monde l’a élu délégué de classe.'),
     EX('我们请她当翻译。', 'wǒ men qǐng tā dāng fān yì', 'Nous lui avons demandé de servir d’interprète.'),
     EX('老师让我当组长。', 'lǎo shī ràng wǒ dāng zǔ zhǎng', 'Le professeur m’a nommé chef de groupe.'),
     EX('公司选她当代表。', 'gōng sī xuǎn tā dāng dài biǎo', 'L’entreprise l’a choisie comme représentante.')],
    {'q': '« Tout le monde l’a élu délégué de classe » :', 'a': ['大家选他当班长。', '大家选他班长。'], 'ok': 0,
     'why': '当 se place devant le rôle.'}),

  ecran('使人, 使我 : l’effet d’une chose', [
    'Vous connaissez 使 (fiche 320) : une chose produit un effet sur quelqu’un. Avec <b>人</b>, l’effet vaut pour tout le monde : 这个地方<b>使人</b>很放松 — <i>cet endroit détend</i>.',
    'Avec un pronom, l’effet touche une personne précise : 这次旅行<b>使我</b>明白了很多 — <i>ce voyage m’a fait comprendre beaucoup de choses</i>.',
    'Le sujet de 使 reste une chose, un fait, une parole ; jamais une personne qui donne un ordre : 他的话<b>使我们</b>很感动 — <i>ses paroles nous ont beaucoup touchés</i>.',
    '使 sonne écrit. En conversation, 让 le remplace : 这个地方<b>让人</b>很放松. Le français dit « rendre », « faire » ; le chinois écrit 使 et parle avec 让.'],
    [EX('这个地方使人很放松。', 'zhè ge dì fang shǐ rén hěn fàng sōng', 'Cet endroit détend.', note='À l’oral : 这个地方让人很放松.'),
     EX('这次旅行使我明白了很多。', 'zhè cì lǚ xíng shǐ wǒ míng bai le hěn duō', 'Ce voyage m’a fait comprendre beaucoup de choses.'),
     EX('他的话使我们很感动。', 'tā de huà shǐ wǒ men hěn gǎn dòng', 'Ses paroles nous ont beaucoup touchés.')],
    {'q': '« Cet endroit détend », en conversation :', 'a': ['这个地方让人很放松。', '这个地方使人放松一下。'], 'ok': 0,
     'why': 'À l’oral, 让 remplace 使 ; derrière, un état, pas une action.'}),

  ecran('À lire : 将, le 把 de l’écrit', [
    'Dans les consignes, les avis et la presse, <b>将</b> remplace 把 : 请<b>将</b>手机关闭 — <i>veuillez éteindre votre téléphone</i>. Même ordre : 将, l’objet, puis le verbe.',
    'À l’écrit, un verbe de deux syllabes peut fermer seul la phrase, comme 关闭. Le plus souvent, il est suivi d’un lieu ou d’une personne : 请<b>将</b>表格交给前台 — <i>remettez le formulaire à l’accueil</i>.',
    'Ne le confondez pas avec le 将 du futur (fiche 406) : 会议将在明天举行. Le 将 de 把 est suivi d’un nom, puis du verbe ; le 将 du futur, directement du verbe ou d’un moment.',
    'Le français écrit et parle de la même façon : « mettez les déchets dans la poubelle ». Le chinois change d’outil : 请<b>将</b>垃圾放进垃圾桶 sur l’affiche, 把垃圾扔了 à la maison.'],
    [EX('请将手机关闭。', 'qǐng jiāng shǒu jī guān bì', 'Veuillez éteindre votre téléphone.', note='À l’oral : 把手机关了吧.'),
     EX('请将表格交给前台。', 'qǐng jiāng biǎo gé jiāo gěi qián tái', 'Remettez le formulaire à l’accueil.', note='À l’oral : 把表格给前台就行了.'),
     EX('请将垃圾放进垃圾桶。', 'qǐng jiāng lā jī fàng jìn lā jī tǒng', 'Mettez les déchets dans la poubelle.', note='À l’oral : 把垃圾扔了吧.')],
    {'q': 'Sur une affiche, 请将手机关闭. Entre amis, on dit :', 'a': ['把手机关了吧。', '将手机关了吧。'], 'ok': 0,
     'why': '将 appartient à l’écrit ; à l’oral, c’est 把.'}),

  ecran('À l’oral — 快把饭吃了, 把东西都带上, 把话说清楚', [
    'Pour presser quelqu’un : <b>快把饭吃了</b> — <i>finis vite ton repas</i>. Le 了 dit « que ce soit fait ».',
    'Pour un coup de propre avant une visite : <b>把房间收拾收拾</b>，客人快到了 — <i>range un peu la chambre, les invités arrivent</i>.',
    'Pour ne rien oublier en partant : <b>把东西都带上</b> — <i>prends bien toutes tes affaires</i>. 都 compte les affaires, il se place après elles.',
    'Pour exiger une explication : <b>把话说清楚</b> — <i>explique-toi clairement</i>. Et pour proposer quelqu’un : 让他当组长吧.'],
    [EX('快把饭吃了。', 'kuài bǎ fàn chī le', 'Finis vite ton repas.', reg='oral'),
     EX('把房间收拾收拾，客人快到了。', 'bǎ fáng jiān shōu shi shōu shi, kè rén kuài dào le', 'Range un peu la chambre, les invités arrivent.', reg='oral'),
     EX('把东西都带上。', 'bǎ dōng xi dōu dài shang', 'Prends bien toutes tes affaires.', reg='oral'),
     EX('把话说清楚。', 'bǎ huà shuō qīng chu', 'Explique-toi clairement.', reg='oral'),
     EX('让他当组长吧。', 'ràng tā dāng zǔ zhǎng ba', 'Qu’il soit chef de groupe.', reg='oral')],
    {'q': 'Vos invités arrivent bientôt, et la chambre est en désordre :', 'a': ['把房间收拾收拾吧。', '把房间收拾吧。'], 'ok': 0,
     'why': 'Le verbe redoublé ferme la phrase et adoucit la demande.'},
    reg='oral'),
]

# ---------------------------------------------------------------------
# Tableau, piège
# ---------------------------------------------------------------------
tableau = {'cols': ['Construction', 'Exemple', 'Ce qu’elle fait'], 'rows': [
  ['把 + O + VV', '你把房间收拾收拾吧', 'Un peu, sans effort'],
  ['把 + O + V一V', '你把桌子擦一擦', 'Verbe d’une syllabe'],
  ['把 + O + V了V', '他把桌子擦了擦', 'Le même, au passé'],
  ['把 + O + V了 (disparition)', '我把那辆旧车卖了', 'Vendu, mangé, jeté, oublié'],
  ['把 + O + V了！', '把药吃了！', 'Que ce soit fait (impératif)'],
  ['把 + O + V完了', '我把这本书看完了', 'Verbe sans disparition : un résultat'],
  ['把 + O + V了 + 遍', '我把课文读了三遍', 'Combien de passages'],
  ['把 + O + V了 + 好几遍', '他把这个句子说了好几遍', 'Plusieurs fois'],
  ['把 + O + V + durée', '把面条煮三分钟', 'Combien de temps (recettes)'],
  ['把 + O + 好好 + V', '把衣服好好洗一洗', 'La manière, devant le verbe'],
  ['把 + O + 轻轻 + V', '把门轻轻关上', 'Doucement'],
  ['把 + O + 都 + V', '我把作业都写完了', 'Tous les éléments de l’objet'],
  ['把 + O + 往前 + V', '请把椅子往前拉一点儿', 'La direction, devant le verbe'],
  ['没 + 把 + O + V (fiche 307)', '我没把作业写完', 'La négation reste devant 把'],
  ['表扬 + personne + ce qu’elle a fait', '老师表扬他作业写得好', 'Féliciter pour'],
  ['批评 + personne + ce qu’elle a fait', '经理批评他上班迟到', 'Reprocher de'],
  ['谢谢 + personne + verbe', '谢谢你帮我', 'Le même ordre'],
  ['选 + personne + 当 + rôle', '大家选他当班长', 'Élire, choisir comme'],
  ['请 + personne + 当 + rôle', '我们请她当翻译', 'Demander de servir de'],
  ['让 + personne + 当 + rôle', '老师让我当组长', 'Nommer, désigner'],
  ['chose + 使人 + état', '这个地方使人很放松', 'L’effet sur tout le monde (écrit)'],
  ['chose + 使我 + changement', '这次旅行使我明白了很多', 'L’effet sur quelqu’un (écrit)'],
  ['chose + 让人 + état', '这个地方让人很放松', 'Le même, en conversation'],
  ['请将 + O + V (écrit)', '请将手机关闭', 'À lire ; à l’oral, 把'],
  ['将 + O + 交给 + personne (écrit)', '请将表格交给前台', 'À lire'],
  ['快把 + O + V了 (oral)', '快把饭吃了', 'Presser quelqu’un'],
  ['把 + O + 都 + 带上 (oral)', '把东西都带上', 'Ne rien oublier'],
  ['把话说清楚 (oral)', '把话说清楚', 'Exiger une explication'],
]}

piege = {
  'bad': {'hz': '你把桌子擦吧。', 'py': 'nǐ bǎ zhuō zi cā ba'},
  'good': {'hz': '你把桌子擦一擦吧。', 'py': 'nǐ bǎ zhuō zi cā yi cā ba'},
  'why': 'En français, le verbe seul suffit : « essuyez la table ». Avec 把, le chinois exige de dire ce qui arrive à l’objet, et le verbe nu ne le dit pas. Fermez-le toujours : par un redoublement (擦一擦, un petit coup), un résultat (擦干净), un nombre de fois (擦了两遍), ou un 了 si l’objet disparaît (把药吃了). 你把桌子擦吧 reste en suspens.'}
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
  B([('你', 'nǐ'), ('把房间', 'bǎ fáng jiān'), ('收拾收拾', 'shōu shi shōu shi'), ('吧', 'ba'), '。'], 2, 'Rangez un peu la chambre.', reg='oral'),
  B([('你', 'nǐ'), ('把桌子', 'bǎ zhuō zi'), ('擦一擦', 'cā yi cā'), '。'], 2, 'Donnez un coup d’éponge sur la table.'),
  B([('他', 'tā'), ('把桌子', 'bǎ zhuō zi'), ('擦了擦', 'cā le cā'), '，', ('然后', 'rán hòu'), ('坐下来吃饭', 'zuò xià lái chī fàn'), '。'], 2, 'Il a donné un coup d’éponge sur la table, puis s’est assis pour manger.'),
  B([('我', 'wǒ'), ('把', 'bǎ'), ('那辆旧车', 'nà liàng jiù chē'), ('卖了', 'mài le'), '。'], 1, 'J’ai vendu la vieille voiture.'),
  B([('我', 'wǒ'), ('把那个人的名字', 'bǎ nà ge rén de míng zi'), ('忘了', 'wàng le'), '。'], 2, 'J’ai oublié le nom de cette personne.'),
  B([('把药', 'bǎ yào'), ('吃了', 'chī le'), '！'], 1, 'Prenez votre médicament !', reg='oral'),
  B([('我', 'wǒ'), ('把课文', 'bǎ kè wén'), ('读了', 'dú le'), ('三遍', 'sān biàn'), '。'], 3, 'J’ai lu le texte trois fois.'),
  B([('把面条', 'bǎ miàn tiáo'), ('煮', 'zhǔ'), ('三分钟', 'sān fēn zhōng'), '。'], 2, 'Faites cuire les nouilles trois minutes.'),
  B([('把衣服', 'bǎ yī fu'), ('好好', 'hǎo hǎo'), ('洗一洗', 'xǐ yi xǐ'), '。'], 1, 'Lavez bien ces vêtements.'),
  B([('我', 'wǒ'), ('把作业', 'bǎ zuò yè'), ('都', 'dōu'), ('写完了', 'xiě wán le'), '。'], 2, 'J’ai fini tous mes devoirs.'),
  B([('请', 'qǐng'), ('把椅子', 'bǎ yǐ zi'), ('往前', 'wǎng qián'), ('拉一点儿', 'lā yì diǎnr'), '。'], 2, 'Avancez un peu votre chaise, s’il vous plaît.'),
  B([('老师', 'lǎo shī'), ('表扬', 'biǎo yáng'), ('他', 'tā'), ('作业写得好', 'zuò yè xiě de hǎo'), '。'], 1, 'Le professeur l’a félicité pour ses devoirs.'),
  B([('经理', 'jīng lǐ'), ('批评', 'pī píng'), ('他', 'tā'), ('上班迟到', 'shàng bān chí dào'), '。'], 1, 'Le directeur lui a reproché d’arriver en retard.'),
  B([('大家', 'dà jiā'), ('选他', 'xuǎn tā'), ('当', 'dāng'), ('班长', 'bān zhǎng'), '。'], 2, 'Tout le monde l’a élu délégué de classe.'),
  B([('我们', 'wǒ men'), ('请', 'qǐng'), ('她', 'tā'), ('当翻译', 'dāng fān yì'), '。'], 1, 'Nous lui avons demandé de servir d’interprète.'),
  B([('这个地方', 'zhè ge dì fang'), ('使', 'shǐ'), ('人', 'rén'), ('很放松', 'hěn fàng sōng'), '。'], 1, 'Cet endroit détend.'),
  B([('请', 'qǐng'), ('将', 'jiāng'), ('手机', 'shǒu jī'), ('关闭', 'guān bì'), '。'], 1, 'Veuillez éteindre votre téléphone (écrit).'),
  B([('把话', 'bǎ huà'), ('说清楚', 'shuō qīng chu'), '。'], 1, 'Explique-toi clairement.', reg='oral'),
]
leurres = ['比', '连', '而是', '随着', '关于', '按照', '正在', '除了', '既然', '尽管', '于是', '如果']
equiv = [['往', '向'], ['使', '让'], ['将', '把']]

# ---------------------------------------------------------------------
# Gabarits
# ---------------------------------------------------------------------
gabarits = []

# 1. Écran 1 — 你 / 你们 + 把 + O + VV / V一V + 吧
gabarits.append(gab(
  [S('s'), T('把', 'bǎ'), S('o'), S('v'), T('吧', 'ba'), P('。')],
  '… un petit coup de … sur ….',
  {'s': liste(('你', 'nǐ', 'toi'), ('你们', 'nǐ men', 'vous')),
   'o': col(('房间', 'fáng jiān', 'la chambre'), ('桌子', 'zhuō zi', 'la table'), ('衣服', 'yī fu', 'les vêtements'),
            ('菜', 'cài', 'le plat'), ('地', 'dì', 'le sol'), ('这个问题', 'zhè ge wèn tí', 'cette question'),
            ('汤', 'tāng', 'la soupe'), ('厨房', 'chú fáng', 'la cuisine'), ('这篇文章', 'zhè piān wén zhāng', 'cet article'),
            ('自行车', 'zì xíng chē', 'le vélo'), ('冰箱', 'bīng xiāng', 'le réfrigérateur'), ('鞋', 'xié', 'les chaussures')),
   'v': col(('收拾收拾', 'shōu shi shōu shi', 'ranger un peu'), ('擦一擦', 'cā yi cā', 'essuyer'), ('洗一洗', 'xǐ yi xǐ', 'laver'),
            ('尝一尝', 'cháng yi cháng', 'goûter'), ('扫一扫', 'sǎo yi sǎo', 'balayer'), ('想一想', 'xiǎng yi xiǎng', 'réfléchir à'),
            ('热一热', 'rè yi rè', 'réchauffer'), ('打扫打扫', 'dǎ sǎo dǎ sǎo', 'nettoyer un peu'), ('改一改', 'gǎi yi gǎi', 'retoucher'),
            ('修一修', 'xiū yi xiū', 'réparer'), ('整理整理', 'zhěng lǐ zhěng lǐ', 'mettre de l’ordre dans'), ('刷一刷', 'shuā yi shuā', 'brosser'))},
  [['o', 'v']], ['s']))

# 2. Écran 1 — sujet + 把 + O + V了V，suite
gabarits.append(gab(
  [S('s'), T('把', 'bǎ'), S('o'), S('v'), P('，'), S('r'), P('。')],
  '… a … un peu …, puis ….',
  {'s': liste(('他', 'tā', 'il'), ('她', 'tā', 'elle'), ('妈妈', 'mā ma', 'maman')),
   'o': col(('桌子', 'zhuō zi', 'la table'), ('头发', 'tóu fa', 'ses cheveux'), ('汤', 'tāng', 'la soupe'),
            ('手', 'shǒu', 'ses mains'), ('门', 'mén', 'la porte'), ('饭', 'fàn', 'le repas'),
            ('鞋', 'xié', 'ses chaussures'), ('地', 'dì', 'le sol'), ('身上的雪', 'shēn shang de xuě', 'la neige sur ses vêtements'),
            ('包', 'bāo', 'son sac'), ('杯子', 'bēi zi', 'le verre'), ('被子', 'bèi zi', 'la couette')),
   'v': col(('擦了擦', 'cā le cā', 'essuyé'), ('梳了梳', 'shū le shū', 'coiffé'), ('尝了尝', 'cháng le cháng', 'goûté'),
            ('洗了洗', 'xǐ le xǐ', 'lavé'), ('推了推', 'tuī le tuī', 'poussé'), ('热了热', 'rè le rè', 'réchauffé'),
            ('擦了擦', 'cā le cā', 'ciré'), ('扫了扫', 'sǎo le sǎo', 'balayé'), ('拍了拍', 'pāi le pāi', 'secoué'),
            ('翻了翻', 'fān le fān', 'fouillé'), ('洗了洗', 'xǐ le xǐ', 'rincé'), ('叠了叠', 'dié le dié', 'plié')),
   'r': col(('然后坐下来吃饭', 'rán hòu zuò xià lái chī fàn', 's’est assis pour manger'), ('就去上班了', 'jiù qù shàng bān le', 'est parti travailler'), ('说有点儿咸', 'shuō yǒu diǎnr xián', 'l’a trouvée un peu salée'),
            ('就开始做饭', 'jiù kāi shǐ zuò fàn', 'a commencé à cuisiner'), ('没推开', 'méi tuī kāi', 'n’a pas pu l’ouvrir'), ('就给孩子吃了', 'jiù gěi hái zi chī le', 'l’a donné à l’enfant'),
            ('就出门了', 'jiù chū mén le', 'est sorti'), ('又把桌子擦了擦', 'yòu bǎ zhuō zi cā le cā', 'a essuyé la table'), ('就进屋了', 'jiù jìn wū le', 'est entré'),
            ('没找到钥匙', 'méi zhǎo dào yào shi', 'n’a pas trouvé les clés'), ('给我倒了杯茶', 'gěi wǒ dào le bēi chá', 'm’a servi un thé'), ('就下楼了', 'jiù xià lóu le', 'est descendu'))},
  [['o', 'v', 'r']], ['s']))

# 3. Écran 2 — sujet + 把 + O + V了 (la chose disparaît)
gabarits.append(gab(
  [S('s'), T('把', 'bǎ'), S('o'), S('v'), T('了', 'le'), P('。')],
  '… a … ….',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('我朋友', 'wǒ péng you', 'mon ami')),
   'o': col(('那辆旧车', 'nà liàng jiù chē', 'la vieille voiture'), ('那个人的名字', 'nà ge rén de míng zi', 'le nom de cette personne'), ('旧报纸', 'jiù bào zhǐ', 'les vieux journaux'),
            ('剩下的蛋糕', 'shèng xià de dàn gāo', 'le reste du gâteau'), ('那瓶牛奶', 'nà píng niú nǎi', 'la bouteille de lait'), ('那些照片', 'nà xiē zhào piàn', 'ces photos'),
            ('钥匙', 'yào shi', 'les clés'), ('那件旧衣服', 'nà jiàn jiù yī fu', 'le vieux vêtement'), ('电视', 'diàn shì', 'la télévision'),
            ('这个工作', 'zhè ge gōng zuò', 'ce travail'), ('药', 'yào', 'le médicament'), ('那封信', 'nà fēng xìn', 'cette lettre')),
   'v': col(('卖', 'mài', 'vendu'), ('忘', 'wàng', 'oublié'), ('扔', 'rēng', 'jeté'),
            ('吃', 'chī', 'mangé'), ('喝', 'hē', 'bu'), ('删', 'shān', 'effacé'),
            ('丢', 'diū', 'perdu'), ('送人', 'sòng rén', 'donné'), ('关', 'guān', 'éteint'),
            ('辞', 'cí', 'quitté'), ('吃', 'chī', 'pris'), ('烧', 'shāo', 'brûlé'))},
  [['o', 'v']], ['s']))

# 4. Écran 2 — 快 / 赶紧 / 你先 + 把 + O + V了！ (oral)
gabarits.append(gab(
  [S('k'), T('把', 'bǎ'), S('o'), S('v'), T('了', 'le'), P('！')],
  '… … ce … !',
  {'k': liste(('快', 'kuài', 'vite'), ('赶紧', 'gǎn jǐn', 'dépêche-toi'), ('你先', 'nǐ xiān', 'd’abord')),
   'o': col(('药', 'yào', 'le médicament'), ('牛奶', 'niú nǎi', 'le lait'), ('手机', 'shǒu jī', 'le téléphone'),
            ('电视', 'diàn shì', 'la télévision'), ('这些垃圾', 'zhè xiē lā jī', 'ces déchets'), ('这杯水', 'zhè bēi shuǐ', 'ce verre d’eau'),
            ('那条消息', 'nà tiáo xiāo xi', 'ce message'), ('灯', 'dēng', 'la lumière'), ('剩下的饭', 'shèng xià de fàn', 'le reste du repas'),
            ('这碗汤', 'zhè wǎn tāng', 'ce bol de soupe'), ('空调', 'kōng tiáo', 'la climatisation'), ('这些旧衣服', 'zhè xiē jiù yī fu', 'ces vieux vêtements')),
   'v': col(('吃', 'chī', 'prends'), ('喝', 'hē', 'bois'), ('关', 'guān', 'éteins'),
            ('关', 'guān', 'éteins'), ('扔', 'rēng', 'jette'), ('喝', 'hē', 'bois'),
            ('删', 'shān', 'efface'), ('关', 'guān', 'éteins'), ('吃', 'chī', 'finis'),
            ('喝', 'hē', 'bois'), ('关', 'guān', 'éteins'), ('扔', 'rēng', 'jette'))},
  [['o', 'v']], ['k'], reg='oral'))

# 5. Écran 3 — sujet + 把 + O + V了 + 遍
gabarits.append(gab(
  [S('s'), T('把', 'bǎ'), S('o'), S('v'), T('了', 'le'), S('n'), P('。')],
  '… a … … … fois.',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('她', 'tā', 'elle')),
   'n': liste(('两遍', 'liǎng biàn', 'deux fois'), ('三遍', 'sān biàn', 'trois fois'), ('好几遍', 'hǎo jǐ biàn', 'plusieurs fois')),
   'o': col(('课文', 'kè wén', 'le texte'), ('这个句子', 'zhè ge jù zi', 'cette phrase'), ('作业', 'zuò yè', 'les devoirs'),
            ('房间', 'fáng jiān', 'la chambre'), ('这部电影', 'zhè bù diàn yǐng', 'ce film'), ('这首歌', 'zhè shǒu gē', 'cette chanson'),
            ('这封邮件', 'zhè fēng yóu jiàn', 'ce courriel'), ('这些生词', 'zhè xiē shēng cí', 'ces mots nouveaux'), ('衣服', 'yī fu', 'les vêtements'),
            ('这个问题', 'zhè ge wèn tí', 'cette question'), ('这个故事', 'zhè ge gù shi', 'cette histoire'), ('计划', 'jì huà', 'le projet')),
   'v': col(('读', 'dú', 'lu'), ('说', 'shuō', 'dit'), ('检查', 'jiǎn chá', 'vérifié'),
            ('打扫', 'dǎ sǎo', 'nettoyé'), ('看', 'kàn', 'vu'), ('听', 'tīng', 'écouté'),
            ('写', 'xiě', 'écrit'), ('念', 'niàn', 'lu à voix haute'), ('洗', 'xǐ', 'lavé'),
            ('解释', 'jiě shì', 'expliqué'), ('讲', 'jiǎng', 'raconté'), ('改', 'gǎi', 'modifié'))},
  [['o', 'v']], ['s', 'n']))

# 6. Écran 3 — 先把 + O + V + durée (recette)
gabarits.append(gab(
  [T('先', 'xiān'), T('把', 'bǎ'), S('o'), S('v'), S('d'), P('。')],
  'D’abord, faites … … pendant ….',
  {'o': col(('米', 'mǐ', 'le riz'), ('面条', 'miàn tiáo', 'les nouilles'), ('鸡蛋', 'jī dàn', 'les œufs'),
            ('肉', 'ròu', 'la viande'), ('饺子', 'jiǎo zi', 'les raviolis'), ('豆子', 'dòu zi', 'les haricots'),
            ('包子', 'bāo zi', 'les brioches'), ('汤', 'tāng', 'la soupe'), ('鱼', 'yú', 'le poisson'),
            ('衣服', 'yī fu', 'les vêtements'), ('茶', 'chá', 'le thé'), ('菜', 'cài', 'les légumes')),
   'v': col(('泡', 'pào', 'tremper'), ('煮', 'zhǔ', 'cuire'), ('煮', 'zhǔ', 'cuire'),
            ('炖', 'dùn', 'mijoter'), ('煮', 'zhǔ', 'cuire'), ('泡', 'pào', 'tremper'),
            ('蒸', 'zhēng', 'cuire à la vapeur'), ('热', 'rè', 'réchauffer'), ('蒸', 'zhēng', 'cuire à la vapeur'),
            ('泡', 'pào', 'tremper'), ('泡', 'pào', 'infuser'), ('洗', 'xǐ', 'laver')),
   'd': col(('半个小时', 'bàn ge xiǎo shí', 'une demi-heure'), ('三分钟', 'sān fēn zhōng', 'trois minutes'), ('八分钟', 'bā fēn zhōng', 'huit minutes'),
            ('两个小时', 'liǎng ge xiǎo shí', 'deux heures'), ('十分钟', 'shí fēn zhōng', 'dix minutes'), ('一个晚上', 'yí ge wǎn shang', 'une nuit'),
            ('十五分钟', 'shí wǔ fēn zhōng', 'quinze minutes'), ('两分钟', 'liǎng fēn zhōng', 'deux minutes'), ('十分钟', 'shí fēn zhōng', 'dix minutes'),
            ('二十分钟', 'èr shí fēn zhōng', 'vingt minutes'), ('三分钟', 'sān fēn zhōng', 'trois minutes'), ('两遍', 'liǎng biàn', 'deux fois'))},
  [['o', 'v', 'd']], []))

# 7. Écran 4 — 请 / 你 + 把 + O + manière + V
gabarits.append(gab(
  [S('s'), T('把', 'bǎ'), S('o'), S('a'), S('v'), P('。')],
  '… … … … (la manière avant le verbe).',
  {'s': liste(('请', 'qǐng', 's’il vous plaît'), ('你', 'nǐ', 'toi')),
   'o': col(('衣服', 'yī fu', 'les vêtements'), ('门', 'mén', 'la porte'), ('这些字', 'zhè xiē zì', 'ces caractères'),
            ('鸡蛋', 'jī dàn', 'les œufs'), ('这个问题', 'zhè ge wèn tí', 'cette question'), ('菜', 'cài', 'les légumes'),
            ('杯子', 'bēi zi', 'le verre'), ('孩子', 'hái zi', 'l’enfant'), ('牛奶', 'niú nǎi', 'le lait'),
            ('这件事', 'zhè jiàn shì', 'cette affaire'), ('箱子', 'xiāng zi', 'la valise'), ('合同', 'hé tong', 'le contrat')),
   'a': col(('好好', 'hǎo hǎo', 'bien'), ('轻轻', 'qīng qīng', 'doucement'), ('认真', 'rèn zhēn', 'soigneusement'),
            ('慢慢', 'màn màn', 'lentement'), ('好好', 'hǎo hǎo', 'bien'), ('仔细', 'zǐ xì', 'avec soin'),
            ('小心', 'xiǎo xīn', 'prudemment'), ('轻轻', 'qīng qīng', 'doucement'), ('慢慢', 'màn màn', 'lentement'),
            ('慢慢', 'màn màn', 'calmement'), ('小心', 'xiǎo xīn', 'prudemment'), ('仔细', 'zǐ xì', 'attentivement')),
   'v': col(('洗一洗', 'xǐ yi xǐ', 'laver'), ('关上', 'guān shang', 'fermer'), ('写一遍', 'xiě yí biàn', 'recopier'),
            ('放进锅里', 'fàng jìn guō lǐ', 'mettre dans la marmite'), ('想一想', 'xiǎng yi xiǎng', 'réfléchir'), ('洗干净', 'xǐ gān jìng', 'laver'),
            ('放在桌子上', 'fàng zài zhuō zi shang', 'poser sur la table'), ('放到床上', 'fàng dào chuáng shang', 'poser sur le lit'), ('倒进杯子里', 'dào jìn bēi zi lǐ', 'verser dans le verre'),
            ('说清楚', 'shuō qīng chu', 'expliquer'), ('搬下来', 'bān xià lái', 'descendre'), ('看一遍', 'kàn yí biàn', 'relire'))},
  [['o', 'a', 'v']], ['s']))

# 8. Écran 4 — sujet + 把 + O + 都 + V résultat + 了
gabarits.append(gab(
  [S('s'), T('把', 'bǎ'), S('o'), T('都', 'dōu'), S('v'), T('了', 'le'), P('。')],
  '… a … tous les / toutes les ….',
  {'s': liste(('我', 'wǒ', 'je'), ('他', 'tā', 'il'), ('我们', 'wǒ men', 'nous')),
   'o': col(('作业', 'zuò yè', 'devoirs'), ('衣服', 'yī fu', 'vêtements'), ('菜', 'cài', 'plats'),
            ('钱', 'qián', 'argent'), ('东西', 'dōng xi', 'affaires'), ('照片', 'zhào piàn', 'photos'),
            ('窗户', 'chuāng hu', 'fenêtres'), ('书', 'shū', 'livres'), ('灯', 'dēng', 'lumières'),
            ('啤酒', 'pí jiǔ', 'bières'), ('旧报纸', 'jiù bào zhǐ', 'vieux journaux'), ('椅子', 'yǐ zi', 'chaises')),
   'v': col(('写完', 'xiě wán', 'fini'), ('洗干净', 'xǐ gān jìng', 'lavé'), ('吃光', 'chī guāng', 'mangé'),
            ('花完', 'huā wán', 'dépensé'), ('收拾好', 'shōu shi hǎo', 'rangé'), ('删掉', 'shān diào', 'effacé'),
            ('打开', 'dǎ kāi', 'ouvert'), ('放回去', 'fàng huí qù', 'remis en place'), ('关掉', 'guān diào', 'éteint'),
            ('喝完', 'hē wán', 'bu'), ('扔掉', 'rēng diào', 'jeté'), ('搬出去', 'bān chū qù', 'sorti'))},
  [['o', 'v']], ['s']))

# 9. Écran 5 — sujet + 表扬 / 批评 + personne + ce qu’elle a fait
gabarits.append(gab(
  [S('s'), S('b'), S('p'), S('a'), P('。')],
  '… a … … pour / de ….',
  {'p': liste(('他', 'tā', 'lui'), ('她', 'tā', 'elle'), ('我', 'wǒ', 'moi')),
   's': col(('老师', 'lǎo shī', 'le professeur'), ('经理', 'jīng lǐ', 'le directeur'), ('妈妈', 'mā ma', 'maman'),
            ('老师', 'lǎo shī', 'le professeur'), ('经理', 'jīng lǐ', 'le directeur'), ('爸爸', 'bà ba', 'papa'),
            ('老板', 'lǎo bǎn', 'le patron'), ('老师', 'lǎo shī', 'le professeur'), ('医生', 'yī shēng', 'le médecin'),
            ('妈妈', 'mā ma', 'maman'), ('教练', 'jiào liàn', 'l’entraîneur'), ('经理', 'jīng lǐ', 'le directeur')),
   'b': col(('表扬', 'biǎo yáng', 'félicité'), ('批评', 'pī píng', 'reproché'), ('批评', 'pī píng', 'grondé'),
            ('批评', 'pī píng', 'reproché'), ('表扬', 'biǎo yáng', 'félicité'), ('表扬', 'biǎo yáng', 'félicité'),
            ('批评', 'pī píng', 'reproché'), ('表扬', 'biǎo yáng', 'félicité'), ('批评', 'pī píng', 'reproché'),
            ('表扬', 'biǎo yáng', 'félicité'), ('批评', 'pī píng', 'reproché'), ('批评', 'pī píng', 'reproché')),
   'a': col(('作业写得好', 'zuò yè xiě de hǎo', 'ses devoirs bien faits'), ('上班迟到', 'shàng bān chí dào', 'son retard au travail'), ('不听话', 'bù tīng huà', 'sa désobéissance'),
            ('上课说话', 'shàng kè shuō huà', 'ses bavardages en classe'), ('工作认真', 'gōng zuò rèn zhēn', 'son sérieux au travail'), ('懂事', 'dǒng shì', 'sa sagesse'),
            ('没把事情做好', 'méi bǎ shì qing zuò hǎo', 'le travail mal fait'), ('帮助同学', 'bāng zhù tóng xué', 'l’aide aux camarades'), ('不按时吃药', 'bú àn shí chī yào', 'les médicaments mal pris'),
            ('把房间收拾得很干净', 'bǎ fáng jiān shōu shi de hěn gān jìng', 'la chambre bien rangée'), ('训练不努力', 'xùn liàn bù nǔ lì', 'le manque d’effort à l’entraînement'), ('说话太随便', 'shuō huà tài suí biàn', 'son langage trop désinvolte'))},
  [['s', 'b', 'a']], ['p']))

# 10. Écran 6 — sujet + 选 / 请 / 让 + personne + 当 + rôle
gabarits.append(gab(
  [S('s'), S('v'), S('p'), T('当', 'dāng'), S('r'), P('。')],
  '… a … … comme ….',
  {'p': liste(('他', 'tā', 'lui'), ('她', 'tā', 'elle')),
   's': col(('大家', 'dà jiā', 'tout le monde'), ('我们', 'wǒ men', 'nous'), ('老师', 'lǎo shī', 'le professeur'),
            ('公司', 'gōng sī', 'l’entreprise'), ('他们', 'tā men', 'ils'), ('同学们', 'tóng xué men', 'les camarades'),
            ('老板', 'lǎo bǎn', 'le patron'), ('我们', 'wǒ men', 'nous'), ('学校', 'xué xiào', 'l’école'),
            ('大家', 'dà jiā', 'tout le monde'), ('导演', 'dǎo yǎn', 'le réalisateur'), ('朋友们', 'péng you men', 'les amis')),
   'v': col(('选', 'xuǎn', 'élu'), ('请', 'qǐng', 'demandé'), ('让', 'ràng', 'nommé'),
            ('选', 'xuǎn', 'choisi'), ('请', 'qǐng', 'demandé'), ('选', 'xuǎn', 'élu'),
            ('让', 'ràng', 'nommé'), ('选', 'xuǎn', 'choisi'), ('请', 'qǐng', 'engagé'),
            ('让', 'ràng', 'désigné'), ('选', 'xuǎn', 'choisi'), ('请', 'qǐng', 'demandé')),
   'r': col(('班长', 'bān zhǎng', 'délégué de classe'), ('翻译', 'fān yì', 'interprète'), ('组长', 'zǔ zhǎng', 'chef de groupe'),
            ('代表', 'dài biǎo', 'représentant'), ('导游', 'dǎo yóu', 'guide'), ('队长', 'duì zhǎng', 'capitaine'),
            ('经理', 'jīng lǐ', 'directeur'), ('主持人', 'zhǔ chí rén', 'présentateur'), ('老师', 'lǎo shī', 'professeur'),
            ('裁判', 'cái pàn', 'arbitre'), ('主角', 'zhǔ jué', 'rôle principal'), ('摄影师', 'shè yǐng shī', 'photographe'))},
  [['s', 'v', 'r']], ['p']))

# 11. Écran 7 — chose + 使 / 让 + 人 / 我 / 我们 + état
gabarits.append(gab(
  [S('o'), S('c'), S('p'), S('e'), P('。')],
  '… rend … ….',
  {'c': liste(('使', 'shǐ', 'rend (écrit)'), ('让', 'ràng', 'rend')),
   'p': liste(('人', 'rén', 'on'), ('我', 'wǒ', 'moi'), ('我们', 'wǒ men', 'nous')),
   'o': col(('这个地方', 'zhè ge dì fang', 'cet endroit'), ('他的话', 'tā de huà', 'ses paroles'), ('这个消息', 'zhè ge xiāo xi', 'cette nouvelle'),
            ('这次旅行', 'zhè cì lǚ xíng', 'ce voyage'), ('这部电影', 'zhè bù diàn yǐng', 'ce film'), ('这种天气', 'zhè zhǒng tiān qì', 'ce temps'),
            ('这样的结果', 'zhè yàng de jié guǒ', 'un tel résultat'), ('他的态度', 'tā de tài du', 'son attitude'), ('这个问题', 'zhè ge wèn tí', 'ce problème'),
            ('老师的鼓励', 'lǎo shī de gǔ lì', 'les encouragements du professeur'), ('这种音乐', 'zhè zhǒng yīn yuè', 'cette musique'), ('那场比赛', 'nà chǎng bǐ sài', 'ce match')),
   'e': col(('很放松', 'hěn fàng sōng', 'détendu'), ('很感动', 'hěn gǎn dòng', 'ému'), ('很高兴', 'hěn gāo xìng', 'heureux'),
            ('很难忘', 'hěn nán wàng', 'inoubliable'), ('很难过', 'hěn nán guò', 'triste'), ('很不舒服', 'hěn bù shū fu', 'mal à l’aise'),
            ('很失望', 'hěn shī wàng', 'déçu'), ('很生气', 'hěn shēng qì', 'en colère'), ('很头疼', 'hěn tóu téng', 'embarrassé'),
            ('很有信心', 'hěn yǒu xìn xīn', 'confiant'), ('很想睡觉', 'hěn xiǎng shuì jiào', 'somnolent'), ('很紧张', 'hěn jǐn zhāng', 'tendu'))},
  [['o', 'e']], ['c', 'p']))

# 12. Écran 9 — 把 + O + V (fermé)，raison (oral)
gabarits.append(gab(
  [T('把', 'bǎ'), S('o'), S('v'), P('，'), S('r'), P('。')],
  '… …, ….',
  {'r': liste(('客人快到了', 'kè rén kuài dào le', 'les invités arrivent'), ('妈妈马上就回来了', 'mā ma mǎ shàng jiù huí lái le', 'maman rentre bientôt'), ('一会儿有人来', 'yí huìr yǒu rén lái', 'quelqu’un vient tout à l’heure')),
   'o': col(('房间', 'fáng jiān', 'la chambre'), ('桌子', 'zhuō zi', 'la table'), ('地', 'dì', 'le sol'),
            ('厨房', 'chú fáng', 'la cuisine'), ('碗', 'wǎn', 'les bols'), ('垃圾', 'lā jī', 'les déchets'),
            ('电视', 'diàn shì', 'la télévision'), ('鞋', 'xié', 'les chaussures'), ('衣服', 'yī fu', 'les vêtements'),
            ('水果', 'shuǐ guǒ', 'les fruits'), ('茶', 'chá', 'le thé'), ('玩具', 'wán jù', 'les jouets')),
   'v': col(('收拾收拾', 'shōu shi shōu shi', 'range un peu'), ('擦一擦', 'cā yi cā', 'essuie'), ('扫一扫', 'sǎo yi sǎo', 'balaie'),
            ('打扫打扫', 'dǎ sǎo dǎ sǎo', 'nettoie un peu'), ('洗一洗', 'xǐ yi xǐ', 'lave'), ('扔了', 'rēng le', 'jette'),
            ('关了', 'guān le', 'éteins'), ('放好', 'fàng hǎo', 'range'), ('收起来', 'shōu qǐ lái', 'range'),
            ('洗一洗', 'xǐ yi xǐ', 'lave'), ('泡好', 'pào hǎo', 'prépare'), ('收好', 'shōu hǎo', 'range'))},
  [['o', 'v']], ['r'], reg='oral'))

# ---------------------------------------------------------------------
# Transformations (9), 改错 (8), réemplois (4)
# ---------------------------------------------------------------------
def TR(consigne, de, vers, fr, reg=None):
    d = {'consigne': consigne, 'de': EX(*de), 'vers': {'seg': seg(*vers), 'fr': fr}}
    if reg:
        d['reg'] = reg
    return d

transfo = [
  TR('Adoucissez la demande avec un verbe redoublé', ('你把桌子擦干净。', 'nǐ bǎ zhuō zi cā gān jìng', 'Essuie bien la table.'),
     [('你', 'nǐ'), ('把桌子', 'bǎ zhuō zi'), ('擦一擦', 'cā yi cā'), ('吧', 'ba'), '。'], 'Donne donc un coup d’éponge sur la table.', reg='oral'),
  TR('Racontez-le au passé', ('你把头发梳一梳。', 'nǐ bǎ tóu fa shū yi shū', 'Coiffe-toi un peu.'),
     [('她', 'tā'), ('把头发', 'bǎ tóu fa'), ('梳了梳', 'shū le shū'), '，', ('就', 'jiù'), ('出门了', 'chū mén le'), '。'], 'Elle s’est donné un coup de peigne, et elle est sortie.'),
  TR('Dites-le avec 把', ('我读了三遍课文。', 'wǒ dú le sān biàn kè wén', 'J’ai lu trois fois le texte.'),
     [('我', 'wǒ'), ('把课文', 'bǎ kè wén'), ('读了', 'dú le'), ('三遍', 'sān biàn'), '。'], 'J’ai lu le texte trois fois.'),
  TR('Mettez l’objet devant, avec 把', ('面条煮三分钟。', 'miàn tiáo zhǔ sān fēn zhōng', 'Les nouilles, trois minutes de cuisson.'),
     [('先', 'xiān'), ('把面条', 'bǎ miàn tiáo'), ('煮', 'zhǔ'), ('三分钟', 'sān fēn zhōng'), '。'], 'Faites d’abord cuire les nouilles trois minutes.'),
  TR('Ajoutez « bien », avec 好好', ('把衣服洗一洗。', 'bǎ yī fu xǐ yi xǐ', 'Lave ces vêtements.'),
     [('把衣服', 'bǎ yī fu'), ('好好', 'hǎo hǎo'), ('洗一洗', 'xǐ yi xǐ'), '。'], 'Lave bien ces vêtements.'),
  TR('Dites « tous », avec 都', ('我写完了作业。', 'wǒ xiě wán le zuò yè', 'J’ai fini mes devoirs.'),
     [('我', 'wǒ'), ('把作业', 'bǎ zuò yè'), ('都', 'dōu'), ('写完了', 'xiě wán le'), '。'], 'J’ai fini tous mes devoirs.'),
  TR('Dites-le en une phrase, avec 表扬', ('他作业写得好，老师表扬了他。', 'tā zuò yè xiě de hǎo, lǎo shī biǎo yáng le tā', 'Ses devoirs étaient bien faits, le professeur l’a félicité.'),
     [('老师', 'lǎo shī'), ('表扬', 'biǎo yáng'), ('他', 'tā'), ('作业写得好', 'zuò yè xiě de hǎo'), '。'], 'Le professeur l’a félicité pour ses devoirs.'),
  TR('Dites-le avec 选⋯当', ('他当了班长，是大家选的。', 'tā dāng le bān zhǎng, shì dà jiā xuǎn de', 'Il est devenu délégué de classe : c’est tout le monde qui l’a élu.'),
     [('大家', 'dà jiā'), ('选他', 'xuǎn tā'), ('当', 'dāng'), ('班长', 'bān zhǎng'), '。'], 'Tout le monde l’a élu délégué de classe.'),
  TR('Dites-le en conversation', ('请将手机关闭。', 'qǐng jiāng shǒu jī guān bì', 'Veuillez éteindre votre téléphone.'),
     [('把手机', 'bǎ shǒu jī'), ('关了', 'guān le'), ('吧', 'ba'), '。'], 'Éteins ton téléphone.', reg='oral'),
]

def FX(toks, bad, bon, why):
    s = seg(*toks)
    assert s[bad]['p']
    return {'seg': s, 'bad': bad, 'bon': bon, 'why': why}

fixes = [
  FX([('你', 'nǐ'), ('把桌子', 'bǎ zhuō zi'), ('擦', 'cā'), ('吧', 'ba'), '。'], 2, '你把桌子擦一擦吧。',
     'Le verbe de 把 ne reste jamais nu : redoublez-le, ou ajoutez un résultat.'),
  FX([('他', 'tā'), ('把桌子', 'bǎ zhuō zi'), ('擦擦了', 'cā ca le'), '。'], 2, '他把桌子擦了擦。',
     'Au passé, 了 se place entre les deux verbes : 擦了擦.'),
  FX([('我', 'wǒ'), ('把药', 'bǎ yào'), ('吃', 'chī'), '。'], 2, '我把药吃了。',
     '吃 fait disparaître l’objet : 了 suffit, mais il est nécessaire.'),
  FX([('我', 'wǒ'), ('把三遍', 'bǎ sān biàn'), ('课文', 'kè wén'), ('读了', 'dú le'), '。'], 1, '我把课文读了三遍。',
     'Le nombre de fois suit le verbe ; 把 garde seulement l’objet.'),
  FX([('把衣服', 'bǎ yī fu'), ('洗一洗', 'xǐ yi xǐ'), ('好好', 'hǎo hǎo'), '。'], 2, '把衣服好好洗一洗。',
     'L’adverbe de manière se place devant le verbe, après l’objet.'),
  FX([('请', 'qǐng'), ('把椅子', 'bǎ yǐ zi'), ('拉', 'lā'), ('往前', 'wǎng qián'), ('一点儿', 'yì diǎnr'), '。'], 3, '请把椅子往前拉一点儿。',
     'La direction, avec 往, vient devant le verbe.'),
  FX([('经理', 'jīng lǐ'), ('批评他', 'pī píng tā'), ('为了', 'wèi le'), ('上班迟到', 'shàng bān chí dào'), '。'], 2, '经理批评他上班迟到。',
     '« Reprocher de » : ni « pour » ni « de » en chinois ; la faute suit directement la personne.'),
  FX([('大家', 'dà jiā'), ('选他', 'xuǎn tā'), ('作为', 'zuò wéi'), ('班长', 'bān zhǎng'), '。'], 2, '大家选他当班长。',
     '« Comme » ne se traduit pas : en conversation, 当 se place devant le rôle.'),
]

reemploi = [
  {'q': 'Vos invités arrivent dans une heure. Demandez à votre colocataire de ranger un peu le salon.',
   'verif': [{'type': 'contient', 'v': '把', 'msg': 'L’objet devant, avec 把.'},
             {'type': 'un_parmi', 'v': ['收拾收拾', '打扫打扫', '擦一擦', '扫一扫'], 'msg': 'Fermez le verbe par un redoublement : 收拾收拾.'}],
   'modeles': [EX('客人一个小时以后到，你把客厅收拾收拾吧。', 'kè rén yí ge xiǎo shí yǐ hòu dào, nǐ bǎ kè tīng shōu shi shōu shi ba', 'Les invités arrivent dans une heure, range un peu le salon.', reg='oral'),
               EX('你把客厅打扫打扫吧，客人快到了。', 'nǐ bǎ kè tīng dǎ sǎo dǎ sǎo ba, kè rén kuài dào le', 'Nettoie un peu le salon, les invités arrivent.', reg='oral')],
   'criteres': ['把 + le salon', 'Un verbe redoublé, jamais nu', '吧 pour adoucir la demande']},
  {'q': 'Expliquez à un ami comment faire cuire des œufs : combien de minutes ?',
   'verif': [{'type': 'contient', 'v': '把鸡蛋', 'msg': 'Les œufs devant, avec 把.'},
             {'type': 'contient', 'v': '分钟', 'msg': 'La durée derrière le verbe : ⋯分钟.'}],
   'modeles': [EX('把鸡蛋煮八分钟就好了。', 'bǎ jī dàn zhǔ bā fēn zhōng jiù hǎo le', 'Fais cuire les œufs huit minutes, et c’est prêt.', reg='oral'),
               EX('先把水烧开，再把鸡蛋煮十分钟。', 'xiān bǎ shuǐ shāo kāi, zài bǎ jī dàn zhǔ shí fēn zhōng', 'Fais d’abord bouillir l’eau, puis cuire les œufs dix minutes.')],
   'criteres': ['把 + les œufs', 'La durée après le verbe', 'Pas de 了 dans une consigne']},
  {'q': 'Racontez que votre directeur vous a félicité(e) aujourd’hui, et pourquoi.',
   'verif': [{'type': 'contient', 'v': '表扬', 'msg': 'Féliciter : 表扬.'},
             {'type': 'contient', 'v': '表扬我', 'msg': 'La personne juste après 表扬.'}],
   'modeles': [EX('今天经理表扬我工作认真。', 'jīn tiān jīng lǐ biǎo yáng wǒ gōng zuò rèn zhēn', 'Aujourd’hui, le directeur m’a félicité(e) pour mon sérieux.'),
               EX('今天经理表扬我把报告写得很好。', 'jīn tiān jīng lǐ biǎo yáng wǒ bǎ bào gào xiě de hěn hǎo', 'Aujourd’hui, le directeur m’a félicité(e) pour mon rapport.')],
   'criteres': ['表扬 + 我', 'Ce que vous avez fait, juste après', 'Pas de 为了']},
  {'q': 'Votre équipe doit choisir un représentant. Proposez votre collègue.',
   'verif': [{'type': 'contient', 'v': '当代表', 'msg': 'Le rôle, avec 当 devant : 当代表.'},
             {'type': 'un_parmi', 'v': ['选', '让'], 'msg': 'Choisir ou désigner : 选, 让.'}],
   'modeles': [EX('我们选他当代表吧。', 'wǒ men xuǎn tā dāng dài biǎo ba', 'Choisissons-le comme représentant.', reg='oral'),
               EX('让她当代表吧，她中文说得最好。', 'ràng tā dāng dài biǎo ba, tā zhōng wén shuō de zuì hǎo', 'Qu’elle soit notre représentante : c’est elle qui parle le mieux chinois.', reg='oral')],
   'criteres': ['选 ou 让 + la personne', '当 devant le rôle', 'Pas de « comme »']},
]

fiche = {
  'id': 'g411', 'hsk': 4, 'fam': 'phrase', 'th': ['logement', 'travail'],
  'title': '把 et factitif, deuxième passage : 收拾收拾, 卖了, 读了三遍, 好好洗, 表扬他, 选他当, 使人, 将',
  'resume': 'Fermer le verbe de 把 par un redoublement (擦一擦, 擦了擦), un simple 了 quand l’objet disparaît (卖了, 吃了), un nombre de fois ou une durée (读了三遍, 煮三分钟) ; placer la manière, 都 et la direction entre l’objet et le verbe ; féliciter ou reprocher (表扬, 批评 + personne + action) ; choisir quelqu’un comme (选⋯当) ; dire l’effet d’une chose (使人, 让人) ; lire 将, le 把 de l’écrit.',
  'hsk3': [],
  'equiv': equiv,
  'steps': steps, 'tableau': tableau, 'piege': piege,
  'voir': ['g307', 'g320', 'g318', 'g406'],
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
# Garde-fou : le verbe de 把 jamais nu en fin de phrase
for g in gabarits:
    for s in tirages(g, None):
        h = hz(s)
        assert not re.search('把[^，。！]*(?<![了一])[擦洗扫煮卖吃]。', h), h
err = controles(fiche)
assert not err, '\n'.join(err)

if __name__ == '__main__':
    tot = sum(combos(g) for g in gabarits)
    print('g411 — %d écrans, %d gabarits, %d phrases engendrées' % (len(steps), len(gabarits), tot))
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
