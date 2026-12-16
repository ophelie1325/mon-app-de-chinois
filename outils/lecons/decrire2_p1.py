# -*- coding: utf-8 -*-
"""Leçon 2, partie 1 — À la gare (audio, trois voix). Lue par decrire2.py."""
from lecon_lib import L
from aides import *

ZHOU = PE('z', '小周', '周', 'Xiao Zhou', 'jeune femme, au téléphone', '#8A4260', '#F6E9EF', voix='A')
DAWEI = PE('d', '大伟', '伟', 'Dawei', 'homme, au téléphone', '#3C5375', '#E8EEF6', voix='B')
MARIE = PE('m', '玛丽', '玛', 'Marie', 'jeune femme', '#3D7A69', '#E9F3F0', voix='C', cache='p1-glob:0', cache_hz='Troisième voix', cache_fr='à découvrir',
           cache_desc='une femme, à la fin : à vous de découvrir qui c’est')

D1 = [
    L('z', '喂，大伟，你到车站了吗？', 'Wèi, Dà wěi, nǐ dào chē zhàn le ma?', 'Allô, Dawei, tu es arrivé à la gare ?'),
    L('d', '到了到了。这儿人太多了！你朋友长什么样？', 'Dào le dào le. Zhèr rén tài duō le! Nǐ péng you zhǎng shén me yàng?', 'Oui, oui, j’y suis. Il y a un monde fou ! Elle est comment, ton amie ?'),
    L('z', '她是法国人，个子很高，很瘦，长头发。', 'Tā shì Fǎ guó rén, gè zi hěn gāo, hěn shòu, cháng tóu fa.', 'Elle est française, grande, très mince, les cheveux longs.'),
    L('d', '什么颜色的头发？', 'Shén me yán sè de tóu fa?', 'De quelle couleur, les cheveux ?'),
    L('z', '金色的，眼睛是蓝色的，还戴眼镜。', 'Jīn sè de, yǎn jing shì lán sè de, hái dài yǎn jìng.', 'Blonds, les yeux bleus, et elle porte des lunettes.'),
    L('d', '喂？你说得太快了，再说一次！', 'Wèi? Nǐ shuō de tài kuài le, zài shuō yí cì!', 'Allô ? Tu parles trop vite, répète !'),
    L('z', '金——色——的——头发！蓝——眼睛！', 'Jīn — sè — de — tóu fa! Lán — yǎn jing!', 'Che-veux blonds ! Yeux bleus !'),
    L('d', '好好好。那边有一个金头发的，但是她很矮，也不年轻了……', 'Hǎo hǎo hǎo. Nà biān yǒu yí ge jīn tóu fa de, dàn shì tā hěn ǎi, yě bù nián qīng le…', 'D’accord, d’accord. Là-bas, il y en a une blonde, mais elle est petite, et plus très jeune…'),
    L('z', '哈哈，不是她！我朋友很年轻，二十多岁。', 'Hā ha, bú shì tā! Wǒ péng you hěn nián qīng, èr shí duō suì.', 'Ha ha, ce n’est pas elle ! Mon amie est jeune, elle a la vingtaine.'),
    L('d', '欸，她怎么还没出来？太磨蹭了吧！', 'Éi, tā zěn me hái méi chū lái? Tài mó ceng le ba!', 'Dis, pourquoi elle n’est pas encore sortie ? Elle traîne, là !'),
    L('z', '她走得很慢，她的包很大！', 'Tā zǒu de hěn màn, tā de bāo hěn dà!', 'Elle marche lentement, son sac est très gros !'),
    L('d', '哦，我看见她了！大高个儿，金头发，蓝眼睛，戴眼镜……', 'Ò, wǒ kàn jiàn tā le! Dà gāo gèr, jīn tóu fa, lán yǎn jing, dài yǎn jìng…', 'Ah, je la vois ! Une grande, blonde, les yeux bleus, avec des lunettes…'),
    L('z', '对对对，就是她！她叫玛丽。', 'Duì duì duì, jiù shì tā! Tā jiào Mǎ lì.', 'Oui, oui, c’est elle ! Elle s’appelle Marie.'),
    L('d', '欸，美女！你是玛丽吗？', 'Éi, měi nǚ! Nǐ shì Mǎ lì ma?', 'Excuse-moi, mademoiselle ! Tu es Marie ?'),
    L('m', '是啊！你是……？', 'Shì a! Nǐ shì…?', 'Oui ! Et toi, tu es… ?'),
    L('d', '我是大伟，小周的朋友。你中文说得真好！', 'Wǒ shì Dà wěi, Xiǎo Zhōu de péng you. Nǐ Zhōng wén shuō de zhēn hǎo!', 'Je suis Dawei, l’ami de Xiao Zhou. Tu parles vraiment bien chinois !'),
    L('m', '哪里哪里！', 'Nǎ li nǎ li!', 'Oh, pas tant que ça !'),
]

