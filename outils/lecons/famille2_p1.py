# -*- coding: utf-8 -*-
"""Leçon 3, partie 1 — Qui est qui ? (audio, deux voix). Lue par famille2.py."""
from lecon_lib import L
from aides import *
import cassetete as K

MEI = PE('m', '美玲', '美', 'Meiling', 'femme, 28 ans', '#8A4260', '#F6E9EF', voix='A')
WANG = PE('w', '老王', '王', 'Lao Wang', 'homme, 45 ans', '#3C5375', '#E8EEF6', voix='B')

D1 = [
    L('w', '美玲，看什么呢？这么高兴！', 'Měi líng, kàn shén me ne? Zhè me gāo xìng!', 'Meiling, qu’est-ce que tu regardes ? Tu as l’air si contente !'),
    L('m', '王哥，你看，我手机里的照片。这是去年八月的，我们全家都去我外婆家了。', 'Wáng gē, nǐ kàn, wǒ shǒu jī li de zhào piàn. Zhè shì qù nián bā yuè de, wǒ men quán jiā dōu qù wǒ wài pó jiā le.', 'Wang, regarde, les photos de mon téléphone. C’était en août dernier, toute la famille est allée chez ma grand-mère.'),
    L('w', '你们全家？你家有几口人？', 'Nǐ men quán jiā? Nǐ jiā yǒu jǐ kǒu rén?', 'Toute la famille ? Vous êtes combien, chez toi ?'),
    L('m', '三口：我爸爸、我妈妈和我。', 'Sān kǒu: wǒ bà ba, wǒ mā ma hé wǒ.', 'Trois : mon père, ma mère et moi.'),
    L('w', '哟，这儿人真多啊！这个戴眼镜的是你爷爷吧？', 'Yō, zhèr rén zhēn duō a! Zhè ge dài yǎn jìng de shì nǐ yé ye ba?', 'Oh, qu’est-ce qu’il y a du monde ! Celui qui porte des lunettes, c’est ton grand-père paternel ?'),
    L('m', '不是爷爷，是外公，我妈妈的爸爸。这个是外婆。', 'Bú shì yé ye, shì wài gōng, wǒ mā ma de bà ba. Zhè ge shì wài pó.', 'Non, c’est mon grand-père maternel, le père de ma mère. Et là, ma grand-mère maternelle.'),
    L('w', '哦，你妈妈的爸爸妈妈。那这个高个子的男的呢？他是你什么人？', 'Ò, nǐ mā ma de bà ba mā ma. Nà zhè ge gāo gè zi de nán de ne? Tā shì nǐ shén me rén?', 'Ah, les parents de ta mère. Et cet homme, le grand ? C’est qui pour toi ?'),
    L('m', '他是我舅舅，我妈妈的弟弟。我妈妈在这儿，你看，短头发的这个。', 'Tā shì wǒ jiù jiu, wǒ mā ma de dì di. Wǒ mā ma zài zhèr, nǐ kàn, duǎn tóu fa de zhè ge.', 'C’est mon oncle, le petit frère de ma mère. Ma mère est là, regarde, celle aux cheveux courts.'),
    L('w', '这个长头发的女的是你舅舅的妻子吧？', 'Zhè ge cháng tóu fa de nǚ de shì nǐ jiù jiu de qī zi ba?', 'Cette femme aux cheveux longs, c’est la femme de ton oncle ?'),
    L('m', '不是不是，她是我阿姨。', 'Bú shì bú shì, tā shì wǒ ā yí.', 'Non, non, c’est ma tante.'),
    L('w', '哦，你妈妈的妹妹？', 'Ò, nǐ mā ma de mèi mei?', 'Ah, la petite sœur de ta mère ?'),
    L('m', '对。这个是她老公，宝宝的爸爸。', 'Duì. Zhè ge shì tā lǎo gōng, bǎo bao de bà ba.', 'Oui. Et lui, c’est son mari, le papa du bébé.'),
    L('w', '宝宝这么小啊！是儿子还是女儿？', 'Bǎo bao zhè me xiǎo a! Shì ér zi hái shi nǚ ér?', 'Qu’il est petit, ce bébé ! C’est un garçon ou une fille ?'),
    L('m', '儿子，今年两岁。你看，这是今年一月的照片，在我爷爷奶奶家。', 'Ér zi, jīn nián liǎng suì. Nǐ kàn, zhè shì jīn nián yī yuè de zhào piàn, zài wǒ yé ye nǎi nai jiā.', 'Un garçon, il a deux ans. Regarde, ça, c’est une photo de janvier, chez mes grands-parents paternels.'),
    L('w', '这次我知道了：这是你爸爸的爸爸妈妈，你爷爷奶奶，对吧？', 'Zhè cì wǒ zhī dao le: zhè shì nǐ bà ba de bà ba mā ma, nǐ yé ye nǎi nai, duì ba?', 'Cette fois, je sais : ce sont les parents de ton père, tes grands-parents, c’est ça ?'),
    L('m', '对！这两个男的是我伯伯和我叔叔。伯伯是我爸爸的哥哥，叔叔是我爸爸的弟弟。', 'Duì! Zhè liǎng ge nán de shì wǒ bó bo hé wǒ shū shu. Bó bo shì wǒ bà ba de gē ge, shū shu shì wǒ bà ba de dì di.', 'Oui ! Ces deux hommes sont mes oncles. Le premier est le grand frère de mon père, le second son petit frère.'),
    L('w', '那这个女的呢？也是你阿姨？', 'Nà zhè ge nǚ de ne? Yě shì nǐ ā yí?', 'Et cette femme ? C’est aussi ta tante maternelle ?'),
    L('m', '不是，她是我姑姑，我爸爸的妹妹。这个小孩儿是她女儿，八岁了。', 'Bú shì, tā shì wǒ gū gu, wǒ bà ba de mèi mei. Zhè ge xiǎo háir shì tā nǚ ér, bā suì le.', 'Non, c’est ma tante paternelle, la petite sœur de mon père. Cette enfant, c’est sa fille, elle a huit ans.'),
    L('w', '欸，你叔叔……是不是叫李明？', 'Éi, nǐ shū shu… shì bu shì jiào Lǐ Míng?', 'Tiens, ton oncle… il ne s’appellerait pas Li Ming ?'),
    L('m', '对啊！你认识他？', 'Duì a! Nǐ rèn shi tā?', 'Mais si ! Tu le connais ?'),
    L('w', '他是我大学同学！我们二十多年没见了。', 'Tā shì wǒ dà xué tóng xué! Wǒ men èr shí duō nián méi jiàn le.', 'C’est mon camarade d’université ! Ça fait plus de vingt ans qu’on ne s’est pas vus.'),
    L('m', '真的吗？那下次我们一起吃饭吧！你也叫你老婆来！', 'Zhēn de ma? Nà xià cì wǒ men yì qǐ chī fàn ba! Nǐ yě jiào nǐ lǎo po lái!', 'C’est vrai ? Alors la prochaine fois, mangeons ensemble ! Dis aussi à ta femme de venir !'),
    L('w', '好啊！我家那位也认识他。', 'Hǎo a! Wǒ jiā nà wèi yě rèn shi tā.', 'D’accord ! Ma moitié le connaît aussi.'),
]

def DV(hz, py, o, a, why):
    return Q('Qui est-ce, pour moi ?', o, a, why, 'Regardez d’abord si c’est un homme ou une femme, puis son âge.', hz=hz, py=py, zh=True)
