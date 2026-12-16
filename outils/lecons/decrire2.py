# -*- coding: utf-8 -*-
"""Leçon 2, HSK 2 : Présenter et décrire quelqu’un (étape « decrire »).

Contenu validé par Ophélie le 11 décembre 2026 (doc projet
claude/lecon2-decrire-hsk2-valide.md). Parties 1 et 2 dans decrire2_p1.py
et decrire2_p2.py. Lancer : python3 outils/lecons/decrire2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lecon_lib import emettre, resume_de
from aides import *
from decrire2_p1 import P1, IMAGES
from decrire2_p2 import P2

# =====================================================================
# Partie 3 — À vous
# =====================================================================
ECRIT3 = {'id': 'p3-ecrit', 'type': 'ecrit', 'nom': 'Le portrait de quelqu’un que vous connaissez', 'court_nom': 'votre portrait', 'sous': 'Produire', 'comp': 'Production écrite', 'min': 7, 'obj': 'décrire une personne de votre entourage : son physique, puis sa façon de faire.',
    'consigne': ['Choisissez <b>une vraie personne</b> : un ami, un parent, un collègue. Remplissez d’abord sa fiche. Elle n’est pas notée : elle prépare la suite.', 'Ensuite, complétez <b>dix phrases</b> sur elle : cinq sur le physique, cinq sur ce qu’elle fait bien ou mal. Les phrases disent 他 : pour une femme, pensez 她, la réponse est la même.',
                 'Touchez <b>Vérifier</b>. Si votre réponse est juste mais imprévue, l’IA la relit. Si vous pensez avoir raison, touchez <b>Je pense que c’est juste</b>.'],
    'profil_titre': 'Sa fiche', 'profil': [{'lab': 'Qui est-ce ?', 'ph': '我朋友'}, {'lab': 'Taille et silhouette', 'ph': '很高，很瘦'}, {'lab': 'Cheveux', 'ph': '短头发，黑色的'}, {'lab': 'Yeux, lunettes', 'ph': '咖啡色的，戴眼镜'}, {'lab': 'Ce qu’il ou elle fait bien, et mal', 'ph': '做饭做得很好，开车开得太快……', 'long': 1}],
    'items': [PH('Sa taille', '他个子', '。', 'taille', '很高', 'la taille : 很高, 不高, 很矮…', '个子 + 很 + adjectif, sans 是.', 'Grand ou petit ? Avec 很 ou 不.'), PH('La longueur de ses cheveux', '他头发', '。', 'longueur', '很短', 'la longueur : 很长, 很短, 不长…', '头发 + 很 + adjectif. Pas de verbe « avoir ».', 'Longs ou courts ?'),
              PH('La couleur de ses cheveux', '他的头发是', '的。', 'couleur', '黑色', 'une couleur', '是 + couleur + 的.', 'Une couleur : 黑色, 金色, 咖啡色…'), PH('La couleur de ses yeux', '他的眼睛是', '的。', 'couleur', '咖啡色', 'une couleur', '是 + couleur + 的. 眼睛 yǎn jing, les yeux.', 'Une couleur : 咖啡色, 蓝色, 绿色…'),
              PH('Porte-t-il des lunettes ?', '他', '眼镜。', 'lunettes', '不戴', '戴 ou 不戴', '戴 dài : porter. 不 se dit bú devant 戴.', 'Le verbe « porter », nié ou non.'), PH('Comment parle-t-il ?', '他说话说得', '。', 'jugement', '很快', 'un jugement : 很快, 很慢, 不太清楚…', '说话说得… : le verbe se répète.', 'Vite ? Lentement ? Bien ?'),
              PH('Comment cuisine-t-il ?', '他做饭做得', '。', 'jugement', '很好吃', 'un jugement : 很好, 很好吃, 不太好…', '做饭做得… : le verbe se répète.', 'Bien ? Pas très bien ?'), PH('Ce qu’il ne fait pas vite, ou pas bien (avec 不)', '他走路走得', '。', 'jugement', '不快', 'un jugement nié avec 不', '不 vient après 得, et 很 disparaît.', 'Il faut 不 + adjectif.', re='不'),
              PH('Ce qu’il fait bien : quel verbe ?', '他', '得很好。', 'verbe', '唱', 'un verbe : 唱, 写, 教, 跑, 说…', 'Verbe + 得很好. Avec un objet : 唱歌唱得很好.', 'Un verbe d’action, en un ou plusieurs caractères.'), PH('Demandez comment il conduit.', '他开车开得', '？', 'interro', '怎么样', '怎么样, ou 快不快, 好不好', '怎么样 prend la place du jugement.', 'Le mot qui demande « comment est-ce ? ».')]}

ORAL3 = {'id': 'p3-oral', 'type': 'oral', 'nom': 'Décrire au micro une personne sur une image', 'court_nom': 'décrire au micro', 'sous': 'Produire', 'comp': 'Production orale', 'min': 6, 'obj': 'décrire quelqu’un en quelques phrases, puis répondre à des questions.', 'img': 'inconnu-parc', 'duree_s': 25,
    'consigne': ['Regardez bien l’image : vous allez décrire cette personne à quelqu’un qui ne la voit pas.', 'Écoutez la question (bouton rouge), puis répondez au micro. Pour la première, dites <b>trois à cinq phrases</b>.', C_VU], 'items': [
        OQ('他长什么样？', 'Tā zhǎng shén me yàng?', 'À quoi ressemble-t-il ?', 'trois à cinq phrases : âge, taille, silhouette, cheveux, lunettes', [('physique', 'Vous donnez un trait physique')], [('头发', 'Vous parlez de ses cheveux'), ('.{12,}', 'Vous dites plusieurs phrases')], '他很年轻，个子很高，很瘦。他是黑头发，头发很短，还戴眼镜。'),
        OQ('他头发长不长？什么颜色的？', 'Tā tóu fa cháng bu cháng? Shén me yán sè de?', 'A-t-il les cheveux longs ? De quelle couleur ?', 'la longueur et la couleur', [('longueur', 'Vous dites la longueur'), ('couleur', 'Vous dites la couleur')], [], '他头发不长，是黑色的。'),
        OQ('他多大了？', 'Tā duō dà le?', 'Quel âge a-t-il ?', 'un âge approximatif', [('age', 'Vous dites son âge')], [], '他二十多岁，很年轻。'),
        OQ('他戴不戴眼镜？', 'Tā dài bu dài yǎn jìng?', 'Porte-t-il des lunettes ?', '戴 ou 不戴', [], [('戴', 'Vous employez 戴')], '他戴眼镜。'),
        OQ('他在跑步。他跑得怎么样？', 'Tā zài pǎo bù. Tā pǎo de zěn me yàng?', 'Il est en train de courir. Comment court-il ?', 'un jugement avec 得', [('jugement', 'Vous donnez un jugement')], [('得', 'Vous employez 得')], '他跑得很快。'),
        OQ('你呢？你做什么做得很好？', 'Nǐ ne? Nǐ zuò shén me zuò de hěn hǎo?', 'Et vous ? Que faites-vous bien ?', 'quelque chose que vous faites bien, avec 得', [], [('得', 'Vous employez 得')], '我做饭做得很好。', sur='Et maintenant, sur vous')]}
LIBRE3 = {'id': 'p3-libre', 'type': 'oral_libre', 'nom': 'Présenter quelqu’un de votre entourage', 'court_nom': 'présenter un proche', 'sous': 'Produire', 'comp': 'Production orale', 'min': 4, 'duree_s': 45, 'obj': 'présenter une vraie personne, son allure et ce qu’elle fait bien ou mal.',
    'consigne': ['Reprenez la personne de votre portrait, ou choisissez-en une autre. Dites <b>trois à cinq phrases</b> : qui c’est, à quoi elle ressemble, ce qu’elle fait bien ou mal.', 'Glissez <b>une forme orale</b> : 牛 ou 厉害了 (neutre : 很厉害), ou 磨蹭 (neutre : 动作很慢).', 'Reliez vos remarques avec 也, 还 ou 但是. Vous avez 45 secondes.'], 'items': [
        OQ('你的朋友长什么样？他做什么做得好，做什么做得不好？', 'Nǐ de péng you zhǎng shén me yàng? Tā zuò shén me zuò de hǎo, zuò shén me zuò de bù hǎo?', 'À quoi ressemble votre ami ? Que fait-il bien, que fait-il mal ?', 'une présentation : physique, une qualité et un défaut avec 得, une forme orale', [('physique', 'Vous donnez un trait physique')],
           [('得', 'Vous jugez une action avec 得'), ('也|还|但是', 'Vous reliez vos remarques'), ('牛|厉害|磨蹭', 'Vous employez 牛, 厉害 ou 磨蹭')], '我朋友个子很高，也很瘦，是金头发。他做饭做得很好，牛！但是他有点儿磨蹭，经常来得很晚。')]}
CONV3 = {'id': 'p3-conv', 'type': 'conv', 'nom': 'Conversation : vous avez perdu votre ami', 'court_nom': 'la conversation', 'sous': 'Interagir', 'comp': 'Interaction', 'min': 6, 'tours': 6, 'tours_min': 4, 'obj': 'décrire quelqu’un à un inconnu qui vous aide à le chercher.',
    'consigne': ['Dans un grand centre commercial chinois, vous avez perdu votre ami, et votre téléphone n’a plus de batterie. Vous demandez de l’aide à un vigile, un 保安 (bǎo ān).', 'Répondez au micro ou en écrivant. Il vous pose des questions pour reconnaître votre ami : taille, cheveux, lunettes, âge, façon de marcher…', 'À la fin, il vous montre quelqu’un : dites si c’est bien lui. Échangez au moins quatre fois, puis touchez <b>Terminer la conversation</b>.'],
    'ouverture': {'hz': '你好！你在找人吗？他长什么样？', 'py': 'Nǐ hǎo! Nǐ zài zhǎo rén ma? Tā zhǎng shén me yàng?'},
    'role': '你是中国一个大商场的保安，四十多岁，热情，想帮忙。一个学中文的法国人（HSK 2 水平）找不到自己的朋友了。只说简单的普通话，句子短，用 HSK 1–2 的词，可以用一点口语（哦、好好好、欸）。每次只问一个问题，问题包括：他长什么样、个子高不高、头发长不长、什么颜色的头发、戴不戴眼镜、多大了、走得快不快。对方说得不清楚，你就再问一下。问了四五个问题以后，你看见了一个人，就说“欸，那边有一个人……是不是那个帅哥（或者美女）？”，让对方说是不是。只用中文回答，不用拼音，不用翻译，每次最多两句话。'}
TACHE3 = {'id': 'p3-tache', 'type': 'tache', 'nom': 'Tâche finale : votre avis sur l’appli', 'court_nom': 'la tâche finale', 'sous': 'Tâche finale', 'comp': 'Production écrite', 'min': 6, 'obj': 'écrire un vrai avis sur quelqu’un dont vous avez suivi les cours.',
    'consigne': ['Pensez à un professeur, un coach ou un guide que vous avez <b>vraiment eu</b>. L’appli vous demande votre avis.', 'Écrivez entre 40 et 80 caractères, avec <b>au moins trois jugements avec 得</b>, dont <b>un négatif</b>, un <b>但是</b>, et un <b>也</b> ou un <b>还</b>. Inspirez-vous des avis de Martin, Anna, Tom et Maria.', 'Touchez <b>Vérifier mon message</b> : le code contrôle les points demandés, puis l’IA relit la langue et le naturel.'],
    'de': 'L’appli vous écrit :', 'message': {'hz': '你的课上完了！老师教得怎么样？写一写吧！', 'py': 'Nǐ de kè shàng wán le! Lǎo shī jiāo de zěn me yàng? Xiě yi xiě ba!'}, 'min_car': 40, 'max_car': 80,
    'controles': [{'re': '得', 'min': 3, 'lab': 'Au moins trois jugements avec 得'}, {'re': '得(不|太|很慢|很晚|有点)', 'lab': 'Un jugement négatif (得不…, 得太…)'}, {'re': '但是|可是', 'lab': 'Une réserve, avec 但是'}, {'re': '也|还', 'lab': 'Un ajout, avec 也 ou 还'}],
    'ex': '李老师很年轻，教得非常好，说得也很慢，我都能听懂。她人很好，还经常帮我们。但是她汉字写得不太漂亮，课也有点儿贵。',
    'consigne_ia': 'Avis d’une apprenante francophone (HSK 2) sur un professeur, un coach ou un guide, publié sur une appli. Il doit contenir au moins trois jugements avec 得 dont un négatif, 但是, et 也 ou 还. Corrige la langue et le naturel, en français, brièvement.'}
BILAN3 = {'id': 'p3-bilan', 'type': 'bilan', 'nom': 'Bilan de la leçon', 'sous': 'Bilan', 'comp': 'Production écrite', 'min': 1}
P3 = {'id': 'p3', 'titre': 'À vous', 'meta': 'Écrit, oral et conversation · ≈ 30 min', 'desc': 'Vous décrivez quelqu’un que vous connaissez, puis vous publiez un vrai avis.', 'fin': 'Vous savez décrire quelqu’un et donner votre avis sur ce qu’il fait.',
      'ouvre': {'mots': [], 'mots_aff': [], 'chars': [], 'gram': ['g302'], 'gram_aff': []}, 'acts': [ECRIT3, ORAL3, LIBRE3, CONV3, TACHE3, BILAN3]}

# --- Lexique ----------------------------------------------------------------
DE = ('decrire',)
NOMS = ['大伟', '小周', '玛丽亚', '玛丽', '刘老师', '张老师', '李老师', '马丁', '安娜', '汤姆']
FORMES = {}
LEXIQUE = [
    X('喂', 'wèi', 'allô', 'expr'),
    X('车站', 'chē zhàn', 'gare, arrêt de bus', 'nom', ['个'], th=('voyage', 'decrire')),
    X('长什么样', 'zhǎng shén me yàng', 'à quoi ressemble… ? (apparence)', 'expr', th=DE),
    X('颜色', 'yán sè', 'couleur', 'nom', ['种'], th=('decrire', 'achats')),
    X('黑色', 'hēi sè', 'noir', 'nom', ['种'], th=('decrire', 'achats'), ex=('她的头发是黑色的。', 'Tā de tóu fa shì hēi sè de.', 'Elle a les cheveux noirs.')),
    X('绿色', 'lǜ sè', 'vert', 'nom', ['种'], th=('decrire', 'achats'), ex=('他的眼睛是绿色的。', 'Tā de yǎn jing shì lǜ sè de.', 'Il a les yeux verts.')),
    X('蓝色', 'lán sè', 'bleu', 'nom', ['种'], th=('decrire', 'achats')),
    X('金色', 'jīn sè', 'doré ; blond (cheveux)', 'nom', ['种'], th=DE),
    X('咖啡色', 'kā fēi sè', 'marron ; châtain (cheveux)', 'nom', ['种'], th=('decrire', 'achats'), ex=('我的眼睛是咖啡色的。', 'Wǒ de yǎn jing shì kā fēi sè de.', 'J’ai les yeux marron.')),
    X('棕色', 'zōng sè', 'brun, marron', 'nom', ['种'], ex=('他的头发是棕色的。', 'Tā de tóu fa shì zōng sè de.', 'Il a les cheveux bruns.'), th=DE),
    X('金', 'jīn', 'or ; doré, blond (devant un nom)', ['nom', 'adj'], th=DE),
    X('蓝', 'lán', 'bleu (devant un nom)', 'adj', th=DE),
    X('色', 'sè', 'couleur (dans un mot composé)', 'nom', th=DE, ex=('他喜欢什么颜色？', 'Tā xǐ huan shén me yán sè?', 'Quelle couleur aime-t-il ?')),
    X('那边', 'nà biān', 'là-bas', 'pron', th=('espace',)),
    X('看见', 'kàn jiàn', 'voir, apercevoir', 'verbe'),
    X('大高个儿', 'dà gāo gèr', 'grand gaillard, grande perche (oral)', 'nom', ['个'], th=DE),
    X('美女', 'měi nǚ', 'belle femme ; pour interpeller une jeune femme (oral)', 'nom', ['个', '位'], th=DE),
    X('帅哥', 'shuài gē', 'beau garçon ; pour interpeller un jeune homme (oral)', 'nom', ['个', '位'], th=DE, ex=('帅哥，请问，车站在哪儿？', 'Shuài gē, qǐng wèn, chē zhàn zài nǎr?', 'Excusez-moi, jeune homme, où est la gare ?')),
    X('短', 'duǎn', 'court', 'adj', th=DE),
    X('爸爸', 'bà ba', 'papa, père', 'nom', ['个'], th=('famille',), ex=('我爸爸有点儿胖。', 'Wǒ bà ba yǒu diǎnr pàng.', 'Mon père est un peu rond.')),
    X('妹妹', 'mèi mei', 'petite sœur', 'nom', ['个'], th=('famille',), ex=('我妹妹也戴眼镜。', 'Wǒ mèi mei yě dài yǎn jìng.', 'Ma petite sœur porte aussi des lunettes.')),
    X('牛', 'niú', 'bœuf, vache ; trop fort ! génial (oral)', ['adj', 'nom'], ['头'], th=('decrire', 'avis')),
    X('厉害', 'lì hai', 'très fort, impressionnant ; 厉害了 : chapeau !', 'adj', th=('decrire', 'avis')),
    X('家教', 'jiā jiào', 'professeur particulier', 'nom', ['个', '位'], th=('decrire', 'travail'), ex=('我想找一个汉语家教。', 'Wǒ xiǎng zhǎo yí ge Hàn yǔ jiā jiào.', 'Je cherche un professeur particulier de chinois.')),
    X('做饭', 'zuò fàn', 'cuisiner, faire à manger', 'verbe', th=('quotidien', 'nourriture')),
    X('开车', 'kāi chē', 'conduire', 'verbe', th=('quotidien', 'voyage'), ex=('他开车开得很慢。', 'Tā kāi chē kāi de hěn màn.', 'Il conduit lentement.')),
]

LECON = {
    'id': 'decrire-2', 'source': 'decrire2.py', 'etape': 'decrire', 'theme': 'decrire', 'hsk': 2, 'n': 2, 'cn': '第二课', 'titre': 'Présenter et décrire quelqu’un',
    'bilan': 'Vous savez dire à quoi ressemble quelqu’un, ce qu’il fait bien ou mal, et relier vos remarques.',
    'gram': [{'id': 'g302', 'nom': '得', 'titre': 'Juger une action'}, {'id': 'g211', 'nom': '也, 还, 但是, 所以', 'titre': 'Enchaîner des remarques'}],
    'cats': {
        'taille': {'re': '高|矮'}, 'longueur': {'re': '长|短'}, 'couleur': {'mots': ['黑', '金', '蓝', '绿', '咖啡', '棕', '白', '灰', '红', '黄']}, 'lunettes': {'re': '^(不)?戴'},
        'physique': {'re': '高|矮|胖|瘦|头发|眼睛|眼镜|年轻|老|漂亮|好看|帅'}, 'age': {'re': '年轻|老|岁|[0-9一二三四五六七八九十]+'},
        'jugement': {'re': '好|快|慢|清楚|漂亮|不错|好吃|好听|好看|早|晚|多|少|糟|大|小'}, 'verbe': {'re': '唱|写|教|跑|说|做|开|画|跳|游|打|学|走|睡|吃|玩|踢|讲|弹|拍'},
        'interro': {'re': '怎么样|咋样|.不.'}},
    'parties': [P1, P2, P3], 'images': IMAGES, 'lexique': LEXIQUE, 'noms': NOMS, 'formes': FORMES,
    'lectures_ok': [('哦', 'ò'), ('欸', 'éi'), ('教', 'jiāo'), ('了', 'le'), ('长', 'cháng'), ('长', 'zhǎng'), ('得', 'de')],
}

def resume():
    return resume_de(LECON, {
        'n': 2, 'situations': 'À la gare · Sur une appli · À vous', 'gram_court': '得', 'gram_txt': 'Dire ce que quelqu’un fait bien ou mal : <span class="zh">得</span> · relier des remarques : <span class="zh">也, 还, 但是, 所以</span>',
        'gram_long': 'Dire ce que quelqu’un fait bien ou mal : <span class="zh">她说得很慢</span> · relier des remarques : <span class="zh">也, 还, 但是, 所以</span>',
        'mots_txt': '<span class="zh">个子, 头发, 眼睛, 眼镜, 年轻, 瘦, 矮, 颜色, 快, 慢, 家教</span>, et une révision du HSK 1',
        'objectifs': ['Décrire l’apparence de quelqu’un : taille, silhouette, cheveux, yeux, âge', 'Dire ce que quelqu’un fait bien ou mal', 'Enchaîner deux ou trois remarques, avec une réserve ou une conséquence'],
        'gram': [{'id': 'g302', 'nom': '得', 'titre': 'Juger une action', 'ex': [M('她说得很慢。', 'Tā shuō de hěn màn.', 'Elle parle lentement.'), M('他汉字写得不漂亮。', 'Tā Hàn zì xiě de bú piào liang.', 'Il n’écrit pas joliment les caractères.')]},
                 {'id': 'g211', 'nom': '也, 还, 但是, 所以', 'titre': 'Enchaîner des remarques', 'ex': [M('他很高，还戴眼镜。', 'Tā hěn gāo, hái dài yǎn jìng.', 'Il est grand, et il porte aussi des lunettes.')]},
                 {'id': 'g202', 'nom': '很, 不, 的', 'titre': 'Décrire sans « être » ni « avoir »', 'ex': [M('她头发很长。', 'Tā tóu fa hěn cháng.', 'Elle a les cheveux longs.')]}],
        'mots': [M('个子', 'gè zi', 'taille, stature'), M('头发', 'tóu fa', 'cheveux'), M('长', 'cháng', 'long'), M('短', 'duǎn', 'court'), M('高', 'gāo', 'grand'), M('矮', 'ǎi', 'petit (de taille)'), M('胖', 'pàng', 'rond, gros'), M('瘦', 'shòu', 'mince'), M('年轻', 'nián qīng', 'jeune'), M('老', 'lǎo', 'vieux'),
                 M('眼镜', 'yǎn jìng', 'lunettes'), M('戴', 'dài', 'porter (lunettes…)'), M('颜色', 'yán sè', 'couleur'), M('黑色', 'hēi sè', 'noir'), M('金色', 'jīn sè', 'doré, blond'), M('咖啡色', 'kā fēi sè', 'marron, châtain'), M('蓝色', 'lán sè', 'bleu'), M('绿色', 'lǜ sè', 'vert'), M('快', 'kuài', 'rapide'), M('慢', 'màn', 'lent'), M('坏', 'huài', 'mauvais, méchant'), M('家教', 'jiā jiào', 'professeur particulier')],
        'oral': [dict(M('牛', 'niú', 'trop fort !'), neutre='很厉害'), dict(M('厉害了', 'lì hai le', 'chapeau !'), neutre='真了不起'), dict(M('磨蹭', 'mó ceng', 'qui traîne'), neutre='动作很慢'), dict(M('美女', 'měi nǚ', 'mademoiselle ! (pour interpeller)'), neutre='小姐'), dict(M('帅哥', 'shuài gē', 'jeune homme ! (pour interpeller)'), neutre='先生'), dict(M('大高个儿', 'dà gāo gèr', 'un grand gaillard'), neutre='个子很高的人')],
        'revision': ['大', '小', '新', '漂亮', '好看', '好听', '高兴', '非常', '真', '很', '太', '了'],
    })

if __name__ == '__main__':
    emettre(LECON, resume())