ROUTE = {
    'id': 'p1-route', 'type': 'qcm', 'nom': 'Mise en route : les mots du HSK 1', 'court_nom': 'mise en route', 'sous': 'Révision',
    'comp': 'Compréhension écrite', 'comp_aff': 'Mots du HSK 1', 'min': 3, 'obj': 'retrouver les mots du HSK 1 qui servent à décrire.',
    'consigne': ['Des questions rapides sur des mots que vous connaissez déjà. Touchez le haut-parleur pour entendre.', 'Touchez <b>la réponse</b> qui vous semble juste, puis <b>Vérifier</b>.', 'Si c’est faux, un indice s’affiche : changez votre réponse.'],
    'items': [
        Q('Que veut dire cette phrase ?', ['Son sac est neuf.', 'Son sac est grand.', 'Son sac est joli.'], 1, '大 dà : grand. 很 relie le nom et l’adjectif, sans 是.', 'Le contraire de 小.', hz='她的包很大。', py='Tā de bāo hěn dà.'),
        Q('Quel est le contraire de 大 ?', ['小', '少', '多'], 0, '小 xiǎo : petit. 少 et 多 parlent de quantité : peu, beaucoup.', 'On parle de taille, pas de quantité.', zh=True),
        Q('Que veut dire cette phrase ?', ['Ton téléphone est cher ?', 'C’est bien ton téléphone ?', 'Ton téléphone est neuf ?'], 2, '新 xīn : neuf, nouveau.', 'Pensez à 新同学, « nouvel élève ».', hz='你的手机是新的吗？', py='Nǐ de shǒu jī shì xīn de ma?'),
        Q('Comment dit-on « elle est jolie » ?', ['她是漂亮。', '她很漂亮。', '她有漂亮。'], 1, 'L’adjectif sert de verbe : 她很漂亮. Ni 是 ni 有.', 'En chinois, l’adjectif se passe du verbe « être ».', zh=True),
        Q('Une chanson vous plaît. Vous dites :', ['很好听！', '很好看！', '很好吃！'], 0, '好听 hǎo tīng : agréable à entendre. 好看 se dit de ce qu’on regarde, 好吃 de ce qu’on mange.', 'Une chanson, ça s’écoute.', zh=True),
        Q('Que veut dire cette phrase ?', ['Ce film est long.', 'Ce film est bien.', 'Ce film est récent.'], 1, '好看 hǎo kàn : beau à voir, bien. On le dit d’un film, d’un vêtement, d’une personne.', '好 + 看 : « bon à regarder ».', hz='这个电影很好看。', py='Zhè ge diàn yǐng hěn hǎo kàn.'),
        Q('Que veut dire cette phrase ?', ['Il est très content aujourd’hui.', 'Il est très occupé aujourd’hui.', 'Il est très fatigué aujourd’hui.'], 0, '非常 fēi cháng : extrêmement ; 高兴 gāo xìng : content.', 'Pensez à 很高兴认识你.', hz='他今天非常高兴。', py='Tā jīn tiān fēi cháng gāo xìng.'),
        Q('Complétez : 这儿人太多___！', ['的', '吗', '了'], 2, '太…了 : « trop », ou « vraiment très ». Les deux mots vont ensemble.', '太 appelle un petit mot à la fin.', zh=True),
        Q('La ville n’est pas grande : 这个城市___。', ['不很大', '不大', '没大'], 1, 'Avec 不, 很 disparaît : 不大. 没 ne s’emploie pas devant un adjectif.', 'On retire 很 quand on nie.', zh=True),
        Q('Que veut dire 真 dans cette phrase ?', ['un peu', 'trop', 'vraiment'], 2, '真 zhēn : « vraiment ». On l’emploie pour s’exclamer.', 'On s’exclame devant quelque chose de joli.', hz='你的家真漂亮！', py='Nǐ de jiā zhēn piào liang!'),
        Q('Comment dit-on « une belle photo » ?', ['漂亮的照片', '照片漂亮', '漂亮是照片'], 0, 'Devant le nom, l’adjectif de deux syllabes prend 的 : 漂亮的照片.', 'Ce qui décrit vient avant le nom.', zh=True),
        Q('Complétez : 你今天高兴___高兴？', ['没', '不', '很'], 1, '高兴不高兴 : on pose la question en répétant l’adjectif autour de 不.', 'Question « oui ou non », sans 吗.', zh=True),
    ]}

INTRO1 = {'id': 'p1-intro', 'type': 'intro', 'nom': 'Avant d’écouter : le document', 'sous': 'Introduction', 'comp': 'Compréhension orale', 'min': 0.5,
          'entendre': 'Un enregistrement d’environ {duree} : une conversation téléphonique, dans un endroit bruyant. Une troisième personne parle à la fin. Pendant l’écoute, le nom et la couleur de celui qui parle s’allument.',
          'sert': 'Dire à quoi ressemble quelqu’un, et identifier une personne d’après sa description.',
          'questions': ['Que fait Dawei à la gare ?', 'Pourquoi se trompe-t-il d’abord ?', 'Pourquoi s’impatiente-t-il ?', 'Comment se termine la conversation ?']}

GLOB1 = {
    'id': 'p1-glob', 'type': 'qcm', 'globale': 1, 'ecoute': 1, 'nom': 'Comprendre la situation', 'court_nom': 'comprendre la situation',
    'sous': 'Compréhension globale', 'comp': 'Compréhension orale', 'min': 3, 'obj': 'comprendre la situation : qui cherche qui, et comment ça se termine.', 'consigne': C_GLOB,
    'items': [
        Q('Que fait Dawei à la gare ?', ['Il vient chercher une amie de Xiao Zhou, qu’il ne connaît pas.', 'Il vient chercher Xiao Zhou, qui arrive avec une collègue.', 'Il prend le train avec une amie que Xiao Zhou lui présente.'], 0,
          'Il demande 你朋友长什么样？ (« ton amie, elle est comment ? ») : il doit la reconnaître sans l’avoir jamais vue. À la fin, il se présente : 我是大伟，小周的朋友.', 'Réécoutez de {2} à {3} : que demande Dawei, et sur qui ?', cles=['vient chercher', 'ne connaît pas', 'amie de']),
        Q('Pourquoi se trompe-t-il d’abord ?', ['Il a oublié le nom de la personne et il le demande à tout le monde.', 'Il voit une femme qui a la bonne couleur de cheveux, mais rien d’autre.', 'Il est sorti du mauvais côté de la gare et il attend au mauvais endroit.'], 1,
          '那边有一个金头发的，但是她很矮，也不年轻了 : elle est blonde, mais petite et plus très jeune. Xiao Zhou rit : 哈哈，不是她！', 'Réécoutez de {8} à {9} : qui voit-il, et que répond Xiao Zhou ?'),
        Q('Pourquoi s’impatiente-t-il ?', ['Xiao Zhou refuse de lui donner plus de détails.', 'Il y a du bruit et le téléphone coupe sans arrêt.', 'La personne qu’il attend tarde à sortir de la gare.'], 2,
          '她怎么还没出来？太磨蹭了吧！ : « pourquoi n’est-elle pas encore sortie ? Elle traîne ! » Xiao Zhou l’excuse : elle marche lentement, son sac est très gros.', 'Réécoutez de {10} à {11}.'),
        Q('Comment se termine la conversation ?', ['Il la reconnaît, l’appelle, et la complimente sur son chinois.', 'Il la reconnaît, l’appelle, mais elle refuse de le suivre.', 'Il ne la trouve pas, et Xiao Zhou vient l’aider à chercher.'], 0,
          '我看见她了！ (« je la vois ! »), puis 美女！你是玛丽吗？ Il se présente et lui dit 你中文说得真好！ Elle répond modestement 哪里哪里.', 'Réécoutez à partir de {12}.'),
    ]}