ROUTE = {
    'id': 'p1-route', 'type': 'qcm', 'nom': 'Mise en route : la famille proche', 'court_nom': 'mise en route', 'sous': 'Révision', 'comp': 'Compréhension écrite', 'comp_aff': 'Mots du HSK 1', 'min': 4,
    'obj': 'retrouver les mots de la famille proche : ils serviront à expliquer tous les autres.',
    'consigne': ['Des questions rapides sur des mots que vous connaissez déjà. Souvent, une petite devinette dit un lien de parenté <b>avec d’autres mots</b>.', 'Touchez <b>la réponse</b> qui vous semble juste, puis <b>Vérifier</b>. Touchez le haut-parleur pour entendre.', 'Si c’est faux, un indice s’affiche : changez votre réponse.'],
    'items': [
        DV('我妈妈的儿子，八岁。我十岁。', 'Wǒ mā ma de ér zi, bā suì. Wǒ shí suì.', ['哥哥', '弟弟', '妹妹'], 1, 'Même mère que moi, un garçon, plus jeune : 弟弟 dì di.'),
        DV('我爸爸的女儿，十五岁。我十岁。', 'Wǒ bà ba de nǚ ér, shí wǔ suì. Wǒ shí suì.', ['姐姐', '妹妹', '哥哥'], 0, 'Même père, une fille, plus âgée : 姐姐 jiě jie.'),
        DV('我妈妈的儿子，二十岁。我十岁。', 'Wǒ mā ma de ér zi, èr shí suì. Wǒ shí suì.', ['弟弟', '爸爸', '哥哥'], 2, 'Même mère, un garçon, plus âgé : 哥哥 gē ge.'),
        DV('我爸爸的女儿，五岁。我十岁。', 'Wǒ bà ba de nǚ ér, wǔ suì. Wǒ shí suì.', ['姐姐', '妹妹', '女儿'], 1, 'Même père, une fille, plus jeune : 妹妹 mèi mei.'),
        DV('我妹妹的爸爸。', 'Wǒ mèi mei de bà ba.', ['哥哥', '儿子', '爸爸'], 2, 'Ma petite sœur et moi avons le même père : c’est 我爸爸.'),
        DV('我哥哥的妈妈。', 'Wǒ gē ge de mā ma.', ['妈妈', '姐姐', '女儿'], 0, 'Mon grand frère et moi avons la même mère : 我妈妈.'),
        DV('我的孩子，是女的。', 'Wǒ de hái zi, shì nǚ de.', ['妹妹', '女儿', '妈妈'], 1, '女儿 nǚ ér : ma fille. 孩子 ne dit pas si c’est un garçon ou une fille.'),
        DV('我的孩子，是男的。', 'Wǒ de hái zi, shì nán de.', ['儿子', '弟弟', '哥哥'], 0, '儿子 ér zi : mon fils.'),
        Q('Que demande-t-on ?', ['Combien de personnes il y a dans ta famille.', 'Combien d’enfants tu as.', 'Quel âge ont tes parents.'], 0, '几口人 jǐ kǒu rén : « combien de bouches ». 口 compte les membres d’une famille.', '口, la bouche, sert à compter…', hz='你家有几口人？', py='Nǐ jiā yǒu jǐ kǒu rén?'),
        Q('Complétez : 我家有四___人。', ['个', '口', '岁'], 1, 'Pour une famille, on compte avec 口 : 四口人.', 'Le classificateur de la famille.', zh=True),
        Q('Complétez : 我___有哥哥。', ['不', '没', '别'], 1, '有 se nie toujours avec 没 : 没有, jamais 不有.', 'Un seul verbe refuse 不.', zh=True),
        Q('On vous demande 你有没有弟弟？. Vous en avez deux :', ['有，我有二个弟弟。', '是，我两个弟弟。', '有，我有两个弟弟。'], 2, 'On répond avec le verbe : 有. Devant un classificateur, « deux » se dit 两.', 'On reprend le verbe de la question ; et « deux », devant 个 ?', zh=True),
        Q('Combien a-t-il de frères et sœurs ?', ['un', 'deux', 'quatre'], 0, '四口人 : le père, la mère, une sœur aînée, et lui.', 'Comptez les personnes nommées, sans les parents ni celui qui parle.', hz='我家有四口人：爸爸、妈妈、姐姐和我。', py='Wǒ jiā yǒu sì kǒu rén: bà ba, mā ma, jiě jie hé wǒ.'),
        Q('Que veut dire 家人 dans cette phrase ?', ['les voisins', 'la maison', 'la famille, les proches'], 2, '家人 jiā rén : les gens de la maison, la famille.', '家 + 人.', hz='我很想我的家人。', py='Wǒ hěn xiǎng wǒ de jiā rén.'),
        Q('De qui parle-t-on ?', ['de son petit ami', 'de son frère', 'de son ami d’enfance'], 0, '男朋友 nán péng you : le petit ami. 女朋友 : la petite amie.', '男, homme, et 朋友, ami.', hz='她的男朋友是法国人。', py='Tā de nán péng you shì Fǎ guó rén.'),
        Q('À qui dit-on cela ?', ['à un collègue', 'à un enfant', 'à une petite amie'], 1, '小朋友 xiǎo péng you : façon affectueuse d’appeler un enfant qu’on ne connaît pas.', '小, petit, et 朋友, ami.', hz='小朋友，你几岁了？', py='Xiǎo péng you, nǐ jǐ suì le?'),
        Q('Quels animaux y a-t-il chez lui ?', ['deux chats', 'un chien et deux oiseaux', 'un chat et un chien'], 2, '猫 māo, le chat ; 狗 gǒu, le chien ; 只 compte les animaux.', '猫 imite le miaulement.', hz='我家有一只猫和一只狗。', py='Wǒ jiā yǒu yì zhī māo hé yì zhī gǒu.'),
    ]}

INTRO1 = {'id': 'p1-intro', 'type': 'intro', 'nom': 'Avant d’écouter : le document', 'sous': 'Introduction', 'comp': 'Compréhension orale', 'min': 0.5,
          'entendre': 'Un enregistrement d’environ {duree} : deux personnes regardent des photos sur un téléphone. Les photos apparaissent pendant l’écoute, sans légende. Écoutez sans lire.',
          'sert': 'Dire qui est qui dans une famille, et demander quel lien unit deux personnes.',
          'questions': ['Qui parle, et où sont-ils ?', 'Chez qui les deux photos ont-elles été prises ?', 'Quel est le ton entre eux ?', 'Comment se termine la conversation ?']}
GLOB1 = {
    'id': 'p1-glob', 'type': 'qcm', 'globale': 1, 'ecoute': 1, 'nom': 'Comprendre la situation', 'court_nom': 'comprendre la situation', 'sous': 'Compréhension globale', 'comp': 'Compréhension orale', 'min': 4,
    'obj': 'comprendre la situation : qui parle, de quoi, et comment ça se termine.', 'consigne': C_GLOB, 'items': [
        Q('Qui parle, et où sont-ils ?', ['Deux collègues qui s’entendent bien, au bureau.', 'Un père et sa fille adulte, chez leurs cousins.', 'Un photographe et une cliente, dans son studio.'], 0,
          'Elle l’appelle 王哥, « grand frère Wang » : c’est ainsi qu’on appelle un collègue un peu plus âgé. Il ne connaît pas sa famille, et demande même 你家有几口人？ : ce n’est donc pas un parent.', 'Réécoutez de {1} à {3} : comment s’appellent-ils l’un l’autre ? Se connaissent-ils depuis toujours ?', cles=['collègue', 'bureau', '同事']),
        Q('Chez qui les deux photos ont-elles été prises ?', ['Les deux chez la famille de son père, à un an d’écart.', 'D’abord chez la famille de sa mère, puis chez celle de son père.', 'D’abord chez son oncle, puis au mariage de sa tante.'], 1,
          'La première, en août : 我们全家都去我外婆家了. La seconde, en janvier : 在我爷爷奶奶家. 外婆 est la mère de la mère, 爷爷奶奶 les parents du père.', 'Réécoutez {2}, puis {14}.'),
        Q('Quel est le ton entre eux ?', ['Il insiste lourdement, et elle finit par s’agacer.', 'Elle parle beaucoup, et il écoute sans rien dire.', 'Il devine, souvent de travers, et elle corrige en souriant.'], 2,
          'Il se trompe quatre fois (你爷爷吧？, 你舅舅的妻子吧？…) ; elle répond simplement 不是不是, puis explique. Quand il trouve enfin, elle s’exclame 对！', 'Réécoutez de {5} à {12} : que se passe-t-il à chaque fois ?'),
        Q('Comment se termine la conversation ?', ['Ils prévoient un repas avec l’oncle, qu’il a connu jeune.', 'Il lui demande de lui envoyer toutes les photos.', 'Elle l’invite à passer l’été chez ses grands-parents.'], 0,
          '李明 est son camarade d’université (我大学同学), perdu de vue depuis vingt ans. Elle propose 下次我们一起吃饭吧！', 'Réécoutez à partir de {19}.')]}

# --- L’arbre de la famille de 美玲 ------------------------------------------
def ND(i, x, y, s, **k):
    return dict({'id': i, 'x': x, 'y': y, 's': s}, **k)
NOEUDS = [('yy', 1.2, 0, 'h', '爷爷', 'yé ye'), ('nn', 2.2, 0, 'f', '奶奶', 'nǎi nai'), ('wg', 6.8, 0, 'h', '外公', 'wài gōng'), ('wp', 7.8, 0, 'f', '外婆', 'wài pó'),
          ('bo', 0, 1, 'h', '伯伯', 'bó bo'), ('ba', 1.1, 1, 'h', '爸爸', 'bà ba'), ('shu', 2.2, 1, 'h', '叔叔', 'shū shu'), ('gu', 3.3, 1, 'f', '姑姑', 'gū gu'), ('gm', 4.3, 1, 'h', None, None),
          ('ma', 5.6, 1, 'f', '妈妈', 'mā ma'), ('ay', 6.7, 1, 'f', '阿姨', 'ā yí'), ('am', 7.7, 1, 'h', '阿姨的老公', 'ā yí de lǎo gōng'), ('jiu', 8.8, 1, 'h', '舅舅', 'jiù jiu'),
          ('nv', 3.7, 2, 'f', '姑姑的女儿', 'gū gu de nǚ ér'), ('moi', 4.95, 2, 'f', '美玲', 'Měi líng'), ('bb', 7.2, 2, 'h', '宝宝', 'bǎo bao')]
LIENS = {'couples': [['yy', 'nn'], ['wg', 'wp'], ['gu', 'gm'], ['ay', 'am'], ['ba', 'ma', 'bas', 4.95]],
         'enfants': [{'p': ['yy', 'nn'], 'e': ['bo', 'ba', 'shu', 'gu']}, {'p': ['wg', 'wp'], 'e': ['ma', 'ay', 'jiu']}, {'p': ['ba', 'ma'], 'e': ['moi']}, {'p': ['gu', 'gm'], 'e': ['nv']}, {'p': ['ay', 'am'], 'e': ['bb']}]}
A_VIDE = dict({'noeuds': [ND(i, x, y, s, **({} if h else {'fixe': 'son mari'})) for i, x, y, s, h, p in NOEUDS]}, **LIENS)
A_PLEIN = dict({'noeuds': [ND(i, x, y, s, **({'hz': h, 'py': p} if h else {'fixe': 'son mari'})) for i, x, y, s, h, p in NOEUDS], 'z': .9,
                'trait': {'wg': '戴眼镜', 'jiu': '高个子', 'ma': '短头发', 'ay': '长头发', 'bb': '两岁', 'nv': '八岁'}}, **LIENS)
