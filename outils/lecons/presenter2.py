# -*- coding: utf-8 -*-
"""Leçon 1, HSK 2 : Se présenter (étape « presenter »).

Contenu validé par Ophélie le 10 décembre 2026 (doc projet
prompt-continuite-20261210b-lecon-modele.md), compréhension globale de la
partie 3 et atelier « Déduire » validés le 11 décembre (maquettes
A-Ecoute et B-Atelier). Lancer : python3 outils/lecons/presenter2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lecon_lib import L, emettre, resume_de

# --- Personnages et voix ------------------------------------------------
# voix : timbre de secours de la synthèse du téléphone (A grave-moyen,
# B grave, C aigu) ; les voix Gemini sont gravées dans outils/audio/voix.json.
WANG = {'id': 'w', 'hz': '王老师', 'av': '王', 'nom': 'la professeure Wang', 'desc': 'une femme d’une cinquantaine d’années',
        'coul': '#8A4260', 'fond': '#F6E9EF', 'fonce': '#6E3049', 'voix': 'A',
        'cache': 'p1-glob:0', 'cache_hz': 'Première voix', 'cache_fr': 'à découvrir',
        'cache_desc': 'femme, une cinquantaine d’années : à vous de découvrir qui c’est'}
SOPHIE = {'id': 's', 'hz': '苏菲', 'av': '苏', 'nom': 'Sophie', 'desc': 'jeune femme française, arrivée depuis peu',
          'coul': '#3D7A69', 'fond': '#E9F3F0', 'fonce': '#2C5B4E', 'bord': '#DCEBE6', 'voix': 'C'}
MARC = {'id': 'm', 'hz': '马克', 'av': '马', 'nom': 'Marc', 'desc': 'jeune homme',
        'coul': '#3C5375', 'fond': '#E8EEF6', 'fonce': '#2B3D57', 'voix': 'B'}
CHAUFFEUR = {'id': 'd', 'hz': '司机', 'av': '司', 'nom': 'le chauffeur', 'desc': 'homme, une cinquantaine d’années',
             'coul': '#A85A32', 'fond': '#FBEFE6', 'fonce': '#8A4626', 'voix': 'B',
             'cache': 'p3-glob:0', 'cache_hz': 'Deuxième voix', 'cache_fr': 'à découvrir',
             'cache_desc': 'homme, une cinquantaine d’années : à vous de découvrir qui c’est'}

def Q(q, o, a, why, hint='', **k):
    d = {'q': q, 'o': o, 'a': a, 'why': why, 'hint': hint}
    d.update(k)
    return d

def VF(phrase, vrai, why, hint=''):
    return {'q': phrase, 'o': ['Vrai', 'Faux'], 'a': 0 if vrai else 1, 'why': why, 'hint': hint}

def T(h, p):
    return [h, p]

# =====================================================================
# Partie 1 — La soirée d’accueil
# =====================================================================
D1 = [
    L('w', '大家好！我姓王，是你们的汉语老师。请问，你叫什么名字？', 'Dà jiā hǎo! Wǒ xìng Wáng, shì nǐ men de Hàn yǔ lǎo shī. Qǐng wèn, nǐ jiào shén me míng zi?',
      'Bonsoir à tous ! Je m’appelle Wang, je suis votre professeure de chinois. Dis-moi, comment tu t’appelles ?'),
    L('s', '王老师好！我叫苏菲，我是法国人。', 'Wáng lǎo shī hǎo! Wǒ jiào Sū Fēi, wǒ shì Fǎ guó rén.',
      'Bonsoir, madame Wang ! Je m’appelle Sophie, je suis française.'),
    L('w', '哦，法国人！你什么时候来的？', 'Ò, Fǎ guó rén! Nǐ shén me shí hou lái de?', 'Ah, française ! Tu es arrivée quand ?'),
    L('s', '上个星期来的。', 'Shàng ge xīng qī lái de.', 'La semaine dernière.'),
    L('w', '坐飞机来的吧？', 'Zuò fēi jī lái de ba?', 'En avion, je suppose ?'),
    L('s', '不是，我是从上海坐火车来的，坐了十多个小时！', 'Bú shì, wǒ shì cóng Shàng hǎi zuò huǒ chē lái de, zuò le shí duō ge xiǎo shí!',
      'Non, je suis venue de Shanghai en train, plus de dix heures de trajet !'),
    L('w', '哎呀，十多个小时啊！好好好。你呢？你也是新同学吧？', 'Āi yā, shí duō ge xiǎo shí a! Hǎo hǎo hǎo. Nǐ ne? Nǐ yě shì xīn tóng xué ba?',
      'Oh là là, plus de dix heures ! Bon, bon. Et toi ? Tu es nouveau aussi, je suppose ?'),
    L('m', '对，老师好！我叫马克，我是德国人。', 'Duì, lǎo shī hǎo! Wǒ jiào Mǎ kè, wǒ shì Dé guó rén.',
      'Oui, bonsoir madame ! Je m’appelle Marc, je suis allemand.'),
    L('w', '你也是上个星期来中国的吗？', 'Nǐ yě shì shàng ge xīng qī lái Zhōng guó de ma?', 'Toi aussi, tu es arrivé en Chine la semaine dernière ?'),
    L('m', '不是不是，我是去年九月来的，在北京学了一年汉语。这个月我跟我哥们儿一起来成都了。',
      'Bú shì bú shì, wǒ shì qù nián jiǔ yuè lái de, zài Běi jīng xué le yì nián Hàn yǔ. Zhè ge yuè wǒ gēn wǒ gē menr yì qǐ lái Chéng dū le.',
      'Non, non, je suis arrivé en septembre dernier, j’ai étudié le chinois un an à Pékin. Ce mois-ci, je suis venu à Chengdu avec mon pote.'),
    L('w', '哥们儿？', 'Gē menr?', 'Ton « pote » ?'),
    L('m', '嗯，就是我的好朋友！他叫大卫，也是法国人。他今天没来。', 'Èn, jiù shì wǒ de hǎo péng you! Tā jiào Dà wèi, yě shì Fǎ guó rén. Tā jīn tiān méi lái.',
      'Oui, c’est-à-dire mon meilleur ami ! Il s’appelle David, il est français aussi. Il n’est pas venu ce soir.'),
    L('s', '欸，法国人？他哪儿的？', 'Éi, Fǎ guó rén? Tā nǎr de?', 'Ah bon, français ? Il est d’où ?'),
    L('m', '里昂的。', 'Lǐ áng de.', 'De Lyon.'),
    L('s', '真的啊？我也是里昂的！我想认识他！', 'Zhēn de a? Wǒ yě shì Lǐ áng de! Wǒ xiǎng rèn shi tā!',
      'C’est vrai ? Moi aussi, je suis de Lyon ! J’aimerais faire sa connaissance !'),
    L('w', '好啊，明天让他来吧！很高兴认识你们。', 'Hǎo a, míng tiān ràng tā lái ba! Hěn gāo xìng rèn shi nǐ men.',
      'Très bien, qu’il vienne demain ! Ravie de vous connaître.'),
]

MISE_EN_ROUTE = {
    'id': 'p1-route', 'type': 'qcm', 'nom': 'Mise en route : les mots du HSK 1', 'court_nom': 'mise en route',
    'sous': 'Révision', 'comp': 'Compréhension écrite', 'comp_aff': 'Mots du HSK 1', 'min': 3,
    'obj': 'retrouver les mots du HSK 1 dont vous aurez besoin pour vous présenter.',
    'consigne': ['Dix questions rapides sur des mots que vous connaissez déjà. Touchez le haut-parleur pour entendre le mot.',
                 'Touchez <b>la réponse</b> qui vous semble juste, puis <b>Vérifier</b>.',
                 'Si c’est faux, un indice s’affiche : changez votre réponse.'],
    'items': [
        Q('Que veut dire ce mot ?', ['le nom, le prénom', 'le pays d’origine', 'le métier exercé'], 0,
          '名字 míng zi, c’est le nom qu’on vous demande : 你叫什么名字？ « Comment tu t’appelles ? »', 'Pensez à la question 你叫什么名字？', hz='名字', py='míng zi'),
        Q('Vous bousculez quelqu’un dans la rue. Que dites-vous ?', ['没关系', '对不起', '不客气'], 1,
          '对不起 duì bu qǐ : « pardon, excusez-moi ». 没关系 répond à une excuse, 不客气 répond à un merci.', 'On s’excuse : lequel de ces mots demande pardon ?', zh=True),
        Q('Quelqu’un vous dit 对不起. Que répondez-vous ?', ['不客气', '对不起', '没关系'], 2,
          '没关系 méi guān xi : « ce n’est pas grave ». C’est la réponse à une excuse.', 'Vous voulez dire « ce n’est pas grave ».', zh=True),
        Q('Que veut dire ce mot ?', ['connaître quelqu’un', 'apprendre une langue', 'parler à quelqu’un'], 0,
          '认识 rèn shi : connaître, faire la connaissance de quelqu’un. 很高兴认识你 : « ravi de te connaître ».', 'Pensez à 很高兴认识你.', hz='认识', py='rèn shi'),
        Q('Avant de poser une question à un inconnu, vous dites :', ['再见', '谢谢', '请问'], 2,
          '请问 qǐng wèn : « excusez-moi, puis-je vous demander… ». On l’emploie avant une question.', 'Le mot contient 问, « demander ».', zh=True),
        Q('Que veut dire ce mot ?', ['madame', 'jeune fille', 'épouse'], 0,
          '女士 nǚ shì : « madame », formule polie, souvent devant le nom : 王女士.', 'C’est une formule polie pour une femme.', hz='女士', py='nǚ shì'),
        Q('Que veut dire ce mot ?', ['les adultes', 'tout le monde', 'la famille'], 1,
          '大家 dà jiā : « tout le monde ». 大家好！ : « Bonjour à tous ! »', 'Pensez à 大家好！, au début d’un cours.', hz='大家', py='dà jiā'),
        Q('Pour dire votre âge : 我二十六___。', ['岁', '年', '个'], 0,
          '岁 suì sert à compter les années d’âge : 我二十六岁. 年 compte les années du calendrier.', 'Le mot qui compte les années d’âge.', zh=True),
        Q('Que veut dire ce mot ?', ['professeur', 'grand frère', 'monsieur'], 2,
          '先生 xiān sheng : « monsieur ». 王先生 : « monsieur Wang ».', 'C’est la formule polie pour un homme.', hz='先生', py='xiān sheng'),
        Q('On vous dit 谢谢. Que répondez-vous ?', ['没关系', '不客气', '对不起'], 1,
          '不客气 bú kè qi : « de rien ». 不 se dit bú devant 客, au 4e ton.', 'Vous voulez dire « de rien ».', zh=True),
    ]}

INTRO1 = {'id': 'p1-intro', 'type': 'intro', 'nom': 'Avant d’écouter : le document', 'sous': 'Introduction',
          'comp': 'Compréhension orale', 'min': 0.5,
          'entendre': 'Un enregistrement d’environ {duree} : une conversation entre trois personnes, un soir, à Chengdu. Pendant l’écoute, le nom et la couleur de celui qui parle s’allument.',
          'sert': 'Dire quand et comment on est arrivé quelque part, et comprendre les autres quand ils le racontent.',
          'questions': ['Qui parle, et quel lien y a-t-il entre eux ?', 'Que veut surtout savoir la femme qui parle en premier ?',
                        'Sur quoi se trompe-t-elle à propos de Marc ?', 'Pourquoi Sophie s’intéresse-t-elle à l’ami de Marc ?',
                        'Comment se termine la conversation ?']}

GLOB1 = {
    'id': 'p1-glob', 'type': 'qcm', 'globale': 1, 'ecoute': 1, 'nom': 'Comprendre la situation', 'court_nom': 'comprendre la situation',
    'sous': 'Compréhension globale', 'comp': 'Compréhension orale', 'min': 3,
    'obj': 'comprendre la situation : qui parle, de quoi, et comment ça se termine.',
    'consigne': ['Écoutez <b>toute</b> la conversation une première fois, sans vous arrêter, pour comprendre la situation. Le texte reste caché : on comprend à l’oreille.',
                 'Lisez la question, puis <b>touchez la réponse</b> qui vous semble juste. Elle s’entoure de rouge.',
                 'Touchez <b>Vérifier</b>. Si c’est faux, réécoutez puis changez votre réponse.',
                 'Réécoutez autant que vous voulez : l’audio <b>continue</b> quand vous passez à la question suivante.'],
    'items': [
        Q('Qui parle, et quel lien y a-t-il entre eux ?',
          ['Une hôtesse d’accueil et deux clients qui arrivent à l’hôtel.', 'Une professeure de chinois et deux nouveaux élèves de sa classe.', 'Une étudiante chinoise et deux amis qu’elle reçoit chez elle.'], 1,
          'Elle se présente dès la première réplique : 我姓王，是你们的汉语老师 (« je suis votre professeure de chinois »), et les deux jeunes l’appellent 王老师 et 老师. Elle demande à Marc : 你也是新同学吧？ (« tu es nouveau toi aussi ? »).',
          'Réécoutez le tout début ({1-2}) : comment la femme se présente-t-elle ?', cles=['professeur', '老师', 'élève']),
        Q('Que veut surtout savoir la femme qui parle en premier ?',
          ['Combien de temps chacun compte rester en Chine.', 'Quand et comment chacun est arrivé en Chine.', 'Où chacun habite et avec qui il vit à Chengdu.'], 1,
          'Elle demande à Sophie 你什么时候来的？ (« tu es arrivée quand ? »), puis 坐飞机来的吧？ (« en avion ? »), et à Marc 你也是上个星期来中国的吗？',
          'Réécoutez de {3} à {9} : notez les questions qu’elle pose.'),
        Q('Sur quoi se trompe-t-elle à propos de Marc ?',
          ['Elle croit qu’il vient d’arriver, mais il est en Chine depuis un an.', 'Elle croit qu’il est français, mais il vient en fait d’Allemagne.', 'Elle croit qu’il parle bien chinois, mais il débute à peine.'], 0,
          'Elle lui demande s’il est arrivé la semaine dernière, comme Sophie. Il répond 不是不是，我是去年九月来的 : il est arrivé en septembre dernier et a déjà étudié un an à Pékin. Seule l’arrivée à Chengdu est récente.',
          'Réécoutez de {9} à {10} : que lui demande-t-elle, et que répond-il ?'),
        Q('Pourquoi Sophie s’intéresse-t-elle à l’ami de Marc ?',
          ['Il étudie à l’université où elle voudrait entrer.', 'Il cherche quelqu’un pour partager un logement.', 'Il vient de Lyon, comme elle, et elle veut le connaître.'], 2,
          'Marc dit que son ami est de Lyon (里昂的). Sophie s’exclame 我也是里昂的！我想认识他！ : « moi aussi, je suis de Lyon ! J’aimerais faire sa connaissance ! »',
          'Réécoutez de {13} à {15} : d’où vient l’ami de Marc ?'),
        Q('Comment se termine la conversation ?',
          ['La femme propose que l’ami de Marc vienne le lendemain.', 'Marc appelle son ami pour lui dire de venir tout de suite.', 'Sophie donne son numéro à Marc pour le transmettre à son ami.'], 0,
          'La professeure conclut 好啊，明天让他来吧！ (« très bien, qu’il vienne demain ! »), puis 很高兴认识你们 (« ravie de vous connaître »).',
          'Réécoutez la fin, à partir de {16}.'),
    ]}

FICHE1 = {
    'id': 'p1-fiche', 'type': 'fiche', 'nom': 'Fiche à compléter : quand, comment, d’où, avec qui', 'court_nom': 'la fiche à compléter',
    'sous': 'Compréhension détaillée', 'comp': 'Compréhension orale', 'min': 5,
    'obj': 'repérer quand, comment, d’où et avec qui chacun est arrivé.',
    'consigne': ['Sophie et Marc racontent leur arrivée. Vous remplissez <b>deux fiches</b> : une sur Sophie, une sur Marc.',
                 'Touchez une ligne vide : <b>trois réponses</b> s’ouvrent juste en dessous.',
                 'Réécoutez le passage qui en parle, puis touchez la bonne réponse. L’ordre est libre, et vous pouvez changer une réponse en touchant de nouveau la ligne.',
                 'Quand toutes les lignes sont remplies, touchez <b>Vérifier</b>.'],
    'court': 'remplissez les deux fiches. Touchez une ligne vide, réécoutez le passage qui en parle, puis touchez la bonne réponse parmi les trois. L’ordre est libre. Quand tout est rempli, touchez Vérifier.',
    'cartes': [
        {'av': '苏', 'coul': '#3D7A69', 'titre': 'Ce que Sophie raconte', 'lignes': [
            {'lab': 'Nationalité', 'o': ['allemande', 'française', 'chinoise'], 'a': 1, 'why': '我是法国人 : « je suis française » ({2}).'},
            {'lab': 'Arrivée en Chine', 'o': ['la semaine dernière', 'le mois dernier', 'l’an dernier'], 'a': 0, 'why': '上个星期来的 : « la semaine dernière » ({4}). 上个月 serait le mois dernier.'},
            {'lab': 'Partie de', 'o': ['Pékin', 'Chengdu', 'Shanghai'], 'a': 2, 'why': '我是从上海坐火车来的 : « je suis venue de Shanghai en train » ({6}).'},
            {'lab': 'Moyen de transport', 'o': ['en train', 'en avion', 'en bus'], 'a': 0, 'why': '坐火车 : « en train ». La professeure avait proposé 坐飞机, l’avion : Sophie répond 不是 ({5-6}).'},
            {'lab': 'Durée du trajet', 'o': ['six heures', 'plus de dix heures', 'deux jours'], 'a': 1, 'why': '坐了十多个小时 : « plus de dix heures de trajet ». 十多个 = dix et quelques ({6}).'},
            {'lab': 'Ville d’origine', 'o': ['Paris', 'Marseille', 'Lyon'], 'a': 2, 'why': '我也是里昂的 : « moi aussi, je suis de Lyon » ({15}).'},
        ]},
        {'av': '马', 'coul': '#3C5375', 'titre': 'Ce que Marc raconte', 'lignes': [
            {'lab': 'Nationalité', 'o': ['allemande', 'française', 'suisse'], 'a': 0, 'why': '我是德国人 : « je suis allemand » ({8}). C’est son ami David qui est français.'},
            {'lab': 'Arrivée en Chine', 'o': ['la semaine dernière', 'en septembre dernier', 'ce mois-ci'], 'a': 1, 'why': '我是去年九月来的 : « je suis arrivé en septembre de l’an dernier » ({10}).'},
            {'lab': 'Avant Chengdu, il était à', 'o': ['Shanghai', 'Lyon', 'Pékin'], 'a': 2, 'why': '在北京学了一年汉语 : « j’ai étudié le chinois un an à Pékin » ({10}).'},
            {'lab': 'Il y a étudié', 'o': ['un an', 'six mois', 'deux ans'], 'a': 0, 'why': '学了一年汉语 : « j’ai étudié un an ». 一 se dit yì devant 年, au 2e ton ({10}).'},
            {'lab': 'Venu à Chengdu', 'o': ['seul', 'avec un ami', 'avec sa sœur'], 'a': 1, 'why': '我跟我哥们儿一起来成都了 : « je suis venu à Chengdu avec mon pote » ({10}).'},
            {'lab': 'Arrivé à Chengdu', 'o': ['l’an dernier', 'la semaine dernière', 'ce mois-ci'], 'a': 2, 'why': '这个月 : « ce mois-ci » ({10}).'},
        ]},
    ],
    'bravo': 'Vous avez repéré toutes les circonstances : quand, d’où, comment et avec qui.'}

VF1 = {
    'id': 'p1-vf', 'type': 'vf', 'ecoute': 1, 'nom': 'Vrai ou faux : ce que la professeure a compris', 'court_nom': 'vrai ou faux',
    'sous': 'Compréhension fine', 'comp': 'Compréhension orale', 'min': 4,
    'obj': 'saisir les malentendus et ce que corrige 不是.',
    'consigne': ['Écoutez de nouveau la conversation, en entier ou par passages.',
                 'Lisez chaque phrase : est-elle <b>vraie</b> ou <b>fausse</b> d’après ce que vous entendez ?',
                 'Touchez votre réponse, puis <b>Vérifier</b>. L’explication cite la réplique qui donne la réponse.'],
    'items': [
        VF('La professeure pense d’abord que Sophie est venue en avion.', True, 'Elle propose 坐飞机来的吧？ (« en avion, je suppose ? ») : c’est ce qu’elle imagine ({5}).', 'Réécoutez {5}.'),
        VF('Sophie est venue de Shanghai en avion.', False, 'Elle corrige : 不是，我是从上海坐火车来的 : en train, pas en avion ({6}).', 'Réécoutez {6} : qu’est-ce que Sophie corrige ?'),
        VF('Le trajet de Sophie a duré plus de dix heures.', True, '坐了十多个小时 : « plus de dix heures de trajet ». La professeure le répète, étonnée : 哎呀，十多个小时啊！ ({6-7})', 'Réécoutez {6-7}.'),
        VF('La professeure croit que Marc est arrivé en même temps que Sophie.', True, 'Elle lui demande 你也是上个星期来中国的吗？ (« toi aussi, tu es arrivé la semaine dernière ? ») ({9}).', 'Réécoutez {9} : quel mot montre qu’elle le compare à Sophie ?'),
        VF('Marc est arrivé en Chine en septembre de cette année.', False, '去年九月 : septembre de l’an dernier. 去年 = l’an dernier ({10}).', 'Réécoutez {10} : quelle année ?'),
        VF('Marc a appris le chinois à Pékin pendant un an.', True, '在北京学了一年汉语 : « j’ai étudié le chinois un an à Pékin » ({10}).', 'Réécoutez {10}.'),
        VF('Marc est venu seul à Chengdu.', False, '我跟我哥们儿一起来成都了 : il est venu avec son pote ({10}).', 'Réécoutez la fin de {10}.'),
        VF('L’ami de Marc est allemand, comme lui.', False, '他叫大卫，也是法国人 : David est français ({12}).', 'Réécoutez {12}.'),
        VF('L’ami de Marc est présent ce soir.', False, '他今天没来 : « il n’est pas venu aujourd’hui » ({12}).', 'Réécoutez la fin de {12}.'),
        VF('Sophie et l’ami de Marc viennent de la même ville.', True, 'Marc : 里昂的 (« de Lyon »). Sophie : 我也是里昂的 (« moi aussi ») ({14-15}).', 'Réécoutez {13} à {15}.'),
    ]}

SUR_SHI = [{'k': 'avec', 'lab': 'Avec 是', 'coul': '#F6D77A'}, {'k': 'sans', 'lab': 'Sans 是', 'coul': '#A9C7E8'},
           {'k': 'autre', 'lab': 'Autre chose', 'coul': '#EBA5B8'}]
def S_(t, k, ex=False):
    d = {'t': t, 'k': k}
    if ex:
        d['ex'] = 1
    return d

REP1 = {
    'id': 'p1-rep', 'type': 'reperer', 'nom': 'Surligner les 是…的', 'court_nom': 'surligner les 是…的',
    'sous': 'Repérer', 'comp': 'Compréhension écrite', 'comp_aff': 'Grammaire en contexte', 'min': 3,
    'obj': 'repérer les phrases qui précisent quand, d’où ou comment, avec ou sans 是.',
    'consigne': ['Vous avez compris la conversation : le texte s’affiche maintenant. Regardez les morceaux soulignés.',
                 'Pour chacun, demandez-vous : la phrase précise-t-elle <b>quand, d’où ou comment</b> quelqu’un est venu ? Si oui, y a-t-il <b>是</b> devant la précision, ou est-il tombé ?',
                 'Touchez d’abord un surligneur en bas de l’écran, puis le morceau qui correspond. Si le morceau ne précise pas une circonstance, prenez <b>Autre chose</b>.',
                 'Exemple déjà fait : « 上个星期来的。 » est surligné en bleu : la précision est là, mais 是 est tombé.'],
    'surligneurs': SUR_SHI,
    'lignes': [{'n': 1}, {'n': 2},
               {'n': 3, 'segs': [S_('哦，法国人！', None), S_('你什么时候来的？', 'sans')]},
               {'n': 4, 'segs': [S_('上个星期来的。', 'sans', True)]},
               {'n': 5, 'segs': [S_('坐飞机来的吧？', 'sans')]},
               {'n': 6, 'segs': [S_('不是，', 'autre'), S_('我是从上海坐火车来的，', 'avec'), S_('坐了十多个小时！', 'autre')]},
               {'n': 7}, {'n': 8},
               {'n': 9, 'segs': [S_('你也是上个星期来中国的吗？', 'avec')]},
               {'n': 10, 'segs': [S_('不是不是，', None), S_('我是去年九月来的，', 'avec'), S_('在北京学了一年汉语。', 'autre'), S_('这个月我跟我哥们儿一起来成都了。', 'autre')]},
               {'n': 11}, {'n': 12},
               {'n': 13, 'segs': [S_('欸，法国人？', None), S_('他哪儿的？', 'autre')]},
               {'n': 14, 'segs': [S_('里昂的。', 'autre')]},
               {'n': 15, 'segs': [S_('真的啊？', None), S_('我也是里昂的！', 'autre'), S_('我想认识他！', None)]},
               {'n': 16}],
    'corrige': ['Sans 是 : 你什么时候来的？, 上个星期来的。, 坐飞机来的吧？ La précision (quand, comment) est là, 是 est tombé : c’est très courant à l’oral.',
                'Avec 是 : 我是从上海坐火车来的, 你也是上个星期来中国的吗？, 我是去年九月来的.',
                'Autre chose : 不是 veut dire ici « non » ; 学了一年汉语 et 来成都了 annoncent un fait avec 了 ; dans 他哪儿的？, 里昂的 et 我也是里昂的, 的 dit l’origine (« de Lyon »), pas une circonstance de l’arrivée.'],
    'note': 'Attention au piège de 我也是里昂的 : il y a 是 et 的, mais aucune action passée n’est précisée. C’est « je suis de Lyon », comme 我是法国人.'}

ATELIER1 = {
    'id': 'p1-atelier', 'type': 'atelier', 'nom': 'Atelier : 是…的', 'court_nom': 'l’atelier 是…的',
    'sous': 'Atelier de grammaire', 'comp': 'Compréhension écrite', 'comp_aff': 'Grammaire', 'min': 6,
    'obj': 'comprendre à quoi sert 是…的 en partant de la conversation.',
    'consigne': ['Voici <b>les phrases que vous venez de surligner</b> dans l’activité précédente. Les morceaux en bleu sont construits de la même façon.',
                 'Écoutez-les (bouton rouge) et regardez ce qui revient à chaque fois.',
                 'Répondez ensuite aux petites questions, <b>une par une</b>. Chaque réponse ouvre la question suivante.',
                 'À la fin, vous complétez vous-même la règle, avant de voir la fiche.'],
    'obs': [
        {'qui': '王老师', 'hz': '你[b:什么时候]来[b:的]？', 'py': 'Nǐ shén me shí hou lái de?', 'fr': 'Tu es arrivée quand ?'},
        {'qui': '苏菲', 'hz': '[b:上个星期]来[b:的]。', 'py': 'Shàng ge xīng qī lái de.', 'fr': 'La semaine dernière.'},
        {'qui': '苏菲', 'hz': '我[b:是][b:从上海坐火车]来[b:的]。', 'py': 'Wǒ shì cóng Shàng hǎi zuò huǒ chē lái de.', 'fr': 'Je suis venue de Shanghai en train.'},
        {'qui': '马克', 'hz': '我[b:是][b:去年九月]来[b:的]，在北京学[o:了]一年汉语。这个月我跟我哥们儿一起来成都[o:了]。',
         'py': 'Wǒ shì qù nián jiǔ yuè lái de, zài Běi jīng xué le yì nián Hàn yǔ. Zhè ge yuè wǒ gēn wǒ gē menr yì qǐ lái Chéng dū le.',
         'fr': 'Je suis arrivé en septembre dernier, j’ai étudié le chinois un an à Pékin. Ce mois-ci, je suis venu à Chengdu avec mon pote.'},
    ],
    'ded': [
        {'q': 'Quand la professeure demande 你什么时候来的？, sait-elle déjà que Sophie est venue ?',
         'o': ['Oui : Sophie est devant elle, elle demande seulement un détail.', 'Non : elle demande si Sophie est déjà arrivée en Chine.', 'On ne peut pas savoir : la question est trop courte.'],
         'a': 0, 'rep': 'Oui : Sophie est devant elle. La professeure demande seulement un détail, quand.',
         'hint': 'Où est Sophie quand on lui pose la question ?'},
        {'q': 'Qu’est-ce qui vient entre 是 et le verbe ? Rangez chaque morceau bleu dans sa case.', 'type': 'ranger',
         'morceaux': [{'h': '什么时候', 'b': 0}, {'h': '从上海坐火车', 'b': 1}, {'h': '上个星期', 'b': 0}, {'h': '去年九月', 'b': 0}],
         'boites': ['Quand ?', 'D’où, comment ?'],
         'rep': 'Entre 是 et le verbe vient la précision : quand (什么时候, 上个星期, 去年九月) ou d’où, comment (从上海坐火车).',
         'hint': '从上海 dit d’où, 坐火车 dit comment ; les autres disent quand.'},
        {'q': '上个星期来的 et 我是从上海坐火车来的 : qu’est-ce que ça change quand 是 manque ?',
         'o': ['Rien pour le sens : 是 tombe souvent à l’oral, mais il reste à la négation 不是…的.', 'Sans 是, la phrase parle du futur : « je viendrai la semaine prochaine ».', 'Sans 是, la phrase devient une question qui attend une réponse.'],
         'a': 0, 'rep': 'Rien pour le sens : 是 tombe souvent à l’oral. Il reste obligatoire à la négation : 不是…的.',
         'hint': 'Les deux phrases parlent de la même arrivée, dans le passé.'},
        {'q': 'Marc dit 是去年九月来的, puis 来成都了 : pourquoi deux structures différentes ?',
         'o': ['La professeure ignorait qu’il était venu à Chengdu : il l’annonce avec 了.', 'Il se trompe de structure : il aurait dû dire 是这个月来成都的.', '了 sert à raconter ce qu’on fait avec un ami, 是…的 à parler de soi.'],
         'a': 0, 'rep': 'La professeure ignorait qu’il était venu à Chengdu : il l’annonce, avec 了. 是…的 précise un fait déjà connu.',
         'hint': 'Que savait déjà la professeure, et que lui apprend Marc ?'},
    ],
    'regle': {'txt': 'On sait déjà que l’action a eu lieu. Pour préciser quand, d’où ou comment, on dit : {0} + la précision + le verbe + {1}. À l’oral, {2} tombe souvent. À la négation, on dit {3}…的.',
              'chips': ['是', '的', '了', '是', '不是', '没'], 'ok': ['是', '的', '是', '不是'],
              'hint': 'Regardez où sont 是 et 的 dans 我是坐火车来的.'},
    'fiche': {'gid': 'g301', 'suite': 'la négation 不是…的, puis le récapitulatif', 'cartes': [
        {'nom': 'Préciser les circonstances', 'sur': 'La structure <span class="zh">是…的</span>', 'titre': 'Préciser quand, d’où, comment', 'fil': '的',
         'html': 'On sait déjà que l’action <b>a eu lieu</b>. Avec <span class="zh">是…的</span>, on précise <b>quand</b>, <b>d’où</b>, <b>comment</b> ou <b>avec qui</b>.',
         'anim': {'toks': [T('我', 'wǒ') + ['n'], T('是', 'shì') + ['shi'], T('坐火车', 'zuò huǒ chē') + ['c'], T('来', 'lái') + ['v'], T('的', 'de') + ['de']], 'oral': 1,
                  'say': ['Point de départ : elle est venue (来). Ça, on le sait déjà.', 'On ajoute ce qu’on veut préciser : comment elle est venue.',
                          'La structure se voit : 是 + la circonstance + le verbe + 的.', 'Le 的 ferme toujours la phrase : 我是坐火车来的。',
                          'À l’oral, 是 tombe souvent : 我坐火车来的。 Le 的, lui, reste.']},
         'piege': 'on ne dit pas <span class="zh">我是去年来了</span>. Avec <span class="zh">是…的</span>, pas de <span class="zh">了</span>.'},
        {'nom': 'La négation', 'sur': 'La structure <span class="zh">是…的</span>', 'titre': 'Corriger une précision : 不是…的', 'fil': '不',
         'html': 'Pour dire que ce n’est <b>pas</b> ainsi que ça s’est passé, on met <span class="zh">不</span> devant <span class="zh">是</span>. Ici, <span class="zh">是</span> ne tombe <b>jamais</b>. <span class="zh">不</span> se dit <b>bú</b> devant <span class="zh">是</span>.',
         'anim': {'toks': [T('我', 'wǒ') + ['n'], T('不是', 'bú shì') + ['shi'], T('坐飞机', 'zuò fēi jī') + ['c'], T('来', 'lái') + ['v'], T('的', 'de') + ['de']],
                  'say': ['Point de départ : je suis venue (来).', 'La précision qu’on corrige : en avion.', 'À la négation : 不是 + la précision + le verbe + 的.',
                          'Phrase complète : 我不是坐飞机来的。', 'Ici, 是 reste toujours : on ne dit pas 我不坐飞机来的.']},
         'ex': [{'hz': '我不是坐飞机来的，是坐火车来的。', 'py': 'Wǒ bú shì zuò fēi jī lái de, shì zuò huǒ chē lái de.', 'fr': 'Je ne suis pas venue en avion, mais en train.'}],
         'piege': 'pour corriger une précision, on dit <span class="zh">不是…的</span>. <span class="zh">没</span> nierait l’action elle-même : « je ne suis pas venue ».'},
        {'nom': 'Récapitulatif', 'sur': 'La structure <span class="zh">是…的</span>', 'titre': 'À retenir', 'fil': '是',
         'html': '<b>Affirmation</b> : (是) + précision + verbe + 的.<br><b>Question</b> : 你(是)什么时候来的？<br><b>Négation</b> : 不是 + précision + verbe + 的.<br>Une <b>nouvelle</b> à annoncer se dit avec 了 : 我来成都了。',
         'ex': [{'hz': '你是怎么来的？', 'py': 'Nǐ shì zěn me lái de?', 'fr': 'Tu es venu comment ?'},
                {'hz': '我跟哥们儿一起来的。', 'py': 'Wǒ gēn gē menr yì qǐ lái de.', 'fr': 'Je suis venu avec mon pote.'},
                {'hz': '他不是上个星期来的。', 'py': 'Tā bú shì shàng ge xīng qī lái de.', 'fr': 'Ce n’est pas la semaine dernière qu’il est arrivé.'}]},
    ]},
    'consigne_appl': ['On sait déjà que l’action a eu lieu : choisissez la phrase qui <b>précise</b> la circonstance demandée.',
                      'Touchez la phrase juste, puis <b>Vérifier</b>. Touchez le haut-parleur pour l’entendre.',
                      'Attention aux phrases avec 了 : elles annoncent une nouvelle, elles ne précisent pas une circonstance.'],
    'appl': [
        Q('Vous savez que Léa est venue. Précisez : « hier ».', ['她是昨天来的。', '她是昨天来了。', '她昨天是来的。'], 0, '是 + 昨天 (la précision) + 来 + 的. Pas de 了 avec 是…的, et 是 se place devant la précision.', 'Où se place 是 ? Et 了, a-t-il sa place ?', zh=True),
        Q('Précisez : il est venu « en avion ».', ['他坐飞机是来的。', '他是坐飞机来的。', '他是坐飞机来了。'], 1, '是 + 坐飞机 (comment) + 来 + 的.', 'La précision vient entre 是 et le verbe.', zh=True),
        Q('Demandez à un ami d’où il est venu.', ['你从哪儿来了？', '你是从哪儿来的？', '你是哪儿从来的？'], 1, '你是从哪儿来的？ : « tu es venu d’où ? » La précision 从哪儿 se place entre 是 et 来.', 'La question porte sur un détail d’une arrivée déjà connue.', zh=True),
        Q('Corrigez : ce n’est pas en train qu’elle est venue.', ['她没坐火车来的。', '她不坐火车来的。', '她不是坐火车来的。'], 2, 'À la négation : 不是…的. 不 se dit bú devant 是. 没 nierait la venue elle-même.', 'Quelle négation garde 是 ?', zh=True),
        Q('Annoncez une nouvelle : « Je suis arrivée à Chengdu ! »', ['我来成都了！', '我是来成都的！', '我是成都来的！'], 0, 'On annonce un fait nouveau avec 了 : 我来成都了！ 是…的 servirait à préciser un fait déjà connu.', 'Votre ami ne savait pas que vous étiez venue.', zh=True),
        Q('Précisez : je suis venu « avec mon pote ».', ['我是跟哥们儿一起来了。', '我是跟哥们儿一起来的。', '我跟哥们儿是一起来的。'], 1, '是 + 跟哥们儿一起 (avec qui) + 来 + 的.', '是 vient juste avant toute la précision.', zh=True),
        Q('À l’oral, répondez court à 你什么时候来的？ : « le mois dernier ».', ['上个月来了。', '上个月是来。', '上个月来的。'], 2, 'À l’oral, 是 tombe souvent : 上个月来的。 Le 的 reste.', 'Quel mot ne tombe jamais ?', zh=True),
        Q('Précisez : elle est venue « seule ».', ['她是一个人来的。', '她一个人是来的。', '她是一个人来了。'], 0, '是 + 一个人 (comment) + 来 + 的. 一 se dit yí devant 个.', 'La précision vient entre 是 et le verbe.', zh=True),
        Q('Corrigez : Marc n’est pas arrivé la semaine dernière.', ['马克不是上个星期来的。', '马克没上个星期来的。', '马克上个星期不是来的。'], 0, '不是 + 上个星期 + 来 + 的 : on corrige la précision « la semaine dernière ».', 'La négation se place devant la précision.', zh=True),
        Q('Demandez comment ils sont venus.', ['你们怎么来了？', '你们是怎么来的？', '你们怎么是来的？'], 1, '你们是怎么来的？ : « vous êtes venus comment ? » 怎么 est la précision demandée.', 'La question porte sur la manière.', zh=True),
    ]}

ORDRE1 = {
    'id': 'p1-ordre', 'type': 'ordre', 'nom': 'Remettre les mots dans l’ordre', 'court_nom': 'l’ordre des mots',
    'sous': 'Retenir', 'comp': 'Production écrite', 'comp_aff': 'Construire une phrase', 'min': 4,
    'obj': 'placer 是…的, et 不是…的, au bon endroit dans la phrase.',
    'consigne': ['Lisez la phrase en français. Vous allez l’écrire en chinois avec les étiquettes du bas.',
                 'Touchez les étiquettes <b>dans l’ordre de la phrase</b> : chacune monte dans la ligne du haut. Pour en retirer une, touchez-la dans la ligne du haut.',
                 'Attention : <b>plusieurs étiquettes sont en trop</b>. Quand la phrase vous semble juste, touchez <b>Vérifier</b>.'],
    'exemple': '« Je suis venu en train. » → <span class="zh">我 · 是 · 坐 · 火车 · 来 · 的</span>',
    'note': 'Sous chaque étiquette, le pinyin du mot seul ; dans la phrase, 不 se dit bú devant 是.',
    'items': [
        {'fr': 'Je ne suis pas venue en avion.', 'toks': [T('我', 'wǒ'), T('不', 'bù'), T('是', 'shì'), T('坐', 'zuò'), T('飞机', 'fēi jī'), T('来', 'lái'), T('的', 'de')],
         'extra': [T('了', 'le'), T('没', 'méi'), T('在', 'zài')], 'why': '不是 + 坐飞机 + 来 + 的 : on corrige la précision. 不 se dit bú devant 是.', 'hint': 'La négation se met devant 是.'},
        {'fr': 'Tu es arrivé quand ?', 'toks': [T('你', 'nǐ'), T('什么时候', 'shén me shí hou'), T('来', 'lái'), T('的', 'de')],
         'extra': [T('是', 'shì'), T('了', 'le'), T('吗', 'ma')], 'alt': ['你是什么时候来的'], 'why': 'À l’oral, 是 tombe souvent : 你什么时候来的？ La forme avec 是 est juste aussi. Pas de 吗 : 什么时候 pose déjà la question.', 'hint': 'Le mot interrogatif reste à sa place, avant le verbe.'},
        {'fr': 'Je suis venu de Pékin.', 'toks': [T('我', 'wǒ'), T('是', 'shì'), T('从', 'cóng'), T('北京', 'Běi jīng'), T('来', 'lái'), T('的', 'de')],
         'extra': [T('了', 'le'), T('在', 'zài'), T('去', 'qù')], 'alt': ['我从北京来的'], 'why': '从北京 (d’où) se place entre 是 et 来.', 'hint': 'D’où : 从 + le lieu, avant le verbe.'},
        {'fr': 'Il est venu avec son pote.', 'toks': [T('他', 'tā'), T('是', 'shì'), T('跟', 'gēn'), T('哥们儿', 'gē menr'), T('一起', 'yì qǐ'), T('来', 'lái'), T('的', 'de')],
         'extra': [T('了', 'le'), T('没', 'méi'), T('在', 'zài')], 'alt': ['他跟哥们儿一起来的'], 'why': '跟哥们儿一起 (avec qui) se place entre 是 et 来.', 'hint': 'Avec qui : 跟 + la personne + 一起, avant le verbe.'},
        {'fr': 'Elle est arrivée à Chengdu le mois dernier.', 'toks': [T('她', 'tā'), T('是', 'shì'), T('上个月', 'shàng ge yuè'), T('来', 'lái'), T('成都', 'Chéng dū'), T('的', 'de')],
         'extra': [T('了', 'le'), T('没', 'méi'), T('过', 'guo')], 'alt': ['她上个月来成都的'], 'why': '是 + 上个月 + 来成都 + 的. Le lieu d’arrivée suit le verbe 来.', 'hint': 'Quand : juste après 是.'},
        {'fr': 'Ce n’est pas la semaine dernière que Marc est arrivé.', 'toks': [T('马克', 'Mǎ kè'), T('不', 'bù'), T('是', 'shì'), T('上个星期', 'shàng ge xīng qī'), T('来', 'lái'), T('的', 'de')],
         'extra': [T('没', 'méi'), T('了', 'le'), T('在', 'zài')], 'why': '不是 + 上个星期 + 来 + 的 : c’est la précision qu’on corrige.', 'hint': 'Ce n’est pas la venue qu’on nie, c’est la date.'},
        {'fr': 'Vous êtes venus comment ?', 'toks': [T('你们', 'nǐ men'), T('是', 'shì'), T('怎么', 'zěn me'), T('来', 'lái'), T('的', 'de')],
         'extra': [T('了', 'le'), T('吗', 'ma'), T('在', 'zài')], 'alt': ['你们怎么来的'], 'why': '怎么 (comment) se place entre 是 et 来. Pas de 吗 : 怎么 pose déjà la question.', 'hint': 'Le mot interrogatif est la précision demandée.'},
        {'fr': 'Je suis venue seule.', 'toks': [T('我', 'wǒ'), T('是', 'shì'), T('一个人', 'yí ge rén'), T('来', 'lái'), T('的', 'de')],
         'extra': [T('了', 'le'), T('没', 'méi'), T('在', 'zài')], 'alt': ['我一个人来的'], 'why': '一个人 (« seule ») est la précision : entre 是 et 来. 一 se dit yí devant 个.', 'hint': 'Comment : seule.'},
        {'fr': 'Il est arrivé en Chine l’an dernier.', 'toks': [T('他', 'tā'), T('是', 'shì'), T('去年', 'qù nián'), T('来', 'lái'), T('中国', 'Zhōng guó'), T('的', 'de')],
         'extra': [T('了', 'le'), T('在', 'zài'), T('过', 'guo')], 'alt': ['他去年来中国的'], 'why': '是 + 去年 + 来中国 + 的.', 'hint': 'Quand : juste après 是.'},
        {'fr': 'Tu es venu de Shanghai en train ?', 'toks': [T('你', 'nǐ'), T('是', 'shì'), T('从', 'cóng'), T('上海', 'Shàng hǎi'), T('坐', 'zuò'), T('火车', 'huǒ chē'), T('来', 'lái'), T('的', 'de'), T('吗', 'ma')],
         'extra': [T('了', 'le'), T('在', 'zài'), T('没', 'méi')], 'why': 'D’où (从上海) puis comment (坐火车), entre 是 et 来 ; 吗 en fin de phrase pour une question fermée.', 'hint': 'D’abord d’où, puis comment.'},
    ]}

RELIER1 = {
    'id': 'p1-relier', 'type': 'relier', 'nom': 'Caractère, pinyin, sens : 姓 / 星, 名 / 明', 'court_nom': 'caractère, pinyin, sens',
    'sous': 'Caractère, pinyin, sens', 'comp': 'Compréhension écrite', 'comp_aff': 'Lexique et tons', 'min': 3,
    'obj': 'reconnaître les mots de la partie et ne pas confondre les caractères proches.',
    'revoir': '姓 et 星',
    'consigne': ['Chaque mot a <b>trois faces</b> : son caractère, sa prononciation (pinyin) et son sens. Ici, elles sont mélangées dans trois colonnes.',
                 'Pour relier, touchez un caractère, puis son pinyin : <b>un trait</b> les relie. Touchez ensuite ce pinyin, puis le sens qui va avec.',
                 'Attention aux tons : 姓 et 星 se ressemblent, mais pas leur ton. Touchez un caractère pour l’entendre.',
                 'Pour défaire un trait, touchez de nouveau ses deux bouts. Quand chaque caractère est relié jusqu’au sens, touchez <b>Vérifier</b>.'],
    'groupes': [
        [{'hz': '姓', 'py': 'xìng', 'fr': 'avoir pour nom de famille'}, {'hz': '星', 'py': 'xīng', 'fr': 'étoile (dans 星期, la semaine)'},
         {'hz': '名', 'py': 'míng', 'fr': 'prénom (sur un formulaire)'}, {'hz': '明', 'py': 'míng', 'fr': 'clair (dans 明天, demain)'},
         {'hz': '名字', 'py': 'míng zi', 'fr': 'nom (« comment tu t’appelles »)'}],
        [{'hz': '姓名', 'py': 'xìng míng', 'fr': 'nom et prénom'}, {'hz': '哥们儿', 'py': 'gē menr', 'fr': 'pote, copain (oral)'},
         {'hz': '火车', 'py': 'huǒ chē', 'fr': 'train'}, {'hz': '飞机', 'py': 'fēi jī', 'fr': 'avion'},
         {'hz': '认识', 'py': 'rèn shi', 'fr': 'connaître quelqu’un'}],
    ],
    'indice': 'Les traits en pointillés rouges sont à revoir. Touchez le caractère pour l’entendre, et regardez le ton : xìng (4e ton) ou xīng (1er ton) ?',
    'bravo': '姓 xìng (nom de famille) a la clé 女, la femme ; 星 xīng (étoile) a la clé 日, le soleil. 名 et 明 se prononcent tous les deux míng.'}

DICTEE1 = {
    'id': 'p1-dictee', 'type': 'dictee', 'nom': 'Dictée de mots', 'court_nom': 'la dictée',
    'sous': 'Retenir', 'comp': 'Production écrite', 'comp_aff': 'Écrire', 'min': 3,
    'obj': 'écrire de mémoire les mots de la soirée d’accueil, sans confondre les caractères.',
    'revoir': '姓 et 名',
    'consigne': ['Touchez le bouton rouge pour entendre un mot de la leçon. Réécoutez autant que vous voulez.',
                 'Écrivez-le <b>en caractères</b> dans la case, avec le clavier chinois de votre téléphone (tapez le pinyin, puis choisissez le bon caractère dans la liste).',
                 'Touchez <b>Vérifier</b>. Si un caractère est faux, il est souligné en rouge : vous pouvez le corriger.'],
    'items': [
        {'hz': '姓名', 'py': 'xìng míng', 'fr': 'nom et prénom', 'why': '姓 xìng, celui du nom de famille, a la clé 女 ; 名 míng est celui de 名字. 星 et 明 se prononcent presque pareil, mais ce sont d’autres mots.'},
        {'hz': '名字', 'py': 'míng zi', 'fr': 'nom', 'why': '名 de 名字, pas 明 (clair, demain) ; 字 se prononce zi, au ton neutre.'},
        {'hz': '火车', 'py': 'huǒ chē', 'fr': 'train', 'why': '火 huǒ, le feu, et 车 chē, le véhicule : « le véhicule à feu ».'},
        {'hz': '飞机', 'py': 'fēi jī', 'fr': 'avion', 'why': '飞 fēi, voler, et 机 jī, la machine.'},
        {'hz': '上个星期', 'py': 'shàng ge xīng qī', 'fr': 'la semaine dernière', 'why': '星 xīng (1er ton) dans 星期, la semaine : pas 姓 xìng.'},
        {'hz': '去年', 'py': 'qù nián', 'fr': 'l’an dernier', 'why': '去 qù, aller, partir : 去年, « l’année partie ».'},
        {'hz': '认识', 'py': 'rèn shi', 'fr': 'connaître quelqu’un', 'why': '认 rèn et 识 shi, tous deux avec la clé 讠 de la parole.'},
        {'hz': '哥们儿', 'py': 'gē menr', 'fr': 'pote, copain', 'why': '哥 gē, le grand frère, 们 men, et le 儿 de l’oral du Nord.'},
        {'hz': '汉语', 'py': 'Hàn yǔ', 'fr': 'le chinois', 'why': '汉 Hàn, les Han, et 语 yǔ, la langue.'},
        {'hz': '姓', 'py': 'xìng', 'fr': 'avoir pour nom de famille', 'why': '姓 a la clé 女, la femme : le nom de famille passait autrefois par la mère. 星 (étoile) a la clé 日.'},
    ]}

P1 = {
    'id': 'p1', 'titre': 'La soirée d’accueil', 'meta': 'Audio · trois voix · ≈ 35 min',
    'desc': 'Trois personnes font connaissance un soir, à Chengdu.',
    'fin': 'Vous savez maintenant dire quand et comment vous êtes arrivé·e, et comprendre les autres quand ils le racontent.',
    'doc': {'nature': 'audio', 'perso': [WANG, SOPHIE, MARC], 'lignes': D1},
    'ouvre': {'mots': ['姓', '哥们儿', '名字', '认识', '请问', '先生', '女士', '对不起', '没关系', '大家', '岁', '不客气'],
              'mots_aff': [{'hz': '姓', 'fr': 'nom de famille'}, {'hz': '哥们儿', 'fr': 'pote · oral'}],
              'chars': ['姓'], 'gram': ['g301'], 'gram_aff': [{'nom': '是…的', 'fr': 'préciser quand, d’où, comment'}]},
    'acts': [MISE_EN_ROUTE, INTRO1, GLOB1, FICHE1, VF1, REP1, ATELIER1, ORDRE1, RELIER1, DICTEE1]}

# =====================================================================
# Leçon
# =====================================================================
LECON = {
    'id': 'presenter-2', 'source': 'presenter2.py', 'etape': 'presenter', 'theme': 'presenter', 'hsk': 2, 'n': 1,
    'cn': '第一课', 'titre': 'Se présenter',
    'bilan': 'Vous savez dire d’où vous venez, quand et comment vous êtes arrivé·e, et parler de vos proches.',
    'gram': [{'id': 'g301', 'nom': '是…的', 'titre': 'Préciser quand, comment, d’où l’on est venu'}],
    'cats': {
        'temps': {'mots': ['上个星期', '上星期', '上个月', '去年', '前年', '昨天', '前天', '今年', '这个月', '这个星期', '上周', '月', '年', '号', '星期', '天', '以前', '前'],
                  're': '[0-9一二三四五六七八九十两]+(年|月|号|天|个月|个星期)'},
        'transport': {'mots': ['飞机', '火车', '高铁', '动车', '汽车', '公共汽车', '公交车', '出租车', '地铁', '船', '自行车', '走路', '开车', '坐车', '大巴']},
        'personne': {'mots': ['一个人', '自己', '朋友', '哥们儿', '闺蜜', '妈妈', '爸爸', '家人', '同学', '同事', '男朋友', '女朋友', '老公', '老婆', '丈夫', '妻子', '先生', '太太', '孩子', '儿子', '女儿', '哥哥', '姐姐', '弟弟', '妹妹']},
        'lieu': {'mots': ['北京', '上海', '成都', '广州', '深圳', '法国', '中国', '巴黎', '里昂', '马赛', '大学', '学校', '家', '公司', '网上', '书']},
        'esquive': {'mots': ['不告诉你', '保密', '你猜', '秘密', '哈哈', '不说', '这个嘛', '不太方便', '算了吧']},
    },
    'parties': [P1],
    # Interjections : lectures de l’oral, relues le 11 décembre 2026.
    'lectures_ok': [('哦', 'ò'), ('嗯', 'èn'), ('欸', 'éi')],
}

def resume():
    return resume_de(LECON, {
        'n': 1, 'situations': 'La soirée d’accueil · Profils sur une appli d’échange · En route',
        'gram_court': '是…的',
        'gram_txt': 'Préciser quand, comment, d’où l’on est venu : <span class="zh">是…的</span>',
        'gram_long': 'Préciser quand, comment, d’où l’on est venu : <span class="zh">是…的</span> · <span class="zh">你什么时候来的？</span>',
        'mots_txt': '<span class="zh">姓, 名, 姓名, 男孩儿, 女孩儿, 拉家常, 挣, 师傅</span>, et une révision du HSK 1',
        'objectifs': ['Dire d’où vous venez, quand et comment vous êtes arrivé·e', 'Présenter un ami ou une amie à quelqu’un',
                      'Répondre aux questions d’un inconnu, ou les esquiver avec le sourire'],
        'gram': [{'id': 'g301', 'nom': '是…的', 'titre': 'Préciser quand, comment, d’où l’on est venu',
                  'ex': [{'hz': '你什么时候来的？', 'py': 'Nǐ shén me shí hou lái de?', 'fr': 'Tu es arrivé quand ?'},
                         {'hz': '我是坐火车来的。', 'py': 'Wǒ shì zuò huǒ chē lái de.', 'fr': 'Je suis venue en train.'}]}],
        'mots': [{'hz': '姓', 'py': 'xìng', 'fr': 'avoir pour nom de famille'}, {'hz': '名', 'py': 'míng', 'fr': 'prénom (dans un formulaire)'},
                 {'hz': '姓名', 'py': 'xìng míng', 'fr': 'nom et prénom'}, {'hz': '男孩儿', 'py': 'nán háir', 'fr': 'garçon'},
                 {'hz': '女孩儿', 'py': 'nǚ háir', 'fr': 'fille'}, {'hz': '拉家常', 'py': 'lā jiā cháng', 'fr': 'bavarder de tout et de rien'},
                 {'hz': '挣', 'py': 'zhèng', 'fr': 'gagner (de l’argent)'}, {'hz': '师傅', 'py': 'shī fu', 'fr': 'maître ; pour interpeller poliment un artisan, un conducteur…'}],
        'oral': [{'hz': '哥们儿', 'py': 'gē menr', 'fr': 'mon pote', 'neutre': '好朋友'}, {'hz': '闺蜜', 'py': 'guī mì', 'fr': 'ma meilleure amie', 'neutre': '好朋友'},
                 {'hz': '你哪儿的？', 'py': 'Nǐ nǎr de?', 'fr': 'T’es d’où ?', 'neutre': '你是哪里人？'}],
        'revision': ['名字', '认识', '请问', '先生', '女士', '对不起', '没关系', '不客气', '大家', '国', '汉语', '见', '叫', '男', '您', '女', '是', '岁', '喂', '谢谢', '再见', '中国', '中文'],
    })

if __name__ == '__main__':
    emettre(LECON, resume())