IMGS = ['marie', 'marie-sans-lunettes', 'marie-cheveux-courts', 'marie-yeux-marron']
LET = ['Portrait A', 'Portrait B', 'Portrait C', 'Portrait D']
AVIS1 = {
    'id': 'p1-avis', 'type': 'fiche', 'nom': 'Avis de recherche', 'court_nom': 'l’avis de recherche', 'sous': 'Compréhension détaillée', 'comp': 'Compréhension orale', 'min': 6,
    'obj': 'repérer tous les détails d’une description, puis retrouver la bonne personne.',
    'consigne': ['Xiao Zhou décrit son amie, et Dawei décrit une autre femme. Vous remplissez <b>deux avis</b> : un sur Marie, un sur la femme qui n’est pas Marie.', C_LIGNES,
                 'Réécoutez le passage qui en parle, puis touchez la bonne réponse. L’ordre est libre.', C_FICHE + ' Ensuite, vous cherchez Marie parmi quatre portraits.'],
    'court': 'remplissez les deux avis. Touchez une ligne vide, réécoutez le passage qui en parle, puis touchez la bonne réponse. Quand tout est rempli, touchez Vérifier : vous chercherez ensuite Marie parmi quatre portraits.',
    'cartes': [
        {'av': '玛', 'coul': '#3D7A69', 'titre': 'On cherche : Marie', 'lignes': [
            LG('Nationalité', ['anglaise', 'allemande', 'française'], 2, '她是法国人 ({3}).'),
            LG('Âge', ['la vingtaine', 'la trentaine', 'douze ans'], 0, '二十多岁 : vingt ans et quelques ({9}). 十二岁, « douze ans », a les mêmes chiffres dans un autre ordre.'),
            LG('Taille', ['petite', 'grande', 'moyenne'], 1, '个子很高 ({3}) ; Dawei dit 大高个儿, « une grande » ({12}).'),
            LG('Silhouette', ['mince', 'ronde', 'musclée'], 0, '很瘦 hěn shòu : très mince ({3}).'),
            LG('Longueur des cheveux', ['courts', 'mi-longs', 'longs'], 2, '长头发 cháng tóu fa : les cheveux longs ({3}).'),
            LG('Couleur des cheveux', ['bruns', 'blonds', 'châtains'], 1, '金色的 : dorés, donc blonds ({5}).'),
            LG('Yeux', ['bleus', 'verts', 'marron'], 0, '眼睛是蓝色的 ({5}).'),
            LG('Signe distinctif', ['un chapeau', 'des lunettes', 'une écharpe'], 1, '还戴眼镜 : elle porte aussi des lunettes ({5}). 眼镜 yǎn jìng, les lunettes ; 眼睛 yǎn jing, les yeux.'),
            LG('Ce qu’elle porte', ['un gros sac', 'deux valises', 'un petit sac'], 0, '她的包很大 ({11}).'),
            LG('Sa façon de marcher', ['vite', 'en courant', 'lentement'], 2, '她走得很慢 ({11}).'),
        ]},
        {'av': '?', 'coul': '#776E66', 'titre': 'Ce n’est pas elle', 'lignes': [
            LG('Cheveux', ['noirs', 'blonds', 'roux'], 1, '一个金头发的 : « une blonde » ({8}). C’est ce qui trompe Dawei.'),
            LG('Taille', ['petite', 'grande', 'moyenne'], 0, '她很矮 tā hěn ǎi : elle est petite ({8}).'),
            LG('Âge', ['très jeune', 'la vingtaine', 'plus très jeune'], 2, '也不年轻了 : elle n’est plus toute jeune ({8}). Avec 了, la situation a changé.'),
            LG('Marie, elle, est', ['grande et jeune', 'brune et jeune', 'grande et âgée'], 0, 'Marie est grande (个子很高) et jeune (很年轻，二十多岁) ({9}).'),
        ]}],
    'bravo': 'Vous pouvez maintenant reconnaître Marie dans la foule.',
    'etapes': [{'type': 'choisir', 'nom': 'Retrouver Marie', 'obj': 'reconnaître une personne d’après sa description.',
        'consigne': ['Pensez à l’avis que vous venez de remplir. Voici quatre portraits : <b>un seul</b> est celui de Marie.', 'Chacun des autres diffère d’elle par un seul trait. Touchez votre réponse, puis <b>Vérifier</b>.'],
        'items': [
            Q('Quel portrait est celui de Marie ?', LET, 2, 'Longs cheveux blonds, yeux bleus, lunettes : tout y est.', 'Cheveux longs et blonds, yeux bleus, lunettes.', oi=[IMGS[1], IMGS[2], IMGS[0], IMGS[3]]),
            Q('Ce n’est pas Marie. Pourquoi ?', ['她不戴眼镜。', '她头发不长。', '她不年轻。'], 0, '她不戴眼镜 : elle ne porte pas de lunettes. Marie en porte.', 'Que manque-t-il sur son visage ?', img=IMGS[1], zh=True),
            Q('Ce n’est pas Marie. Pourquoi ?', ['她的头发是黑色的。', '她的头发很短。', '她不戴眼镜。'], 1, '她的头发很短 : ses cheveux sont courts (短 duǎn). Marie a les cheveux longs.', 'Regardez la longueur de ses cheveux.', img=IMGS[2], zh=True),
            Q('Ce n’est pas Marie. Pourquoi ?', ['她的眼睛是绿色的。', '她的头发很短。', '她的眼睛是咖啡色的。'], 2, '咖啡色 kā fēi sè : « couleur café », marron. Marie a les yeux bleus (蓝色).', 'Regardez la couleur de ses yeux.', img=IMGS[3], zh=True),
            Q('De qui parle cette phrase ?', LET, 3, '长头发 et 不戴眼镜 : cheveux longs, sans lunettes.', 'Deux détails : la longueur des cheveux, et les lunettes.', oi=[IMGS[0], IMGS[3], IMGS[2], IMGS[1]], hz='她是长头发，不戴眼镜。', py='Tā shì cháng tóu fa, bú dài yǎn jìng.'),
        ]}]}

VF1 = {
    'id': 'p1-vf', 'type': 'vf', 'ecoute': 1, 'nom': 'Vrai ou faux : Dawei cherche, Xiao Zhou explique', 'court_nom': 'vrai ou faux', 'sous': 'Compréhension fine', 'comp': 'Compréhension orale', 'min': 5,
    'obj': 'saisir les malentendus et les petits mots qui changent le sens.', 'consigne': C_VF,
    'items': [
        VF('Au début de l’appel, Dawei est déjà à la gare.', True, '到了到了 : « j’y suis, j’y suis » ({2}).', 'Réécoutez le début de {2}.'),
        VF('Dawei trouve qu’il n’y a presque personne.', False, '这儿人太多了！ : « il y a un monde fou ici ! » ({2}).', 'Réécoutez {2} : 太多了, ou 太少了 ?', (['Il trouve qu’il y a trop de monde.', 'Il trouve qu’il fait trop chaud.', 'Il trouve que c’est trop petit.'], 0)),
        VF('Dawei n’a pas tout compris, car Xiao Zhou parle trop vite.', True, '你说得太快了，再说一次！ ({6})', 'Réécoutez {6}.'),
        VF('Xiao Zhou répète alors toute la description.', False, 'Elle ne redit que deux choses, en détachant les syllabes : 金色的头发, 蓝眼睛 ({7}).', 'Réécoutez {7} : combien de détails donne-t-elle ?', (['Elle redit la taille et l’âge.', 'Elle redit les cheveux et les yeux.', 'Elle redit seulement le prénom.'], 1)),
        VF('Dawei voit une femme blonde plus âgée que Marie.', True, '也不年轻了 : elle n’est plus toute jeune ({8}).', 'Réécoutez {8}.'),
        VF('Xiao Zhou se fâche quand Dawei se trompe.', False, '哈哈，不是她！ : elle en rit ({9}).', 'Réécoutez le tout début de {9}.', (['Elle soupire et raccroche.', 'Elle doute et hésite.', 'Elle rit et le corrige.'], 2)),
        VF('Dawei trouve que Marie met trop de temps à sortir.', True, '太磨蹭了吧！ : « elle traîne ! » ({10}). 磨蹭 est un mot de l’oral, plus moqueur que 慢.', 'Réécoutez {10}.'),
        VF('D’après Xiao Zhou, Marie marche lentement parce qu’elle est fatiguée.', False, '她走得很慢，她的包很大！ : c’est à cause de son gros sac ({11}).', 'Réécoutez {11} : de quoi parle Xiao Zhou ?', (['C’est parce que son sac est gros.', 'C’est parce qu’il y a du monde.', 'C’est parce qu’elle s’est perdue.'], 0)),
        VF('Dawei connaissait le prénom de Marie avant d’arriver à la gare.', False, 'Xiao Zhou ne le lui donne qu’à la fin : 就是她！她叫玛丽 ({13}).', 'Réécoutez {13} : à quel moment Xiao Zhou dit-elle son prénom ?', (['Il l’a lu sur le sac de Marie.', 'Marie le lui a dit elle-même.', 'Xiao Zhou le lui dit à la fin.'], 2)),
        VF('Dawei interpelle Marie avec un mot courant pour une jeune femme.', True, '美女 měi nǚ, « belle fille », sert à interpeller une jeune femme, même sans compliment. Plus neutre : 小姐. Pour un jeune homme : 帅哥 ({14}).', 'Réécoutez {14}.'),
        VF('Dawei se présente comme le frère de Xiao Zhou.', False, '小周的朋友 : il est son ami ({16}).', 'Réécoutez {16}.', (['Il se présente comme son collègue.', 'Il se présente comme son ami.', 'Il se présente comme son voisin.'], 1)),
        VF('Marie accepte le compliment sur son chinois avec modestie.', True, '哪里哪里 : « oh, pas tant que ça » ({17}).', 'Réécoutez {17}.'),
    ]}