# Les mots de l’arbre doivent être ceux que calcule l’arbre lui-même.
for i, x, y, s, h, p in NOEUDS:
    if h and i not in ('am', 'nv', 'moi', 'bb'):
        assert K.lien(A_VIDE, 'moi', i) == h, (i, h, K.lien(A_VIDE, 'moi', i))

def PAS(de, a, poser, trop, why, hint, txt='Réécoutez autant que vous voulez.'):
    return {'de': de, 'a': a, 'poser': poser, 'trop': trop, 'why': why, 'hint': hint, 'txt': txt}
ARBRE1 = {
    'id': 'p1-arbre', 'type': 'arbre', 'nom': 'L’arbre de la famille de Meiling', 'court_nom': 'l’arbre de la famille', 'sous': 'Compréhension détaillée', 'comp': 'Compréhension orale', 'min': 9,
    'obj': 'comprendre chaque mot de parenté au moment où on l’explique, et le placer.', 'revoir': 'oncles et tantes',
    'consigne': ['Le dialogue est <b>découpé en petits passages</b>. Touchez le bouton rouge : l’enregistrement s’arrête tout seul après chaque personne présentée.',
                 'Dans l’arbre, Meiling (美玲) est déjà placée. ♥ relie un couple ; les traits descendent vers les enfants. Le côté du père est à gauche, celui de la mère à droite.',
                 'Posez les <b>étiquettes</b> du passage : glissez-les avec le doigt sur une personne, ou touchez l’étiquette, puis la personne. Les étiquettes claires décrivent quelqu’un (lunettes, cheveux, âge) : posez-les sur la bonne personne.',
                 'Il y a des étiquettes <b>en trop</b>. Touchez <b>Vérifier</b>, puis passez au passage suivant.'],
    'arbre': A_VIDE, 'donne': [['moi', '美玲']],
    'etiq': dict([(h, p) for i, x, y, s, h, p in NOEUDS if h], **{'戴眼镜': 'dài yǎn jìng', '高个子': 'gāo gè zi', '长头发': 'cháng tóu fa', '短头发': 'duǎn tóu fa', '两岁': 'liǎng suì', '八岁': 'bā suì', '舅舅的妻子': 'jiù jiu de qī zi'}),
    'pas': [
        PAS(1, 4, [['ba', '爸爸'], ['ma', '妈妈']], ['哥哥', '阿姨'], '三口：我爸爸、我妈妈和我 : ils sont trois. 全家 quán jiā : toute la famille.', 'Qui vit avec Meiling ?'),
        PAS(5, 6, [['wg', '外公'], ['wp', '外婆'], ['wg', '戴眼镜', 1]], ['爷爷', '奶奶', ['长头发', 1]], '外公，我妈妈的爸爸 : le père de la mère. 外婆 est donc la mère de la mère. C’est lui qui porte des lunettes (戴眼镜的).', 'Lao Wang se trompe : écoutez ce que Meiling corrige. De quel côté est-ce ?'),
        PAS(7, 8, [['jiu', '舅舅'], ['jiu', '高个子', 1], ['ma', '短头发', 1]], ['叔叔', ['长头发', 1]], '舅舅，我妈妈的弟弟 : le frère de la mère. 短头发的这个, c’est 我妈妈.', 'Le grand, et celle aux cheveux courts : deux personnes différentes.'),
        PAS(9, 12, [['ay', '阿姨'], ['ay', '长头发', 1], ['am', '阿姨的老公']], ['舅舅的妻子', '姑姑'], '阿姨 : la sœur de la mère (你妈妈的妹妹？ — 对). 她老公 : son mari.', 'Est-ce la femme de l’oncle ? Écoutez la réponse de Meiling.'),
        PAS(13, 14, [['bb', '宝宝'], ['bb', '两岁', 1]], ['姑姑的女儿', ['八岁', 1]], '宝宝 : le bébé. 儿子，今年两岁 : un garçon de deux ans.', 'Le bébé a pour père le mari de 阿姨.'),
        PAS(15, 15, [['yy', '爷爷'], ['nn', '奶奶']], ['外公', '外婆'], '你爸爸的爸爸妈妈，你爷爷奶奶 : les parents du père.', 'De quel côté : 爸爸 ou 妈妈 ?'),
        PAS(16, 16, [['bo', '伯伯'], ['shu', '叔叔']], ['舅舅', '姑姑'], '伯伯是我爸爸的哥哥，叔叔是我爸爸的弟弟 : l’aîné est à gauche du père, le cadet à droite.', 'Dans l’arbre, les plus âgés sont à gauche. Qui est le grand frère du père ?'),
        PAS(17, 18, [['gu', '姑姑'], ['nv', '姑姑的女儿'], ['nv', '八岁', 1]], ['阿姨', ['两岁', 1]], '姑姑，我爸爸的妹妹 : la sœur du père. Sa fille a huit ans : 八岁了.', '阿姨 est du côté de la mère : et celle-ci ?'),
    ]}

VF1 = {'id': 'p1-vf', 'type': 'vf', 'ecoute': 1, 'nom': 'Vrai ou faux : ce que Lao Wang croyait', 'court_nom': 'vrai ou faux', 'sous': 'Compréhension fine', 'comp': 'Compréhension orale', 'min': 5, 'obj': 'saisir les erreurs de Lao Wang et ce que Meiling corrige.', 'consigne': C_VF, 'items': [
        VF('La première photo a été prise l’été dernier.', True, '去年八月的 : en août de l’an dernier ({2}).', 'Réécoutez {2}.'),
        VF('Meiling a un frère.', False, '三口：我爸爸、我妈妈和我 : elle est fille unique ({4}).', 'Réécoutez {4} : qui nomme-t-elle ?', (['Elle est fille unique.', 'Elle a une petite sœur.', 'Elle a deux grands frères.'], 0)),
        VF('Lao Wang prend le grand-père maternel pour le grand-père paternel.', True, '是你爷爷吧？ — 不是爷爷，是外公 ({5-6}).', 'Réécoutez {5} et {6}.'),
        VF('L’homme de grande taille est le grand frère de la mère.', False, '舅舅，我妈妈的弟弟 : son petit frère ({8}). 舅舅 se dit pour tous les frères de la mère, aînés ou cadets.', 'Réécoutez {8} : 哥哥, ou 弟弟 ?', (['C’est le mari de la tante.', 'C’est le petit frère de la mère.', 'C’est le petit frère du père.'], 1)),
        VF('La mère de Meiling a les cheveux longs.', False, '短头发的这个 : cheveux courts ({8}).', 'Réécoutez la fin de {8}.', (['Elle a les cheveux blancs.', 'Elle a les cheveux bruns.', 'Elle a les cheveux courts.'], 2)),
        VF('La femme aux cheveux longs est la femme de l’oncle.', False, '不是不是，她是我阿姨 : c’est la sœur de la mère ({9-11}).', 'Réécoutez de {9} à {11}.', (['C’est la petite sœur de la mère.', 'C’est la petite sœur du père.', 'C’est la grand-mère maternelle.'], 0)),
        VF('Le bébé est un garçon.', True, '儿子，今年两岁 ({14}).', 'Réécoutez le début de {14}.'),
        VF('À la deuxième photo, Lao Wang se trompe encore de grands-parents.', False, '这次我知道了 : cette fois, il a compris. Meiling confirme : 对！ ({15-16})', 'Réécoutez {15} et le premier mot de {16}.', (['Il n’ose plus deviner.', 'Il trouve la bonne réponse.', 'Il demande leurs noms.'], 1)),
        VF('Le père de Meiling a deux frères.', True, 'Un aîné, 伯伯, et un cadet, 叔叔 ({16}).', 'Réécoutez {16}.'),
        VF('Sur la deuxième photo, Lao Wang prend la sœur du père pour une sœur de la mère.', True, '也是你阿姨？ : il se trompe de côté. Meiling corrige : 姑姑 ({17-18}).', 'Réécoutez {17}.'),
        VF('La fille de 姑姑 a deux ans.', False, '这个小孩儿是她女儿，八岁了 : huit ans. C’est le bébé qui a deux ans ({18}).', 'Réécoutez la fin de {18}.', (['Elle a douze ans.', 'Elle a dix ans.', 'Elle a huit ans.'], 2)),
        VF('Lao Wang reconnaît 李明 sur la photo.', True, '是不是叫李明？ ({19})', 'Réécoutez {19}.'),
        VF('Lao Wang et 李明 se voient tous les ans.', False, '二十多年没见了 : plus de vingt ans sans se voir ({21}).', 'Réécoutez {21}.', (['Ils ne se sont pas vus depuis deux ans.', 'Ils ne se sont pas vus depuis vingt ans.', 'Ils se sont vus le mois dernier.'], 1)),
        VF('Lao Wang viendra seul au repas, car sa femme ne connaît pas 李明.', False, '我家那位也认识他 : « ma moitié le connaît aussi ». 我家那位, c’est une façon discrète de dire 我妻子 ({23}).', 'Réécoutez {23} : qui est 我家那位 ?', (['Sa femme connaît aussi 李明 et peut venir.', 'Sa femme connaît 李明 mais travaille ce jour-là.', 'Sa femme ne veut pas revoir 李明 cette année.'], 0))]}

