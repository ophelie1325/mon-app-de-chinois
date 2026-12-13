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

def VF(phrase, vrai, why, hint='', corr=None):
    """corr = (trois corrections, rang de la bonne) pour une affirmation fausse."""
    d = {'q': phrase, 'o': ['Vrai', 'Faux'], 'a': 0 if vrai else 1, 'why': why, 'hint': hint}
    if corr:
        d['corr'] = {'o': corr[0], 'a': corr[1]}
    return d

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
                 'Si elle est <b>fausse</b>, choisissez ensuite parmi trois propositions ce qu’il faut dire à la place.',
                 'Touchez votre réponse, puis <b>Vérifier</b>. L’explication cite la réplique qui donne la réponse.'],
    'items': [
        VF('La professeure pense d’abord que Sophie est venue en avion.', True, 'Elle propose 坐飞机来的吧？ (« en avion, je suppose ? ») : c’est ce qu’elle imagine ({5}).', 'Réécoutez {5}.'),
        VF('Sophie est venue de Shanghai en avion.', False, 'Elle corrige : 不是，我是从上海坐火车来的 : en train, pas en avion ({6}).', 'Réécoutez {6} : qu’est-ce que Sophie corrige ?', corr=(['Elle est venue de Shanghai en train.', 'Elle est venue de Pékin en avion.', 'Elle est venue de Shanghai en bus.'], 0)),
        VF('Le trajet de Sophie a duré plus de dix heures.', True, '坐了十多个小时 : « plus de dix heures de trajet ». La professeure le répète, étonnée : 哎呀，十多个小时啊！ ({6-7})', 'Réécoutez {6-7}.'),
        VF('La professeure croit que Marc est arrivé en même temps que Sophie.', True, 'Elle lui demande 你也是上个星期来中国的吗？ (« toi aussi, tu es arrivé la semaine dernière ? ») ({9}).', 'Réécoutez {9} : quel mot montre qu’elle le compare à Sophie ?'),
        VF('Marc est arrivé en Chine en septembre de cette année.', False, '去年九月 : septembre de l’an dernier. 去年 = l’an dernier ({10}).', 'Réécoutez {10} : quelle année ?', corr=(['Il est arrivé en octobre de cette année.', 'Il est arrivé il y a deux ans, en septembre.', 'Il est arrivé en septembre de l’an dernier.'], 2)),
        VF('Marc a appris le chinois à Pékin pendant un an.', True, '在北京学了一年汉语 : « j’ai étudié le chinois un an à Pékin » ({10}).', 'Réécoutez {10}.'),
        VF('Marc est venu seul à Chengdu.', False, '我跟我哥们儿一起来成都了 : il est venu avec son pote ({10}).', 'Réécoutez la fin de {10}.', corr=(['Il est venu avec sa sœur.', 'Il est venu avec un pote.', 'Il est venu avec sa copine.'], 1)),
        VF('L’ami de Marc est allemand, comme lui.', False, '他叫大卫，也是法国人 : David est français ({12}).', 'Réécoutez {12}.', corr=(['Il est français, comme Marc.', 'Il est suisse, comme Marc.', 'Il est belge, comme Sophie.'], 0)),
        VF('L’ami de Marc est présent ce soir.', False, '他今天没来 : « il n’est pas venu aujourd’hui » ({12}).', 'Réécoutez la fin de {12}.', corr=(['Il arrive plus tard ce soir.', 'Il n’est pas venu ce soir.', 'Il est parti avant la fin.'], 1)),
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
# Partie 2 — Profils sur une appli d’échange linguistique (écrit)
# =====================================================================
LIN = {'id': 'l', 'hz': '林小雨', 'av': '林', 'nom': 'Lin Xiaoyu', 'desc': 'femme, 25 ans, Chengdu',
       'coul': '#B98526', 'fond': '#FBF3E2', 'fonce': '#8E651A'}
ZHANG = {'id': 'z', 'hz': '张凯', 'av': '张', 'nom': 'Zhang Kai', 'desc': 'homme, 28 ans, Chengdu',
         'coul': '#3C5375', 'fond': '#E8EEF6', 'fonce': '#2B3D57'}

D2 = [
    L('l', '我是成都女孩儿，在一家公司工作。', 'Wǒ shì Chéng dū nǚ háir, zài yì jiā gōng sī gōng zuò.',
      'Je suis une fille de Chengdu, je travaille dans une entreprise.'),
    L('l', '我会说一点儿法语，是在大学学的。', 'Wǒ huì shuō yì diǎnr Fǎ yǔ, shì zài dà xué xué de.',
      'Je parle un peu français, je l’ai appris à l’université.'),
    L('l', '我的闺蜜在法国，我明年想去看她，所以想找一个法国朋友，一起学习。',
      'Wǒ de guī mì zài Fǎ guó, wǒ míng nián xiǎng qù kàn tā, suǒ yǐ xiǎng zhǎo yí ge Fǎ guó péng you, yì qǐ xué xí.',
      'Ma meilleure amie est en France, je voudrais aller la voir l’an prochain : je cherche donc un ami français pour apprendre ensemble.'),
    L('l', '我可以教你中文，也可以跟你一起去吃好吃的！', 'Wǒ kě yǐ jiāo nǐ Zhōng wén, yě kě yǐ gēn nǐ yì qǐ qù chī hǎo chī de!',
      'Je peux t’apprendre le chinois, et aussi t’emmener manger de bonnes choses !'),
    L('z', '北京男孩儿，现在在成都工作。', 'Běi jīng nán háir, xiàn zài zài Chéng dū gōng zuò.',
      'Garçon de Pékin, je travaille maintenant à Chengdu.'),
    L('z', '我先在北京上大学，然后在上海工作了两年，是去年来成都的。',
      'Wǒ xiān zài Běi jīng shàng dà xué, rán hòu zài Shàng hǎi gōng zuò le liǎng nián, shì qù nián lái Chéng dū de.',
      'J’ai d’abord fait mes études à Pékin, puis j’ai travaillé deux ans à Shanghai ; je suis arrivé à Chengdu l’an dernier.'),
    L('z', '我很喜欢法国，想认识法国朋友。', 'Wǒ hěn xǐ huan Fǎ guó, xiǎng rèn shi Fǎ guó péng you.',
      'J’aime beaucoup la France, je voudrais connaître des amis français.'),
    L('z', '我不会说法语，我们可以说中文和英语。', 'Wǒ bú huì shuō Fǎ yǔ, wǒ men kě yǐ shuō Zhōng wén hé Yīng yǔ.',
      'Je ne parle pas français : nous pouvons parler chinois et anglais.'),
]
BLOCS2 = [
    {'titre': '林小雨', 'av': '林', 'coul': '#B98526', 'meta': '姓名　姓：林　名：小雨　·　女　·　25岁　·　成都', 'lignes': D2[:4]},
    {'titre': '张凯', 'av': '张', 'coul': '#3C5375', 'meta': '姓名　姓：张　名：凯　·　男　·　28岁　·　成都', 'lignes': D2[4:]},
]

INTRO2 = {'id': 'p2-intro', 'type': 'intro', 'nom': 'Avant de lire : le document', 'sous': 'Introduction',
          'comp': 'Compréhension écrite', 'min': 0.5,
          'entendre': 'Deux courtes fiches de présentation, publiées sur une appli. Sophie, qui parle mal anglais, cherche un ou une 语伴 (yǔ bàn, partenaire d’échange : on s’aide à apprendre la langue de l’autre). Elle hésite entre ces deux profils.',
          'sert': 'Lire une présentation écrite, et présenter quelqu’un d’autre : il, elle, au lieu de je.',
          'questions': ['Qui a écrit ces deux profils ?', 'Pourquoi cherchent-ils un ami français ?',
                        'Quelle différence compte le plus pour Sophie ?', 'Que propose chacun en échange ?']}

GLOB2 = {
    'id': 'p2-glob', 'type': 'qcm', 'globale': 1, 'nom': 'Comprendre la situation', 'court_nom': 'comprendre la situation',
    'sous': 'Compréhension globale', 'comp': 'Compréhension écrite', 'min': 2,
    'obj': 'comprendre qui écrit, pourquoi, et ce qui peut décider Sophie.',
    'consigne': ['Lisez les deux profils <b>une première fois</b>, sans chercher chaque mot : le pinyin est là si besoin.',
                 'Lisez la question, puis <b>touchez la réponse</b> qui vous semble juste.',
                 'Touchez <b>Vérifier</b>. Si c’est faux, relisez le passage indiqué, puis changez votre réponse.'],
    'items': [
        Q('Qui a écrit ces deux profils ?',
          ['Deux jeunes qui vivent à Chengdu et cherchent un ami français.', 'Deux professeurs de Chengdu qui proposent des cours de chinois.', 'Deux étudiants français qui cherchent un logement à Chengdu.'], 0,
          'Tous deux vivent à Chengdu : 我是成都女孩儿, 现在在成都工作. Tous deux cherchent un ami français : 想找一个法国朋友, 想认识法国朋友.',
          'Relisez le début de chaque profil, puis la phrase qui contient 法国朋友.'),
        Q('Pourquoi cherchent-ils un ami français ?',
          ['Elle prépare un examen de français, lui doit partir travailler en France.', 'Elle veut faire ses études en France, lui a de la famille à Paris.', 'Elle veut aller voir son amie en France, lui aime beaucoup la France.'], 2,
          'Xiaoyu : 我的闺蜜在法国，我明年想去看她 (« ma meilleure amie est en France, je voudrais aller la voir l’an prochain »). Zhang Kai : 我很喜欢法国 (« j’aime beaucoup la France »).',
          'Cherchez 闺蜜 dans le premier profil, et 喜欢 dans le second.'),
        Q('Sophie parle mal anglais. Quelle différence compte le plus pour elle ?',
          ['Elle habite à Chengdu, lui vient d’arriver de Pékin.', 'Elle parle un peu français, lui ne le parle pas du tout.', 'Elle est encore étudiante, lui travaille déjà à Chengdu.'], 1,
          'Xiaoyu : 我会说一点儿法语 (« je parle un peu français »). Zhang Kai : 我不会说法语，我们可以说中文和英语 : avec lui, l’échange se ferait en chinois et en anglais.',
          'Cherchez 法语 et 英语 dans les deux profils.'),
        Q('Que propose chacun en échange ?',
          ['Elle : des cours payants de chinois ; lui : des cours payants d’anglais.', 'Elle : visiter la ville ensemble ; lui : aider Sophie à trouver un travail.', 'Elle : apprendre le chinois et sortir manger ; lui : parler chinois et anglais.'], 2,
          'Xiaoyu : 我可以教你中文，也可以跟你一起去吃好吃的 (« je peux t’apprendre le chinois, et aussi t’emmener manger de bonnes choses »). Zhang Kai : 我们可以说中文和英语.',
          'Cherchez 可以 (« pouvoir ») à la fin de chaque profil.'),
    ]}

FICHE2 = {
    'id': 'p2-fiche', 'type': 'fiche', 'nom': 'Fiche à compléter : les deux profils', 'court_nom': 'la fiche à compléter',
    'sous': 'Compréhension détaillée', 'comp': 'Compréhension écrite', 'min': 4,
    'obj': 'relever les informations précises de chaque profil.',
    'consigne': ['Vous remplissez <b>deux fiches</b>, une par profil, pour aider Sophie à comparer.',
                 'Touchez une ligne vide : <b>trois réponses</b> s’ouvrent juste en dessous.',
                 'Relisez le profil, puis touchez la bonne réponse. L’ordre est libre, et vous pouvez changer une réponse en touchant de nouveau la ligne.',
                 'Quand toutes les lignes sont remplies, touchez <b>Vérifier</b>.'],
    'court': 'remplissez les deux fiches. Touchez une ligne vide, relisez le profil, puis touchez la bonne réponse parmi les trois. L’ordre est libre. Quand tout est rempli, touchez Vérifier.',
    'cartes': [
        {'av': '林', 'coul': '#B98526', 'titre': 'Le profil de Lin Xiaoyu', 'lignes': [
            {'lab': 'Ville d’origine', 'o': ['Pékin', 'Chengdu', 'Shanghai'], 'a': 1, 'why': '我是成都女孩儿 : « je suis une fille de Chengdu ». La ville se place devant 女孩儿, sans 的.'},
            {'lab': 'Travail', 'o': ['dans une entreprise', 'dans une université', 'dans un restaurant'], 'a': 0, 'why': '在一家公司工作 : « je travaille dans une entreprise ». 一 se dit yì devant 家.'},
            {'lab': 'Français', 'o': ['ne le parle pas', 'le parle très bien', 'en parle un peu'], 'a': 2, 'why': '我会说一点儿法语 : « je parle un peu français ».'},
            {'lab': 'L’a appris', 'o': ['à l’université', 'en France', 'avec son amie'], 'a': 0, 'why': '是在大学学的 : « je l’ai appris à l’université ». C’est un 是…的 : elle précise où.'},
            {'lab': 'Projet', 'o': ['travailler en France', 'voir son amie en France', 'étudier en France'], 'a': 1, 'why': '我的闺蜜在法国，我明年想去看她 : elle veut aller voir sa meilleure amie l’an prochain.'},
            {'lab': 'Elle propose', 'o': ['de visiter la ville', 'de parler anglais', 'de sortir manger'], 'a': 2, 'why': '也可以跟你一起去吃好吃的 : « je peux aussi t’emmener manger de bonnes choses ».'},
        ]},
        {'av': '张', 'coul': '#3C5375', 'titre': 'Le profil de Zhang Kai', 'lignes': [
            {'lab': 'Ville d’origine', 'o': ['Chengdu', 'Shanghai', 'Pékin'], 'a': 2, 'why': '北京男孩儿 : « garçon de Pékin ». Il ne dit pas 我是 : la présentation commence sans sujet.'},
            {'lab': 'Études', 'o': ['à Pékin', 'à Shanghai', 'à Chengdu'], 'a': 0, 'why': '我先在北京上大学 : « j’ai d’abord fait mes études à Pékin ».'},
            {'lab': 'Ensuite', 'o': ['un an d’études à Shanghai', 'deux ans de travail à Shanghai', 'deux ans de travail à Pékin'], 'a': 1, 'why': '然后在上海工作了两年 : « puis j’ai travaillé deux ans à Shanghai ».'},
            {'lab': 'Arrivé à Chengdu', 'o': ['l’an dernier', 'cette année', 'il y a deux ans'], 'a': 0, 'why': '是去年来成都的 : « je suis arrivé à Chengdu l’an dernier ».'},
            {'lab': 'Français', 'o': ['en parle un peu', 'ne le parle pas', 'l’apprend en ce moment'], 'a': 1, 'why': '我不会说法语 : « je ne parle pas français ». 不 se dit bú devant 会.'},
            {'lab': 'Langues de l’échange', 'o': ['chinois et français', 'anglais seulement', 'chinois et anglais'], 'a': 2, 'why': '我们可以说中文和英语 : « nous pouvons parler chinois et anglais ».'},
        ]},
    ],
    'bravo': 'Vous avez tout relevé. Sophie peut comparer les deux profils.'}

VF2 = {
    'id': 'p2-vf', 'type': 'vf', 'nom': 'Vrai ou faux : quel profil pour Sophie ?', 'court_nom': 'vrai ou faux',
    'sous': 'Compréhension fine', 'comp': 'Compréhension écrite', 'min': 3,
    'obj': 'lire les détails qui comptent pour choisir.',
    'consigne': ['Relisez les deux profils.',
                 'Lisez chaque phrase : est-elle <b>vraie</b> ou <b>fausse</b> d’après les profils ?',
                 'Si elle est <b>fausse</b>, choisissez ensuite parmi trois propositions ce qu’il faut dire à la place.',
                 'Touchez votre réponse, puis <b>Vérifier</b>. L’explication cite le passage qui donne la réponse.'],
    'items': [
        VF('Lin Xiaoyu a appris le français à l’université.', True, '是在大学学的 : « je l’ai appris à l’université ».', 'Cherchez 大学 dans son profil.'),
        VF('Lin Xiaoyu est née à Pékin.', False, '我是成都女孩儿 : c’est une fille de Chengdu. C’est Zhang Kai qui vient de Pékin.', 'Relisez la première phrase de son profil.', corr=(['Elle est née à Shanghai.', 'Elle est née à Chongqing.', 'Elle est née à Chengdu.'], 2)),
        VF('La meilleure amie de Xiaoyu habite en France.', True, '我的闺蜜在法国 : 闺蜜, c’est la meilleure amie, à l’oral.', 'Cherchez 闺蜜.'),
        VF('Xiaoyu va en France cette année.', False, '我明年想去看她 : 明年, c’est l’an prochain.', 'Quand veut-elle partir ? Cherchez 年.', corr=(['Elle veut y aller l’an prochain.', 'Elle y est allée l’an dernier.', 'Elle veut y aller dans deux ans.'], 0)),
        VF('Zhang Kai est arrivé à Chengdu l’an dernier.', True, '是去年来成都的 : « je suis arrivé à Chengdu l’an dernier ».', 'Cherchez 去年.'),
        VF('Zhang Kai a fait ses études à Shanghai.', False, '我先在北京上大学 : ses études, c’était à Pékin. À Shanghai, il a travaillé.', 'Relisez la phrase avec 先 et 然后.', corr=(['Il a fait ses études à Chengdu.', 'Il a fait ses études à Pékin.', 'Il a fait ses études en France.'], 1)),
        VF('Zhang Kai a d’abord étudié, puis il a travaillé.', True, '先在北京上大学，然后在上海工作了两年 : 先… 然后… veut dire « d’abord…, puis… ».', 'Que vient après 先, et après 然后 ?'),
        VF('Zhang Kai parle un peu français.', False, '我不会说法语 : il ne parle pas français.', 'Cherchez 法语 dans son profil.', corr=(['Il parle très bien français.', 'Il parle un peu allemand.', 'Il ne parle pas français.'], 2)),
        VF('Avec Zhang Kai, l’échange se ferait en chinois et en anglais.', True, '我们可以说中文和英语 : « nous pouvons parler chinois et anglais ».', 'Relisez la dernière phrase de son profil.'),
        VF('Les deux profils ont été écrits par des gens nés à Chengdu.', False, 'Xiaoyu est de Chengdu, mais Zhang Kai est un 北京男孩儿, un garçon de Pékin.', 'Relisez le début de chaque profil.', corr=(['Seule Xiaoyu est de Chengdu.', 'Seul Zhang Kai est de Chengdu.', 'Aucun des deux n’est de Chengdu.'], 0)),
        VF('Xiaoyu propose aussi de sortir manger ensemble.', True, '也可以跟你一起去吃好吃的 : « je peux aussi t’emmener manger de bonnes choses ».', 'Cherchez 吃.'),
        VF('Sophie parle mal anglais : le profil de Xiaoyu lui convient mieux.', True, 'Xiaoyu parle un peu français ; avec Zhang Kai, il faudrait parler chinois et anglais.', 'Comparez ce que chacun dit des langues.'),
    ]}

SUR_P2 = [{'k': 'shide', 'lab': '是…的', 'coul': '#F6D77A'}, {'k': 'ordre', 'lab': '先…然后…', 'coul': '#B9DFA0'},
          {'k': 'omis', 'lab': 'Sans sujet', 'coul': '#A9C7E8'}, {'k': 'autre', 'lab': 'Autre chose', 'coul': '#EBA5B8'}]

REP2 = {
    'id': 'p2-rep', 'type': 'reperer', 'nom': 'Surligner : 是…的, 先…然后…', 'court_nom': 'surligner',
    'sous': 'Repérer', 'comp': 'Compréhension écrite', 'comp_aff': 'Grammaire en contexte', 'min': 3,
    'obj': 'repérer comment on se présente par écrit : ce qu’on précise, dans quel ordre, et ce qu’on laisse tomber.',
    'consigne': ['Regardez les morceaux soulignés dans les deux profils.',
                 'Pour chacun, demandez-vous : précise-t-il <b>où, quand ou comment</b> (是…的) ? Raconte-t-il <b>dans l’ordre</b> (先…然后…) ? Commence-t-il <b>sans sujet</b>, sans 我 ni 我是 ? Sinon, prenez <b>Autre chose</b>.',
                 'Touchez d’abord un surligneur en bas de l’écran, puis le morceau qui correspond.',
                 'Exemple déjà fait : « 是在大学学的。 » est surligné en jaune : Xiaoyu précise où elle a appris le français.'],
    'surligneurs': SUR_P2,
    'lignes': [{'n': 1, 'segs': [S_('我是成都女孩儿，', 'autre'), S_('在一家公司工作。', None)]},
               {'n': 2, 'segs': [S_('我会说一点儿法语，', 'autre'), S_('是在大学学的。', 'shide', True)]},
               {'n': 3, 'segs': [S_('我的闺蜜在法国，', 'autre'), S_('我明年想去看她，', 'autre'), S_('所以想找一个法国朋友，一起学习。', None)]},
               {'n': 4},
               {'n': 5, 'segs': [S_('北京男孩儿，现在在成都工作。', 'omis')]},
               {'n': 6, 'segs': [S_('我先在北京上大学，', 'ordre'), S_('然后在上海工作了两年，', 'ordre'), S_('是去年来成都的。', 'shide')]},
               {'n': 7},
               {'n': 8, 'segs': [S_('我不会说法语，', 'autre'), S_('我们可以说中文和英语。', None)]}],
    'corrige': ['是…的 : 是在大学学的 (où elle a appris), 是去年来成都的 (quand il est arrivé). Le fait est connu, on précise une circonstance.',
                '先…然后… : 我先在北京上大学，然后在上海工作了两年 : « d’abord…, puis… ». Vous le reverrez au HSK 3 : ici, il suffit de le reconnaître.',
                'Sans sujet : 北京男孩儿，现在在成都工作 : dans un profil, on commence souvent sans 我是, comme un titre.',
                'Autre chose : 我是成都女孩儿 est une présentation avec 是, sans circonstance ; les autres morceaux donnent des faits.'],
    'note': 'Regardez 成都女孩儿 et 北京男孩儿 : la ville se place devant le nom, sans 的, comme dans 法国人.'}

CHASSE2 = {
    'id': 'p2-chasse', 'type': 'qcm', 'vf': 1, 'nom': 'Chasse aux erreurs', 'court_nom': 'la chasse aux erreurs',
    'sous': 'Retenir', 'comp': 'Compréhension écrite', 'comp_aff': 'Grammaire', 'min': 4,
    'obj': 'repérer les erreurs typiques d’un francophone qui se présente en chinois.',
    'revoir': '是…的 et l’âge',
    'consigne': ['Sophie prépare son propre profil. Elle a écrit douze phrases : <b>quatre sont fautives</b>.',
                 'Lisez chaque phrase (touchez le haut-parleur pour l’entendre) : est-elle <b>correcte</b> ou <b>fautive</b> ?',
                 'Si elle est <b>fautive</b>, choisissez ensuite parmi trois propositions la phrase corrigée.',
                 'Touchez votre réponse, puis <b>Vérifier</b>. L’explication dit ce qui ne va pas et comment corriger.'],
    'items': [
        Q('Cette phrase est-elle correcte ?', ['Correcte', 'Fautive'], 0, '姓 + le nom de famille seul, puis 叫 + le nom complet : c’est juste.', 'Que suit 姓, et que suit 叫 ?', hz='我姓林，叫林小雨。', py='Wǒ xìng Lín, jiào Lín Xiǎo yǔ.'),
        Q('Cette phrase est-elle correcte ?', ['Correcte', 'Fautive'], 1, '姓 ne se suit que du nom de famille : 我姓林. Pour le nom complet, on dit 我叫林小雨.', '姓 donne seulement une partie du nom.', hz='我姓林小雨。', corr={'o': ['我叫林，姓林小雨。', '我姓林小雨，叫林。', '我姓林，叫林小雨。'], 'py': ['Wǒ jiào Lín, xìng Lín Xiǎo yǔ.', 'Wǒ xìng Lín Xiǎo yǔ, jiào Lín.', 'Wǒ xìng Lín, jiào Lín Xiǎo yǔ.'], 'a': 2}, py='Wǒ xìng Lín Xiǎo yǔ.'),
        Q('Cette phrase est-elle correcte ?', ['Correcte', 'Fautive'], 0, '是 + 去年 (quand) + 来成都 + 的 : on précise quand on est arrivé.', 'Regardez la fin de la phrase.', hz='我是去年来成都的。', py='Wǒ shì qù nián lái Chéng dū de.'),
        Q('Cette phrase est-elle correcte ?', ['Correcte', 'Fautive'], 0, 'L’âge se dit sans 是 : 我二十五岁.', 'Pour l’âge, faut-il un verbe ?', hz='我二十五岁。', py='Wǒ èr shí wǔ suì.'),
        Q('Cette phrase est-elle correcte ?', ['Correcte', 'Fautive'], 1, 'Avec 是…的, pas de 了. Il faut 我是去年来成都的. Pour annoncer une nouvelle, on dirait 我去年来成都了, sans 是.', '是… et 了 vont-ils ensemble ?', hz='我是去年来成都了。', corr={'o': ['我是去年来成都的。', '我是去年来了成都。', '我是来成都去年的。'], 'py': ['Wǒ shì qù nián lái Chéng dū de.', 'Wǒ shì qù nián lái le Chéng dū.', 'Wǒ shì lái Chéng dū qù nián de.'], 'a': 0}, py='Wǒ shì qù nián lái Chéng dū le.'),
        Q('Cette phrase est-elle correcte ?', ['Correcte', 'Fautive'], 0, '一点儿 se place après le verbe, devant ce qu’on parle : 说一点儿法语. 一 se dit yì devant 点.', 'Où est 一点儿 ?', hz='我会说一点儿法语。', py='Wǒ huì shuō yì diǎnr Fǎ yǔ.'),
        Q('Cette phrase est-elle correcte ?', ['Correcte', 'Fautive'], 0, '是 + 在大学 (où) + 学 + 的 + 法语 : l’objet peut venir après 的.', 'Quelle circonstance est précisée ?', hz='我是在大学学的法语。', py='Wǒ shì zài dà xué xué de Fǎ yǔ.'),
        Q('Cette phrase est-elle correcte ?', ['Correcte', 'Fautive'], 1, 'Pour l’âge, pas de 是 : on dit 我二十五岁. C’est une erreur très courante chez les francophones (« je suis… »).', 'Comment dit-on son âge en chinois ?', hz='我是二十五岁。', corr={'o': ['我二十五个岁。', '我二十五岁。', '我二十五年。'], 'py': ['Wǒ èr shí wǔ gè suì.', 'Wǒ èr shí wǔ suì.', 'Wǒ èr shí wǔ nián.'], 'a': 1}, py='Wǒ shì èr shí wǔ suì.'),
        Q('Cette phrase est-elle correcte ?', ['Correcte', 'Fautive'], 0, 'La ville devant le nom, sans 的 : 成都女孩儿, « une fille de Chengdu ».', 'Où se place la ville ?', hz='她是成都女孩儿。', py='Tā shì Chéng dū nǚ háir.'),
        Q('Cette phrase est-elle correcte ?', ['Correcte', 'Fautive'], 0, '先… 然后… : « d’abord…, puis… ». Les deux actions sont dans l’ordre.', 'Que veulent dire 先 et 然后 ?', hz='我先在北京上大学，然后去了上海。', py='Wǒ xiān zài Běi jīng shàng dà xué, rán hòu qù le Shàng hǎi.'),
        Q('Cette phrase est-elle correcte ?', ['Correcte', 'Fautive'], 1, '一点儿 se place après le verbe : 我会说一点儿法语. En français, « un peu » vient avant ; en chinois, 一点儿 va devant l’objet.', 'Où se place 一点儿 ?', hz='我一点儿会说法语。', corr={'o': ['我会一点儿说法语。', '我会说法语一点儿。', '我会说一点儿法语。'], 'py': ['Wǒ huì yì diǎnr shuō Fǎ yǔ.', 'Wǒ huì shuō Fǎ yǔ yì diǎnr.', 'Wǒ huì shuō yì diǎnr Fǎ yǔ.'], 'a': 2}, py='Wǒ yì diǎnr huì shuō Fǎ yǔ.'),
        Q('Cette phrase est-elle correcte ?', ['Correcte', 'Fautive'], 0, '可以 + verbe : « nous pouvons parler chinois et anglais ». 和 relie les deux langues.', 'Regardez 可以 et 和.', hz='我们可以说中文和英语。', py='Wǒ men kě yǐ shuō Zhōng wén hé Yīng yǔ.'),
    ]}

RELIER2 = {
    'id': 'p2-relier', 'type': 'relier', 'nom': 'Caractère, pinyin, sens : 教 / 叫', 'court_nom': 'caractère, pinyin, sens',
    'sous': 'Caractère, pinyin, sens', 'comp': 'Compréhension écrite', 'comp_aff': 'Lexique et tons', 'min': 3,
    'obj': 'reconnaître les mots des profils et ne pas confondre les caractères proches.',
    'revoir': '教 et 叫',
    'consigne': ['Chaque mot a <b>trois faces</b> : son caractère, sa prononciation (pinyin) et son sens. Ici, elles sont mélangées dans trois colonnes.',
                 'Pour relier, touchez un caractère, puis son pinyin : <b>un trait</b> les relie. Touchez ensuite ce pinyin, puis le sens qui va avec.',
                 'Attention aux tons : 教 et 叫 se ressemblent à l’oreille, mais pas leur ton. Touchez un caractère pour l’entendre.',
                 'Pour défaire un trait, touchez de nouveau ses deux bouts. Quand chaque caractère est relié jusqu’au sens, touchez <b>Vérifier</b>.'],
    'groupes': [
        [{'hz': '教', 'py': 'jiāo', 'fr': 'enseigner, apprendre à quelqu’un'}, {'hz': '叫', 'py': 'jiào', 'fr': 's’appeler'},
         {'hz': '语伴', 'py': 'yǔ bàn', 'fr': 'partenaire d’échange de langue'}, {'hz': '闺蜜', 'py': 'guī mì', 'fr': 'meilleure amie (oral)'},
         {'hz': '公司', 'py': 'gōng sī', 'fr': 'entreprise'}],
        [{'hz': '男孩儿', 'py': 'nán háir', 'fr': 'garçon'}, {'hz': '女孩儿', 'py': 'nǚ háir', 'fr': 'fille'},
         {'hz': '明年', 'py': 'míng nián', 'fr': 'l’an prochain'}, {'hz': '英语', 'py': 'Yīng yǔ', 'fr': 'l’anglais'},
         {'hz': '大学', 'py': 'dà xué', 'fr': 'université'}],
    ],
    'indice': 'Les traits en pointillés rouges sont à revoir. Touchez le caractère pour l’entendre, et regardez le ton : jiāo (1er ton) ou jiào (4e ton) ?',
    'bravo': '教 jiāo (enseigner) a la clé 攵, la main qui frappe : l’ancien maître tenait une baguette. 叫 jiào (appeler) a la clé 口, la bouche.'}

def E2(hz, py, qui, why, hint=''):
    a = {'l': 0, 'z': 1, 'd': 2}[qui]
    return Q('Qui pourrait dire cette phrase ?', ['林小雨', '张凯', 'Les deux'], a, why, hint or 'Relisez les deux profils.', hz=hz, py=py, cache=1, zh=True)

ECOUTE2 = {
    'id': 'p2-ecoute', 'type': 'choisir', 'nom': 'Écouter, puis choisir le profil', 'court_nom': 'écouter, puis choisir',
    'sous': 'Écouter et choisir', 'comp': 'Compréhension orale', 'min': 3,
    'obj': 'reconnaître à l’oreille des phrases de présentation.',
    'consigne': ['Touchez le haut-parleur : vous entendez une phrase, <b>sans la voir</b>. Réécoutez autant que vous voulez.',
                 'Qui pourrait la dire : Lin Xiaoyu, Zhang Kai, ou les deux ? Touchez votre réponse, puis <b>Vérifier</b>.',
                 'La phrase s’affiche avec la correction.'],
    'items': [
        E2('我是在大学学的法语。', 'Wǒ shì zài dà xué xué de Fǎ yǔ.', 'l', 'Xiaoyu a appris le français à l’université. Zhang Kai ne parle pas français.'),
        E2('我是北京人。', 'Wǒ shì Běi jīng rén.', 'z', 'Zhang Kai est un 北京男孩儿, un garçon de Pékin.'),
        E2('我想认识法国朋友。', 'Wǒ xiǎng rèn shi Fǎ guó péng you.', 'd', 'Tous deux cherchent un ami français : 想找一个法国朋友, 想认识法国朋友.'),
        E2('我明年想去法国。', 'Wǒ míng nián xiǎng qù Fǎ guó.', 'l', 'Xiaoyu veut aller voir son amie en France l’an prochain (明年).'),
        E2('我是去年来成都的。', 'Wǒ shì qù nián lái Chéng dū de.', 'z', 'Zhang Kai : 是去年来成都的. Xiaoyu, elle, est de Chengdu.'),
        E2('我在成都工作。', 'Wǒ zài Chéng dū gōng zuò.', 'd', 'Tous deux travaillent à Chengdu : elle dans une entreprise, lui depuis l’an dernier.'),
        E2('我是成都人。', 'Wǒ shì Chéng dū rén.', 'l', 'Xiaoyu est une 成都女孩儿, une fille de Chengdu.'),
        E2('我在上海工作过。', 'Wǒ zài Shàng hǎi gōng zuò guo.', 'z', 'Zhang Kai a travaillé deux ans à Shanghai. 过 : on l’a déjà fait.'),
        E2('我不会说法语。', 'Wǒ bú huì shuō Fǎ yǔ.', 'z', 'Zhang Kai : 我不会说法语. 不 se dit bú devant 会.'),
        E2('我可以教你中文。', 'Wǒ kě yǐ jiāo nǐ Zhōng wén.', 'l', 'C’est Xiaoyu qui le propose : 我可以教你中文.'),
        E2('我们可以说英语。', 'Wǒ men kě yǐ shuō Yīng yǔ.', 'z', 'Zhang Kai propose de parler chinois et anglais.'),
        E2('我在北京上的大学。', 'Wǒ zài Běi jīng shàng de dà xué.', 'z', 'Zhang Kai a fait ses études à Pékin : 我先在北京上大学. 上的大学 : le 的 de 是…的, avant l’objet.'),
        E2('我的闺蜜在法国。', 'Wǒ de guī mì zài Fǎ guó.', 'l', 'Xiaoyu : 我的闺蜜在法国, sa meilleure amie est en France.'),
        E2('我们可以一起去吃好吃的。', 'Wǒ men kě yǐ yì qǐ qù chī hǎo chī de.', 'l', 'C’est Xiaoyu qui propose de sortir manger.'),
    ]}

# L’atelier « présenter quelqu’un d’autre » attend la décision d’Ophélie
# (fiche à créer ou atelier de communication sans fiche).
P2_ATELIER = None

P2 = {
    'id': 'p2', 'titre': 'Profils sur une appli d’échange', 'meta': 'Écrit · ≈ 27 min',
    'desc': 'Sophie cherche un partenaire d’échange et hésite entre deux profils.',
    'fin': 'Vous savez lire une présentation écrite et dire d’où vient quelqu’un, ce qu’il fait, ce qu’il cherche.',
    'doc': {'nature': 'ecrit', 'perso': [LIN, ZHANG], 'lignes': D2, 'blocs': BLOCS2},
    'ouvre': {'mots': ['姓名', '名', '男孩儿', '女孩儿', '闺蜜', '语伴', '教', '公司'],
              'mots_aff': [{'hz': '姓名', 'fr': 'nom et prénom'}, {'hz': '女孩儿', 'fr': 'fille'}, {'hz': '男孩儿', 'fr': 'garçon'}, {'hz': '闺蜜', 'fr': 'meilleure amie · oral'}],
              'chars': ['名'], 'gram': ['g301'], 'gram_aff': [{'nom': '是…的', 'fr': 'préciser où, quand'}]},
    'acts': [INTRO2, GLOB2, FICHE2, VF2, REP2, CHASSE2, RELIER2, ECOUTE2]}

# =====================================================================
# Partie 3 — En route (audio, 2 voix : Sophie, le chauffeur)
# =====================================================================
D3 = [
    L('d', '去哪儿？', 'Qù nǎr?', 'Vous allez où ?'),
    L('s', '四川大学，谢谢。', 'Sì chuān Dà xué, xiè xie.', 'À l’université du Sichuan, merci.'),
    L('d', '好。欸，你哪儿的？美国的？', 'Hǎo. Éi, nǐ nǎr de? Měi guó de?', 'D’accord. Dites, tu es d’où ? D’Amérique ?'),
    L('s', '不是，我是法国人。', 'Bú shì, wǒ shì Fǎ guó rén.', 'Non, je suis française.'),
    L('d', '法国啊！我女儿就在法国。你什么时候来的？', 'Fǎ guó a! Wǒ nǚ ér jiù zài Fǎ guó. Nǐ shén me shí hou lái de?',
      'La France ! Ma fille est justement en France. Tu es arrivée quand ?'),
    L('s', '上个星期来的。您女儿在法国做什么？', 'Shàng ge xīng qī lái de. Nín nǚ ér zài Fǎ guó zuò shén me?',
      'La semaine dernière. Que fait votre fille en France ?'),
    L('d', '在大学学习呢，学法语。哎，你一个人来的？', 'Zài dà xué xué xí ne, xué Fǎ yǔ. Āi, nǐ yí ge rén lái de?',
      'Elle fait ses études à l’université, elle étudie le français. Et toi, tu es venue seule ?'),
    L('s', '对，一个人来的。', 'Duì, yí ge rén lái de.', 'Oui, seule.'),
    L('d', '你多大了？结婚了吗？', 'Nǐ duō dà le? Jié hūn le ma?', 'Tu as quel âge ? Tu es mariée ?'),
    L('s', '二十六。还没结婚呢。', 'Èr shí liù. Hái méi jié hūn ne.', 'Vingt-six ans. Pas encore mariée.'),
    L('d', '有男朋友吗？', 'Yǒu nán péng you ma?', 'Tu as un copain ?'),
    L('s', '哈哈，师傅，您问得真多！', 'Hā ha, shī fu, nín wèn de zhēn duō!', 'Ha ha, vous posez beaucoup de questions, monsieur !'),
    L('d', '没事儿，拉拉家常嘛！你在法国做什么工作？一个月挣多少？', 'Méi shìr, lā la jiā cháng ma! Nǐ zài Fǎ guó zuò shén me gōng zuò? Yí ge yuè zhèng duō shao?',
      'Ce n’est rien, on bavarde ! Tu fais quoi comme travail en France ? Tu gagnes combien par mois ?'),
    L('s', '我是老师。挣得不多。您呢？', 'Wǒ shì lǎo shī. Zhèng de bù duō. Nín ne?', 'Je suis professeure. Je ne gagne pas beaucoup. Et vous ?'),
    L('d', '我啊，开出租车，一个月挣七八千吧。不多，不多。', 'Wǒ a, kāi chū zū chē, yí ge yuè zhèng qī bā qiān ba. Bù duō, bù duō.',
      'Moi ? Je conduis un taxi, je gagne dans les sept ou huit mille par mois. Pas beaucoup, pas beaucoup.'),
    L('d', '好，四川大学到了。你中文说得很好！', 'Hǎo, Sì chuān Dà xué dào le. Nǐ Zhōng wén shuō de hěn hǎo!',
      'Bon, nous voilà à l’université du Sichuan. Tu parles très bien chinois !'),
    L('s', '哪里哪里！谢谢师傅，再见！', 'Nǎ li nǎ li! Xiè xie shī fu, zài jiàn!', 'Oh, pas tant que ça ! Merci, monsieur, au revoir !'),
]

INTRO3 = {'id': 'p3-intro', 'type': 'intro', 'nom': 'Avant d’écouter : le document', 'sous': 'Introduction',
          'comp': 'Compréhension orale', 'min': 0.5,
          'entendre': 'Un enregistrement d’environ {duree} : Sophie fait un trajet dans Chengdu et parle avec quelqu’un qu’elle ne connaît pas.',
          'sert': 'Répondre aux questions d’un inconnu, ou les esquiver avec le sourire, et renvoyer la question.',
          'questions': ['Où sont-ils, et qui parle avec Sophie ?', 'Que cherche son interlocuteur ?', 'Pourquoi la France l’intéresse-t-elle ?',
                        'Au fil du trajet, sur quoi portent ses questions ?', 'Comment se termine le trajet ?']}

GLOB3 = {
    'id': 'p3-glob', 'type': 'qcm', 'globale': 1, 'ecoute': 1, 'nom': 'Comprendre la situation', 'court_nom': 'comprendre la situation',
    'sous': 'Compréhension globale', 'comp': 'Compréhension orale', 'min': 3,
    'obj': 'comprendre la situation : où, qui, de quoi on parle.',
    'consigne': GLOB1['consigne'],
    'items': [
        Q('Où sont-ils, et qui parle avec Sophie ?',
          ['Elle est dans le bus et discute avec un autre passager.', 'Elle est en taxi et discute avec le chauffeur.', 'Elle est dans le train et discute avec son voisin de siège.'], 1,
          'Dès le début, il demande 去哪儿？ (« où allez-vous ? ») et Sophie donne une adresse. Elle l’appelle 师傅, comme on appelle un chauffeur, et à la fin il annonce 四川大学到了 : « nous voilà à l’université du Sichuan ».',
          'Réécoutez le tout début ({1-2}) : que demande la deuxième voix en premier ? Puis la fin, à partir de {16}.', cles=['taxi', 'chauffeur', '司机', '出租车']),
        Q('Que cherche le chauffeur ?',
          ['Il veut savoir si elle connaît le chemin jusqu’à l’université.', 'Il veut lui proposer ses services pour d’autres trajets.', 'Il fait la conversation pour passer le temps du trajet.'], 2,
          'Il le dit lui-même quand Sophie lui fait remarquer qu’il pose beaucoup de questions : 没事儿，拉拉家常嘛！ (« ce n’est rien, on bavarde ! »). 拉家常, c’est parler de tout et de rien : la famille, le travail, la vie de tous les jours.',
          'Réécoutez à partir de {12} : Sophie lui fait une remarque en riant, et il lui répond.'),
        Q('Pourquoi la France l’intéresse-t-elle ?',
          ['Il y a travaillé quand il était jeune.', 'Sa fille fait ses études là-bas.', 'Son fils veut y partir l’an prochain.'], 1,
          '我女儿就在法国 : « ma fille est justement en France ». Un peu plus loin, il précise qu’elle étudie le français à l’université (在大学学习呢，学法语).',
          'Réécoutez de {5} à {7} : il parle d’un membre de sa famille.'),
        Q('Au fil du trajet, ses questions portent de plus en plus sur…',
          ['La France : les villes, la cuisine, le coût de la vie.', 'La vie privée de Sophie : son âge, si elle est mariée, son salaire.', 'Les projets de Sophie : ses études, la durée de son séjour, ses voyages.'], 1,
          'Il enchaîne 你多大了？ (« quel âge as-tu ? »), 结婚了吗？ (« es-tu mariée ? »), 有男朋友吗？ (« as-tu un copain ? »), puis 一个月挣多少？ (« combien gagnes-tu par mois ? »). En Chine, ces questions sont fréquentes, même entre inconnus, surtout de la part des plus âgés : elles passent pour de l’intérêt, pas pour de l’indiscrétion.',
          'Réécoutez de {9} à {13} et notez de quoi parle chacune de ses questions.'),
        Q('Comment se termine le trajet ?',
          ['Il s’excuse d’avoir posé trop de questions, elle lui répond que ce n’est pas grave.', 'Il lui laisse son numéro pour sa fille, elle promet de l’appeler bientôt.', 'Il lui fait un compliment sur son chinois, elle répond modestement et le remercie.'], 2,
          'Il lui dit 你中文说得很好！ (« tu parles très bien chinois ! ») et Sophie répond 哪里哪里 : la façon modeste de recevoir un compliment, un peu comme « oh, pas tant que ça ». Puis 谢谢师傅，再见！',
          'Réécoutez la fin, à partir de {16}.'),
    ]}

FICHE3 = {
    'id': 'p3-fiche', 'type': 'fiche', 'nom': 'Fiche à compléter : ce que chacun apprend sur l’autre', 'court_nom': 'la fiche à compléter',
    'sous': 'Compréhension détaillée', 'comp': 'Compréhension orale', 'min': 5,
    'obj': 'repérer les informations précises que chacun donne sur lui.',
    'consigne': ['Pendant le trajet, Sophie et le chauffeur apprennent des choses l’un sur l’autre. Vous remplissez <b>deux fiches</b> : une sur Sophie, une sur le chauffeur.',
                 'Touchez une ligne vide : <b>trois réponses</b> s’ouvrent juste en dessous.',
                 'Réécoutez le passage qui en parle, puis touchez la bonne réponse. L’ordre est libre, et vous pouvez changer une réponse en touchant de nouveau la ligne.',
                 'Quand toutes les lignes sont remplies, touchez <b>Vérifier</b>.'],
    'court': FICHE1['court'],
    'cartes': [
        {'av': '苏', 'coul': '#3D7A69', 'titre': 'Ce que le chauffeur apprend sur Sophie', 'lignes': [
            {'lab': 'Nationalité', 'o': ['américaine', 'française', 'anglaise'], 'a': 1, 'why': '不是，我是法国人 : il l’avait crue américaine (美国的？), elle corrige ({3-4}).'},
            {'lab': 'Arrivée en Chine', 'o': ['la semaine dernière', 'le mois dernier', 'l’an dernier'], 'a': 0, 'why': '上个星期来的 : « la semaine dernière » ({6}).'},
            {'lab': 'Venue', 'o': ['avec une amie', 'avec sa famille', 'seule'], 'a': 2, 'why': '对，一个人来的 : « oui, seule » ({8}). 一 se dit yí devant 个.'},
            {'lab': 'Âge', 'o': ['16 ans', '26 ans', '36 ans'], 'a': 1, 'why': '二十六 : « vingt-six » ({10}). Elle répond court, sans 岁.'},
            {'lab': 'Mariée ?', 'o': ['pas encore', 'oui, depuis peu', 'elle ne répond pas'], 'a': 0, 'why': '还没结婚呢 : « pas encore mariée ». 还没…呢 : pas encore ({10}).'},
            {'lab': 'Métier', 'o': ['étudiante', 'professeure', 'traductrice'], 'a': 1, 'why': '我是老师 : « je suis professeure » ({14}).'},
        ]},
        {'av': '司', 'coul': '#A85A32', 'titre': 'Ce que Sophie apprend sur le chauffeur', 'lignes': [
            {'lab': 'Sa fille vit', 'o': ['à Pékin', 'en France', 'aux États-Unis'], 'a': 1, 'why': '我女儿就在法国 : « ma fille est justement en France » ({5}).'},
            {'lab': 'Sa fille fait', 'o': ['des études de français', 'des études de médecine', 'un stage en entreprise'], 'a': 0, 'why': '在大学学习呢，学法语 : elle étudie le français à l’université ({7}).'},
            {'lab': 'Son métier', 'o': ['chauffeur de bus', 'livreur', 'chauffeur de taxi'], 'a': 2, 'why': '开出租车 : « je conduis un taxi » ({15}).'},
            {'lab': 'Ce qu’il gagne', 'o': ['environ 7 000 à 8 000 par mois', 'exactement 7 800 par mois', 'environ 70 000 par an'], 'a': 0, 'why': '一个月挣七八千吧 : 七八千, « sept ou huit mille », et 吧 rend le chiffre approximatif ({15}).'},
            {'lab': 'Le chinois de Sophie', 'o': ['difficile à comprendre', 'très bon, d’après lui', 'il ne dit rien'], 'a': 1, 'why': '你中文说得很好！ : « tu parles très bien chinois ! » ({16}).'},
            {'lab': 'Il la dépose', 'o': ['à la gare', 'à son hôtel', 'à l’université du Sichuan'], 'a': 2, 'why': '四川大学到了 : « nous voilà à l’université du Sichuan » ({16}).'},
        ]},
    ],
    'bravo': 'Vous avez tout repéré : ce que chacun dit, et ce que Sophie garde pour elle.'}

VF3 = {
    'id': 'p3-vf', 'type': 'vf', 'ecoute': 1, 'nom': 'Vrai ou faux', 'court_nom': 'vrai ou faux',
    'sous': 'Compréhension fine', 'comp': 'Compréhension orale', 'min': 4,
    'obj': 'saisir ce que Sophie dit vraiment, et ce qu’elle évite de dire.',
    'consigne': VF1['consigne'],
    'items': [
        VF('Le chauffeur croit d’abord que Sophie est américaine.', True, '你哪儿的？美国的？ : « tu es d’où ? D’Amérique ? » ({3}).', 'Réécoutez {3}.'),
        VF('Sophie est arrivée en Chine il y a un mois.', False, '上个星期来的 : la semaine dernière ({6}).', 'Réécoutez le début de {6}.', corr=(['Elle est arrivée la semaine dernière.', 'Elle est arrivée il y a deux semaines.', 'Elle est arrivée le mois dernier.'], 0)),
        VF('La fille du chauffeur étudie le français en France.', True, '在大学学习呢，学法语 ({7}).', 'Réécoutez {7}.'),
        VF('Sophie est venue en Chine avec une amie.', False, '一个人来的 : elle est venue seule ({8}).', 'Réécoutez {8}.', corr=(['Elle est venue avec sa mère.', 'Elle est venue avec Marc.', 'Elle est venue seule.'], 2)),
        VF('Sophie a vingt-six ans.', True, '二十六 ({10}).', 'Réécoutez {10}.'),
        VF('Sophie est déjà mariée.', False, '还没结婚呢 : pas encore. 还没…呢 veut dire « pas encore » ({10}).', 'Réécoutez la fin de {10}.', corr=(['Elle s’est mariée l’an dernier.', 'Elle n’est pas encore mariée.', 'Elle est divorcée depuis un an.'], 1)),
        VF('Sophie trouve que le chauffeur pose beaucoup de questions.', True, '您问得真多！ : « vous posez vraiment beaucoup de questions ! » ({12}).', 'Réécoutez {12}.'),
        VF('Sophie dit au chauffeur combien elle gagne.', False, '挣得不多 : « je ne gagne pas beaucoup ». Elle ne donne pas de chiffre : elle esquive ({14}).', 'Réécoutez {14} : donne-t-elle un chiffre ?', corr=(['Elle dit seulement qu’elle gagne peu.', 'Elle dit qu’elle gagne cinq mille yuans.', 'Elle refuse de parler de son travail.'], 0)),
        VF('Sophie est professeure.', True, '我是老师 ({14}).', 'Réécoutez le début de {14}.'),
        VF('Le chauffeur gagne exactement huit mille yuans par mois.', False, '七八千吧 : « sept ou huit mille, à peu près ». 吧 montre qu’il donne un ordre de grandeur ({15}).', 'Réécoutez {15} : combien de chiffres entendez-vous ?', corr=(['Il gagne huit mille yuans par an.', 'Il gagne plus de dix mille yuans.', 'Il gagne sept ou huit mille yuans.'], 2)),
        VF('Le chauffeur trouve qu’il gagne beaucoup.', False, '不多，不多 : « pas beaucoup, pas beaucoup » ({15}).', 'Réécoutez la fin de {15}.', corr=(['Il dit qu’il gagne trop pour un chauffeur.', 'Il trouve qu’il ne gagne pas beaucoup.', 'Il ne veut pas parler de son salaire.'], 1)),
        VF('Le chauffeur trouve que Sophie parle bien chinois.', True, '你中文说得很好！ ({16}).', 'Réécoutez {16}.'),
    ]}

SUR_P3 = [{'k': 'rep', 'lab': 'Répond', 'coul': '#F6D77A'}, {'k': 'esq', 'lab': 'Esquive', 'coul': '#A9C7E8'},
          {'k': 'ren', 'lab': 'Renvoie', 'coul': '#EBA5B8'}]

REP3 = {
    'id': 'p3-rep', 'type': 'reperer', 'nom': 'Répondre, esquiver, renvoyer la question', 'court_nom': 'répondre, esquiver, renvoyer',
    'sous': 'Repérer', 'comp': 'Interaction', 'comp_aff': 'Façons de communiquer', 'min': 4,
    'obj': 'voir comment Sophie répond, esquive ou renvoie la question.',
    'consigne': ['Vous avez compris la conversation : le texte s’affiche maintenant. Regardez seulement les répliques de <b>Sophie</b>, dans les cadres verts.',
                 'Pour chaque morceau souligné, demandez-vous ce que fait Sophie : elle <b>répond</b> à la question, elle <b>esquive</b> (elle ne répond pas vraiment), ou elle <b>renvoie</b> la question au chauffeur.',
                 'Touchez d’abord un surligneur en bas de l’écran, puis le morceau qui correspond. Une réplique peut contenir deux gestes : surlignez chaque morceau à part.',
                 'Exemple déjà fait : « 不是，我是法国人。 » est surligné en jaune : Sophie répond.'],
    'surligneurs': SUR_P3,
    'lignes': [{'n': 1}, {'n': 2}, {'n': 3},
               {'n': 4, 'segs': [S_('不是，我是法国人。', 'rep', True)]},
               {'n': 5},
               {'n': 6, 'segs': [S_('上个星期来的。', 'rep'), S_('您女儿在法国做什么？', 'ren')]},
               {'n': 7},
               {'n': 8, 'segs': [S_('对，一个人来的。', 'rep')]},
               {'n': 9},
               {'n': 10, 'segs': [S_('二十六。', 'rep'), S_('还没结婚呢。', 'rep')]},
               {'n': 11},
               {'n': 12, 'segs': [S_('哈哈，师傅，您问得真多！', 'esq')]},
               {'n': 13},
               {'n': 14, 'segs': [S_('我是老师。', 'rep'), S_('挣得不多。', 'esq'), S_('您呢？', 'ren')]},
               {'n': 15}, {'n': 16}, {'n': 17}],
    'corrige': ['Répond : 我是法国人, 上个星期来的, 一个人来的, 二十六, 还没结婚呢, 我是老师. Des réponses courtes, sans répéter la question.',
                'Esquive : 您问得真多！ (en riant, au lieu de dire si elle a un copain) et 挣得不多 (sans donner de chiffre).',
                'Renvoie : 您女儿在法国做什么？ et 您呢？ : elle relance la conversation vers lui.'],
    'note': 'En Chine, l’âge, le mariage ou le salaire se demandent souvent, même entre inconnus. On n’est pas obligé de répondre : une esquive aimable, avec un sourire, est tout à fait acceptée.'}

def SIT(q, o, a, why, hint=''):
    return Q(q, o, a, why, hint or 'Pensez à ce que fait Sophie dans le taxi.', zh=True)

ATELIER3 = {
    'id': 'p3-atelier', 'type': 'choisir', 'nom': 'Atelier : la bonne réplique selon la situation', 'court_nom': 'la bonne réplique',
    'sous': 'Atelier', 'comp': 'Interaction', 'comp_aff': 'Communication', 'min': 3,
    'obj': 'choisir la réplique qui convient, et connaître l’équivalent neutre des formes orales.',
    'consigne': ['Lisez la situation, puis choisissez <b>la réplique qui convient le mieux</b>. Touchez le haut-parleur pour entendre.',
                 'Touchez <b>Vérifier</b>. L’explication dit pourquoi les autres répliques vont moins bien.'],
    'items': [
        SIT('Le chauffeur vous demande combien vous gagnez. Vous ne voulez pas dire de chiffre, mais vous restez aimable.', ['我不告诉你！', '挣得不多。', '关你什么事？'], 1,
            '挣得不多 : on répond sans répondre, comme Sophie. 我不告诉你 sonne sec avec un inconnu ; 关你什么事？ (« ça te regarde ? ») est franchement impoli.'),
        SIT('Un inconnu vous demande 你哪儿的？. Que veut-il savoir ?', ['d’où vous venez', 'où vous allez', 'où vous habitez'], 0,
            '你哪儿的？, c’est « t’es d’où ? », à l’oral. On répond par sa ville ou son pays : 里昂的, 法国的.'),
        SIT('Quel est l’équivalent neutre de 你哪儿的？ ?', ['你去哪儿？', '你在哪儿？', '你是哪里人？'], 2,
            '你是哪里人？ : « de quelle région êtes-vous ? ». 你在哪儿 demande où l’on est en ce moment, 你去哪儿 où l’on va.'),
        SIT('Le chauffeur vous dit 你中文说得很好！. Vous répondez modestement :', ['哪里哪里！', '对，很好！', '没关系！'], 0,
            '哪里哪里 : la façon modeste de recevoir un compliment. 对，很好 paraîtrait prétentieux ; 没关系 répond à une excuse.'),
        SIT('On vous demande 结婚了吗？. Vous n’êtes pas mariée, pour l’instant.', ['不结婚。', '还没呢。', '没有结婚了。'], 1,
            '还没呢 : « pas encore ». 不结婚 voudrait dire « je ne me marie pas », et 没有结婚了 mélange deux structures.'),
        SIT('Vous montez dans un taxi. Comment appeler le chauffeur poliment ?', ['老师！', '先生！', '师傅！'], 2,
            '师傅 : pour interpeller un chauffeur, un artisan, un réparateur. 先生 est possible, mais plus distant ; 老师 est pour un enseignant.'),
        SIT('Vous avez répondu au chauffeur. Vous voulez lui renvoyer la question.', ['您呢？', '您好吗？', '您是谁？'], 0,
            '您呢？ : « et vous ? ». C’est ce que fait Sophie. 您好吗 demande comment il va ; 您是谁 demande qui il est.'),
        SIT('On vous demande 你多大了？. Vous voulez esquiver en riant.', ['我不知道。', '没关系。', '你猜！'], 2,
            '你猜！ : « devinez ! », avec un sourire. 我不知道 (« je ne sais pas ») serait étrange pour son âge.'),
        SIT('Le chauffeur demande 去哪儿？. Vous répondez :', ['四川大学，谢谢。', '我去了四川大学。', '我是四川大学的。'], 0,
            'On donne l’adresse, tout court : 四川大学，谢谢。 去了 dirait qu’on y est déjà allé ; 我是四川大学的, « je suis de l’université du Sichuan ».'),
        SIT('Le chauffeur dit 拉拉家常嘛！. Qu’entend-il par là ?', ['on bavarde, c’est tout', 'parlez de votre famille', 'c’est la coutume en famille'], 0,
            '拉家常 : parler de tout et de rien, de la vie de tous les jours. Il veut dire que ses questions ne sont pas indiscrètes.'),
        SIT('Un chauffeur âgé vous demande votre salaire. En Chine, c’est surtout…', ['une marque d’intérêt, assez courante', 'une façon de demander un pourboire', 'le signe qu’il vous trouve impolie'], 0,
            'Ces questions (âge, mariage, salaire) sont fréquentes, surtout chez les plus âgés : elles montrent de l’intérêt. On peut répondre, ou esquiver aimablement.'),
        SIT('On vous demande 有男朋友吗？. Vous esquivez en riant.', ['没有朋友。', '哈哈，保密！', '我有朋友。'], 1,
            '保密 bǎo mì : « c’est un secret ! ». 没有朋友 voudrait dire « je n’ai pas d’amis », et 我有朋友 « j’ai des amis ».'),
    ]}

RELIER3 = {
    'id': 'p3-relier', 'type': 'relier', 'nom': 'Caractère, pinyin, sens : 挣 / 正 / 争', 'court_nom': 'caractère, pinyin, sens',
    'sous': 'Caractère, pinyin, sens', 'comp': 'Compréhension écrite', 'comp_aff': 'Lexique et tons', 'min': 3,
    'obj': 'reconnaître les mots de la partie et ne pas confondre les caractères proches.',
    'revoir': '挣 et 争',
    'consigne': ['Chaque mot a <b>trois faces</b> : son caractère, sa prononciation (pinyin) et son sens. Ici, elles sont mélangées dans trois colonnes.',
                 'Pour relier, touchez un caractère, puis son pinyin : <b>un trait</b> les relie. Touchez ensuite ce pinyin, puis le sens qui va avec.',
                 'Attention aux tons : 挣 et 争 se ressemblent, mais pas leur ton. Touchez un mot pour l’entendre.',
                 'Pour défaire un trait, touchez de nouveau ses deux bouts. Quand chaque caractère est relié jusqu’au sens, touchez <b>Vérifier</b>.'],
    'groupes': [
        [{'hz': '挣', 'py': 'zhèng', 'fr': 'gagner (de l’argent)'}, {'hz': '正', 'py': 'zhèng', 'fr': 'droit, correct'},
         {'hz': '争', 'py': 'zhēng', 'fr': 'se disputer'}, {'hz': '师傅', 'py': 'shī fu', 'fr': '« maître » : pour appeler un chauffeur'},
         {'hz': '女儿', 'py': 'nǚ ér', 'fr': 'fille (son enfant)'}],
        [{'hz': '拉家常', 'py': 'lā jiā cháng', 'fr': 'bavarder de tout et de rien'}, {'hz': '结婚', 'py': 'jié hūn', 'fr': 'se marier'},
         {'hz': '出租车', 'py': 'chū zū chē', 'fr': 'taxi'}, {'hz': '男朋友', 'py': 'nán péng you', 'fr': 'petit ami'},
         {'hz': '工作', 'py': 'gōng zuò', 'fr': 'travail ; travailler'}],
    ],
    'indice': 'Les traits en pointillés rouges sont à revoir. Touchez le caractère pour l’entendre, et regardez le ton : zhèng (4e ton) ou zhēng (1er ton) ?',
    'bravo': '挣 zhèng (gagner) et 争 zhēng (se disputer) ont le même élément 争, qui donne le son ; la clé 扌 (la main) indique une action : gagner sa vie de ses mains.'}

DICTEE3 = dict(DICTEE1, id='p3-dictee', obj='écrire de mémoire les mots du trajet en taxi.', revoir='挣 et 师傅', items=[
    {'hz': '师傅', 'py': 'shī fu', 'fr': 'maître (pour un chauffeur)', 'why': '师 shī, le maître, et 傅 fu, au ton neutre ; 傅 a la clé 亻 de la personne.'},
    {'hz': '挣', 'py': 'zhèng', 'fr': 'gagner (de l’argent)', 'why': '挣 a la clé 扌 de la main, à gauche de 争.'},
    {'hz': '结婚', 'py': 'jié hūn', 'fr': 'se marier', 'why': '结 jié, nouer, et 婚 hūn, le mariage, avec la clé 女.'},
    {'hz': '出租车', 'py': 'chū zū chē', 'fr': 'taxi', 'why': '出租 chū zū, louer, et 车 chē, le véhicule.'},
    {'hz': '女儿', 'py': 'nǚ ér', 'fr': 'fille (son enfant)', 'why': '女 nǚ, la femme, et 儿 ér, l’enfant.'},
    {'hz': '男朋友', 'py': 'nán péng you', 'fr': 'petit ami', 'why': '男 nán, homme, et 朋友 péng you, ami.'},
    {'hz': '一个人', 'py': 'yí ge rén', 'fr': 'seul, seule', 'why': '一 se dit yí devant 个, au 4e ton.'},
    {'hz': '工作', 'py': 'gōng zuò', 'fr': 'travail', 'why': '工 gōng, le travail, et 作 zuò, faire, avec la clé 亻.'},
    {'hz': '大学', 'py': 'dà xué', 'fr': 'université', 'why': '大 dà, grand, et 学 xué, étudier.'},
    {'hz': '上个星期', 'py': 'shàng ge xīng qī', 'fr': 'la semaine dernière', 'why': '星 xīng (1er ton) dans 星期 : pas 姓 xìng.'},
    {'hz': '老师', 'py': 'lǎo shī', 'fr': 'professeur', 'why': '师 shī, le même caractère que dans 师傅.'},
    {'hz': '多少', 'py': 'duō shao', 'fr': 'combien', 'why': '多 duō, beaucoup, et 少 shao, peu, au ton neutre.'},
])

def ET(fr, toks, extra, why, hint, alt=None):
    d = {'fr': fr, 'toks': toks, 'extra': extra, 'why': why, 'hint': hint}
    if alt:
        d['alt'] = alt
    return d

TRAD3 = {
    'id': 'p3-trad', 'type': 'ordre', 'nom': 'Traduire en chinois, avec des étiquettes', 'court_nom': 'traduire en chinois',
    'sous': 'Retenir', 'comp': 'Production écrite', 'comp_aff': 'Traduire', 'min': 3,
    'obj': 'redire en chinois les phrases du trajet.',
    'consigne': ORDRE1['consigne'],
    'exemple': '« Tu es venue seule ? » → <span class="zh">你 · 一个人 · 来 · 的</span>',
    'note': ORDRE1['note'].replace('不 se dit bú devant 是', '一 se dit yí devant 个'),
    'items': [
        ET('Je ne suis pas encore mariée.', [T('我', 'wǒ'), T('还', 'hái'), T('没', 'méi'), T('结婚', 'jié hūn'), T('呢', 'ne')],
           [T('不', 'bù'), T('了', 'le'), T('吗', 'ma')], '还没…呢 : « pas encore ». On nie avec 没, puisque le mariage n’a pas eu lieu.', '« Pas encore » : 还 + la négation + …呢.'),
        ET('Je ne gagne pas beaucoup.', [T('我', 'wǒ'), T('挣', 'zhèng'), T('得', 'de'), T('不', 'bù'), T('多', 'duō')],
           [T('很', 'hěn'), T('的', 'de'), T('没', 'méi')], 'Verbe + 得 + jugement : 挣得不多. 不 se place après 得, devant 多.', 'Le jugement vient après 得.'),
        ET('Vous posez vraiment beaucoup de questions !', [T('您', 'nín'), T('问', 'wèn'), T('得', 'de'), T('真', 'zhēn'), T('多', 'duō')],
           [T('的', 'de'), T('了', 'le'), T('吗', 'ma')], '问得真多 : verbe + 得 + 真 + 多. 您, la forme polie de 你.', 'Comme 挣得不多.'),
        ET('Que fait votre fille en France ?', [T('您', 'nín'), T('女儿', 'nǚ ér'), T('在', 'zài'), T('法国', 'Fǎ guó'), T('做', 'zuò'), T('什么', 'shén me')],
           [T('吗', 'ma'), T('的', 'de'), T('去', 'qù')], 'Le lieu (在法国) vient avant le verbe. Pas de 吗 : 什么 pose déjà la question.', 'Le lieu se place devant le verbe.'),
        ET('Tu es d’où ?', [T('你', 'nǐ'), T('哪儿', 'nǎr'), T('的', 'de')],
           [T('是', 'shì'), T('吗', 'ma'), T('在', 'zài')], '你哪儿的？ : la forme orale du chauffeur. 你是哪儿的 est juste aussi.', 'Trois étiquettes suffisent, à l’oral.', alt=['你是哪儿的']),
        ET('Tu parles très bien chinois !', [T('你', 'nǐ'), T('中文', 'Zhōng wén'), T('说', 'shuō'), T('得', 'de'), T('很', 'hěn'), T('好', 'hǎo')],
           [T('的', 'de'), T('是', 'shì'), T('了', 'le')], '中文 se met en tête, puis 说得很好 : verbe + 得 + jugement.', 'On commence par la langue, puis le verbe.'),
        ET('Tu as quel âge ?', [T('你', 'nǐ'), T('多', 'duō'), T('大', 'dà'), T('了', 'le')],
           [T('吗', 'ma'), T('岁', 'suì'), T('是', 'shì')], '你多大了？ : la question courante entre adultes. Pas de 吗 : 多大 pose la question.', '« Combien grand » : 多 + 大.'),
        ET('Ma fille est justement en France.', [T('我', 'wǒ'), T('女儿', 'nǚ ér'), T('就', 'jiù'), T('在', 'zài'), T('法国', 'Fǎ guó')],
           [T('是', 'shì'), T('的', 'de'), T('了', 'le')], '就 : « justement », devant le verbe 在. À l’oral, 我女儿 sans 的.', '就 se place devant 在.'),
        ET('Je suis venue la semaine dernière.', [T('我', 'wǒ'), T('是', 'shì'), T('上个星期', 'shàng ge xīng qī'), T('来', 'lái'), T('的', 'de')],
           [T('了', 'le'), T('在', 'zài'), T('去', 'qù')], '是 + 上个星期 + 来 + 的 : on précise quand. À l’oral, 是 peut tomber.', 'La précision vient entre 是 et le verbe.', alt=['我上个星期来的']),
        ET('Je conduis un taxi.', [T('我', 'wǒ'), T('开', 'kāi'), T('出租车', 'chū zū chē')],
           [T('坐', 'zuò'), T('是', 'shì'), T('的', 'de')], '开 : conduire. 坐出租车 voudrait dire « prendre le taxi », comme passager.', 'Le chauffeur conduit, il ne s’assoit pas à l’arrière.'),
        ET('Tu gagnes combien par mois ?', [T('你', 'nǐ'), T('一个月', 'yí ge yuè'), T('挣', 'zhèng'), T('多少', 'duō shao')],
           [T('几', 'jǐ'), T('的', 'de'), T('吗', 'ma')], '一个月 (par mois) se place devant le verbe ; 多少 pour une somme, 几 pour un petit nombre.', 'La durée « par mois » vient avant 挣.'),
        ET('Tu es venue seule ?', [T('你', 'nǐ'), T('一个人', 'yí ge rén'), T('来', 'lái'), T('的', 'de')],
           [T('了', 'le'), T('吗', 'ma'), T('在', 'zài')], '一个人 (comment) + 来 + 的 : on précise comment elle est venue, 是 est tombé.', 'Une question en 是…的, sans 是.', alt=['你是一个人来的']),
    ]}

def TR(hz, py, o, a, why):
    return Q('Que veut dire cette phrase ?', o, a, why, 'Regardez chaque mot, puis relisez la phrase en entier.', hz=hz, py=py)

TRADFR3 = {
    'id': 'p3-tradfr', 'type': 'choisir', 'nom': 'Traduire en français', 'court_nom': 'traduire en français',
    'sous': 'Comprendre', 'comp': 'Compréhension écrite', 'comp_aff': 'Traduire', 'min': 2,
    'obj': 'rendre en bon français le sens exact des phrases du trajet.',
    'consigne': ['Lisez la phrase chinoise (touchez le haut-parleur pour l’entendre).',
                 'Choisissez la traduction <b>la plus juste</b> : attention aux petits mots (还没, 吧, 就…) qui changent le sens.',
                 'Touchez <b>Vérifier</b>.'],
    'items': [
        TR('我还没结婚呢。', 'Wǒ hái méi jié hūn ne.', ['Je ne me suis jamais mariée.', 'Je ne suis pas encore mariée.', 'Je ne veux pas me marier.'], 1, '还没…呢 : « pas encore ». Rien ne dit « jamais » ni « je ne veux pas ».'),
        TR('挣得不多。', 'Zhèng de bù duō.', ['Je ne gagne pas beaucoup.', 'Je ne travaille pas beaucoup.', 'Je ne dépense pas beaucoup.'], 0, '挣 : gagner de l’argent. 不多 : pas beaucoup.'),
        TR('您问得真多！', 'Nín wèn de zhēn duō!', ['Vous répondez vraiment à tout !', 'Vous parlez vraiment beaucoup !', 'Vous posez vraiment beaucoup de questions !'], 2, '问 : demander, poser une question. 真多 : vraiment beaucoup.'),
        TR('一个月挣七八千吧。', 'Yí ge yuè zhèng qī bā qiān ba.', ['Je gagne sept mille huit cents par mois.', 'Je gagne dans les sept ou huit mille par mois.', 'Je gagne au moins huit mille par mois.'], 1, '七八千 : sept ou huit mille ; 吧 rend le chiffre approximatif. Sept mille huit cents se dirait 七千八.'),
        TR('我女儿就在法国。', 'Wǒ nǚ ér jiù zài Fǎ guó.', ['Ma fille est justement en France.', 'Ma fille vient d’aller en France.', 'Ma fille va bientôt en France.'], 0, '就 : « justement », pour souligner la coïncidence. Rien ne dit qu’elle vient de partir.'),
        TR('拉拉家常嘛！', 'Lā la jiā cháng ma!', ['Parlez-moi de votre famille !', 'On bavarde, c’est tout !', 'C’est une tradition familiale !'], 1, '拉家常 : bavarder de tout et de rien. 嘛 : « voyons, c’est évident ».'),
        TR('你一个人来的？', 'Nǐ yí ge rén lái de?', ['Tu es la seule à venir ?', 'Tu viens d’arriver ?', 'Tu es venue seule ?'], 2, '一个人 : seul ; …来的 : une question sur la façon de venir.'),
        TR('哪里哪里！', 'Nǎ li nǎ li!', ['Oh, pas tant que ça !', 'Où ça, où ça ?', 'Nulle part, nulle part !'], 0, 'Après un compliment, 哪里哪里 ne demande pas « où » : c’est une réponse modeste.'),
        TR('在大学学习呢，学法语。', 'Zài dà xué xué xí ne, xué Fǎ yǔ.', ['Elle enseigne le français à l’université.', 'Elle veut étudier le français à l’université.', 'Elle est à l’université, elle étudie le français.'], 2, '学习 : étudier. 呢 dit que c’est en cours. Enseigner se dirait 教.'),
        TR('四川大学到了。', 'Sì chuān Dà xué dào le.', ['Allons à l’université du Sichuan.', 'Nous voilà à l’université du Sichuan.', 'L’université du Sichuan est loin.'], 1, '到了 : « on est arrivé ».'),
        TR('你哪儿的？美国的？', 'Nǐ nǎr de? Měi guó de?', ['Tu es d’où ? D’Amérique ?', 'Tu vas où ? En Amérique ?', 'Tu habites où ? En Amérique ?'], 0, '你哪儿的？ demande l’origine : « t’es d’où ? ». 美国的 : « d’Amérique ».'),
        TR('没事儿。', 'Méi shìr.', ['Je n’ai rien à faire.', 'Ce n’est rien.', 'Il n’y a personne.'], 1, '没事儿 : « ce n’est rien, pas de souci », très courant à l’oral.'),
    ]}

P3 = {
    'id': 'p3', 'titre': 'En route', 'meta': 'Audio · deux voix · ≈ 31 min',
    'desc': 'Sophie fait un trajet dans Chengdu.',
    'fin': 'Vous savez répondre aux questions d’un inconnu, les esquiver avec le sourire, et renvoyer la question.',
    'doc': {'nature': 'audio', 'perso': [SOPHIE, CHAUFFEUR], 'lignes': D3},
    'ouvre': {'mots': ['师傅', '挣', '拉家常', '结婚', '司机', '出租车', '女儿', '男朋友'],
              'mots_aff': [{'hz': '师傅', 'fr': 'pour appeler un chauffeur'}, {'hz': '挣', 'fr': 'gagner (de l’argent)'}, {'hz': '拉家常', 'fr': 'bavarder'}, {'hz': '结婚', 'fr': 'se marier · en avance'}],
              'chars': ['挣'], 'gram': ['g301'], 'gram_aff': [{'nom': '是…的', 'fr': 'en question'}]},
    'acts': [INTRO3, GLOB3, FICHE3, VF3, REP3, ATELIER3, RELIER3, DICTEE3, TRAD3, TRADFR3]}

# =====================================================================
# Partie 4 — À vous
# =====================================================================
def PH(fr, avant, apres, cat, exemple, attendu, why, hint):
    return {'fr': fr, 'avant': avant, 'apres': apres, 'cat': cat, 'exemple': exemple, 'attendu': attendu, 'why': why, 'hint': hint}

ECRIT4 = {
    'id': 'p4-ecrit', 'type': 'ecrit', 'nom': 'Votre profil, puis des phrases à compléter', 'court_nom': 'votre profil',
    'sous': 'Produire', 'comp': 'Production écrite', 'min': 6,
    'obj': 'écrire votre propre présentation, avec 是…的 pour dire quand, comment, d’où et avec qui.',
    'consigne': ['D’abord, remplissez <b>votre fiche de profil</b>, comme Lin Xiaoyu et Zhang Kai. Elle n’est pas notée : elle vous sert à préparer la suite.',
                 'Ensuite, complétez <b>dix phrases</b> sur vous, avec vos vraies informations : tapez le mot qui manque avec le clavier chinois.',
                 'Touchez <b>Vérifier</b>. Si votre réponse est juste mais imprévue, l’IA la relit. Si vous pensez avoir raison, touchez <b>Je pense que c’est juste</b>.'],
    'profil_titre': 'Votre profil de 语伴',
    'profil': [{'lab': '姓 · votre nom de famille', 'ph': '马丁'}, {'lab': '名 · votre prénom', 'ph': '苏菲'},
               {'lab': '男 / 女', 'ph': '女'}, {'lab': 'Âge', 'ph': '26岁'}, {'lab': 'Ville', 'ph': '里昂'},
               {'lab': 'Quelques phrases sur vous', 'ph': '我是法国女孩儿……', 'long': 1}],
    'items': [
        PH('Je m’appelle… (votre nom de famille)', '我姓', '。', 'nom', '马丁', 'un nom de famille', '姓 + le nom de famille seul. Pour le nom complet, on dit 我叫….', 'Seulement le nom de famille, sans le prénom.'),
        PH('Je suis… (votre nationalité)', '我是', '人。', 'pays', '法国', 'un pays', 'Pays + 人 : 法国人, 比利时人, 瑞士人.', 'Le nom du pays, devant 人.'),
        PH('Je suis de… (votre ville), à l’oral', '我是', '的。', 'lieu', '里昂', 'une ville ou une région', '我是里昂的 : « je suis de Lyon », comme Sophie. Ici, 是…的 dit l’origine.', 'Le nom de votre ville.'),
        PH('Je suis arrivé·e en Chine… (quand ?)', '我是', '来中国的。', 'temps', '上个月', 'une expression de temps', '是 + le moment + 来 + 的 : on précise quand.', 'Un moment : 上个月, 去年, 2025年…'),
        PH('Je suis venu·e en… (moyen de transport)', '我是坐', '来的。', 'transport', '飞机', 'un moyen de transport', '坐 + le véhicule : 坐飞机, 坐火车.', 'Le véhicule que vous avez pris.'),
        PH('Je suis venu·e avec… (qui ?)', '我是跟', '一起来的。', 'personne', '朋友', 'une personne', '跟 + la personne + 一起 : « avec ». 一 se dit yì devant 起.', 'Une personne : 朋友, 男朋友, 妈妈…'),
        PH('J’ai appris le chinois à… (où ?)', '我是在', '学的中文。', 'lieu', '法国', 'un lieu', '在 + le lieu, entre 是 et le verbe.', 'Un lieu : un pays, une ville, 大学, 网上…'),
        PH('Ce n’est pas en… que je suis venu·e (corrigez)', '我不是坐', '来的。', 'transport', '火车', 'un moyen de transport', 'À la négation, 不是…的 : on corrige la précision. 不 se dit bú devant 是.', 'Le véhicule que vous n’avez pas pris.'),
        PH('J’ai… ans', '我', '岁。', 'nombre', '二十六', 'un âge', 'L’âge se dit sans 是 : 我二十六岁.', 'Un nombre, en chiffres ou en caractères.'),
        PH('Demandez à un ami comment il est venu en Chine.', '你是', '来中国的？', 'interro', '怎么', 'un mot interrogatif sur la manière', '你是怎么来中国的？ : 怎么 demande comment. 什么时候 demanderait quand.', 'Quel mot demande « comment » ?'),
    ]}

def OQ(hz, py, fr, attendu, attend=None, struct=None, esquive=0, sur='', ex=''):
    d = {'hz': hz, 'py': py, 'fr': fr, 'attendu': attendu, 'attend': attend or [], 'struct': struct or [], 'ex': ex}
    if esquive:
        d['esquive'] = 1
    if sur:
        d['sur'] = sur
    return d

ORAL4 = {
    'id': 'p4-oral', 'type': 'oral', 'nom': 'Répondre à des questions au micro', 'court_nom': 'répondre au micro',
    'sous': 'Produire', 'comp': 'Production orale', 'min': 5,
    'obj': 'répondre à l’oral aux questions qu’on vous pose en arrivant.',
    'consigne': ['Écoutez la question (bouton rouge). Vous êtes à la soirée d’accueil, puis dans un taxi : répondez <b>pour vous</b>, avec vos vraies informations.',
                 'Touchez le micro et parlez. Touchez-le de nouveau quand vous avez fini.',
                 'Vous voyez ce que la machine a compris. Si ce n’est pas ce que vous avez dit, réessayez en articulant un peu plus.',
                 'Vous pouvez aussi <b>esquiver</b>, comme Sophie dans le taxi : c’est une réponse acceptée.'],
    'items': [
        OQ('你叫什么名字？', 'Nǐ jiào shén me míng zi?', 'Comment tu t’appelles ?', 'son nom, avec 叫 ou 姓', ex='我姓马丁，叫苏菲。',
           struct=[{'re': '叫|姓', 'lab': 'Vous dites votre nom avec 叫 ou 姓'}]),
        OQ('你是哪国人？', 'Nǐ shì nǎ guó rén?', 'Tu es de quel pays ?', 'son pays', ex='我是法国人。',
           attend=[{'cat': 'pays', 'lab': 'Vous dites votre pays'}]),
        OQ('你是什么时候来中国的？', 'Nǐ shì shén me shí hou lái Zhōng guó de?', 'Tu es arrivé·e en Chine quand ?', 'quand, avec 是…的 ou une réponse courte en …来的', ex='我是上个月来的。',
           attend=[{'cat': 'temps', 'lab': 'Vous dites quand'}], struct=[{'re': '的', 'lab': 'Vous utilisez 是…的'}]),
        OQ('你是怎么来的？', 'Nǐ shì zěn me lái de?', 'Tu es venu·e comment ?', 'un moyen de transport, avec 坐…来的', ex='我是坐飞机来的。',
           attend=[{'cat': 'transport', 'lab': 'Vous dites comment'}], struct=[{'re': '的', 'lab': 'Vous utilisez 是…的'}]),
        OQ('你是一个人来的吗？', 'Nǐ shì yí ge rén lái de ma?', 'Tu es venu·e seul·e ?', 'seul ou avec quelqu’un', ex='不是，我是跟朋友一起来的。',
           attend=[{'cat': 'personne', 'lab': 'Vous dites avec qui'}]),
        OQ('你多大了？结婚了吗？', 'Nǐ duō dà le? Jié hūn le ma?', 'Tu as quel âge ? Tu es marié·e ?', 'son âge et sa situation, ou une esquive aimable', ex='我二十六岁，还没结婚呢。',
           attend=[{'cat': 'nombre', 'lab': 'Vous dites votre âge'}], esquive=1),
        OQ('去哪儿？', 'Qù nǎr?', 'Vous allez où ?', 'appeler le chauffeur 师傅 et donner sa destination', ex='师傅，四川大学，谢谢。',
           attend=[{'cat': 'lieu', 'lab': 'Vous dites où vous allez'}], struct=[{'re': '师傅', 'lab': 'Vous appelez le chauffeur 师傅'}], sur='Dans le taxi, le chauffeur demande'),
    ]}

ORAL_LIBRE4 = {
    'id': 'p4-libre', 'type': 'oral_libre', 'nom': 'Présenter votre 哥们儿 ou votre 闺蜜', 'court_nom': 'présenter un ami',
    'sous': 'Produire', 'comp': 'Production orale', 'min': 4, 'duree_s': 45,
    'obj': 'présenter à l’oral un ami ou une amie, en quelques phrases.',
    'consigne': ['Pensez à votre meilleur ami ou à votre meilleure amie. Vous allez le ou la présenter, comme Marc présente son 哥们儿.',
                 'Dites <b>trois à cinq phrases</b> : son nom, d’où il ou elle vient, ce qu’il ou elle fait, et si vous voulez, quand ou comment vous vous êtes connus.',
                 'Touchez le micro, parlez, puis touchez-le de nouveau. Vous avez 45 secondes.',
                 '哥们儿 et 闺蜜 sont des mots de l’oral, entre amis. Plus neutre : 好朋友.'],
    'items': [
        OQ('介绍一下你的哥们儿或者闺蜜吧！', 'Jiè shào yí xià nǐ de gē menr huò zhě guī mì ba!', 'Présente-nous ton pote ou ta meilleure amie !',
           'une présentation d’un ami : nom, origine, activité', ex='这是我的闺蜜，她叫玛丽，是里昂人，在大学工作。',
           struct=[{'re': '哥们|闺蜜|好朋友|朋友', 'lab': 'Vous dites de qui vous parlez'}, {'re': '叫|姓', 'lab': 'Vous donnez son nom'},
                   {'re': '他|她', 'lab': 'Vous parlez de lui ou d’elle (他, 她)'}], sur='La consigne'),
    ]}

CONV4 = {
    'id': 'p4-conv', 'type': 'conv', 'nom': 'Conversation avec une voisine', 'court_nom': 'la conversation',
    'sous': 'Interagir', 'comp': 'Interaction', 'min': 6, 'tours': 6, 'tours_min': 4,
    'obj': 'tenir une petite conversation avec une voisine curieuse, répondre, esquiver, relancer.',
    'consigne': ['Vous venez d’emménager à Chengdu. Dans la cour de l’immeuble, une voisine d’une soixantaine d’années, une 阿姨 (ā yí), vient vous parler : elle aime 拉家常, bavarder de tout et de rien.',
                 'Répondez au micro ou en écrivant. Elle va vous poser des questions : vous pouvez répondre, esquiver avec le sourire, et lui renvoyer la question (您呢？).',
                 'Échangez au moins quatre fois, puis touchez <b>Terminer la conversation</b> : le correcteur vous dit ce que vous avez bien su dire, et ce qui peut être plus naturel.'],
    'ouverture': {'hz': '你好你好！你是新来的吧？哪儿的呀？', 'py': 'Nǐ hǎo nǐ hǎo! Nǐ shì xīn lái de ba? Nǎr de ya?'},
    'role': ('你是成都一个六十多岁的阿姨，住在一个小区里，很热情，喜欢拉家常。你在小区的院子里遇到了一个刚搬来的外国人（学习汉语的法国人，HSK 2 水平）。'
             '只说简单的普通话，句子短，用 HSK 1–2 的词，可以用一点口语（哎呀、哦、好好好），但不要用四川话。每次只问一个问题，问题包括：哪儿的、什么时候来的、怎么来的、一个人来的吗、多大了、结婚了没有、做什么工作、一个月挣多少。'
             '对方回答了，你就很热情地接一句（比如：哦，法国！好啊！），然后再问。对方不想回答也没关系，你笑一笑，换一个问题。对方问你，你就简单地回答（你退休了，女儿在上海工作）。'
             '只用中文回答，不用拼音，不用翻译，每次最多两句话。'),
}

TACHE4 = {
    'id': 'p4-tache', 'type': 'tache', 'nom': 'Tâche finale : un message au groupe WeChat', 'court_nom': 'la tâche finale',
    'sous': 'Tâche finale', 'comp': 'Production écrite', 'min': 5,
    'obj': 'écrire un vrai message de présentation, comme on le fait en arrivant dans un groupe.',
    'consigne': ['Vous venez d’entrer dans le groupe WeChat des nouveaux étudiants. La responsable du groupe demande à chacun de se présenter.',
                 'Lisez son message (touchez <b>Écouter</b> si besoin), puis répondez : <b>votre nom</b> (avec 姓 ou 叫), <b>d’où vous venez</b>, et <b>au moins deux 是…的</b> (quand, comment, avec qui vous êtes venu·e).',
                 'Écrivez entre 40 et 80 caractères. Touchez <b>Vérifier mon message</b> : le code contrôle les points demandés, puis l’IA relit la langue et le naturel.'],
    'de': 'Dans le groupe « 新同学 », la responsable écrit :',
    'message': {'hz': '新同学们，介绍一下自己吧：你叫什么？哪儿的？什么时候来的？怎么来的？',
                'py': 'Xīn tóng xué men, jiè shào yí xià zì jǐ ba: nǐ jiào shén me? Nǎr de? Shén me shí hou lái de? Zěn me lái de?'},
    'min_car': 40, 'max_car': 80,
    'controles': [{'re': '叫|姓', 'lab': 'Votre nom, avec 姓 ou 叫'},
                  {'re': '人|的', 'lab': 'D’où vous venez'},
                  {'re': '(来|到|学|坐)[^，。！？,.!?]{0,4}的', 'min': 2, 'lab': 'Au moins deux 是…的 (…来的, …学的)'}],
    'ex': '大家好！我姓马丁，叫苏菲，是法国人，里昂的。我是上个星期来成都的，是坐飞机来的，跟我的闺蜜一起来的。很高兴认识你们！',
    'consigne_ia': 'Message de présentation d’une apprenante francophone (HSK 2) dans un groupe WeChat de nouveaux étudiants. Il doit contenir le nom (姓 ou 叫), l’origine, et au moins deux phrases en 是…的. Corrige la langue et le naturel, en français, brièvement.',
}

BILAN4 = {'id': 'p4-bilan', 'type': 'bilan', 'nom': 'Bilan de la leçon', 'sous': 'Bilan', 'comp': 'Production écrite', 'min': 1}

P4 = {
    'id': 'p4', 'titre': 'À vous', 'meta': 'Écrit, oral et conversation · ≈ 27 min',
    'desc': 'Vous parlez de vous, puis vous écrivez un vrai message.',
    'fin': 'Vous savez vous présenter, à l’écrit comme à l’oral, et tenir une conversation avec un inconnu curieux.',
    'ouvre': {'mots': ['语伴'], 'mots_aff': [], 'chars': [], 'gram': ['g301'], 'gram_aff': []},
    'acts': [ECRIT4, ORAL4, ORAL_LIBRE4, CONV4, TACHE4, BILAN4]}


# --- Lexique : mots que la leçon fait entrer dans Vocabulaire ------------
# Règle du 11 décembre 2026 : tout mot de la leçon absent de WORDS doit être
# glosé ici (ou déclaré dans NOMS), sinon la leçon n’est pas écrite. Le
# versement dans WORDS et CHARS est fait par lecon_lib à chaque émission.
def X(hz, py, fr, nat, cl=(), ex=None, th=('presenter',)):
    d = {'hz': hz, 'py': py, 'fr': fr, 'nat': [nat] if isinstance(nat, str) else list(nat), 'cl': list(cl), 'th': list(th)}
    if ex:
        d['ex'] = {'hz': ex[0], 'py': ex[1], 'fr': ex[2]}
    return d

NOMS = ['王', '苏菲', '马克', '大卫', '里昂', '林小雨', '林', '小雨', '张凯', '张', '凯']
FORMES = {'拉拉家常': '拉家常', '不是不是': '不是'}
LEXIQUE = [
    X('姓名', 'xìng míng', 'nom et prénom', 'nom', ex=('请写一下你的姓名。', 'Qǐng xiě yí xià nǐ de xìng míng.', 'Écris ton nom et ton prénom, s’il te plaît.')),
    X('名', 'míng', 'prénom (sur un formulaire)', 'nom', ex=('姓：林　名：小雨', 'xìng: Lín  míng: Xiǎo yǔ', 'Nom : Lin. Prénom : Xiaoyu.')),
    X('女孩儿', 'nǚ háir', 'fille, jeune fille', 'nom', ['个']),
    X('男孩儿', 'nán háir', 'garçon, jeune homme', 'nom', ['个']),
    X('拉家常', 'lā jiā cháng', 'bavarder de tout et de rien', 'expr'),
    X('挣', 'zhèng', 'gagner (de l’argent)', 'verbe', th=('presenter', 'travail')),
    X('师傅', 'shī fu', 'maître ; pour interpeller poliment un chauffeur, un artisan', 'nom', ['位'], th=('presenter', 'travail')),
    X('哥们儿', 'gē menr', 'pote, copain (oral)', 'nom', ['个']),
    X('闺蜜', 'guī mì', 'meilleure amie (oral)', 'nom', ['个']),
    X('语伴', 'yǔ bàn', 'partenaire d’échange linguistique', 'nom', ['个'], ex=('苏菲想找一个语伴。', 'Sū Fēi xiǎng zhǎo yí ge yǔ bàn.', 'Sophie cherche un partenaire d’échange.')),
    X('出租车', 'chū zū chē', 'taxi', 'nom', ['辆'], th=('presenter', 'voyage')),
    X('火车', 'huǒ chē', 'train', 'nom', ['列'], th=('presenter', 'voyage')),
    X('同学', 'tóng xué', 'camarade de classe', 'nom', ['个', '位']),
    X('女士', 'nǚ shì', 'madame', 'nom', ['位'], ex=('王女士，您好！', 'Wáng nǚ shì, nín hǎo!', 'Bonjour, madame Wang !')),
    X('先生', 'xiān sheng', 'monsieur', 'nom', ['位'], ex=('王先生是我的老师。', 'Wáng xiān sheng shì wǒ de lǎo shī.', 'Monsieur Wang est mon professeur.')),
    X('男朋友', 'nán péng you', 'petit ami', 'nom', ['个']),
    X('上个月', 'shàng ge yuè', 'le mois dernier', 'nom', th=('presenter', 'temps'), ex=('我是上个月来的。', 'Wǒ shì shàng ge yuè lái de.', 'Je suis arrivée le mois dernier.')),
    X('德国', 'Dé guó', 'l’Allemagne', 'nom'),
    X('美国', 'Měi guó', 'les États-Unis', 'nom'),
    X('四川', 'Sì chuān', 'le Sichuan (province)', 'nom'),
    X('成都', 'Chéng dū', 'Chengdu', 'nom'),
    X('国', 'guó', 'pays', 'nom'),
    X('新', 'xīn', 'nouveau', 'adj'),
    X('真', 'zhēn', 'vraiment', 'adv'),
    X('千', 'qiān', 'mille', 'num'),
    X('您', 'nín', 'vous (forme polie de 你)', 'pron'),
    X('哪里', 'nǎ lǐ', 'où ; 哪里哪里 : « oh, pas tant que ça » (après un compliment)', 'pron'),
    X('不是', 'bú shì', 'non ; ne pas être', 'expr'),
    X('谢谢', 'xiè xie', 'merci', 'expr'),
    X('再见', 'zài jiàn', 'au revoir', 'expr'),
    X('没事儿', 'méi shìr', 'ce n’est rien, pas de souci (oral)', 'expr'),
    X('哦', 'ò', 'ah ! oh ! (on comprend)', 'expr'),
    X('嗯', 'èn', 'hm, oui (on acquiesce)', 'expr'),
    X('欸', 'éi', 'tiens ! eh ! (surprise, appel)', 'expr'),
    X('哎', 'āi', 'eh ! (pour interpeller)', 'expr'),
    X('哎呀', 'āi yā', 'oh là là !', 'expr'),
    X('哈哈', 'hā ha', 'ha ha ! (rire)', 'expr'),
    X('嘛', 'ma', 'particule : « voyons, c’est évident »', 'part'),
    X('呀', 'ya', 'particule : comme 啊, après une voyelle', 'part', ex=('你是新来的吧？哪儿的呀？', 'Nǐ shì xīn lái de ba? Nǎr de ya?', 'Tu es nouvelle, non ? Tu es d’où ?')),
    X('星', 'xīng', 'étoile ; dans 星期, la semaine', 'nom', ex=('上个星期来的。', 'Shàng ge xīng qī lái de.', 'La semaine dernière.')),
    X('明', 'míng', 'clair ; dans 明天, demain', 'adj', ex=('好啊，明天让他来吧！', 'Hǎo a, míng tiān ràng tā lái ba!', 'Très bien, qu’il vienne demain !')),
    X('正', 'zhèng', 'droit, correct', 'adj', ex=('他说得很正。', 'Tā shuō de hěn zhèng.', 'Sa prononciation est très correcte.')),
    X('争', 'zhēng', 'se disputer, rivaliser', 'verbe', ex=('他们在争什么？', 'Tā men zài zhēng shén me?', 'De quoi se disputent-ils ?')),
]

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
        'lieu': {'mots': ['北京', '上海', '成都', '广州', '深圳', '法国', '中国', '巴黎', '里昂', '马赛', '里尔', '图卢兹', '波尔多', '尼斯', '南特', '斯特拉斯堡', '蒙彼利埃', '纳博讷', '布鲁塞尔', '日内瓦', '蒙特利尔', '大学', '学校', '家', '公司', '网上', '书', '火车站', '机场', '酒店', '宾馆'],
                 're': '[\u4e00-\u9fff]{1,5}(市|省|大学|站|路)'},
        'nom': {'re': '^[\u4e00-\u9fff]{1,2}$'},
        'pays': {'mots': ['法国', '比利时', '瑞士', '加拿大', '德国', '美国', '英国', '意大利', '西班牙', '葡萄牙', '中国', '日本', '韩国', '摩洛哥', '阿尔及利亚', '突尼斯', '塞内加尔', '越南', '荷兰', '俄罗斯', '巴西', '墨西哥'],
                 're': '[\u4e00-\u9fff]{1,4}国'},
        'nombre': {'re': '[0-9一二三四五六七八九十两]+'},
        'interro': {'mots': ['怎么']},
        'esquive': {'mots': ['不告诉你', '保密', '你猜', '秘密', '哈哈', '不说', '这个嘛', '不太方便', '算了吧']},
    },
    'parties': [P1, P2, P3, P4],
    'lexique': LEXIQUE, 'noms': NOMS, 'formes': FORMES,
    # Interjections : lectures de l’oral, relues le 11 décembre 2026.
    'lectures_ok': [('哦', 'ò'), ('嗯', 'èn'), ('欸', 'éi'), ('挣', 'zhèng'), ('挣', 'Zhèng'), ('教', 'jiāo'), ('了', 'le')],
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