REP1 = {
    'id': 'p1-rep', 'type': 'reperer', 'nom': 'Surligner les mots qui décrivent', 'court_nom': 'surligner la description', 'sous': 'Repérer', 'comp': 'Compréhension écrite', 'comp_aff': 'Vocabulaire en contexte', 'min': 4,
    'obj': 'retrouver dans le texte tout ce qui décrit une personne, et le classer.',
    'consigne': ['Vous avez compris la conversation : le texte s’affiche maintenant. Regardez les morceaux soulignés.',
                 'Pour chacun, demandez-vous ce qu’il décrit : la <b>silhouette</b> (grande, mince…), la <b>tête</b> (cheveux, yeux, lunettes), l’<b>âge</b>, ou la <b>façon de faire</b> (parler, marcher…).',
                 'Touchez d’abord un surligneur en bas de l’écran, puis le morceau qui correspond.', 'Exemple déjà fait : « 个子很高， » est surligné en jaune : c’est la taille.'],
    'surligneurs': [{'k': 'sil', 'lab': 'Silhouette', 'coul': '#F6D77A'}, {'k': 'tete', 'lab': 'Tête', 'coul': '#A9C7E8'}, {'k': 'age', 'lab': 'Âge', 'coul': '#B9DFA0'}, {'k': 'fac', 'lab': 'Façon de faire', 'coul': '#EBA5B8'}],
    'lignes': [{'n': 1}, {'n': 2}, SEGS(3, '她是法国人，| / 个子很高，|sil! / 很瘦，|sil / 长头发。|tete'), {'n': 4},
               SEGS(5, '金色的，|tete / 眼睛是蓝色的，|tete / 还戴眼镜。|tete'), SEGS(6, '喂？| / 你说得太快了，|fac / 再说一次！|'), SEGS(7, '金——色——的——头发！|tete / 蓝——眼睛！|tete'),
               SEGS(8, '好好好。| / 那边有一个金头发的，|tete / 但是她很矮，|sil / 也不年轻了……|age'), SEGS(9, '哈哈，不是她！| / 我朋友很年轻，|age / 二十多岁。|age'),
               SEGS(10, '欸，她怎么还没出来？| / 太磨蹭了吧！|fac'), SEGS(11, '她走得很慢，|fac / 她的包很大！|'), SEGS(12, '哦，我看见她了！| / 大高个儿，|sil / 金头发，|tete / 蓝眼睛，|tete / 戴眼镜……|tete'),
               {'n': 13}, {'n': 14}, {'n': 15}, SEGS(16, '我是大伟，小周的朋友。| / 你中文说得真好！|fac'), {'n': 17}],
    'corrige': ['Silhouette : 个子很高, 很瘦, 很矮, et 大高个儿, la forme orale de 个子很高的人.', 'Tête : 长头发, 金色的, 眼睛是蓝色的, 戴眼镜, 金头发, 蓝眼睛.',
                'Âge : 不年轻了, 很年轻, 二十多岁.', 'Façon de faire : 说得太快了, 走得很慢, 说得真好 (verbe + 得 : vous les retrouverez en partie 2), et 磨蹭, qui se moque de quelqu’un de lent.'],
    'note': 'La couleur se dit de deux façons : 眼睛是蓝色的 (une phrase) et 蓝眼睛 (un groupe de mots). C’est l’objet de l’atelier qui suit.'}