REP1 = {'id': 'p1-rep', 'type': 'reperer', 'nom': 'Surligner : expliquer un lien, montrer quelqu’un', 'court_nom': 'surligner', 'sous': 'Repérer', 'comp': 'Compréhension écrite', 'comp_aff': 'Grammaire en contexte', 'min': 4,
    'obj': 'retrouver comment on explique un lien de parenté, et comment on montre une personne.',
    'consigne': ['Vous avez compris la conversation : le texte s’affiche maintenant. Regardez les morceaux soulignés.', 'Le morceau <b>explique-t-il un lien</b> de parenté (le père de…, le frère de…) ? Ou <b>montre-t-il quelqu’un</b> par un détail (lunettes, taille, cheveux) ? Sinon, prenez <b>Autre chose</b>.',
                 'Touchez d’abord un surligneur en bas de l’écran, puis le morceau qui correspond.', 'Exemple déjà fait : « 我妈妈的爸爸。 » est surligné en jaune : il explique qui est 外公.'],
    'surligneurs': [{'k': 'lien', 'lab': 'Explique le lien', 'coul': '#F6D77A'}, {'k': 'mont', 'lab': 'Montre quelqu’un', 'coul': '#A9C7E8'}, {'k': 'autre', 'lab': 'Autre chose', 'coul': '#EBA5B8'}],
    'lignes': [{'n': 1}, SEGS(2, '王哥，你看，| / 我手机里的照片。|autre / 这是去年八月的，我们全家都去我外婆家了。|'), {'n': 3}, {'n': 4}, SEGS(5, '哟，这儿人真多啊！| / 这个戴眼镜的|mont / 是你爷爷吧？|'),
               SEGS(6, '不是爷爷，是外公，| / 我妈妈的爸爸。|lien! / 这个是外婆。|'), SEGS(7, '哦，| / 你妈妈的爸爸妈妈。|lien / 那| / 这个高个子的男的|mont / 呢？他是你什么人？|'),
               SEGS(8, '他是我舅舅，| / 我妈妈的弟弟。|lien / 我妈妈在这儿，你看，| / 短头发的这个。|mont'), SEGS(9, '这个长头发的女的|mont / 是| / 你舅舅的妻子|lien / 吧？|'), {'n': 10}, SEGS(11, '哦，| / 你妈妈的妹妹？|lien'),
               SEGS(12, '对。这个是她老公，| / 宝宝的爸爸。|lien'), {'n': 13}, SEGS(14, '儿子，今年两岁。你看，这是| / 今年一月的照片，|autre / 在我爷爷奶奶家。|'), SEGS(15, '这次我知道了：这是| / 你爸爸的爸爸妈妈，|lien / 你爷爷奶奶，对吧？|'),
               SEGS(16, '对！这两个男的是我伯伯和我叔叔。伯伯是| / 我爸爸的哥哥，|lien / 叔叔是| / 我爸爸的弟弟。|lien'), {'n': 17}, SEGS(18, '不是，她是我姑姑，| / 我爸爸的妹妹。|lien / 这个小孩儿是她女儿，八岁了。|'), {'n': 19}, {'n': 20}, {'n': 21}, {'n': 22}, {'n': 23}],
    'corrige': ['Explique le lien : 我妈妈的爸爸, 我妈妈的弟弟, 你舅舅的妻子, 宝宝的爸爸, 我爸爸的哥哥… On part de la personne connue, puis 的, puis le lien.', 'Montre quelqu’un : 戴眼镜的, 高个子的男的, 短头发的这个, 长头发的女的. Un détail + 的 : le nom qui suit peut disparaître.',
                'Autre chose : 我手机里的照片 et 今年一月的照片 disent de quelle photo il s’agit.'], 'note': 'Regardez 我妈妈 et 我舅舅 : devant un proche, 我 se passe de 的. Mais 我妈妈的弟弟 en a un.'}

