# -*- coding: utf-8 -*-
"""Leçon 3, HSK 2 : La famille (étape « famille »).

Contenu revu avec Ophélie le 16 décembre 2026 (doc projet
claude/lecon3-famille-hsk2-a-valider.md). Parties 1 et 2 dans
famille2_p1.py et famille2_p2.py. Lancer : python3 outils/lecons/famille2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lecon_lib import emettre, resume_de
from aides import *
from famille2_p1 import P1, NOMS1
from famille2_p2 import P2

# =====================================================================
# Partie 3 — À vous
# =====================================================================
P_, L_ = [('parent', 'Vous nommez un lien de parenté')], [('lieu', 'Vous dites où')]
CHAT3 = {'id': 'p3-chat', 'type': 'repondre', 'nom': 'Une amie vous écrit sur WeChat', 'court_nom': 'les messages WeChat', 'sous': 'Produire', 'comp': 'Interaction', 'min': 8, 'obj': 'parler de votre propre famille, en répondant aux questions d’une amie.',
    'contact': {'hz': '小林', 'av': '林', 'coul': '#3D7A69'},
    'consigne': ['Xiaolin (小林), une amie chinoise, vous pose des questions sur <b>votre</b> famille. Répondez avec vos vraies informations, ou inventez.', 'Écrivez votre réponse dans la case du bas, ou touchez le micro pour la dicter. Touchez <b>Envoyer</b>.',
                 'Le code vérifie que vous répondez à la question, puis l’IA relit la langue. Il vous manque un mot (« cousin », « belle-sœur »…) ? Écrivez-le en français dans la phrase : l’IA vous le donnera.'],
    'items': [
        OQ('你家有几口人？', 'Nǐ jiā yǒu jǐ kǒu rén?', 'Vous êtes combien dans ta famille ?', 'un nombre de personnes, avec 口', [('nombre', 'Vous donnez un nombre')], [], '我家有四口人。'),
        OQ('都有谁？', 'Dōu yǒu shéi?', 'Qui donc ?', 'les membres de la famille', P_, [], '爸爸、妈妈、我和我妹妹。'),
        OQ('你有没有姑姑？有几个？', 'Nǐ yǒu méi yǒu gū gu? Yǒu jǐ ge?', 'Tu as des tantes du côté de ton père ? Combien ?', '有 / 没有, et un nombre', [], [('有', 'Vous répondez avec 有 ou 没有')], '有，我有两个姑姑。'),
        OQ('你妈妈有哥哥弟弟吗？', 'Nǐ mā ma yǒu gē ge dì di ma?', 'Ta mère a des frères ?', '有 / 没有, et l’oncle maternel', [], [('有', 'Vous répondez avec 有 ou 没有')], '有，我有一个舅舅。'),
        OQ('你外公外婆在哪儿？', 'Nǐ wài gōng wài pó zài nǎr?', 'Où sont tes grands-parents maternels ?', 'un lieu, ou qu’ils ne sont plus là', [], [('在|没|不', 'Vous dites où ils sont, ou qu’ils ne sont plus là')], '他们在里昂。', aide=''),
        OQ('你们全家经常一起吃饭吗？', 'Nǐ men quán jiā jīng cháng yì qǐ chī fàn ma?', 'Toute ta famille mange souvent ensemble ?', 'oui ou non, et quand', [], [('经常|不|每|星期|月|年|是|对', 'Vous dites si c’est souvent')], '不经常，我们星期天一起吃饭。'),
        OQ('你家谁做的菜最好吃？', 'Nǐ jiā shéi zuò de cài zuì hǎo chī?', 'Chez toi, qui cuisine le mieux ?', 'une personne, avec 做的菜', P_, [('做的', 'Vous employez …做的')], '我奶奶做的菜最好吃。'),
        OQ('她做的什么最好吃？', 'Tā zuò de shén me zuì hǎo chī?', 'Quel est son meilleur plat ?', 'un plat', [('plat', 'Vous nommez un plat')], [], '她做的鱼最好吃。'),
        OQ('你家里谁最高？他是你什么人？', 'Nǐ jiā li shéi zuì gāo? Tā shì nǐ shén me rén?', 'Qui est le plus grand chez toi ? C’est qui pour toi ?', 'une personne et son lien', P_, [], '我叔叔最高，他是我爸爸的弟弟。'),
        OQ('你妈妈的生日是几月几号？', 'Nǐ mā ma de shēng rì shì jǐ yuè jǐ hào?', 'C’est quand, l’anniversaire de ta mère ?', 'une date', [('date', 'Vous donnez une date')], [], '我妈妈的生日是五月十号。'),
        OQ('那天你们做什么？', 'Nà tiān nǐ men zuò shén me?', 'Que faites-vous ce jour-là ?', 'une activité', [('verbe', 'Vous dites ce que vous faites')], [], '我们全家一起吃饭，还给她唱生日歌。'),
        OQ('你有没有全家的照片？给我看看吧！', 'Nǐ yǒu méi yǒu quán jiā de zhào piàn? Gěi wǒ kàn kan ba!', 'Tu as une photo de toute la famille ? Montre-moi !', 'oui ou non, et qui est sur la photo', [], [('有|好|没', 'Vous répondez à sa demande')], '有，你看，戴眼镜的是我爸爸。')]}

ORAL3 = {'id': 'p3-oral', 'type': 'serie', 'nom': 'Parler de la famille au micro', 'court_nom': 'parler de la famille', 'sous': 'Produire', 'comp': 'Production orale', 'min': 9, 'consigne': ['Trois étapes, au micro : d’abord une photo, puis votre famille, enfin les mots de l’oral.'], 'obj': 'dire qui est qui sur une photo, parler des vôtres, et employer les mots de l’oral.', 'etapes': [
    {'type': 'oral', 'nom': 'a · Qui est qui sur la photo ?', 'img': 'photo-xiaolin', 'consigne': ['Voici la famille de Xiaolin, à table. <b>À gauche</b>, son grand-père paternel, avec des lunettes, et sa grand-mère, aux cheveux courts. <b>À droite</b>, sa mère, aux cheveux longs, et son petit frère, sept ans.', 'Écoutez la question (bouton rouge), puis répondez au micro par une phrase complète.', C_VU], 'items': [
        OQ('这个戴眼镜的是谁？', 'Zhè ge dài yǎn jìng de shì shéi?', 'Qui est celui qui porte des lunettes ?', '小林的爷爷', [], [('爷爷', 'Vous dites 爷爷')], '他是小林的爷爷。'), OQ('这个短头发的女的是谁？', 'Zhè ge duǎn tóu fa de nǚ de shì shéi?', 'Qui est la femme aux cheveux courts ?', '小林的奶奶', [], [('奶奶', 'Vous dites 奶奶')], '她是小林的奶奶。'),
        OQ('长头发的这个呢？她是小林什么人？', 'Cháng tóu fa de zhè ge ne? Tā shì Xiǎo lín shén me rén?', 'Et celle aux cheveux longs ? C’est qui pour Xiaolin ?', '她妈妈', [], [('妈', 'Vous dites 妈妈')], '她是小林的妈妈。'), OQ('这个小孩儿是谁？几岁了？', 'Zhè ge xiǎo háir shì shéi? Jǐ suì le?', 'Qui est cet enfant ? Quel âge a-t-il ?', '小林的弟弟，七岁', [('nombre', 'Vous dites son âge')], [('弟弟', 'Vous dites 弟弟')], '他是小林的弟弟，七岁了。'),
        OQ('他们在做什么？', 'Tā men zài zuò shén me?', 'Que font-ils ?', 'ils mangent ensemble', [('verbe', 'Vous dites ce qu’ils font')], [], '他们一起吃饭。')]},
    {'type': 'oral', 'nom': 'b · Et chez vous ?', 'consigne': ['Maintenant, les questions portent sur <b>vous</b>. Répondez avec vos vraies informations, ou inventez si vous préférez.', 'Écoutez (bouton rouge), puis répondez au micro.', C_VU], 'items': [
        OQ('你家有几口人？都有谁？', 'Nǐ jiā yǒu jǐ kǒu rén? Dōu yǒu shéi?', 'Vous êtes combien ? Qui donc ?', 'un nombre, et les personnes', [('nombre', 'Vous donnez un nombre')] + P_, [], '我家有三口人：我爸爸、我妈妈和我。'), OQ('你外公外婆在哪儿？', 'Nǐ wài gōng wài pó zài nǎr?', 'Où sont vos grands-parents maternels ?', 'un lieu, ou qu’ils ne sont plus là', [], [('在|没|不', 'Vous dites où ils sont, ou qu’ils ne sont plus là')], '他们在法国。'),
        OQ('你家里谁戴眼镜？', 'Nǐ jiā li shéi dài yǎn jìng?', 'Qui porte des lunettes dans votre famille ?', 'une ou plusieurs personnes', [('parent', 'Vous dites qui')], [], '我爸爸戴眼镜，我也戴。'), OQ('你最喜欢谁做的菜？', 'Nǐ zuì xǐ huan shéi zuò de cài?', 'De qui préférez-vous la cuisine ?', '…做的菜', [('parent', 'Vous dites qui')], [('做的', 'Vous employez …做的')], '我最喜欢我外婆做的菜。'),
        OQ('你妈妈的弟弟，你叫他什么？', 'Nǐ mā ma de dì di, nǐ jiào tā shén me?', 'Le petit frère de votre mère, vous l’appelez comment ?', '舅舅', [], [('舅舅|舅', 'Vous dites 舅舅')], '我叫他舅舅。')]},
    {'type': 'oral', 'nom': 'c · Le dire comme à un ami', 'consigne': ['Vous entendez une phrase neutre. <b>Redites-la comme à un ami</b>, avec le mot de l’oral.', 'Vous n’avez ni mari ni femme ? Jouez le rôle : l’important est d’avoir dit ces mots une fois.', C_VU], 'items': [
        OQ('我丈夫今天上班。', 'Wǒ zhàng fu jīn tiān shàng bān.', 'Mon mari travaille aujourd’hui.', '我老公…, ou 我家那位…', [], [('老公|我家那位', 'Vous employez 老公 ou 我家那位')], '我老公今天上班。', sur='Redites-la comme à un ami'), OQ('我妻子很喜欢吃鱼。', 'Wǒ qī zi hěn xǐ huan chī yú.', 'Ma femme aime beaucoup le poisson.', '我老婆…, ou 我家那位…', [], [('老婆|我家那位', 'Vous employez 老婆 ou 我家那位')], '我老婆很喜欢吃鱼。', sur='Redites-la comme à un ami'),
        OQ('我外婆八十岁了。', 'Wǒ wài pó bā shí suì le.', 'Ma grand-mère a quatre-vingts ans.', '我姥姥… (Nord)', [], [('姥姥', 'Vous employez 姥姥')], '我姥姥八十岁了。', sur='Redites-la comme à Pékin'), OQ('她的孩子两岁了。', 'Tā de hái zi liǎng suì le.', 'Son enfant a deux ans.', '她的宝宝…', [], [('宝宝', 'Vous employez 宝宝')], '她的宝宝两岁了。', sur='Redites-la avec tendresse'),
        OQ('我妈妈说，你下次再来！', 'Wǒ mā ma shuō, nǐ xià cì zài lái!', 'Ma mère dit : reviens quand tu veux !', '我妈说…', [], [('我妈(?!妈)', 'Vous dites 我妈, en deux syllabes')], '我妈说，你下次再来！', sur='Redites-la comme Meiling')]}]}
LIBRE3 = {'id': 'p3-libre', 'type': 'oral_libre', 'nom': 'Raconter un moment en famille', 'court_nom': 'raconter un moment', 'sous': 'Produire', 'comp': 'Production orale', 'min': 4, 'duree_s': 50, 'obj': 'enchaîner deux ou trois faits, à l’oral, sur un moment passé en famille.',
    'consigne': ['Pensez à un repas, un anniversaire ou un dimanche en famille. Dites <b>trois à cinq phrases</b> : quand, chez qui, qui était là, ce que vous avez fait ou mangé.', 'Enchaînez avec 中午 / 下午, 也, 还, 都. Vous pouvez dire ce que quelqu’un a préparé : ……做的…….', 'Vous avez 50 secondes. 了 est bienvenu, mais jamais exigé.'], 'items': [
        OQ('上次你们全家一起吃饭，是什么时候？你们做什么了？', 'Shàng cì nǐ men quán jiā yì qǐ chī fàn, shì shén me shí hou? Nǐ men zuò shén me le?', 'La dernière fois que toute votre famille a mangé ensemble, c’était quand ? Qu’avez-vous fait ?', 'un petit récit : moment, personnes, deux faits enchaînés', [('moment', 'Vous dites quand'), ('parent', 'Vous parlez de quelqu’un de la famille')], [('也|还|都|然后', 'Vous enchaînez vos phrases')], '上个星期天，我们全家都去奶奶家了。中午我们吃了奶奶做的鱼，非常好吃。下午我和妹妹还唱歌了。')]}
CONV3 = {'id': 'p3-conv', 'type': 'conv', 'nom': 'Conversation : vos photos de famille', 'court_nom': 'la conversation', 'sous': 'Interagir', 'comp': 'Interaction', 'min': 6, 'tours': 6, 'tours_min': 4, 'obj': 'confirmer ou corriger quelqu’un qui devine mal, en expliquant le lien.',
    'consigne': ['Xiaolin regarde une photo de <b>votre</b> famille, sur votre téléphone. Comme Lao Wang, elle essaie de deviner qui est qui… et se trompe souvent.', 'Confirmez, ou corrigez en <b>expliquant le lien</b> : 不是，他是我舅舅，我妈妈的弟弟. Répondez au micro ou en écrivant.', 'Échangez au moins quatre fois, puis touchez <b>Terminer la conversation</b>.'],
    'ouverture': {'hz': '哇，这是你们全家的照片啊！这个戴眼镜的是你爷爷吧？', 'py': 'Wā, zhè shì nǐ men quán jiā de zhào piàn a! Zhè ge dài yǎn jìng de shì nǐ yé ye ba?'},
    'role': '你是小林，二十多岁，性格开朗，正在看朋友手机里的一张全家福。朋友是学中文的法国人（HSK 2 水平）。你喜欢猜照片上的人是谁，但是经常猜错。只说简单的普通话，句子短，用 HSK 1–2 的词和亲属称呼（爷爷、奶奶、外公、外婆、叔叔、伯伯、姑姑、舅舅、阿姨、哥哥、姐姐、弟弟、妹妹、老公、老婆）。每次指着照片上的一个人猜，比如：“这个长头发的是你姐姐吧？”“那这个小孩儿呢？是你弟弟？”对方说不是，你就说“哦，……！”，重复一下正确的关系，然后再猜下一个人。如果对方的亲属称呼和解释不一样（比如“舅舅，我爸爸的弟弟”），你就很自然地问一下：“你爸爸的弟弟？那是叔叔吧？”不要问什么时候结婚。只用中文回答，不用拼音，不用翻译，每次最多两句话。'}
TACHE3 = {'id': 'p3-tache', 'type': 'tache', 'nom': 'Tâche finale : votre 朋友圈', 'court_nom': 'la tâche finale', 'sous': 'Tâche finale', 'comp': 'Production écrite', 'min': 6, 'obj': 'publier le récit d’un moment en famille, comme Meiling.',
    'consigne': ['Vous venez de passer un moment en famille, et vous le racontez dans votre <b>朋友圈</b>. Relisez celui de Meiling si vous voulez.', 'Écrivez entre 40 et 80 caractères : <b>au moins deux faits enchaînés</b> (中午, 下午, 也, 还…), <b>deux personnes</b> désignées par leur lien avec vous, et <b>ce que quelqu’un a fait ou préparé</b> (……做的……).',
                 'Touchez <b>Vérifier mon message</b> : le code contrôle les points demandés, puis l’IA relit la langue et le naturel. Ensuite, une amie commentera.'],
    'de': 'Xiaolin vous écrit :', 'message': {'hz': '星期天你和家人做什么了？发个朋友圈吧！', 'py': 'Xīng qī tiān nǐ hé jiā rén zuò shén me le? Fā ge péng you quān ba!'}, 'min_car': 40, 'max_car': 80,
    'controles': [{'re': '爷爷|奶奶|外公|外婆|姥姥|姥爷|伯伯|叔叔|姑姑|舅舅|阿姨|爸|妈|哥哥|姐姐|弟弟|妹妹|儿子|女儿|老公|老婆|丈夫|妻子', 'min': 2, 'lab': 'Au moins deux personnes de la famille'}, {'re': '(做|买|画|写|唱|拍|包)的', 'lab': 'Ce que quelqu’un a fait (…做的, …买的)'}, {'re': '也|还|都|然后|下午|晚上|中午|早上|上午', 'min': 2, 'lab': 'Des faits enchaînés (中午, 下午, 也, 还, 都)'}],
    'ex': '昨天是我妈妈的生日，我们全家都去外婆家了。中午我们吃了外婆做的饺子，非常好吃！下午我给妈妈唱了生日歌，弟弟还画了一只猫。妈妈很高兴！',
    'consigne_ia': 'Publication 朋友圈 d’une apprenante francophone (HSK 2) : un moment passé en famille, deux faits enchaînés au moins, deux personnes avec leur lien de parenté, et ce que quelqu’un a fait ou préparé (……做的……). Corrige la langue et le naturel, en français, brièvement. Ne pénalise jamais l’absence de 了.'}
COMM3 = {'id': 'p3-commentaires', 'type': 'conv', 'nom': 'Répondre aux commentaires', 'court_nom': 'répondre aux commentaires', 'sous': 'Tâche finale', 'comp': 'Interaction', 'min': 3, 'tours': 2, 'tours_min': 2, 'avec': 'p3-tache', 'obj': 'répondre à une amie qui commente votre publication.',
    'consigne': ['Votre publication est en ligne, et Xiaolin la commente : elle pose des questions sur ce que vous avez raconté.', 'Répondez à <b>deux commentaires au moins</b>, brièvement, comme Meiling. Puis touchez <b>Terminer la conversation</b>.'],
    'ouverture': {'hz': '看到你的朋友圈了！那天都有谁啊？', 'py': 'Kàn dào nǐ de péng you quān le! Nà tiān dōu yǒu shéi a?'},
    'role': '你是小林，二十多岁，在朋友的朋友圈下面写评论。朋友是学中文的法国人（HSK 2 水平），她刚发了一个朋友圈，讲她和家人在一起的一天。你读了她写的内容，每次写一条很短的评论，问一个关于那天的问题（谁做的菜？最好吃的是什么？他是怎么来的？照片是谁拍的？），问题要和她写的内容有关系。用 HSK 1–2 的词。只用中文，不用拼音，不用翻译，每次一句话。'}
BILAN3 = {'id': 'p3-bilan', 'type': 'bilan', 'nom': 'Bilan de la leçon', 'sous': 'Bilan', 'comp': 'Production écrite', 'min': 1}
P3 = {'id': 'p3', 'titre': 'À vous', 'meta': 'Écrit, oral et conversation · ≈ 35 min', 'desc': 'Vous parlez de votre famille, puis vous publiez un vrai message.', 'fin': 'Vous savez parler de votre famille et raconter un moment passé ensemble.',
      'ouvre': {'mots': [], 'mots_aff': [], 'chars': [], 'gram': ['g331'], 'gram_aff': []}, 'acts': [CHAT3, ORAL3, LIBRE3, CONV3, TACHE3, COMM3, BILAN3]}

IMAGES = [
    IM('photo-ete', 'Photo de famille, l’été : une dizaine de personnes dans une cour, un grand-père à lunettes au centre, un bébé dans les bras.', 'Warm family photo scene in a Chinese courtyard in summer, about nine people of three generations standing and sitting together: an elderly man with glasses and an elderly woman seated in the middle, a tall man, a woman with short hair, a woman with long hair holding a toddler, light summer clothes, green trees.', 'Are there several people in the picture?|oui', 'Is there an elderly person?|oui', 'Is there any written text in the image?|non'),
    IM('photo-hiver', 'Photo de famille, l’hiver : des grands-parents assis, trois hommes, deux femmes et une petite fille, dans un salon.', 'Family group portrait in winter, eight people in sweaters in front of a plain light wall: an old grandfather and an old grandmother with grey hair seated on a sofa in the middle, three tall middle-aged men with short black hair standing behind them, two women standing beside them, one little girl in a red sweater in front.', 'Are there at least three adult men in the picture?|oui', 'Are there several people in the picture?|oui', 'Is there a child?|oui', 'Is there any written text in the image?|non'),
    IM('couverture', 'Une branche de prunier en fleurs devant des montagnes, au lever du jour.', 'Wide landscape, a plum blossom branch in front of misty blue mountains at dawn, soft colors, empty sky, no people.', 'Is there any written text in the image?|non', 'Is there a person in the image?|non'),
    IM('pyq-repas', 'Une grande table ronde couverte de plats chinois, avec un poisson au centre.', 'A large round family table full of Chinese home dishes seen from above, a whole steamed fish in the center, bowls and chopsticks.', 'Is there food on a table?|oui', 'Is there any written text in the image?|non'),
    IM('pyq-raviolis', 'Des raviolis faits à la main, sur une planche farinée.', 'Still life of many handmade Chinese crescent-shaped dumplings lined up on a floured wooden board, a small bowl of filling and a rolling pin beside them, nobody in the picture.', 'Are there dumplings in the image?|oui', 'Is there any written text in the image?|non'),
    IM('pyq-dessin', 'Un dessin d’enfant au crayon de couleur : un grand-père et une grand-mère qui se tiennent la main.', 'A naive child crayon drawing on white paper showing a smiling grandfather and grandmother holding hands, simple shapes, bright crayon colors, sun in the corner.', 'Is this a child drawing?|oui', 'Are there two people in the drawing?|oui', 'Is there any written text in the image?|non'),
    IM('photo-xiaolin', 'Une famille à table : à gauche, un grand-père à lunettes et une grand-mère aux cheveux courts ; à droite, une femme aux cheveux longs et un petit garçon.', 'A happy family of four, three adults and a single child, smiling, sitting side by side behind a dinner table with dishes, plain light wall behind them, seen from the front, from left to right: an old grandfather with round glasses and grey hair, an old grandmother with short curly white hair, pink blouse and pearl earrings, a mother with very long black hair and a purple sweater, one seven year old boy in a green sweater.', 'Are there exactly four people?|oui', 'Is there only one child in the picture?|oui', 'Are the people smiling?|oui', 'Is there an old man wearing glasses?|oui', 'Is there an old woman with short hair?|oui', 'Is there a woman with long black hair?|oui', 'Is there a young boy?|oui', 'Is there any written text in the image?|non'),
]

FA = ('famille',)
NOMS = ['李美玲', '美玲', '老王', '王哥', '李明', '小林', '大卫', '朵朵', '里昂', '南京'] + NOMS1
FORMES = {'不是不是': '不是', '我家那位': '我家那位'}
LEXIQUE = [
    X('爷爷', 'yé ye', 'grand-père (père du père)', 'nom', ['个', '位'], th=FA),
    X('奶奶', 'nǎi nai', 'grand-mère (mère du père)', 'nom', ['个', '位'], th=FA),
    X('外公', 'wài gōng', 'grand-père (père de la mère)', 'nom', ['个', '位'], th=FA),
    X('外婆', 'wài pó', 'grand-mère (mère de la mère)', 'nom', ['个', '位'], th=FA),
    X('姥姥', 'lǎo lao', 'grand-mère maternelle (mot du Nord)', 'nom', ['个', '位'], th=FA),
    X('姥爷', 'lǎo ye', 'grand-père maternel (mot du Nord)', 'nom', ['个', '位'], th=FA),
    X('伯伯', 'bó bo', 'oncle (frère aîné du père)', 'nom', ['个', '位'], th=FA),
    X('叔叔', 'shū shu', 'oncle (frère cadet du père) ; monsieur (dit par un enfant)', 'nom', ['个', '位'], th=FA),
    X('姑姑', 'gū gu', 'tante (sœur du père)', 'nom', ['个', '位'], th=FA),
    X('舅舅', 'jiù jiu', 'oncle (frère de la mère)', 'nom', ['个', '位'], th=FA),
    X('阿姨', 'ā yí', 'tante (sœur de la mère) ; madame (mère d’un ami, ou dit par un enfant)', 'nom', ['个', '位'], th=FA),
    X('丈夫', 'zhàng fu', 'mari', 'nom', ['个', '位'], th=FA),
    X('老公', 'lǎo gōng', 'mari (entre proches)', 'nom', ['个'], th=FA, ex=('我老公今天上班。', 'Wǒ lǎo gōng jīn tiān shàng bān.', 'Mon mari travaille aujourd’hui.')),
    X('老婆', 'lǎo po', 'femme, épouse (entre proches)', 'nom', ['个'], th=FA, ex=('我老婆很喜欢吃鱼。', 'Wǒ lǎo po hěn xǐ huan chī yú.', 'Ma femme aime beaucoup le poisson.')),
    X('我家那位', 'wǒ jiā nà wèi', 'ma moitié, mon conjoint (oral, pudique)', 'expr', th=FA, ex=('我家那位今天上班。', 'Wǒ jiā nà wèi jīn tiān shàng bān.', 'Ma moitié travaille aujourd’hui.')),
    X('宝宝', 'bǎo bao', 'bébé, petit bout', 'nom', ['个'], th=FA),
    X('儿子', 'ér zi', 'fils', 'nom', ['个'], th=FA),
    X('小孩儿', 'xiǎo háir', 'enfant', 'nom', ['个'], th=FA),
    X('小朋友', 'xiǎo péng yǒu', 'enfant (façon douce de s’adresser à lui)', 'nom', ['个', '位'], th=FA, ex=('小朋友，你几岁了？', 'Xiǎo péng yǒu, nǐ jǐ suì le?', 'Dis-moi, quel âge as-tu ?')),
    X('家人', 'jiā rén', 'la famille, les proches', 'nom', ['个', '位'], th=FA, ex=('我喜欢和家人一起吃饭。', 'Wǒ xǐ huan hé jiā rén yì qǐ chī fàn.', 'J’aime manger en famille.')),
    X('全家', 'quán jiā', 'toute la famille', 'nom', th=FA),
    X('家里', 'jiā li', 'à la maison ; dans la famille', 'nom', th=FA, ex=('你家里谁最高？', 'Nǐ jiā li shéi zuì gāo?', 'Qui est le plus grand dans ta famille ?')),
    X('妈', 'mā', 'maman (我妈 : ma mère, à l’oral)', 'nom', ['个'], th=FA),
    X('男', 'nán', 'masculin, homme', 'adj', th=('decrire', 'famille')),
    X('女', 'nǚ', 'féminin, femme', 'adj', th=('decrire', 'famille')),
    X('狗', 'gǒu', 'chien', 'nom', ['只', '条'], th=FA, ex=('他家有一只猫和一只狗。', 'Tā jiā yǒu yì zhī māo hé yì zhī gǒu.', 'Ils ont un chat et un chien.')),
    X('饺子', 'jiǎo zi', 'raviolis chinois', 'nom', ['个'], th=('nourriture',)),
    X('鱼', 'yú', 'poisson', 'nom', ['条'], th=('nourriture',)),
    X('画', 'huà', 'dessiner, peindre ; dessin', ['verbe', 'nom'], ['张'], th=('quotidien',)),
    X('画儿', 'huàr', 'dessin, peinture', 'nom', ['张'], th=('quotidien',), ex=('你会画画儿吗？', 'Nǐ huì huà huàr ma?', 'Tu sais dessiner ?')),
    X('拍', 'pāi', 'prendre (une photo) ; taper', 'verbe', th=('quotidien',)),
    X('发', 'fā', 'envoyer (un message, une photo)', 'verbe', th=('quotidien',)),
    X('朋友圈', 'péng you quān', 'fil d’actualité de WeChat (« cercle d’amis »)', 'nom', ['个', '条'], th=('quotidien',), ex=('看到你的朋友圈了！', 'Kàn dào nǐ de péng you quān le!', 'J’ai vu ta publication !')),
    X('看到', 'kàn dào', 'voir, apercevoir', 'verbe', ex=('看到你的朋友圈了！', 'Kàn dào nǐ de péng you quān le!', 'J’ai vu ta publication !')),
    X('上班', 'shàng bān', 'aller au travail, travailler', 'verbe', th=('travail', 'quotidien')),
    X('中午', 'zhōng wǔ', 'midi', 'nom', th=('temps',)),
    X('下午', 'xià wǔ', 'après-midi', 'nom', ['个'], th=('temps',)),
    X('上次', 'shàng cì', 'la dernière fois', 'nom', th=('temps',)),
    X('下次', 'xià cì', 'la prochaine fois', 'nom', th=('temps',)),
    X('号', 'hào', 'jour du mois ; numéro', 'nom', th=('temps',)),
    X('是不是', 'shì bu shì', 'est-ce que… ? n’est-ce pas ?', 'expr'),
    X('哇', 'wā', 'waouh !', 'expr', ex=('哇，这是你们全家的照片啊！', 'Wā, zhè shì nǐ men quán jiā de zhào piàn a!', 'Waouh, c’est la photo de toute ta famille !')),
    X('哟', 'yō', 'tiens ! (surprise)', 'expr'),
]

LECON = {
    'id': 'famille-2', 'source': 'famille2.py', 'etape': 'famille', 'theme': 'famille', 'hsk': 2, 'n': 3, 'cn': '第三课', 'titre': 'La famille',
    'bilan': 'Vous savez dire qui est qui dans une famille, des deux côtés, et raconter un moment passé ensemble.',
    'gram': [{'id': 'g331', 'nom': '奶奶做的菜', 'titre': 'Décrire devant le nom, avec 的'}],
    'cats': {
        'parent': {'mots': ['爷爷', '奶奶', '外公', '外婆', '姥姥', '姥爷', '伯伯', '叔叔', '姑姑', '舅舅', '阿姨', '爸', '妈', '哥', '姐', '弟', '妹', '儿子', '女儿', '孩子', '宝宝', '老公', '老婆', '丈夫', '妻子', '朋友', '我家那位', '家人', '我自己', '没有人']},
        'nombre': {'re': '[0-9一二三四五六七八九十两几]+|没有'}, 'lieu': {'re': '在.+'},
        'plat': {'mots': ['饺子', '鱼', '面', '饭', '菜', '肉', '鸡', '水果', '汤', '蛋', '包子', '茶', '咖啡', '蛋糕', '面包', '奶酪', '沙拉', '披萨', '火锅', '豆腐', '虾', '苹果', '土豆', '巧克力']},
        'verbe': {'re': '吃|喝|唱|画|做|看|去|来|玩|买|拍|说|聊|休息|睡|工作|学|走|打|游|送|过生日'},
        'heure': {'re': '[0-9一二三四五六七八九十两]+(点|:|：)|半'}, 'date': {'re': '[0-9一二三四五六七八九十]+月|[0-9一二三四五六七八九十]+[号日]|不知道'},
        'transport': {'mots': ['飞机', '火车', '高铁', '汽车', '车', '地铁', '船', '走路', '自行车']},
        'moment': {'mots': ['星期', '昨天', '前天', '上个月', '去年', '月', '周末', '生日', '年', '中午', '晚上', '以前']}},
    'parties': [P1, P2, P3], 'images': IMAGES, 'lexique': LEXIQUE, 'noms': NOMS, 'formes': FORMES,
    'lectures_ok': [('哦', 'ò'), ('欸', 'éi'), ('哟', 'yō'), ('哇', 'wā'), ('了', 'le'), ('教', 'jiāo'), ('长', 'cháng'), ('谁', 'shéi'), ('得', 'de'), ('地', 'de')],
}

def resume():
    return resume_de(LECON, {
        'n': 3, 'situations': 'Qui est qui ? · Dimanche · À vous', 'gram_court': '的 devant le nom', 'gram_txt': 'Décrire devant le nom : <span class="zh">我妈妈的弟弟, 奶奶做的菜</span>',
        'gram_long': 'Empiler les liens : <span class="zh">我妈妈的弟弟</span> · désigner une chose par celui qui l’a faite : <span class="zh">奶奶做的菜</span>',
        'mots_txt': '<span class="zh">爷爷, 奶奶, 外公, 外婆, 伯伯, 叔叔, 姑姑, 舅舅, 阿姨, 丈夫, 妻子, 生日</span>, et une révision du HSK 1',
        'objectifs': ['Dire qui est qui dans une famille, du côté du père et du côté de la mère', 'Montrer quelqu’un par un détail, et demander quel lien unit deux personnes', 'Raconter un moment en famille, et dire qui a fait quoi'],
        'gram': [{'id': 'g331', 'nom': '的 devant le nom', 'titre': 'Décrire devant le nom', 'ex': [M('他是我妈妈的弟弟。', 'Tā shì wǒ mā ma de dì di.', 'C’est le petit frère de ma mère.'), M('我喜欢奶奶做的菜。', 'Wǒ xǐ huan nǎi nai zuò de cài.', 'J’aime les plats que fait ma grand-mère.')]}],
        'mots': [M('爷爷', 'yé ye', 'grand-père paternel'), M('奶奶', 'nǎi nai', 'grand-mère paternelle'), M('外公', 'wài gōng', 'grand-père maternel'), M('外婆', 'wài pó', 'grand-mère maternelle'), M('伯伯', 'bó bo', 'oncle (frère aîné du père)'), M('叔叔', 'shū shu', 'oncle (frère cadet du père)'), M('姑姑', 'gū gu', 'tante (sœur du père)'), M('舅舅', 'jiù jiu', 'oncle (frère de la mère)'),
                 M('阿姨', 'ā yí', 'tante (sœur de la mère)'), M('丈夫', 'zhàng fu', 'mari'), M('妻子', 'qī zi', 'épouse'), M('小孩儿', 'xiǎo háir', 'enfant'), M('照片', 'zhào piàn', 'photo'), M('全家', 'quán jiā', 'toute la famille'), M('生日', 'shēng rì', 'anniversaire')],
        'oral': [dict(M('老公', 'lǎo gōng', 'mon mari'), neutre='丈夫'), dict(M('老婆', 'lǎo po', 'ma femme'), neutre='妻子'), dict(M('我家那位', 'wǒ jiā nà wèi', 'ma moitié'), neutre='我丈夫 / 我妻子'), dict(M('宝宝', 'bǎo bao', 'bébé, petit bout'), neutre='孩子'), dict(M('姥姥', 'lǎo lao', 'mamie (Nord, côté mère)'), neutre='外婆'), dict(M('姥爷', 'lǎo ye', 'papi (Nord, côté mère)'), neutre='外公')],
        'revision': ['爸爸', '妈妈', '哥哥', '姐姐', '弟弟', '妹妹', '儿子', '女儿', '孩子', '家', '家人', '口', '猫', '狗', '男朋友', '女朋友', '小朋友', '有', '没有'],
    })

if __name__ == '__main__':
    emettre(LECON, resume())