ATEL1 = {
    'id': 'p1-atelier', 'type': 'atelier', 'nom': 'Atelier : décrire quelqu’un', 'court_nom': 'l’atelier « décrire »', 'sous': 'Atelier de grammaire', 'comp': 'Production écrite', 'comp_aff': 'Grammaire', 'min': 14,
    'obj': 'décrire la taille, les cheveux et les yeux sans traduire « être » ni « avoir ».', 'consigne': C_ATEL,
    'obs': [
        OBS('小周', '她[b:个子很高]，[b:很瘦]，长头发。', 'Tā gè zi hěn gāo, hěn shòu, cháng tóu fa.', 'Elle est grande, très mince, les cheveux longs.'),
        OBS('大伟', '[b:什么颜色的]头发？', 'Shén me yán sè de tóu fa?', 'De quelle couleur, les cheveux ?'),
        OBS('小周', '眼睛[b:是蓝色的]。', 'Yǎn jing shì lán sè de.', 'Les yeux sont bleus.'),
        OBS('大伟', '那边有一个[b:金头发的]，但是她[b:很矮]。', 'Nà biān yǒu yí ge jīn tóu fa de, dàn shì tā hěn ǎi.', 'Là-bas, il y en a une blonde, mais elle est petite.')],
    'ded': [
        Q('« Elle est grande » : dans 她个子很高, quel mot traduit « est » ?', ['Aucun : l’adjectif suffit, avec 很 devant.', '个子 : il joue le rôle du verbe « être ».', '很 : il veut dire « est » devant un adjectif.'], 0, '', 'Cherchez 是 dans la phrase : y est-il ?', rep='Aucun : l’adjectif sert de verbe, avec 很 devant. 她个子是高 serait fautif.'),
        Q('« Elle a les cheveux longs » : comment le chinois s’y prend-il ?', ['Il emploie 有, comme le français emploie « avoir ».', 'Il nomme la personne, la partie du corps, puis l’adjectif.', 'Il place toujours l’adjectif au tout début de la phrase.'], 1, '', 'Regardez l’ordre dans 她个子很高 : qui, quoi, comment.', rep='La personne, la partie, l’adjectif : 她头发很长, comme 她个子很高. Pas de verbe « avoir ».'),
        Q('眼睛是蓝色的 : pourquoi 是…的 ici, et pas 很 ?', ['Les yeux sont au pluriel : il faut alors 是…的.', 'C’est une couleur : elle range les yeux dans une catégorie.', 'Xiao Zhou insiste : elle répète pour que Dawei entende.'], 1, '', 'Comparez 高, une qualité qu’on mesure, et 蓝色, une couleur.', rep='Une couleur ne se mesure pas : 是 + couleur + 的. On ne dit pas 很蓝色.'),
        {'q': 'Phrase complète, ou simple groupe de mots ? Rangez chaque morceau.', 'type': 'ranger', 'morceaux': [{'h': '长头发', 'b': 1}, {'h': '头发很长', 'b': 0}, {'h': '蓝眼睛', 'b': 1}, {'h': '眼睛是蓝色的', 'b': 0}], 'boites': ['Phrase complète', 'Groupe de mots'],
         'rep': '头发很长 et 眼睛是蓝色的 sont des phrases. Dans 长头发 et 蓝眼睛, l’adjectif court passe devant le nom, sans 的.', 'hint': 'Dans un groupe de mots, le nom vient en dernier.'}],
    'regle': {'txt': 'Une qualité : la partie du corps + {0} + adjectif. Une couleur : la partie du corps + {1} + couleur + {2}. Pour « avoir les cheveux longs », on n’emploie pas {3}.',
              'chips': ['很', '是', '的', '有', '了', '得'], 'ok': ['很', '是', '的', '有'], 'hint': 'Relisez 个子很高 et 眼睛是蓝色的.'},
    'fiche': {'gid': 'g202', 'suite': 'la couleur, puis le récapitulatif', 'cartes': [
        CARTE('L’adjectif sert de verbe', 'Décrire : <span class="zh">很, 不, 太…了</span>', 'Sans 是, sans 有', '很', 'L’adjectif joue lui-même le rôle du verbe. On dit <b>qui</b>, puis <b>quoi</b>, puis <b>comment</b>.',
              anim('她/tā 头发/tóu_fa 很/hěn 长/cháng', 'n c de v', ['On parle d’elle (她), et on veut dire « long » (长).', 'On précise de quoi il s’agit : les cheveux (头发).', '很 relie les deux : il ne pèse presque rien.', '她头发很长。 Ni 是, ni 有.', 'Mot à mot : « elle, cheveux, longs ».']),
              piege='on ne dit ni <span class="zh">她是高</span> ni <span class="zh">她有头发长</span>. « Être » et « avoir » disparaissent.'),
        CARTE('La couleur', 'Décrire : la couleur', '是 + couleur + 的', '色', 'Pour une couleur, on emploie <span class="zh">是</span> … <span class="zh">的</span>. Devant le nom, la couleur se raccourcit : <span class="zh">蓝眼睛</span>, <span class="zh">金头发</span>, <span class="zh">黑头发</span>.',
              anim('眼睛/yǎn_jing 是/shì 蓝色/lán_sè 的/de', 'n de c de', ['On parle des yeux (眼睛).', 'On ajoute la couleur : 蓝色.', '是 et 的 l’entourent.', '眼睛是蓝色的。', 'Pour poser la question : 眼睛是什么颜色的？'])),
        CARTE('Récapitulatif', 'Décrire quelqu’un', 'Les trois moules', '人', '<b>Une qualité</b> : 个子很高, 头发不长.<br><b>Une couleur</b> : 头发是黑色的.<br><b>Devant le nom</b> : 长头发, 蓝眼睛.<br>Châtain et brun ne se distinguent pas vraiment : <span class="zh">咖啡色</span> ou <span class="zh">棕色</span> pour des cheveux clairs, <span class="zh">黑头发</span> dès qu’ils sont foncés.',
              ex=[M('他个子不高，有点儿胖。', 'Tā gè zi bù gāo, yǒu diǎnr pàng.', 'Il n’est pas grand, un peu rond.'), M('她的头发是什么颜色的？', 'Tā de tóu fa shì shén me yán sè de?', 'De quelle couleur sont ses cheveux ?'), M('我妈妈是短头发。', 'Wǒ mā ma shì duǎn tóu fa.', 'Ma mère a les cheveux courts.')])]},
    'etapes': [
        {'type': 'ordre', 'nom': 'a · Construire la description', 'consigne': C_ORDRE, 'exemple': '« Elle est grande. » → <span class="zh">她 · 个子 · 很 · 高</span>',
         'note': 'Sous chaque étiquette, le pinyin du mot seul ; dans la phrase, 不 se dit bú devant un 4e ton.', 'items': [
            ET('Il a les cheveux courts.', '他/tā 头发/tóu_fa 很/hěn 短/duǎn', '有/yǒu 是/shì 矮/ǎi', 'La personne, la partie, l’adjectif : 他头发很短. Pas de 有. 短 pour une longueur, 矮 pour une personne.', 'Qui, quoi, comment.'),
            ET('Elle est petite.', '她/tā 个子/gè_zi 很/hěn 矮/ǎi', '是/shì 短/duǎn 有/yǒu', '个子很矮 : petite de taille. 短 se dit d’un objet ou des cheveux.', 'Deux mots pour « petit » : lequel va avec la taille ?', ['她很矮']),
            ET('Ses yeux sont verts.', '她/tā 的/de 眼睛/yǎn_jing 是/shì 绿色/lǜ_sè 的/de', '很/hěn 有/yǒu 眼镜/yǎn_jìng', '是 + couleur + 的. 眼镜 yǎn jìng, ce sont les lunettes.', 'Une couleur : quel moule ?', ['她眼睛是绿色的']),
            ET('Mon père est un peu rond.', '我/wǒ 爸爸/bà_ba 有点儿/yǒu_diǎnr 胖/pàng', '是/shì 瘦/shòu 的/de', '有点儿 se place devant l’adjectif : 有点儿胖.', '« Un peu » vient avant l’adjectif.'),
            ET('De quelle couleur sont ses cheveux ?', '他/tā 的/de 头发/tóu_fa 是/shì 什么/shén_me 颜色/yán_sè 的/de', '吗/ma 很/hěn 有/yǒu', '什么颜色 prend la place de la couleur. Pas de 吗 : 什么 pose déjà la question.', 'Mettez 什么颜色 là où irait la couleur.', ['他头发是什么颜色的']),
            ET('Elle porte des lunettes.', '她/tā 戴/dài 眼镜/yǎn_jìng', '有/yǒu 眼睛/yǎn_jing 是/shì', '戴 dài : porter (lunettes, chapeau, montre). 眼镜 jìng, 4e ton.', '« Porter » des lunettes a son propre verbe.'),
            ET('Il n’est ni grand ni petit.', '他/tā 不/bù 高/gāo 也/yě 不/bù 矮/ǎi', '很/hěn 没/méi 是/shì', '不高，也不矮 : avec 不, 很 disparaît.', '« Ni… ni… » : 不…，也不….', ['他不矮也不高']),
            ET('Ses cheveux sont noirs.', '他/tā 的/de 头发/tóu_fa 是/shì 黑色/hēi_sè 的/de', '很/hěn 有/yǒu 蓝色/lán_sè', 'Une couleur : 是黑色的, sans 很.', 'La couleur, avec 是…的.', ['他头发是黑色的']),
            ET('Ma professeure est jeune.', '我/wǒ 的/de 老师/lǎo_shī 很/hěn 年轻/nián_qīng', '是/shì 有/yǒu 老/lǎo', '很年轻, sans 是. Le contraire, pour une personne : 老.', 'L’adjectif se passe de « être ».', ['我老师很年轻']),
            ET('Qui est la personne blonde ?', '那/nà 个/ge 金/jīn 头发/tóu_fa 的/de 人/rén 是/shì 谁/shéi', '吗/ma 很/hěn 有/yǒu', '金头发的人 : ce qui décrit vient devant le nom, avec 的.', 'Ce qui décrit vient avant 人.', ['那个金头发的是谁'])]},
        {'type': 'choisir', 'nom': 'b · Éviter les pièges', 'consigne': C_FORME, 'items': [
            Q('« Il est grand. »', ['他个子很高。', '他个子是高。', '他是个子高的。'], 0, 'L’adjectif, avec 很, sans 是.', 'Où est le piège de « est » ?', zh=True),
            Q('« Elle a les cheveux courts. »', ['她有头发短。', '她头发很短。', '她的头发是短。'], 1, 'La personne, la partie, l’adjectif : 她头发很短.', 'Pas de verbe « avoir ».', zh=True),
            Q('« Il a les yeux bleus. »', ['他的眼睛很蓝色。', '他的眼睛有蓝色。', '他的眼睛是蓝色的。'], 2, '是 + couleur + 的.', 'Quel moule pour une couleur ?', zh=True),
            Q('« Elle n’est pas vieille. »', ['她不是老。', '她不老。', '她没老。'], 1, 'On nie l’adjectif avec 不, sans 是 : 她不老.', 'La négation vient juste devant l’adjectif.', zh=True),
            Q('« Cet homme est petit. »', ['他个子很矮。', '他个子很短。', '他个子很少。'], 0, '矮 ǎi pour la taille d’une personne. 短 est le contraire de 长, 少 celui de 多.', '高 a pour contraire…', zh=True),
            Q('« Elle porte des lunettes. »', ['她穿眼镜。', '她有戴眼镜。', '她戴眼镜。'], 2, '戴 pour ce qu’on pose sur soi (lunettes, chapeau) ; 穿 pour les vêtements.', 'Le verbe des accessoires.', zh=True),
            Q('« Je cherche quelqu’un aux cheveux noirs. »', ['我找一个黑头发的人。', '我找一个人黑头发。', '我找一个人有黑头发的。'], 0, 'Ce qui décrit vient devant 人, suivi de 的.', 'Le nom vient en dernier.', zh=True),
            Q('« Ses cheveux ne sont pas longs. »', ['她的头发不是长的很。', '她的头发不长。', '她没有头发长。'], 1, '不长 : avec 不, 很 disparaît.', 'La négation la plus courte.', zh=True)]},
        {'type': 'ecrit', 'nom': 'c · Écrire le mot juste', 'consigne': C_TAPER, 'items': [
            PF('Dites le contraire.', '她头发很', '。', ['长'], '短 duǎn, court ; 长 cháng, long.', 'Le contraire de « court ».', 'Tā tóu fa hěn cháng.', ('她头发很短。', 'Tā tóu fa hěn duǎn.')),
            PF('Dites le contraire.', '他个子很', '。', ['矮'], '高 gāo, grand ; 矮 ǎi, petit.', 'Le contraire de « grand », pour une personne.', 'Tā gè zi hěn ǎi.', ('他个子很高。', 'Tā gè zi hěn gāo.')),
            PF('Dites le contraire.', '我朋友很', '。', ['瘦'], '胖 pàng, rond, a la clé de la chair (月) ; 瘦 shòu, mince, celle de la maladie (疒).', 'Le contraire de « rond ».', 'Wǒ péng you hěn shòu.', ('我朋友很胖。', 'Wǒ péng you hěn pàng.')),
            PF('Dites le contraire.', '那个老师很', '。', ['年轻'], '老 lǎo, âgé ; 年轻 nián qīng, jeune : « années légères ».', 'Le contraire de « vieux » : deux caractères.', 'Nà ge lǎo shī hěn nián qīng.', ('那个老师很老。', 'Nà ge lǎo shī hěn lǎo.')),
            PF('Posez la question qui correspond à la réponse.', '你的眼睛是什么', '的？', ['颜色'], '什么颜色 shén me yán sè : « de quelle couleur ».', 'Le mot « couleur ».', 'Nǐ de yǎn jing shì shén me yán sè de?', ('我的眼睛是绿色的。', 'Wǒ de yǎn jing shì lǜ sè de.')),
            PF('Posez la question qui correspond à la réponse.', '她长什么', '？', ['样'], '长什么样 zhǎng shén me yàng : « à quoi ressemble-t-elle ? » Ici, 长 se lit zhǎng.', 'Dawei pose cette question au début de l’appel.', 'Tā zhǎng shén me yàng?', ('她很高，是黑头发。', 'Tā hěn gāo, shì hēi tóu fa.'))]},
        {'type': 'oral', 'nom': 'd · Décrire au micro', 'consigne': ['Regardez le portrait et écoutez la question (bouton rouge).', 'Répondez par une phrase complète, au micro.', C_VU], 'items': [
            OQ('他的头发是什么颜色的？', 'Tā de tóu fa shì shén me yán sè de?', 'De quelle couleur sont ses cheveux ?', 'la couleur des cheveux : 金色', [('couleur', 'Vous dites une couleur')], [('头发|金', 'Vous parlez de ses cheveux')], '他的头发是金色的。', img='portrait-jeune-homme'),
            OQ('她头发长不长？', 'Tā tóu fa cháng bu cháng?', 'A-t-elle les cheveux longs ?', 'la longueur des cheveux', [('longueur', 'Vous dites la longueur')], [], '她头发很长。', img='portrait-jeune-femme'),
            OQ('他戴不戴眼镜？', 'Tā dài bu dài yǎn jìng?', 'Porte-t-il des lunettes ?', 'qu’il porte des lunettes', [], [('戴', 'Vous employez 戴')], '他戴眼镜。', img='portrait-homme-age'),
            OQ('她的眼睛是什么颜色的？', 'Tā de yǎn jing shì shén me yán sè de?', 'De quelle couleur sont ses yeux ?', 'la couleur des yeux : 绿色', [('couleur', 'Vous dites une couleur')], [], '她的眼睛是绿色的。', img='portrait-femme'),
            OQ('他长什么样？', 'Tā zhǎng shén me yàng?', 'À quoi ressemble-t-il ?', 'deux ou trois traits : âge, cheveux, silhouette, lunettes', [('physique', 'Vous donnez un trait physique')], [('.{8,}', 'Vous donnez plusieurs traits')], '他六十多岁，头发很短，还戴眼镜。', img='portrait-homme-age')]}]}