S331 = 'Autour du nom : <span class="zh">的</span>'
def EL(fr, t, extra, why, hint, alt=None): return ET(fr, t, extra, why, hint, alt)
DN = 'Remplacez chaque lien par une personne de l’arbre, un pas à la fois.'
def DG(hz, py, o, a, why): return Q('Qui est-ce, pour moi ?', o, a, why, DN, hz=hz, py=py, zh=True)
ATEL1 = {'id': 'p1-atelier', 'type': 'atelier', 'nom': 'Atelier : « le frère de ma mère »', 'court_nom': 'l’atelier 我妈妈的弟弟', 'sous': 'Atelier de grammaire', 'comp': 'Production écrite', 'comp_aff': 'Grammaire', 'min': 16,
    'obj': 'empiler les liens de parenté devant le nom, et montrer quelqu’un par un détail.', 'consigne': C_ATEL,
    'obs': [OBS('美玲', '是外公，[b:我妈妈的]爸爸。', 'Shì wài gōng, wǒ mā ma de bà ba.', 'C’est mon grand-père maternel, le père de ma mère.'), OBS('美玲', '伯伯是[b:我爸爸的]哥哥。', 'Bó bo shì wǒ bà ba de gē ge.', '伯伯, c’est le grand frère de mon père.'),
            OBS('老王', '这个[b:长头发的]女的是[b:你舅舅的]妻子吧？', 'Zhè ge cháng tóu fa de nǚ de shì nǐ jiù jiu de qī zi ba?', 'Cette femme aux cheveux longs, c’est la femme de ton oncle ?'), OBS('老王', '这个[b:戴眼镜的]是你爷爷吧？', 'Zhè ge dài yǎn jìng de shì nǐ yé ye ba?', 'Celui qui porte des lunettes, c’est ton grand-père ?')],
    'ded': [
        Q('« Le frère de ma mère » : dans quel ordre le chinois range-t-il les mots ?', ['Comme le français : le frère, puis la mère, puis moi.', 'À l’envers : moi, puis la mère, puis le frère.', 'Dans n’importe quel ordre, si 的 est présent.'], 1, '', 'Regardez 我妈妈的弟弟 : quel mot vient en premier, lequel en dernier ?', rep='À l’envers du français : 我 → 妈妈 → 弟弟. On part de soi, et la personne dont on parle vient en dernier.'),
        Q('我妈妈, mais 我妈妈的弟弟 : quand 的 tombe-t-il ?', ['Entre 我 (你, 他) et un proche : le lien est étroit.', 'Après toute personne qui porte un nom chinois.', 'Quand la phrase est une question, pour aller vite.'], 0, '', 'Comparez ce qui précède 妈妈 et ce qui précède 弟弟.', rep='Entre 我 / 你 / 他 et un proche, 的 tombe : 我妈妈, 你爷爷, 她老公. Entre deux noms, il reste : 妈妈的弟弟.'),
        Q('这个戴眼镜的是你爷爷吧？ : que désigne 戴眼镜的 ?', ['Les lunettes du grand-père.', 'L’action de mettre ses lunettes.', 'La personne qui porte des lunettes.'], 2, '', 'Quel mot pourrait-on ajouter après 的 ?', rep='戴眼镜的 = 戴眼镜的人. Quand on voit de qui on parle, le nom tombe et 的 reste.'),
        Q('Comment demander quel lien unit deux personnes ?', ['他是你什么人？', '他是什么你人？', '他有你什么人？'], 0, '', 'Lao Wang pose cette question pour l’homme de grande taille.', rep='他是你什么人？ : « il est quoi, pour toi ? ». On répond par le lien : 他是我舅舅.')],
    'regle': {'txt': 'On empile les liens {0} le nom : 我妈妈{1}弟弟. Entre 我 et un proche, 的 {2} : 我妈妈. Pour montrer quelqu’un, un détail + {3} suffit : 戴眼镜的.', 'chips': ['devant', 'derrière', '的', '的', 'tombe', 'reste'], 'ok': ['devant', '的', 'tombe', '的'], 'hint': 'Relisez 我妈妈的弟弟 : qui vient en dernier ?'},
    'fiche': {'gid': 'g331', 'suite': 'montrer quelqu’un, puis le récapitulatif', 'cartes': [
        CARTE('Empiler les liens', S331, 'De moi vers la personne', '的', 'Le français dit « le frère <b>de</b> ma mère ». Le chinois part de <b>moi</b> et arrive à la personne : <span class="zh">我妈妈的弟弟</span>.',
              anim('我/wǒ 妈妈/mā_ma 的/de 弟弟/dì_di', 'c c de v', ['On parle de quelqu’un : 弟弟, un petit frère.', 'Le frère de qui ? On remonte : 我, 妈妈.', '的 relie la mère et le frère.', '我妈妈的弟弟。', 'Et ce frère-là a un nom : 舅舅.']), piege='on ne dit pas <span class="zh">弟弟的我妈妈</span>. La personne dont on parle vient toujours en dernier.'),
        CARTE('Montrer quelqu’un', S331, 'Un détail + 的', '个', 'Devant une photo, on montre quelqu’un par un détail. Le nom peut tomber : <span class="zh">戴眼镜的</span> = <span class="zh">戴眼镜的人</span>. On ajoute souvent <span class="zh">这个</span> ou <span class="zh">那个</span>, devant ou derrière.',
              anim('戴眼镜/dài_yǎn_jìng 的/de 那个/nà_ge', 'c de v', ['On montre quelqu’un : 那个, « celui-là ».', 'Lequel ? Celui qui porte des lunettes.', '的 ferme la description.', '戴眼镜的那个。', 'Pas besoin de dire 人 : on voit de qui on parle.']), [M('短头发的是我妈妈。', 'Duǎn tóu fa de shì wǒ mā ma.', 'Celle aux cheveux courts, c’est ma mère.')]),
        CARTE('Récapitulatif', S331, 'Les mots et les côtés', '家', '<b>Côté du père</b> : 爷爷, 奶奶 ; 伯伯 (frère aîné), 叔叔 (frère cadet), 姑姑 (sœur).<br><b>Côté de la mère</b> : 外公, 外婆 ; 舅舅 (frère), 阿姨 (sœur).<br>Une même personne est 爷爷 pour l’un et 外公 pour l’autre : tout dépend de qui parle.',
              ex=[M('他是你什么人？', 'Tā shì nǐ shén me rén?', 'C’est qui, pour toi ?'), M('她是我爸爸的妹妹。', 'Tā shì wǒ bà ba de mèi mei.', 'C’est la petite sœur de mon père.')])]},
    'etapes': [
        {'type': 'ordre', 'nom': 'a · Empiler les liens', 'sur': 'Dites en chinois', 'consigne': C_ORDRE, 'exemple': '« le père de ma mère » → <span class="zh">我 · 妈妈 · 的 · 爸爸</span>', 'items': [
            EL('le grand frère de mon père', '我/wǒ 爸爸/bà_ba 的/de 哥哥/gē_ge', '弟弟/dì_di 是/shì 个/ge', '我爸爸的哥哥 : c’est 伯伯.', 'Partez de vous.'), EL('la petite sœur de ma mère', '我/wǒ 妈妈/mā_ma 的/de 妹妹/mèi_mei', '姐姐/jiě_jie 是/shì 了/le', '我妈妈的妹妹 : c’est 阿姨.', 'Moi, ma mère, sa sœur.'),
            EL('le mari de ma grande sœur', '我/wǒ 姐姐/jiě_jie 的/de 丈夫/zhàng_fu', '妻子/qī_zi 是/shì 妹妹/mèi_mei', '丈夫 zhàng fu : le mari. À l’oral, 老公.', 'Le mari vient en dernier.'), EL('la femme de mon oncle (le frère de ma mère)', '我/wǒ 舅舅/jiù_jiu 的/de 妻子/qī_zi', '叔叔/shū_shu 丈夫/zhàng_fu 是/shì', '舅舅的妻子 : ce que Lao Wang avait cru.', 'Quel oncle est du côté de la mère ?'),
            EL('la fille de ma tante (la sœur de mon père)', '我/wǒ 姑姑/gū_gu 的/de 女儿/nǚ_ér', '阿姨/ā_yí 儿子/ér_zi 是/shì', '姑姑的女儿, comme sur la deuxième photo.', 'Quelle tante est du côté du père ?'), EL('les photos de ma grand-mère maternelle', '我/wǒ 外婆/wài_pó 的/de 照片/zhào_piàn', '奶奶/nǎi_nai 是/shì 们/men', 'Le même ordre vaut pour une chose : 外婆的照片.', 'La chose vient en dernier.'),
            EL('C’est le fils de ma grande sœur.', '他/tā 是/shì 我/wǒ 姐姐/jiě_jie 的/de 儿子/ér_zi', '有/yǒu 女儿/nǚ_ér 妹妹/mèi_mei', '他是 + le lien empilé.', 'D’abord « c’est », puis partez de vous.'), EL('Celle qui porte des lunettes est ma tante.', '戴/dài 眼镜/yǎn_jìng 的/de 是/shì 我/wǒ 姑姑/gū_gu', '有/yǒu 人/rén 他/tā', '戴眼镜的 = la personne à lunettes.', 'Le détail d’abord, avec 的.', ['戴眼镜的人是我姑姑']),
            EL('Qui est l’homme de grande taille ?', '高/gāo 个子/gè_zi 的/de 男/nán 的/de 是/shì 谁/shéi', '吗/ma 有/yǒu 很/hěn', '高个子的男的 : deux 的, l’un pour le détail, l’autre pour « homme ».', 'Le détail, puis « l’homme », puis la question.', ['高个子的是谁']), EL('Le petit frère de son père est mon professeur.', '他/tā 爸爸/bà_ba 的/de 弟弟/dì_di 是/shì 我/wǒ 老师/lǎo_shī', '有/yǒu 哥哥/gē_ge 叫/jiào', 'Tout le groupe 他爸爸的弟弟 est le sujet.', 'D’abord la personne, avec tous ses liens.')]},
        {'type': 'choisir', 'nom': 'b · Devinettes', 'consigne': ['Chaque devinette décrit quelqu’un avec d’autres mots que dans le dialogue. Lisez-la pas à pas.', 'Qui est-ce ? Touchez la réponse, puis <b>Vérifier</b>.'], 'items': [
            DG('我外婆的女儿，不是我妈妈。', 'Wǒ wài pó de nǚ ér, bú shì wǒ mā ma.', ['姑姑', '阿姨', '姐姐'], 1, 'Une fille de ma grand-mère maternelle, autre que ma mère : sa sœur, 阿姨.'), DG('我爷爷的女儿。', 'Wǒ yé ye de nǚ ér.', ['姑姑', '妹妹', '阿姨'], 0, 'La fille de 爷爷 est la sœur de mon père : 姑姑.'),
            DG('我妈妈的爸爸的儿子。', 'Wǒ mā ma de bà ba de ér zi.', ['叔叔', '爸爸', '舅舅'], 2, '我妈妈的爸爸 = 外公 ; son fils est le frère de ma mère : 舅舅.'), DG('我爸爸的妈妈。', 'Wǒ bà ba de mā ma.', ['外婆', '奶奶', '姑姑'], 1, 'La mère du père : 奶奶 nǎi nai.'),
            DG('我奶奶的儿子，比我爸爸小。', 'Wǒ nǎi nai de ér zi, bǐ wǒ bà ba xiǎo.', ['叔叔', '伯伯', '舅舅'], 0, '比我爸爸小 : plus jeune que mon père. C’est 叔叔.'), DG('我爷爷的儿子，比我爸爸大。', 'Wǒ yé ye de ér zi, bǐ wǒ bà ba dà.', ['叔叔', '舅舅', '伯伯'], 2, '比我爸爸大 : plus âgé que mon père. C’est 伯伯.'),
            DG('我妈妈的妈妈。', 'Wǒ mā ma de mā ma.', ['奶奶', '外婆', '阿姨'], 1, 'La mère de la mère : 外婆 wài pó. Dans le Nord, 姥姥.'), DG('我外公的妻子。', 'Wǒ wài gōng de qī zi.', ['外婆', '妈妈', '奶奶'], 0, 'L’épouse de 外公 : 外婆.'),
            Q('Complétez : 我爸爸是我妈妈的___。', ['妻子', '儿子', '丈夫'], 2, '丈夫 zhàng fu : le mari. À l’oral : 老公.', 'Un homme, marié avec elle.', zh=True), Q('Complétez : 我妈妈是我爸爸的___。', ['丈夫', '老婆', '女儿'], 1, '老婆 lǎo po : la femme, l’épouse, à l’oral. Plus neutre : 妻子.', 'Une femme, mariée avec lui.', zh=True),
            DG('我舅舅的姐姐，我的妈妈是她的妹妹。', 'Wǒ jiù jiu de jiě jie, wǒ de mā ma shì tā de mèi mei.', ['阿姨', '外婆', '姑姑'], 0, 'La grande sœur de ma mère : aînée ou cadette, c’est 阿姨.'), DG('宝宝的妈妈的老公。', 'Bǎo bao de mā ma de lǎo gōng.', ['宝宝的舅舅', '宝宝的爸爸', '宝宝的爷爷'], 1, 'Le mari de la maman du bébé : son papa.')]},
        {'type': 'ecrit', 'nom': 'c · 他是你什么人？', 'arbre': A_PLEIN, 'consigne': ['Vous êtes <b>Meiling</b>, et voici votre arbre. Lao Wang vous montre quelqu’un et demande quel est votre lien.', 'Répondez en tapant <b>le mot qui manque</b> avec le clavier chinois, puis touchez <b>Vérifier</b>.'], 'items': [
            PF('Lao Wang demande :', '他是我', '。', ['外公', '姥爷'], '外公, le père de la mère. Dans le Nord, 姥爷.', 'Cherchez les lunettes dans l’arbre.', 'Tā shì wǒ wài gōng.', ('这个戴眼镜的是你什么人？', 'Zhè ge dài yǎn jìng de shì nǐ shén me rén?')), PF('Lao Wang demande :', '他是我', '。', ['舅舅'], '舅舅, le frère de la mère.', 'Cherchez 高个子 dans l’arbre.', 'Tā shì wǒ jiù jiu.', ('这个高个子的是你什么人？', 'Zhè ge gāo gè zi de shì nǐ shén me rén?')),
            PF('Lao Wang demande :', '她是我', '。', ['阿姨'], '阿姨, la sœur de la mère.', 'Cherchez 长头发 dans l’arbre.', 'Tā shì wǒ ā yí.', ('这个长头发的是你什么人？', 'Zhè ge cháng tóu fa de shì nǐ shén me rén?')), PF('Lao Wang demande :', '他是我爸爸的', '。', ['哥哥'], '伯伯 = 爸爸的哥哥, le frère aîné du père.', 'Est-il à gauche ou à droite du père ?', 'Tā shì wǒ bà ba de gē ge.', ('你伯伯是谁？', 'Nǐ bó bo shì shéi?')),
            PF('Lao Wang demande :', '她是我姑姑的', '。', ['女儿', '孩子'], '姑姑的女儿. En HSK 3, vous apprendrez le mot pour « cousine ».', 'Suivez le trait qui descend de 姑姑.', 'Tā shì wǒ gū gu de nǚ ér.', ('这个八岁的小孩儿是谁？', 'Zhè ge bā suì de xiǎo háir shì shéi?')), PF('Lao Wang demande :', '他是我阿姨的', '。', ['儿子', '孩子', '宝宝'], 'Le bébé est le fils de 阿姨.', 'Suivez le trait qui monte du bébé.', 'Tā shì wǒ ā yí de ér zi.', ('这个两岁的宝宝是谁？', 'Zhè ge liǎng suì de bǎo bao shì shéi?')),
            PF('Lao Wang demande :', '他是我', '。', ['叔叔'], '叔叔, le frère cadet du père.', 'Le frère cadet du père : à sa droite dans l’arbre.', 'Tā shì wǒ shū shu.', ('李明是你爸爸的弟弟吧？他是你什么人？', 'Lǐ Míng shì nǐ bà ba de dì di ba? Tā shì nǐ shén me rén?'))]},
        {'type': 'ecrit', 'nom': 'd · 哪个是你舅舅？', 'arbre': A_PLEIN, 'consigne': ['Cette fois, Lao Wang cherche quelqu’un sur la photo. Montrez-lui la personne <b>par un détail</b>, celui de l’arbre.', 'Tapez le détail, sans 的, puis touchez <b>Vérifier</b>.'], 'items': [
            PF('Répondez par le détail.', '', '的那个。', ['高个子', '个子高'], '高个子的那个 : « le grand ».', 'Lisez l’étiquette claire sous 舅舅.', 'Gāo gè zi de nà ge.', ('哪个是你舅舅？', 'Nǎ ge shì nǐ jiù jiu?')), PF('Répondez par le détail.', '', '的那个。', ['戴眼镜'], '戴眼镜的那个.', 'Lisez l’étiquette claire sous 外公.', 'Dài yǎn jìng de nà ge.', ('哪个是你外公？', 'Nǎ ge shì nǐ wài gōng?')),
            PF('Répondez par le détail.', '', '的那个。', ['短头发', '头发短'], '短头发的那个.', 'Lisez l’étiquette claire sous 妈妈.', 'Duǎn tóu fa de nà ge.', ('哪个是你妈妈？', 'Nǎ ge shì nǐ mā ma?')), PF('Répondez par le détail.', '', '的那个。', ['长头发', '头发长'], '长头发的那个.', 'Lisez l’étiquette claire sous 阿姨.', 'Cháng tóu fa de nà ge.', ('哪个是你阿姨？', 'Nǎ ge shì nǐ ā yí?')),
            PF('Répondez par le détail.', '', '的那个。', ['八岁'], '八岁的那个 : l’âge aussi peut désigner quelqu’un.', 'Lisez l’étiquette claire sous la fille de 姑姑.', 'Bā suì de nà ge.', ('哪个是你姑姑的女儿？', 'Nǎ ge shì nǐ gū gu de nǚ ér?'))]},
        {'type': 'oral', 'nom': 'e · Devinettes au micro', 'consigne': ['Écoutez la devinette (bouton rouge) et dites <b>le mot de parenté</b> au micro.', 'Vous pouvez répondre d’un mot, ou par une phrase : 是我舅舅.', C_VU], 'items': [
            OQ('我妈妈的弟弟，我叫他什么？', 'Wǒ mā ma de dì di, wǒ jiào tā shén me?', 'Le petit frère de ma mère, comment je l’appelle ?', '舅舅', [], [('舅舅', 'Vous dites 舅舅')], '舅舅。'), OQ('我爸爸的妹妹，我叫她什么？', 'Wǒ bà ba de mèi mei, wǒ jiào tā shén me?', 'La petite sœur de mon père, comment je l’appelle ?', '姑姑', [], [('姑姑|姑', 'Vous dites 姑姑')], '姑姑。'),
            OQ('我爸爸的爸爸，我叫他什么？', 'Wǒ bà ba de bà ba, wǒ jiào tā shén me?', 'Le père de mon père, comment je l’appelle ?', '爷爷', [], [('爷爷', 'Vous dites 爷爷')], '爷爷。'), OQ('我妈妈的妈妈，我叫她什么？', 'Wǒ mā ma de mā ma, wǒ jiào tā shén me?', 'La mère de ma mère, comment je l’appelle ?', '外婆 ou 姥姥', [], [('外婆|姥姥', 'Vous dites 外婆 ou 姥姥')], '外婆。'),
            OQ('我爸爸的哥哥，我叫他什么？', 'Wǒ bà ba de gē ge, wǒ jiào tā shén me?', 'Le grand frère de mon père, comment je l’appelle ?', '伯伯', [], [('伯伯|伯', 'Vous dites 伯伯')], '伯伯。'), OQ('我妈妈的妹妹，我叫她什么？', 'Wǒ mā ma de mèi mei, wǒ jiào tā shén me?', 'La petite sœur de ma mère, comment je l’appelle ?', '阿姨', [], [('阿姨|姨', 'Vous dites 阿姨')], '阿姨。')]}]}