PORT = ['portrait-homme-age', 'portrait-jeune-femme', 'portrait-jeune-homme', 'portrait-femme']
def PO(hz, py, a, why, ecoute=0):
    d = Q('De qui parle-t-on ?', LET, a, why, 'Repérez le détail qui ne va qu’avec un seul portrait.', oi=PORT, hz=hz, py=py)
    if ecoute: d['cache'] = 1
    return d
PORTRAITS = {
    'id': 'p1-portraits', 'type': 'choisir', 'nom': 'Associer les descriptions et les portraits', 'court_nom': 'associer les portraits', 'sous': 'Retenir', 'comp': 'Compréhension orale', 'min': 4,
    'obj': 'reconnaître une personne à partir d’une phrase lue ou entendue.', 'revoir': 'les couleurs et les cheveux',
    'consigne': ['Quatre nouvelles personnes. Lisez ou écoutez la phrase, puis touchez <b>le portrait</b> qui correspond.',
                 'Une phrase sur deux n’est <b>pas affichée</b> : touchez le haut-parleur pour l’entendre. Elle s’affiche avec la correction.', 'À l’oreille, 他 (il) et 她 (elle) se disent pareil : fiez-vous à la description.'],
    'items': [
        PO('他的头发是金色的，眼睛是蓝色的。', 'Tā de tóu fa shì jīn sè de, yǎn jing shì lán sè de.', 2, '金色 et 蓝色 : blond aux yeux bleus.'),
        PO('她是长头发，黑色的。', 'Tā shì cháng tóu fa, hēi sè de.', 1, '长头发，黑色的 : longs cheveux noirs.', 1),
        PO('他老了，头发很短，还戴眼镜。', 'Tā lǎo le, tóu fa hěn duǎn, hái dài yǎn jìng.', 0, '他老了 : il est âgé maintenant ; 戴眼镜 : il porte des lunettes.'),
        PO('她戴眼镜，眼睛是绿色的。', 'Tā dài yǎn jìng, yǎn jing shì lǜ sè de.', 3, '绿色 lǜ sè : vert.', 1),
        PO('他有点儿胖，六十多岁。', 'Tā yǒu diǎnr pàng, liù shí duō suì.', 0, '有点儿胖 : un peu rond. 六十多岁 : soixante ans et quelques.', 1),
        PO('她很瘦，头发很长。', 'Tā hěn shòu, tóu fa hěn cháng.', 1, '瘦 shòu : mince ; 长 cháng : long.'),
        PO('她的头发很短，是咖啡色的。', 'Tā de tóu fa hěn duǎn, shì kā fēi sè de.', 3, '短 : courts ; 咖啡色 : châtains, « couleur café ».'),
        PO('他很年轻，是短头发，不戴眼镜。', 'Tā hěn nián qīng, shì duǎn tóu fa, bú dài yǎn jìng.', 2, 'Jeune, cheveux courts, sans lunettes : le jeune homme blond.', 1),
        PO('她四十多岁，是短头发。', 'Tā sì shí duō suì, shì duǎn tóu fa.', 3, '四十多岁 : quarante ans et quelques.'),
        PO('她不戴眼镜，头发是黑色的。', 'Tā bú dài yǎn jìng, tóu fa shì hēi sè de.', 1, '黑色 hēi sè : noir. Sans lunettes : la jeune femme.', 1),
        PO('他不年轻了，也不瘦。', 'Tā bù nián qīng le, yě bú shòu.', 0, '不年轻了 : plus tout jeune ; 不瘦 : pas mince.'),
        PO('他的眼睛不是黑色的，也不是绿色的，是蓝色的。', 'Tā de yǎn jing bú shì hēi sè de, yě bú shì lǜ sè de, shì lán sè de.', 2, 'Ni noirs ni verts : bleus.', 1),
    ]}