RELIER1 = {'id': 'p1-relier', 'type': 'relier', 'nom': 'Caractère, pinyin, sens : les mots de la famille', 'court_nom': 'caractère, pinyin, sens', 'sous': 'Caractère, pinyin, sens', 'comp': 'Compréhension écrite', 'comp_aff': 'Lexique et tons', 'min': 5, 'obj': 'fixer tous les mots nouveaux, avec le ton neutre des mots redoublés.', 'revoir': '外公 et 爷爷',
    'consigne': C_RELIER[:2] + ['Dans les mots redoublés, la deuxième syllabe perd son ton : yé ye, jiù jiu. Touchez un mot pour l’entendre.'] + C_RELIER[3:], 'groupes': [
        [M('外公', 'wài gōng', 'grand-père (côté mère)'), M('外婆', 'wài pó', 'grand-mère (côté mère)'), M('爷爷', 'yé ye', 'grand-père (côté père)'), M('奶奶', 'nǎi nai', 'grand-mère (côté père)'), M('全家', 'quán jiā', 'toute la famille')],
        [M('舅舅', 'jiù jiu', 'oncle (frère de la mère)'), M('阿姨', 'ā yí', 'tante (sœur de la mère)'), M('伯伯', 'bó bo', 'oncle (frère aîné du père)'), M('叔叔', 'shū shu', 'oncle (frère cadet du père)'), M('姑姑', 'gū gu', 'tante (sœur du père)')],
        [M('妻子', 'qī zi', 'épouse'), M('丈夫', 'zhàng fu', 'mari'), M('小孩儿', 'xiǎo háir', 'enfant'), M('照片', 'zhào piàn', 'photo'), M('高个子', 'gāo gè zi', 'personne de grande taille')],
        [M('老公', 'lǎo gōng', 'mari (oral)'), M('老婆', 'lǎo po', 'femme, épouse (oral)'), M('宝宝', 'bǎo bao', 'bébé (oral)'), M('我家那位', 'wǒ jiā nà wèi', 'ma moitié (oral)'), M('什么人', 'shén me rén', 'quel lien, qui pour toi')]],
    'indice': 'Les traits en pointillés rouges sont à revoir. Touchez le mot pour l’entendre. 外, « dehors », marque le côté de la mère.', 'bravo': '女 se cache dans 奶, 姨, 姑, 婆, 妻 : toutes des femmes. 舅 contient 男, l’homme.'}

# --- Fin de partie, 1 : phrases à compléter sur un arbre rempli --------------
N2 = [('a1', 1, 0, 'h', '李大山', 'Lǐ Dà shān'), ('a2', 2, 0, 'f', '陈美', 'Chén Měi'), ('b1', 6, 0, 'h', '王国华', 'Wáng Guó huá'), ('b2', 7, 0, 'f', '张秀兰', 'Zhāng Xiù lán'),
      ('c1', 0, 1, 'h', '李海', 'Lǐ Hǎi'), ('c2', 1, 1, 'h', '李伟', 'Lǐ Wěi'), ('c3', 2, 1, 'h', '李江', 'Lǐ Jiāng'), ('c4', 3, 1, 'f', '李燕', 'Lǐ Yàn'), ('d1', 4.8, 1, 'f', '王兰', 'Wáng Lán'), ('d2', 5.9, 1, 'h', '王军', 'Wáng Jūn'), ('d3', 6.9, 1, 'f', '周红', 'Zhōu Hóng'), ('d4', 8, 1, 'f', '王梅', 'Wáng Méi'),
      ('e1', 2.9, 2, 'h', '李强', 'Lǐ Qiáng'), ('e2', 3.9, 2, 'f', '李丽', 'Lǐ Lì'), ('e3', 4.9, 2, 'h', '李冬', 'Lǐ Dōng'), ('e4', 6.4, 2, 'f', '王静', 'Wáng Jìng')]
ARB2 = {'noeuds': [ND(i, x, y, s, hz=h, py=p) for i, x, y, s, h, p in N2], 'z': .9, 'couples': [['a1', 'a2'], ['b1', 'b2'], ['d2', 'd3'], ['c2', 'd1', 'bas', 3.9]],
        'enfants': [{'p': ['a1', 'a2'], 'e': ['c1', 'c2', 'c3', 'c4']}, {'p': ['b1', 'b2'], 'e': ['d1', 'd2', 'd4']}, {'p': ['c2', 'd1'], 'e': ['e1', 'e2', 'e3']}, {'p': ['d2', 'd3'], 'e': ['e4']}]}