RELIER1 = {
    'id': 'p1-relier', 'type': 'relier', 'nom': 'Caractère, pinyin, sens : 眼睛 / 眼镜', 'court_nom': 'caractère, pinyin, sens', 'sous': 'Caractère, pinyin, sens', 'comp': 'Compréhension écrite', 'comp_aff': 'Lexique et tons', 'min': 5,
    'obj': 'reconnaître les mots de la description, avec leur ton.', 'revoir': '眼睛 et 眼镜', 'consigne': C_RELIER,
    'groupes': [
        [M('个子', 'gè zi', 'taille, stature'), M('头发', 'tóu fa', 'cheveux'), M('眼睛', 'yǎn jing', 'yeux'), M('眼镜', 'yǎn jìng', 'lunettes'), M('戴', 'dài', 'porter (des lunettes)')],
        [M('长', 'cháng', 'long'), M('矮', 'ǎi', 'petit (de taille)'), M('瘦', 'shòu', 'mince'), M('年轻', 'nián qīng', 'jeune'), M('磨蹭', 'mó ceng', 'qui traîne (oral)')],
        [M('颜色', 'yán sè', 'couleur'), M('金色', 'jīn sè', 'doré, blond'), M('蓝色', 'lán sè', 'bleu'), M('车站', 'chē zhàn', 'gare, arrêt'), M('美女', 'měi nǚ', 'pour interpeller une jeune femme')],
        [M('大高个儿', 'dà gāo gèr', 'grand gaillard (oral)'), M('看见', 'kàn jiàn', 'apercevoir, voir'), M('出来', 'chū lái', 'sortir (vers moi)'), M('包', 'bāo', 'sac'), M('那边', 'nà biān', 'là-bas')],
        [M('短', 'duǎn', 'court'), M('胖', 'pàng', 'rond, gros'), M('老', 'lǎo', 'vieux, âgé'), M('棕色', 'zōng sè', 'brun, marron'), M('帅哥', 'shuài gē', 'pour interpeller un jeune homme')]],
    'indice': 'Les traits en pointillés rouges sont à revoir. Touchez le mot pour l’entendre : jing (ton neutre) ou jìng (4e ton) ?',
    'bravo': '眼睛, les yeux : 睛 a la clé 目, l’œil. 眼镜, les lunettes : 镜 a la clé 钅, le métal.'}

DICTEE1 = {'id': 'p1-dictee', 'type': 'dictee', 'nom': 'Dictée de mots', 'court_nom': 'la dictée', 'sous': 'Retenir', 'comp': 'Production écrite', 'comp_aff': 'Écrire', 'min': 5,
    'obj': 'écrire de mémoire les mots de la description.', 'revoir': '瘦 et 矮', 'consigne': C_DICTEE, 'items': [
        DI('头发', 'tóu fa', 'cheveux', '头 tóu, la tête, et 发 fa, au ton neutre.'), DI('眼睛', 'yǎn jing', 'yeux', '睛 a la clé 目 de l’œil ; 镜 (lunettes) a la clé 钅 du métal.'),
        DI('眼镜', 'yǎn jìng', 'lunettes', '镜 jìng, le miroir, le verre, avec la clé 钅 du métal.'), DI('个子', 'gè zi', 'taille', '个, le classificateur, et 子 au ton neutre.'),
        DI('颜色', 'yán sè', 'couleur', '颜 a la clé 页, la tête ; 色 sè, la couleur.'), DI('蓝色', 'lán sè', 'bleu', '蓝 lán a la clé 艹 : le bleu se tirait d’une plante.'),
        DI('年轻', 'nián qīng', 'jeune', '年 nián, l’année, et 轻 qīng, léger, avec la clé 车.'), DI('很瘦', 'hěn shòu', 'très mince', '瘦 a la clé 疒 de la maladie.'),
        DI('很矮', 'hěn ǎi', 'très petit', '矮 a la clé 矢, la flèche, à gauche.'), DI('长头发', 'cháng tóu fa', 'cheveux longs', '长 cháng, long : le même caractère se lit zhǎng dans 长什么样.'),
        DI('黑色', 'hēi sè', 'noir', '黑 hēi : en bas, les quatre points du feu, 灬.'), DI('绿色', 'lǜ sè', 'vert', '绿 lǜ a la clé 纟 de la soie. Au clavier, tapez « lv ».'),
        DI('咖啡色', 'kā fēi sè', 'marron', '咖啡 kā fēi, le café : deux fois la clé 口, puis 色.'), DI('金色', 'jīn sè', 'doré, blond', '金 jīn, l’or, puis 色.'),
        DI('有点儿胖', 'yǒu diǎnr pàng', 'un peu rond', '胖 a la clé 月, celle du corps ; à droite, 半 bàn, la moitié.'),
        DI('坏了', 'huài le', 'en panne, abîmé', '坏 huài a la clé 土 de la terre, et 不 à droite. 怀 huái, avec 忄, est un autre caractère.')]}

P1 = {'id': 'p1', 'titre': 'À la gare', 'meta': 'Audio · trois voix · ≈ 50 min', 'desc': 'Un coup de téléphone dans une gare pleine de monde.',
      'fin': 'Vous savez décrire quelqu’un (taille, silhouette, cheveux, yeux, âge) et reconnaître une personne d’après sa description.',
      'doc': {'nature': 'audio', 'perso': [ZHOU, DAWEI, MARIE], 'lignes': D1},
      'ouvre': {'mots': [], 'mots_aff': [M('个子', 'gè zi', 'taille'), M('头发', 'tóu fa', 'cheveux'), M('瘦', 'shòu', 'mince'), M('矮', 'ǎi', 'petit'), M('年轻', 'nián qīng', 'jeune'), M('颜色', 'yán sè', 'couleur'), M('磨蹭', 'mó ceng', 'qui traîne · oral')],
                'chars': ['颜', '蓝', '瘦', '矮'], 'gram': ['g202'], 'gram_aff': [{'nom': '很, 不, 的', 'fr': 'décrire'}]},
      'acts': [ROUTE, INTRO1, GLOB1, AVIS1, VF1, REP1, ATEL1, PORTRAITS, RELIER1, DICTEE1]}

# --- Images ----------------------------------------------------------------
MA = 'Close-up head and shoulders portrait of the same slim young French woman in her twenties, buttoned green winter coat, completely plain light beige background, '
LU, SL = 'Is the person wearing glasses?|oui', 'Is the person wearing glasses?|non'
IMAGES = [
    IM('marie', 'Une jeune femme mince aux longs cheveux blonds, aux yeux bleus, avec des lunettes.', MA + 'very long straight blond hair falling over her shoulders, bright blue eyes, round glasses.', LU, 'Does the person have long hair?|oui', 'Does the person have blond hair?|oui', 'Does the person have blue eyes?|oui', 'Is there any written text in the image?|non'),
    IM('marie-sans-lunettes', 'Une jeune femme mince aux longs cheveux blonds, aux yeux bleus, sans lunettes.', MA + 'very long straight blond hair falling over her shoulders, bright blue eyes, without eyewear, scarf and buttoned coat, friendly smile.', SL, 'Does the person have long hair?|oui', 'Does the person have blond hair?|oui', 'Is there any written text in the image?|non'),
    IM('marie-cheveux-courts', 'Une jeune femme mince aux cheveux blonds très courts, aux yeux bleus, avec des lunettes.', MA + 'very short boyish pixie haircut, blond hair cut above the ears, bright blue eyes, round glasses.', LU, 'Does the person have long hair?|non', 'Does the person have blond hair?|oui', 'Is there any written text in the image?|non'),
    IM('marie-yeux-marron', 'Une jeune femme mince aux longs cheveux blonds, aux yeux marron, avec des lunettes.', MA + 'very long straight blond hair falling over her shoulders, large dark brown eyes, round glasses.', LU, 'Does the person have long hair?|oui', 'Does the person have blond hair?|oui', 'Does the person have brown eyes?|oui', 'Is there any written text in the image?|non'),
    IM('portrait-homme-age', 'Un homme d’une soixantaine d’années, un peu rond, cheveux gris courts, avec des lunettes.', 'Head and shoulders portrait of a chubby Chinese man in his sixties, round face, short grey hair, rectangular glasses, dark blue jacket, plain light background.', LU, 'Is the person an old man?|oui', 'Does the person have long hair?|non'),
    IM('portrait-jeune-femme', 'Une jeune femme mince aux longs cheveux noirs, sans lunettes.', 'Head and shoulders portrait of a slim young Chinese woman, very long straight black hair, bare face, red sweater, plain light background.', SL, 'Does the person have long black hair?|oui', 'Is the person a woman?|oui'),
    IM('portrait-jeune-homme', 'Un jeune homme blond aux cheveux courts, aux yeux bleus, sans lunettes.', 'Close-up head and shoulders portrait of a young European man, short blond hair, bright blue eyes, bare face, grey sweater, plain light background.', SL, 'Does the person have short blond hair?|oui', 'Is the person a man?|oui'),
    IM('portrait-femme', 'Une femme d’une quarantaine d’années, cheveux châtains courts, yeux verts, avec des lunettes.', 'Close-up head and shoulders portrait of a European woman in her forties, short brown hair in a bob cut, bright green eyes, glasses, beige cardigan, plain light background.', LU, 'Does the person have short brown hair?|oui', 'Is the person a woman?|oui'),
    IM('inconnu-parc', 'Un jeune homme grand et mince, cheveux noirs courts, avec des lunettes, court dans un parc.', 'Full body view of one tall slim young Chinese man in his twenties, short black hair, glasses, blue sportswear, jogging fast on grass, a few green trees behind him, plain sky, seen from the front.', LU, 'Is the person running?|oui', 'Does the person have short black hair?|oui', 'Is there any written text in the image?|non'),
]