ID2 = {h: i for i, x, y, s, h, p in N2}; PY2 = {h: p for i, x, y, s, h, p in N2}
PYL = {'爷爷': 'yé ye', '奶奶': 'nǎi nai', '外公': 'wài gōng', '外婆': 'wài pó', '伯伯': 'bó bo', '叔叔': 'shū shu', '姑姑': 'gū gu', '舅舅': 'jiù jiu', '阿姨': 'ā yí', '哥哥': 'gē ge', '弟弟': 'dì di', '姐姐': 'jiě jie', '妹妹': 'mèi mei', '爸爸': 'bà ba', '妈妈': 'mā ma', '儿子': 'ér zi', '女儿': 'nǚ ér', '丈夫': 'zhàng fu', '妻子': 'qī zi'}
ORAL_ = {'丈夫': ['老公'], '妻子': ['老婆'], '外公': ['姥爷'], '外婆': ['姥姥'], '儿子': ['孩子'], '女儿': ['孩子']}
def lien2(x, y):
    """Le mot pour « x est le … de y », calculé sur l’arbre."""
    m = K.lien(ARB2, ID2[y], ID2[x]); assert m, (x, y); return m
def PC(x, y, leurres, rang, why):
    m = lien2(x, y); assert m not in leurres
    o = list(leurres); o.insert(rang, m)
    return Q('Complétez : %s是%s的___。' % (x, y), o, rang, why, 'Partez de %s dans l’arbre, puis cherchez %s.' % (y, x), zh=True)
def PT(x, y, why):
    m = lien2(x, y)
    return PF('Qui est-ce, pour %s ?' % y, '%s是%s的' % (x, y), '。', [m] + ORAL_.get(m, []), why, 'Partez de %s dans l’arbre, puis cherchez %s.' % (y, x), '%s shì %s de %s.' % (PY2[x], PY2[y], PYL[m]))
PHRASES1 = {'id': 'p1-phrases', 'type': 'serie', 'nom': 'Une autre famille : phrases à compléter', 'court_nom': 'les phrases à compléter', 'sous': 'Retenir', 'comp': 'Production écrite', 'comp_aff': 'Lexique', 'min': 8, 'obj': 'utiliser tous les mots de parenté sur une famille qu’on ne connaît pas.', 'revoir': 'les deux côtés de la famille',
    'consigne': ['Deux étapes sur une même famille : choisir le mot, puis l’écrire.'],
    'etapes': [
        {'type': 'choisir', 'nom': 'a · Choisir le mot', 'arbre': ARB2, 'consigne': ['Voici une nouvelle famille. Repérez d’abord <b>李丽</b>, dans la génération du bas : ses parents, ses grands-parents, ses oncles et tantes.', 'Lisez la phrase, cherchez les deux personnes dans l’arbre, puis touchez <b>le mot de parenté</b> qui convient.', 'Attention : une même personne change de nom selon celui qui parle.'], 'items': [
            PC('王兰', '李伟', ['丈夫', '妹妹'], 1, '♥ les relie : 王兰 est l’épouse, 妻子 (à l’oral 老婆).'), PC('李大山', '李丽', ['外公', '伯伯'], 0, 'Le père de son père : 爷爷.'), PC('张秀兰', '李丽', ['奶奶', '阿姨'], 2, 'La mère de sa mère : 外婆.'),
            PC('李海', '李冬', ['叔叔', '舅舅'], 1, 'Le frère aîné de son père (à gauche de 李伟) : 伯伯.'), PC('李江', '李强', ['伯伯', '舅舅'], 0, 'Le frère cadet de son père (à droite de 李伟) : 叔叔.'), PC('李燕', '李丽', ['阿姨', '姐姐'], 2, 'La sœur de son père : 姑姑.'),
            PC('王军', '李冬', ['叔叔', '伯伯'], 2, 'Le frère de sa mère : 舅舅.'), PC('王梅', '李强', ['姑姑', '外婆'], 1, 'La sœur de sa mère : 阿姨.'), PC('王梅', '王静', ['阿姨', '妹妹'], 0, 'Pour 王静, 王梅 est la sœur du père : 姑姑. Pour 李强, la même personne est 阿姨.'),
            PC('王国华', '王静', ['外公', '爸爸'], 1, 'Pour 王静, c’est le père du père : 爷爷. Pour 李丽, le même homme est 外公.'), PC('李强', '李丽', ['弟弟', '叔叔'], 2, 'À gauche de 李丽 : plus âgé. 哥哥.')]},
        {'type': 'ecrit', 'nom': 'b · Taper le mot', 'arbre': ARB2, 'consigne': ['La même famille. Cette fois, <b>tapez le mot</b> avec le clavier chinois, sans proposition.', 'Touchez <b>Vérifier</b>. Les formes orales (老公, 老婆, 姥姥, 姥爷) sont acceptées.'], 'items': [
            PT('陈美', '李强', 'La mère de son père : 奶奶.'), PT('李伟', '王兰', 'Le mari : 丈夫, ou 老公 à l’oral.'), PF('Les enfants de 李伟', '李伟有三个孩子：一个女儿，两个', '。', ['儿子'], '李丽 est la fille ; 李强 et 李冬 sont les fils.', 'Deux garçons, pour leur père.', 'Lǐ Wěi yǒu sān ge hái zi: yí ge nǚ ér, liǎng ge ér zi.'), PT('王静', '周红', 'Sa fille : 女儿.'),
            PT('李冬', '李丽', 'À droite de 李丽 : plus jeune. 弟弟.'), PT('李丽', '李强', 'Plus jeune que lui : 妹妹.'), PT('王国华', '李冬', 'Le père de sa mère : 外公, ou 姥爷 dans le Nord.'), PT('张秀兰', '王静', 'La mère de son père : 奶奶. Pour 李丽, la même femme est 外婆.'),
            PT('李江', '李海', 'À droite de 李海 : plus jeune. 弟弟.'), PT('王兰', '王静', 'La sœur de son père : 姑姑.'), PF('La famille de 王军', '王军家有三', '人。', ['口'], '口 compte les membres d’une famille : 王军, 周红 et 王静.', 'Le classificateur de la famille.', 'Wáng Jūn jiā yǒu sān kǒu rén.'), PT('李海', '李强', 'Le frère aîné de son père : 伯伯.')]}]}

# --- Fin de partie, 2 : le casse-tête -----------------------------------------
ARB3 = {'noeuds': [ND(*n) for n in [('a1', 1.2, 0, 'h'), ('a2', 2.2, 0, 'f'), ('b1', 6, 0, 'h'), ('b2', 7, 0, 'f'), ('c1', 0, 1, 'h'), ('c2', 1, 1, 'f'), ('c3', 2.1, 1, 'h'), ('c4', 3.2, 1, 'f'), ('c5', 4.2, 1, 'h'),
        ('d1', 5.5, 1, 'f'), ('d2', 6.6, 1, 'f'), ('d3', 7.7, 1, 'h'), ('d4', 8.7, 1, 'f'), ('e1', 0.5, 2, 'h'), ('e2', 3.4, 2, 'h'), ('e3', 4.6, 2, 'f'), ('e4', 5.6, 2, 'h'), ('e5', 8.2, 2, 'h')]],
    'couples': [['a1', 'a2'], ['b1', 'b2'], ['c1', 'c2'], ['c4', 'c5'], ['d3', 'd4'], ['c3', 'd1', 'bas', 4.85]],
    'enfants': [{'p': ['a1', 'a2'], 'e': ['c1', 'c3', 'c4']}, {'p': ['b1', 'b2'], 'e': ['d1', 'd2', 'd3']}, {'p': ['c1', 'c2'], 'e': ['e1']}, {'p': ['c4', 'c5'], 'e': ['e2']}, {'p': ['c3', 'd1'], 'e': ['e3', 'e4']}, {'p': ['d3', 'd4'], 'e': ['e5']}]}
SOL3 = {'a1': '张国强', 'a2': '李秀英', 'b1': '刘建华', 'b2': '陈玉兰', 'c1': '张明', 'c2': '赵红', 'c3': '张亮', 'c4': '张丽', 'c5': '黄伟', 'd1': '刘芳', 'd2': '刘燕', 'd3': '刘军', 'd4': '孙静', 'e1': '张浩', 'e2': '黄小宝', 'e3': '小月', 'e4': '张乐', 'e5': '刘欢'}
def I(hz, py, noms, *regles): return {'hz': hz, 'py': py, 'noms': noms, 'regles': list(regles)}
def LI(de, lien, a, non=0): return dict({'de': de, 'lien': lien, 'a': a}, **({'non': 1} if non else {}))
def NB(de, liens, n): return {'de': de, 'liens': liens, 'nb': n}
def DE2(de, lien, puis, alors): return {'de': de, 'lien': lien, 'puis': puis, 'alors': alors}
INDICES = [
    I('小月的爸爸叫张亮，他有一个哥哥和一个妹妹。', 'Xiǎo yuè de bà ba jiào Zhāng Liàng, tā yǒu yí ge gē ge hé yí ge mèi mei.', ['小月', '张亮'], LI('小月', '爸爸', '张亮'), NB('张亮', ['哥哥'], 1), NB('张亮', ['妹妹'], 1)),
    I('张国强有三个孩子。', 'Zhāng Guó qiáng yǒu sān ge hái zi.', ['张国强'], NB('张国强', ['儿子', '女儿'], 3)),
    I('刘建华不是张浩的爷爷。', 'Liú Jiàn huá bú shì Zhāng Hào de yé ye.', ['刘建华', '张浩'], LI('张浩', '爷爷', '刘建华', 1)),
    I('李秀英是张国强的妻子。', 'Lǐ Xiù yīng shì Zhāng Guó qiáng de qī zi.', ['李秀英', '张国强'], LI('张国强', '妻子', '李秀英')),
    I('陈玉兰的老公是刘欢的爷爷。', 'Chén Yù lán de lǎo gōng shì Liú Huān de yé ye.', ['陈玉兰', '刘欢'], DE2('陈玉兰', '丈夫', '刘欢', '爷爷')),
    I('小月的妈妈有一个弟弟，叫刘军。', 'Xiǎo yuè de mā ma yǒu yí ge dì di, jiào Liú Jūn.', ['小月', '刘军'], LI('小月', '舅舅', '刘军')),
    I('刘燕是刘芳的妹妹。', 'Liú Yàn shì Liú Fāng de mèi mei.', ['刘燕', '刘芳'], LI('刘芳', '妹妹', '刘燕')),
    I('孙静的儿子是刘欢。', 'Sūn Jìng de ér zi shì Liú Huān.', ['孙静', '刘欢'], LI('孙静', '儿子', '刘欢')),
    I('张丽是张亮的妹妹。', 'Zhāng Lì shì Zhāng Liàng de mèi mei.', ['张丽', '张亮'], LI('张亮', '妹妹', '张丽')),
    I('黄伟的妻子是张浩的姑姑。', 'Huáng Wěi de qī zi shì Zhāng Hào de gū gu.', ['黄伟', '张浩'], DE2('黄伟', '妻子', '张浩', '姑姑')),
    I('黄小宝的舅舅是小月的爸爸。', 'Huáng Xiǎo bǎo de jiù jiu shì Xiǎo yuè de bà ba.', ['黄小宝', '小月'], DE2('黄小宝', '舅舅', '小月', '爸爸')),
    I('张浩的叔叔叫张亮。', 'Zhāng Hào de shū shu jiào Zhāng Liàng.', ['张浩', '张亮'], LI('张浩', '叔叔', '张亮')),
    I('张明的妻子叫赵红。', 'Zhāng Míng de qī zi jiào Zhào Hóng.', ['张明', '赵红'], LI('张明', '妻子', '赵红')),
    I('刘芳的儿子叫张乐。', 'Liú Fāng de ér zi jiào Zhāng Lè.', ['刘芳', '张乐'], LI('刘芳', '儿子', '张乐')),
]
A3 = dict(ARB3, noeuds=[dict(n, hz=SOL3[n['id']], py=p) for n, p in zip(ARB3['noeuds'], ['Zhāng Guó qiáng', 'Lǐ Xiù yīng', 'Liú Jiàn huá', 'Chén Yù lán', 'Zhāng Míng', 'Zhào Hóng', 'Zhāng Liàng', 'Zhāng Lì', 'Huáng Wěi', 'Liú Fāng', 'Liú Yàn', 'Liú Jūn', 'Sūn Jìng', 'Zhāng Hào', 'Huáng Xiǎo bǎo', 'Xiǎo yuè', 'Zhāng Lè', 'Liú Huān'])], z=.85)
ID3 = {v: k for k, v in SOL3.items()}; PY3 = {n['hz']: n['py'] for n in A3['noeuds']}
def QF(x, y, leurres, rang, why):
    """« x 叫 y 什么？ »"""
    m = K.lien(ARB3, ID3[x], ID3[y]); assert m and m not in leurres, (x, y, m)
    o = list(leurres); o.insert(rang, m)
    return Q('Comment l’appelle-t-il, ou l’appelle-t-elle ?', o, rang, why, 'Partez de %s dans l’arbre : par quel parent passe-t-on ?' % x, hz='%s叫%s什么？' % (x, y), py='%s jiào %s shén me?' % (PY3[x], PY3[y]), zh=True)
CASSE1 = {'id': 'p1-casse', 'type': 'serie', 'nom': 'Le casse-tête de la famille Zhang', 'court_nom': 'le casse-tête', 'sous': 'Retenir', 'comp': 'Compréhension écrite', 'comp_aff': 'Lire et déduire', 'min': 15, 'obj': 'reconstituer une famille entière à partir d’indices, en changeant de point de vue.', 'revoir': 'les points de vue',
    'consigne': ['Deux étapes : placer les dix-huit personnes, puis répondre sur la famille entière.'],
    'etapes': [
        {'type': 'casse', 'nom': 'Placer les dix-huit personnes', 'arbre': ARB3, 'donne': {'e3': '小月'}, 'sol': SOL3, 'indices': INDICES,
         'consigne': ['L’arbre est vide, sauf <b>小月</b>. Quatorze indices permettent de placer tout le monde. ♥ relie un couple ; les frères et sœurs sont rangés <b>du plus âgé (à gauche) au plus jeune</b>.', 'L’écran est partagé : l’arbre d’un côté, les indices de l’autre. Chaque fenêtre <b>défile toute seule</b>. Tirez la barre du milieu pour agrandir l’une ou l’autre, + et − pour zoomer, la flèche pour voir l’arbre en grand.',
                      'Dans un indice, les noms sont soulignés : <b>glissez un nom</b> jusqu’à sa case, ou touchez le nom puis la case. Vous pouvez aussi toucher une case vide et choisir dans la liste. Pour changer, recommencez.', 'Touchez un indice déjà utilisé : il se grise, son pinyin s’affiche, et les noms déjà placés s’allument dans l’arbre.',
                      'Tous les indices ne servent pas tout de suite : laissez de côté ceux qui ne suffisent pas, revenez-y après. Quand tout est placé, touchez <b>Vérifier</b>. Vous avez <b>trois vérifications</b>.'],
         'solution': '小月 a pour père <span class="zh">张亮</span> ; sa sœur cadette <span class="zh">张丽</span> est donc la <span class="zh">姑姑</span> de <span class="zh">张浩</span>, et son mari est <span class="zh">黄伟</span>. <span class="zh">刘欢</span> se place par sa mère <span class="zh">孙静</span>, la femme de <span class="zh">刘军</span>, le <span class="zh">舅舅</span> de 小月 : d’où <span class="zh">陈玉兰</span> et <span class="zh">刘建华</span>. Il reste <span class="zh">张国强</span> de l’autre côté.'},
        {'type': 'choisir', 'nom': 'Et maintenant, qui appelle qui ?', 'arbre': A3, 'consigne': ['L’arbre est complet. <b>X 叫 Y 什么？</b> veut dire : « comment X appelle-t-il Y ? »', 'Mettez-vous à la place de la première personne, puis choisissez le mot qu’elle emploie.'], 'items': [
            QF('黄小宝', '张国强', ['爷爷', '伯伯'], 1, 'La mère de 黄小宝 est 张丽, la fille de 张国强 : il est donc 外公. Pour 小月, le même homme est 爷爷.'), QF('刘欢', '刘燕', ['阿姨', '妹妹'], 2, '刘燕 est la sœur de son père 刘军 : 姑姑. Pour 小月, elle est 阿姨.'), QF('小月', '刘燕', ['姑姑', '外婆'], 0, 'La sœur de sa mère : 阿姨.'),
            QF('黄小宝', '张明', ['叔叔', '伯伯'], 1, 'Le frère de sa mère, aîné ou cadet : 舅舅.'), QF('张乐', '张明', ['叔叔', '舅舅'], 2, 'Le frère aîné de son père : 伯伯.'), QF('刘欢', '陈玉兰', ['外婆', '姑姑'], 0, 'La mère de son père : 奶奶.'), QF('小月', '张乐', ['哥哥', '叔叔'], 1, 'À droite de 小月 : plus jeune. 弟弟.')]}]}

P1 = {'id': 'p1', 'titre': 'Qui est qui ?', 'meta': 'Audio · deux voix · ≈ 70 min', 'desc': 'Deux personnes regardent des photos sur un téléphone.',
      'fin': 'Vous savez dire qui est qui dans une famille, des deux côtés, et demander quel lien unit deux personnes.',
      'doc': {'nature': 'audio', 'perso': [MEI, WANG], 'lignes': D1, 'photos': [{'img': 'photo-ete', 'de': 1}, {'img': 'photo-hiver', 'de': 14}]},
      'ouvre': {'mots': [], 'mots_aff': [M('外公', 'wài gōng', 'grand-père maternel'), M('外婆', 'wài pó', 'grand-mère maternelle'), M('爷爷', 'yé ye', 'grand-père paternel'), M('奶奶', 'nǎi nai', 'grand-mère paternelle'), M('舅舅', 'jiù jiu', 'frère de la mère'), M('阿姨', 'ā yí', 'sœur de la mère'), M('叔叔', 'shū shu', 'frère cadet du père'), M('姑姑', 'gū gu', 'sœur du père')],
                'chars': ['爷', '奶', '舅', '姑'], 'gram': ['g331'], 'gram_aff': [{'nom': '的', 'fr': 'empiler les liens'}]},
      'acts': [ROUTE, INTRO1, GLOB1, ARBRE1, VF1, REP1, ATEL1, RELIER1, PHRASES1, CASSE1]}
NOMS1 = [h for *_, h, p in N2] + list(SOL3.values())
