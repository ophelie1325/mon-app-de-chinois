# -*- coding: utf-8 -*-
"""Leçon 2, partie 2 — Avis sur une appli (écrit). Lue par decrire2.py."""
from lecon_lib import L
from aides import *

MARTIN = PE('ma', '马丁', '马', 'Martin', 'français', '#3D7A69', '#E9F3F0')
ANNA = PE('an', '安娜', '安', 'Anna', 'allemande', '#8A4260', '#F6E9EF')
TOM = PE('to', '汤姆', '汤', 'Tom', 'américain', '#3C5375', '#E8EEF6')
MARIA = PE('mi', '玛丽亚', '亚', 'Maria', 'espagnole', '#A85A32', '#FBEFE6')
D2 = [
    L('ma', '刘老师很年轻，教得非常好！', 'Liú lǎo shī hěn nián qīng, jiāo de fēi cháng hǎo!', 'Madame Liu est jeune, et elle enseigne extrêmement bien !'),
    L('ma', '她说得很慢，我都能听懂。', 'Tā shuō de hěn màn, wǒ dōu néng tīng dǒng.', 'Elle parle lentement, je comprends tout.'),
    L('ma', '她汉字也写得很漂亮。', 'Tā Hàn zì yě xiě de hěn piào liang.', 'Elle écrit aussi très joliment les caractères.'),
    L('ma', '现在我汉语说得好多了。刘老师，牛！', 'Xiàn zài wǒ Hàn yǔ shuō de hǎo duō le. Liú lǎo shī, niú!', 'Maintenant, je parle beaucoup mieux chinois. Madame Liu, trop forte !'),
    L('an', '刘老师人很好，课也很有意思。', 'Liú lǎo shī rén hěn hǎo, kè yě hěn yǒu yì si.', 'Madame Liu est quelqu’un de bien, et ses cours sont intéressants.'),
    L('an', '但是她经常来得很晚，一次课两个小时，时间也太长了。', 'Dàn shì tā jīng cháng lái de hěn wǎn, yí cì kè liǎng ge xiǎo shí, shí jiān yě tài cháng le.', 'Mais elle arrive souvent en retard, et un cours dure deux heures : c’est trop long, aussi.'),
    L('an', '我不想再上她的课了。', 'Wǒ bù xiǎng zài shàng tā de kè le.', 'Je n’ai plus envie de suivre ses cours.'),
    L('to', '张老师教得很好。他说话说得不快，也不说英语，', 'Zhāng lǎo shī jiāo de hěn hǎo. Tā shuō huà shuō de bú kuài, yě bù shuō Yīng yǔ,', 'Monsieur Zhang enseigne bien. Il ne parle pas vite, et il ne parle pas anglais non plus,'),
    L('to', '只说中文，但是我都懂！厉害了！', 'zhǐ shuō Zhōng wén, dàn shì wǒ dōu dǒng! Lì hai le!', 'seulement chinois, mais je comprends tout ! Chapeau !'),
    L('mi', '张老师人不坏，课也很便宜。', 'Zhāng lǎo shī rén bú huài, kè yě hěn pián yi.', 'Monsieur Zhang n’est pas méchant, et ses cours ne sont pas chers.'),
    L('mi', '但是他教得不太好：他说得太快了，还不写汉字，', 'Dàn shì tā jiāo de bú tài hǎo: tā shuō de tài kuài le, hái bù xiě Hàn zì,', 'Mais il n’enseigne pas très bien : il parle trop vite, et en plus il n’écrit pas les caractères,'),
    L('mi', '所以我学得很慢。', 'suǒ yǐ wǒ xué de hěn màn.', 'donc j’apprends lentement.'),
]
def AV(auteur, et, ls):
    out = [{'hz': l['hz'], 'py': l['py']} for l in ls]
    out[0].update(auteur=auteur, etoiles=et)
    return out
BLOCS2 = [{'av': '刘', 'coul': '#8A4260', 'titre': '刘老师 · 汉语家教', 'meta': 'Femme, 26 ans · 一个小时一百二十块', 'lignes': AV('马丁（法国）', 5, D2[0:4]) + AV('安娜（德国）', 3, D2[4:7])},
          {'av': '张', 'coul': '#3C5375', 'titre': '张老师 · 汉语家教', 'meta': 'Homme, 45 ans · 一个小时八十块', 'lignes': AV('汤姆（美国）', 5, D2[7:9]) + AV('玛丽亚（西班牙）', 2, D2[9:12])}]

INTRO2 = {'id': 'p2-intro', 'type': 'intro', 'nom': 'Avant de lire : le document', 'sous': 'Introduction', 'comp': 'Compréhension écrite', 'min': 0.5,
          'entendre': 'Lucas, un Français, veut progresser en chinois. Il trouve cette page sur son téléphone : deux personnes y sont présentées, avec quatre messages en dessous.',
          'sert': 'Dire ce que quelqu’un fait bien ou mal, et nuancer un jugement.',
          'questions': ['Quelle page Lucas lit-il ?', 'Que pense-t-on de 刘老师 ?', 'Sur quoi les messages se contredisent-ils ?', 'Que nous apprennent les étoiles ?']}
GLOB2 = {'id': 'p2-glob', 'type': 'qcm', 'globale': 1, 'doc_ecrit': 1, 'nom': 'Comprendre la situation', 'court_nom': 'comprendre la situation', 'sous': 'Compréhension globale', 'comp': 'Compréhension écrite', 'min': 4,
    'obj': 'comprendre à quoi sert cette page et ce que les auteurs veulent dire.', 'consigne': C_GLOBL, 'items': [
        Q('Quelle page Lucas lit-il ?', ['Une annonce d’école qui cherche deux nouveaux enseignants.', 'Une appli où des élèves notent des professeurs particuliers.', 'Un forum où des professeurs comparent leurs élèves étrangers.'], 1,
          'Chaque profil porte un prix à l’heure, des étoiles et des messages d’élèves : Martin écrit 我汉语说得好多了, Anna 我不想再上她的课了. 家教 jiā jiào : un professeur particulier.', 'Regardez les étoiles, les prix, et qui écrit.', cles=['élèves', 'notent', 'particuliers', '家教']),
        Q('Que pense-t-on de 刘老师, dans l’ensemble ?', ['On l’apprécie, mais une élève arrête à cause des horaires.', 'On la trouve sévère, mais tout le monde veut continuer.', 'On la trouve trop chère, et personne ne la recommande.'], 0,
          'Martin est enchanté (教得非常好). Anna la trouve bien aussi (人很好), mais elle arrive tard et ses cours sont trop longs : 我不想再上她的课了.', 'Lisez la dernière phrase d’Anna.'),
        Q('Sur quoi les messages se contredisent-ils le plus ?', ['Sur le prix des cours de 张老师.', 'Sur l’âge et l’expérience de 刘老师.', 'Sur la façon d’enseigner de 张老师.'], 2,
          'Tom : 教得很好，说话说得不快. Maria : 教得不太好，说得太快了. Même professeur, deux jugements opposés.', 'Comparez les deux messages sous 张老师.'),
        Q('Que nous apprennent les étoiles ?', ['Chaque professeur a un élève ravi et un élève déçu.', 'Les deux professeurs ont exactement la même moyenne.', 'Les élèves qui notent bas n’ont suivi aucun cours.'], 0,
          '刘老师 a cinq et trois étoiles, 张老师 cinq et deux : à chaque fois, un avis enthousiaste et un avis mitigé.', 'Comptez les étoiles de chaque message.')]}
FICHE2 = {'id': 'p2-fiche', 'type': 'fiche', 'nom': 'Tableau comparatif : les deux professeurs', 'court_nom': 'le tableau comparatif', 'sous': 'Compréhension détaillée', 'comp': 'Compréhension écrite', 'min': 6,
    'obj': 'relever tout ce qu’on apprend sur chaque professeur, pour pouvoir les comparer.',
    'consigne': ['Lucas veut comparer les deux professeurs. Remplissez <b>une carte pour chacun</b>, d’après les profils et les messages.', C_LIGNES + ' Les textes restent affichés.', C_FICHE],
    'cartes': [
        {'av': '刘', 'coul': '#8A4260', 'titre': '刘老师', 'lignes': [
            LG('Âge', ['26 ans', '36 ans', '62 ans'], 0, 'Le profil indique 26 ans ; Martin dit 很年轻, « très jeune ».'),
            LG('Une heure coûte', ['80 yuans', '102 yuans', '120 yuans'], 2, '一百二十块 yì bǎi èr shí kuài : 120. 一百零二 serait 102.'),
            LG('Elle parle', ['lentement', 'vite', 'en anglais'], 0, '她说得很慢，我都能听懂.'),
            LG('Les caractères', ['pas écrits', 'bien écrits', 'mal écrits'], 1, '她汉字也写得很漂亮 : elle les écrit joliment.'),
            LG('Ses cours sont', ['ennuyeux', 'difficiles', 'intéressants'], 2, '课也很有意思.'),
            LG('Un cours dure', ['une heure', 'deux heures', 'trois heures'], 1, '一次课两个小时. Devant 个, « deux » se dit 两.'),
            LG('À l’heure ?', ['rarement', 'toujours', 'on ne sait pas'], 0, '她经常来得很晚 : elle arrive souvent tard.'),
            LG('Martin, depuis', ['stagne', 'a arrêté', 'parle mieux'], 2, '现在我汉语说得好多了 : 好多了, « beaucoup mieux ».')]},
        {'av': '张', 'coul': '#3C5375', 'titre': '张老师', 'lignes': [
            LG('Âge', ['25 ans', '45 ans', '54 ans'], 1, 'Le profil indique 45 ans.'),
            LG('Une heure coûte', ['80 yuans', '18 yuans', '800 yuans'], 0, '八十块 bā shí kuài : 80.'),
            LG('Il parle', ['lentement', 'vite', 'avis partagés'], 2, 'Tom : 说得不快. Maria : 说得太快了.'),
            LG('Les caractères', ['pas écrits', 'bien écrits', 'mal écrits'], 0, 'Maria : 还不写汉字, il ne les écrit pas.'),
            LG('Langue du cours', ['anglais et chinois', 'chinois seulement', 'anglais seulement'], 1, 'Tom : 也不说英语，只说中文.'),
            LG('Le prix, pour Maria', ['trop élevé', 'normal', 'bon marché'], 2, '课也很便宜 pián yi : bon marché.'),
            LG('Comme personne', ['plutôt gentil', 'très froid', 'peu patient'], 0, '人不坏 : « pas méchant », donc plutôt gentil. C’est une façon prudente de complimenter.'),
            LG('Maria progresse', ['vite', 'lentement', 'on ne sait pas'], 1, '所以我学得很慢.')]}],
    'bravo': 'Lucas a maintenant tout ce qu’il faut pour choisir.'}
VF2 = {'id': 'p2-vf', 'type': 'vf', 'doc_ecrit': 1, 'nom': 'Vrai ou faux : que choisir pour Lucas ?', 'court_nom': 'vrai ou faux', 'sous': 'Compréhension fine', 'comp': 'Compréhension écrite', 'min': 5,
    'obj': 'peser des avis qui se contredisent.', 'consigne': ['Lucas a trois critères : quelqu’un qui <b>parle lentement</b>, qui <b>écrit les caractères</b> et qui est <b>à l’heure</b>.'] + C_VFL, 'items': [
        VF('Martin comprend tout ce que dit 刘老师.', True, '我都能听懂. 都 porte sur « tout ce qu’elle dit ».', 'Relisez la deuxième phrase de Martin.'),
        VF('Anna trouve 刘老师 désagréable.', False, '刘老师人很好 : c’est quelqu’un de bien. Ce qui la gêne, ce sont les horaires.', 'Relisez le début du message d’Anna.', (['Elle la trouve gentille, mais souvent en retard.', 'Elle la trouve gentille, mais beaucoup trop chère.', 'Elle la trouve gentille, mais difficile à suivre.'], 0)),
        VF('Anna va continuer les cours.', False, '我不想再上她的课了 : elle n’en veut plus. 不…再…了 : « ne… plus ».', 'Relisez sa dernière phrase.', (['Elle veut changer d’horaire.', 'Elle veut arrêter les cours.', 'Elle veut un cours par mois.'], 1)),
        VF('Tom comprend 张老师 même sans un mot d’anglais.', True, '也不说英语，只说中文，但是我都懂！', 'Que signifie 但是 dans son message ?'),
        VF('Maria et Tom trouvent tous les deux que 张老师 parle trop vite.', False, 'Pour Tom, 说话说得不快 ; pour Maria, 说得太快了.', 'Comparez leurs deux phrases avec 得.', (['Tous deux trouvent qu’il parle lentement.', 'Seul Tom trouve qu’il parle trop vite.', 'Seule Maria trouve qu’il parle trop vite.'], 2)),
        VF('Les cours de 张老师 coûtent moins cher que ceux de 刘老师.', True, '八十块 contre 一百二十块 de l’heure. Maria le confirme : 课也很便宜.', 'Comparez les deux prix.'),
        VF('Maria progresse lentement parce qu’elle travaille peu.', False, 'Elle l’explique par le professeur : il parle trop vite et n’écrit pas les caractères, 所以我学得很慢.', 'Que résume 所以 dans son message ?', (['C’est à cause de la façon d’enseigner.', 'C’est à cause du prix de chaque cours.', 'C’est à cause des horaires de cours.'], 0)),
        VF('Quand Tom écrit 厉害了！, il se plaint.', False, '厉害了 lì hai le : « chapeau, trop fort ! ». C’est de l’admiration, à l’oral. Équivalent neutre : 真了不起.', 'Combien d’étoiles donne-t-il ?', (['Il hésite.', 'Il admire.', 'Il s’excuse.'], 1)),
        VF('牛 est ici un compliment familier.', True, '牛 niú, « la vache », veut dire « trop fort ! » entre amis ou sur internet. Plus neutre : 很厉害.', 'Martin a mis cinq étoiles.'),
        VF('Un cours d’Anna avec 刘老师 lui coûte 240 yuans.', True, 'Deux heures (一次课两个小时) à 120 yuans de l’heure.', 'Multipliez la durée par le prix.'),
        VF('D’après Maria, 张老师 remplit deux des trois critères de Lucas.', False, 'D’après Maria, il parle trop vite et n’écrit pas les caractères. De sa ponctualité, personne ne dit rien.', 'Reprenez les trois critères un par un.', (['D’après elle, il les remplit tous les trois.', 'D’après elle, il n’en remplit qu’un : l’écriture.', 'D’après elle, il n’en remplit aucun de sûr.'], 2)),
        VF('刘老师 remplit les trois critères de Lucas.', False, 'Elle parle lentement et écrit joliment les caractères, mais elle arrive souvent en retard. Deux critères sur trois : c’est quand même le meilleur choix.', 'Relisez le message d’Anna : le critère de l’heure.', (['Elle en remplit deux : il lui manque la ponctualité.', 'Elle en remplit deux : il lui manque les caractères.', 'Elle en remplit un seul : elle parle lentement.'], 0))]}
REP2 = {'id': 'p2-rep', 'type': 'reperer', 'nom': 'Surligner les jugements avec 得', 'court_nom': 'surligner les jugements', 'sous': 'Repérer', 'comp': 'Compréhension écrite', 'comp_aff': 'Grammaire en contexte', 'min': 4,
    'obj': 'repérer verbe + 得 + jugement, et voir où se place 不.',
    'consigne': ['Le texte s’affiche phrase par phrase. Regardez les morceaux soulignés.', 'Y a-t-il <b>得</b> après un verbe ? Si oui, est-ce un <b>bon point</b> ou un <b>reproche</b> ? S’il n’y a pas 得, prenez <b>Sans 得</b>.',
                 'Touchez d’abord un surligneur en bas de l’écran, puis le morceau qui correspond.', 'Exemple déjà fait : « 教得非常好！ » est surligné en vert : 得, et un bon point.'],
    'surligneurs': [{'k': 'pos', 'lab': '得, bon point', 'coul': '#B9DFA0'}, {'k': 'neg', 'lab': '得, reproche', 'coul': '#EBA5B8'}, {'k': 'sans', 'lab': 'Sans 得', 'coul': '#A9C7E8'}],
    'lignes': [SEGS(1, '刘老师很年轻，|sans / 教得非常好！|pos!'), SEGS(2, '她说得很慢，|pos / 我都能听懂。|sans'), SEGS(3, '她汉字也写得很漂亮。|pos'), SEGS(4, '现在我汉语说得好多了。|pos / 刘老师，牛！|'),
               SEGS(5, '刘老师人很好，|sans / 课也很有意思。|sans'), SEGS(6, '但是她经常来得很晚，|neg / 一次课两个小时，| / 时间也太长了。|sans'), {'n': 7},
               SEGS(8, '张老师教得很好。|pos / 他说话说得不快，|pos / 也不说英语，|sans'), SEGS(9, '只说中文，| / 但是我都懂！|sans / 厉害了！|'), SEGS(10, '张老师人不坏，|sans / 课也很便宜。|sans'),
               SEGS(11, '但是他教得不太好：|neg / 他说得太快了，|neg / 还不写汉字，|sans'), SEGS(12, '所以我学得很慢。|neg')],
    'corrige': ['得, bon point : 教得非常好, 说得很慢 (Martin apprécie), 写得很漂亮, 说得好多了, 教得很好, 说话说得不快.', '得, reproche : 来得很晚, 教得不太好, 说得太快了, 学得很慢.',
                'Sans 得 : on décrit la personne (很年轻, 人很好, 人不坏), le cours (很有意思, 太长了, 很便宜), ou on dit ce qu’il fait ou non (不说英语, 不写汉字).'],
    'note': 'Regardez la place de 不 : 不说英语 (il ne parle pas anglais) nie l’action ; 说得不快 (il ne parle pas vite) nie le jugement, après 得.'}

S302 = 'Le complément de degré : <span class="zh">verbe + 得</span>'
ATEL2 = {'id': 'p2-atelier', 'type': 'atelier', 'nom': 'Atelier : verbe + 得', 'court_nom': 'l’atelier 得', 'sous': 'Atelier de grammaire', 'comp': 'Production écrite', 'comp_aff': 'Grammaire', 'min': 16,
    'obj': 'dire comment quelqu’un fait quelque chose : bien, mal, vite, lentement.', 'consigne': C_ATEL,
    'obs': [OBS('马丁', '她说[b:得很慢]。', 'Tā shuō de hěn màn.', 'Elle parle lentement.'), OBS('马丁', '她汉字也写[b:得很漂亮]。', 'Tā Hàn zì yě xiě de hěn piào liang.', 'Elle écrit aussi très joliment les caractères.'),
            OBS('汤姆', '他说话说[b:得不快]，也[o:不]说英语。', 'Tā shuō huà shuō de bú kuài, yě bù shuō Yīng yǔ.', 'Il ne parle pas vite, et il ne parle pas anglais non plus.'), OBS('玛丽亚', '他说[b:得太快了]。', 'Tā shuō de tài kuài le.', 'Il parle trop vite.')],
    'ded': [
        Q('Dans 她说得很慢, où se trouve le jugement ?', ['Après le verbe, et après 得.', 'Avant le verbe, comme un adverbe.', 'En fin de phrase, après une virgule.'], 0, '', 'Le verbe est 说. Que vient-il après ?', rep='Après le verbe : 说 + 得 + 很慢. Comme en français : « elle parle <b>lentement</b> ».'),
        Q('说话说得不快, mais 汉字写得很漂亮 : que fait-on quand le verbe a un objet ?', ['On place l’objet entre 得 et le jugement.', 'On répète le verbe, ou on met l’objet devant.', 'On supprime l’objet, qui se devine toujours.'], 1, '', 'Où sont 话 et 汉字 par rapport au verbe qui porte 得 ?', rep='得 doit suivre le verbe de près : on répète le verbe (说话说得…) ou on met l’objet devant (汉字写得…). Jamais 写得汉字.'),
        Q('不说英语 et 说得不快 : où se met 不 ?', ['Toujours devant le verbe de la phrase.', 'Toujours à la toute fin de la phrase.', 'Devant ce qu’on nie : action ou jugement.'], 2, '', 'Tom parle bien, mais pas vite. Que nie-t-on ?', rep='不说英语 nie l’action ; 说得不快 nie le jugement, donc 不 vient après 得. 不说得快 est fautif.'),
        Q('Comment demander « il enseigne comment ? »', ['他教得怎么样？', '他怎么样教得？', '他教得吗？'], 0, '', 'Mettez le mot interrogatif à la place du jugement.', rep='怎么样 prend la place du jugement : 他教得怎么样？')],
    'regle': {'txt': 'Pour juger une action : verbe + {0} + jugement. La négation se place {1} 得, devant l’adjectif : 说得{2}快. Pour demander « comment ? » : verbe + 得 + {3}.', 'chips': ['得', '的', 'après', 'avant', '不', '怎么样', '没'], 'ok': ['得', 'après', '不', '怎么样'], 'hint': 'Relisez 说得不快.'},
    'fiche': {'gid': 'g302', 'suite': 'l’objet, puis la négation et la question', 'cartes': [
        CARTE('Juger une action', S302, 'Verbe + 得 + jugement', '得', 'Le jugement vient <b>après</b> le verbe, derrière <span class="zh">得</span>. Il se construit comme une phrase d’adjectif, avec <span class="zh">很</span> devant.',
              anim('她/tā 说/shuō 得/de 很慢/hěn_màn', 'n v de c', ['Elle parle : 她说.', 'On veut juger sa façon de parler : 很慢.', '得 accroche le jugement au verbe.', '她说得很慢。', 'Sans 得, 她说很慢 ne tient pas debout.']), piege='on ne dit pas <span class="zh">她说很慢</span> : il manque <span class="zh">得</span>.'),
        CARTE('Avec un objet', S302, 'L’objet passe devant', '得', 'Rien ne s’intercale entre le verbe et <span class="zh">得</span>. On met l’objet <b>avant</b>, ou on <b>répète</b> le verbe.',
              anim('他/tā 汉语/Hàn_yǔ 说/shuō 得/de 很好/hěn_hǎo', 'n c v de de', ['Il parle : 他说.', 'Il parle quoi ? 汉语 vient avant le verbe.', 'Puis 得 et le jugement.', '他汉语说得很好。', 'Ou bien : 他说汉语说得很好。']), [M('她唱歌唱得很好听。', 'Tā chàng gē chàng de hěn hǎo tīng.', 'Elle chante très bien.')]),
        CARTE('Nier, demander', S302, '得不…, 得怎么样？', '不', '<b>Négation</b> : <span class="zh">不</span> après 得, devant l’adjectif, et <span class="zh">很</span> disparaît.<br><b>Question</b> : <span class="zh">怎么样</span>, ou 得 + adjectif + 不 + adjectif.',
              ex=[M('他跑得不快。', 'Tā pǎo de bú kuài.', 'Il ne court pas vite.'), M('你的家教教得怎么样？', 'Nǐ de jiā jiào jiāo de zěn me yàng?', 'Ton professeur particulier enseigne comment ?'), M('他说得快不快？', 'Tā shuō de kuài bu kuài?', 'Est-ce qu’il parle vite ?')])]},
    'etapes': [
        {'type': 'ordre', 'nom': 'a · Transformer', 'sur': 'Dites-le avec le verbe entre parenthèses', 'consigne': ['On vous donne une qualité et, entre parenthèses, <b>un verbe</b>. Dites que la personne fait cette action de cette façon.', 'Touchez les étiquettes <b>dans l’ordre de la phrase</b>. Plusieurs sont en trop.', 'Quand le verbe a un objet, l’objet passe <b>devant</b>, ou le verbe se répète.'],
         'exemple': '<span class="zh">他很快。（跑）</span> → <span class="zh">他 · 跑 · 得 · 很 · 快</span>', 'items': [
            ET('Il marche lentement.', '他/tā 走/zǒu 得/de 很/hěn 慢/màn', '的/de 地/de 了/le', '走 + 得 + 很慢.', 'Le verbe, 得, puis le jugement.', base=('他很慢。（走）', 'Tā hěn màn. (zǒu)')),
            ET('Elle court vite.', '她/tā 跑/pǎo 得/de 很/hěn 快/kuài', '的/de 是/shì 块/kuài', '跑得很快. 块 a le même son, mais compte l’argent.', 'Attention aux deux kuài.', base=('她很快。（跑）', 'Tā hěn kuài. (pǎo)')),
            ET('Il est arrivé tard.', '他/tā 来/lái 得/de 很/hěn 晚/wǎn', '的/de 了/le 慢/màn', '来得很晚. 晚 : tard ; 慢 : lent.', 'Tard, ou lentement ?', base=('他很晚。（来）', 'Tā hěn wǎn. (lái)')),
            ET('Mon professeur particulier explique bien.', '我/wǒ 的/de 家教/jiā_jiào 教/jiāo 得/de 很/hěn 好/hǎo', '地/de 是/shì 叫/jiào', '教得很好.', '教 (enseigner), pas 叫 (s’appeler).', base=('我的家教很好。（教）', 'Wǒ de jiā jiào hěn hǎo. (jiāo)')),
            ET('Tu parles trop vite !', '你/nǐ 说/shuō 得/de 太/tài 快/kuài 了/le', '很/hěn 的/de 不/bù', '太…了 prend la place de 很 : 说得太快了.', '« Trop » : 太…了.', base=('你太快了！（说）', 'Nǐ tài kuài le! (shuō)')),
            ET('Elle parle très bien chinois.', '她/tā 汉语/Hàn_yǔ 说/shuō 得/de 很/hěn 好/hǎo', '的/de 是/shì 了/le', 'L’objet 汉语 passe devant le verbe.', 'D’abord la langue, puis le verbe et 得.', base=('她很好。（说汉语）', 'Tā hěn hǎo. (shuō Hàn yǔ)')),
            ET('Il écrit joliment les caractères.', '他/tā 汉字/Hàn_zì 写/xiě 得/de 很/hěn 漂亮/piào_liang', '的/de 有/yǒu 是/shì', '汉字写得很漂亮.', 'L’objet passe devant.', base=('他很漂亮。（写汉字）', 'Tā hěn piào liang. (xiě Hàn zì)')),
            ET('Ma mère cuisine bien.', '我/wǒ 妈妈/mā_ma 做饭/zuò_fàn 做/zuò 得/de 很/hěn 好/hǎo', '的/de 了/le 是/shì', 'On répète le verbe : 做饭做得很好.', 'Le verbe revient deux fois.', base=('我妈妈很好。（做饭）', 'Wǒ mā ma hěn hǎo. (zuò fàn)')),
            ET('Il conduit trop vite.', '他/tā 开车/kāi_chē 开/kāi 得/de 太/tài 快/kuài 了/le', '很/hěn 的/de 坐/zuò', '开车开得太快了 : le verbe se répète.', '开车, puis 开得….', base=('他太快了。（开车）', 'Tā tài kuài le. (kāi chē)')),
            ET('Elle chante bien.', '她/tā 唱歌/chàng_gē 唱/chàng 得/de 很/hěn 好听/hǎo_tīng', '的/de 好看/hǎo_kàn 是/shì', '唱歌唱得很好听 : agréable à entendre.', 'Une chanson est 好听, pas 好看.', base=('她很好听。（唱歌）', 'Tā hěn hǎo tīng. (chàng gē)'))]},
        {'type': 'ecrit', 'nom': 'b · Dire le contraire', 'consigne': C_TAPER + ['Pour nier, placez <b>不</b> au bon endroit et retirez 很.'], 'items': [
            PF('Dites que ce n’est pas le cas.', '他说得', '。', ['不快'], '说得不快. 不 se dit bú devant 快, au 4e ton.', '不 vient après 得, devant l’adjectif.', 'Tā shuō de bú kuài.', ('他说得很快。', 'Tā shuō de hěn kuài.')),
            PF('Dites que ce n’est pas le cas.', '她写得', '。', ['不好'], '写得不好. Devant 好, au 3e ton, 不 reste bù.', '不 + adjectif, sans 很.', 'Tā xiě de bù hǎo.', ('她写得很好。', 'Tā xiě de hěn hǎo.')),
            PF('Dites que ce n’est pas le cas.', '我走得', '。', ['不慢'], '走得不慢. 不 se dit bú devant 慢.', '不 + adjectif, sans 很.', 'Wǒ zǒu de bú màn.', ('我走得很慢。', 'Wǒ zǒu de hěn màn.')),
            PF('Dites que ce n’est pas le cas.', '你来得', '。', ['不晚'], '来得不晚 : « tu n’arrives pas tard ». 不 reste bù devant 晚.', '不 + adjectif, sans 很.', 'Nǐ lái de bù wǎn.', ('你来得很晚。', 'Nǐ lái de hěn wǎn.')),
            PF('Dites que ce n’est pas le cas.', '他汉字写得', '。', ['不漂亮', '不好看'], '写得不漂亮. 不 se dit bú devant 漂亮.', 'L’objet est déjà devant : il ne reste que 不 et l’adjectif.', 'Tā Hàn zì xiě de bú piào liang.', ('他汉字写得很漂亮。', 'Tā Hàn zì xiě de hěn piào liang.'))]},
        {'type': 'choisir', 'nom': 'c · Retrouver la question', 'consigne': ['Lisez la réponse, puis choisissez <b>la question</b> qu’on a posée.', 'Touchez <b>Vérifier</b>.'], 'items': [
            Q('Quelle question a-t-on posée ?', ['他教什么？', '他教得怎么样？', '他怎么教？'], 1, '教得非常好 juge sa façon d’enseigner : 教得怎么样？', 'La réponse contient 得.', hz='他教得非常好！', py='Tā jiāo de fēi cháng hǎo!', zh=True),
            Q('Quelle question a-t-on posée ?', ['她说得快不快？', '她说不说汉语？', '她快说什么？'], 0, '说得不快 répond à 说得快不快？', 'On répond sur la vitesse.', hz='她说得不快。', py='Tā shuō de bú kuài.', zh=True),
            Q('Quelle question a-t-on posée ?', ['你朋友会做饭吗？', '你朋友做什么饭？', '你朋友做饭做得怎么样？'], 2, '做得很好吃 juge le résultat.', 'On ne demande pas s’il sait, mais comment il fait.', hz='他做饭做得很好吃。', py='Tā zuò fàn zuò de hěn hǎo chī.', zh=True),
            Q('Quelle question a-t-on posée ?', ['他来得晚不晚？', '他什么时候来？', '他今天来不来？'], 0, '来得很晚 répond à 来得晚不晚？', 'La réponse juge l’heure d’arrivée, elle ne la donne pas.', hz='他经常来得很晚。', py='Tā jīng cháng lái de hěn wǎn.', zh=True),
            Q('Quelle question a-t-on posée ?', ['你写什么汉字？', '你汉字写得怎么样？', '你会写汉字吗？'], 1, '写得不太好 juge votre écriture.', '不太好 est un jugement.', hz='我写得不太好。', py='Wǒ xiě de bú tài hǎo.', zh=True)]},
        {'type': 'choisir', 'nom': 'd · Choisir la bonne forme', 'consigne': [C_FORME[0], 'Surveillez la place de l’objet et celle de 不.'], 'items': [
            Q('« Il parle très bien chinois. »', ['他说得汉语很好。', '他说汉语很好得。', '他汉语说得很好。'], 2, 'L’objet passe devant : 汉语说得很好. On peut dire aussi 说汉语说得很好.', 'Rien ne s’intercale entre 得 et le jugement.', zh=True),
            Q('« Elle ne marche pas vite. »', ['她不走得快。', '她走得不快。', '她走不得快。'], 1, '不 après 得 : 走得不快.', 'On nie la vitesse, pas la marche.', zh=True),
            Q('« Il conduit très lentement. »', ['他开车开得很慢。', '他开得车很慢。', '他开车很慢得。'], 0, 'On répète le verbe : 开车开得很慢.', 'Le verbe revient deux fois.', zh=True),
            Q('« Tu écris trop petit ! »', ['你写得很小了！', '你太写得小了！', '你写得太小了！'], 2, '太 + adjectif + 了, après 得.', '太 se colle à l’adjectif.', zh=True),
            Q('« Elle cuisine bien ? »', ['她做饭得好吗？', '她做饭做得好吗？', '她好做饭吗？'], 1, '做饭做得好吗？ : le verbe se répète devant 得.', '做饭 a déjà un objet : 饭.', zh=True),
            Q('« Il apprend vite. »', ['他学得很快。', '他很快学得。', '他学很快。'], 0, '学 + 得 + 很快. 他学很快, sans 得, est l’erreur la plus fréquente.', 'Quel petit mot accroche le jugement ?', zh=True)]},
        {'type': 'oral', 'nom': 'e · Juger au micro', 'consigne': ['Écoutez la situation et la question (bouton rouge).', 'Donnez votre jugement au micro, avec <b>verbe + 得</b>.', C_VU], 'items': [
            OQ('她一个小时走了两公里。她走得怎么样？', 'Tā yí ge xiǎo shí zǒu le liǎng gōng lǐ. Tā zǒu de zěn me yàng?', 'En une heure, elle a fait deux kilomètres à pied. Elle marche comment ?', '走得很慢', [], [('得', 'Vous employez 得'), ('慢|不快', 'Vous dites que c’est lent')], '她走得很慢。'),
            OQ('他说中文，中国人都能听懂。他中文说得怎么样？', 'Tā shuō Zhōng wén, Zhōng guó rén dōu néng tīng dǒng. Tā Zhōng wén shuō de zěn me yàng?', 'Quand il parle chinois, tous les Chinois le comprennent. Il parle comment ?', '说得很好', [], [('得', 'Vous employez 得'), ('好|不错', 'Vous dites que c’est bien')], '他中文说得很好。'),
            OQ('八点上课，他九点来了。他来得怎么样？', 'Bā diǎn shàng kè, tā jiǔ diǎn lái le. Tā lái de zěn me yàng?', 'Le cours est à huit heures, il est arrivé à neuf heures. Qu’en dites-vous ?', '来得太晚了', [], [('得', 'Vous employez 得'), ('晚', 'Vous dites que c’est tard')], '他来得太晚了。'),
            OQ('她做的菜，大家都说好吃。她做饭做得怎么样？', 'Tā zuò de cài, dà jiā dōu shuō hǎo chī. Tā zuò fàn zuò de zěn me yàng?', 'Tout le monde trouve sa cuisine bonne. Elle cuisine comment ?', '做得很好 ou 做得很好吃', [], [('得', 'Vous employez 得'), ('好', 'Vous dites que c’est bien')], '她做饭做得很好吃。'),
            OQ('老师说了三次，我都没听懂。他说得怎么样？', 'Lǎo shī shuō le sān cì, wǒ dōu méi tīng dǒng. Tā shuō de zěn me yàng?', 'Le professeur l’a dit trois fois, je n’ai pas compris. Il parle comment ?', '说得太快了 ou 说得不好', [], [('得', 'Vous employez 得'), ('快|不', 'Vous dites ce qui ne va pas')], '他说得太快了。')]}]}

S211 = 'Ajouter une remarque : <span class="zh">也, 还, 但是, 所以</span>'
ATEL3 = {'id': 'p2-lier', 'type': 'atelier', 'nom': 'Atelier : ajouter une remarque', 'court_nom': 'l’atelier 也, 还, 但是, 所以', 'sous': 'Atelier de grammaire', 'comp': 'Production écrite', 'comp_aff': 'Grammaire', 'min': 12,
    'obj': 'enchaîner deux ou trois remarques sur quelqu’un, au lieu de phrases isolées.',
    'consigne': ['Voici des phrases des avis que vous venez de lire. Les mots en bleu <b>relient</b> deux remarques.'] + C_ATEL[1:],
    'obs': [OBS('马丁', '她说得很慢。她汉字[b:也]写得很漂亮。', 'Tā shuō de hěn màn. Tā Hàn zì yě xiě de hěn piào liang.', 'Elle parle lentement. Elle écrit aussi très joliment les caractères.'), OBS('安娜', '刘老师人很好，[b:但是]她经常来得很晚。', 'Liú lǎo shī rén hěn hǎo, dàn shì tā jīng cháng lái de hěn wǎn.', 'Madame Liu est quelqu’un de bien, mais elle arrive souvent en retard.'),
            OBS('玛丽亚', '他说得太快了，[b:还]不写汉字，[b:所以]我学得很慢。', 'Tā shuō de tài kuài le, hái bù xiě Hàn zì, suǒ yǐ wǒ xué de hěn màn.', 'Il parle trop vite, et en plus il n’écrit pas les caractères, donc j’apprends lentement.')],
    'ded': [
        {'q': 'Que fait chaque mot ? Rangez-les.', 'type': 'ranger', 'morceaux': [{'h': '也', 'b': 0}, {'h': '但是', 'b': 1}, {'h': '还', 'b': 0}, {'h': '所以', 'b': 2}], 'boites': ['Ajoute', 'Oppose', 'Conclut'], 'rep': '也 et 还 ajoutent une remarque, 但是 l’oppose à la précédente, 所以 en tire la conséquence.', 'hint': 'Maria apprend lentement : est-ce une remarque de plus, ou une conséquence ?'},
        Q('Où se placent 也 et 还 ?', ['Juste devant le verbe ou sa négation, jamais en tête.', 'En tête de phrase, comme « aussi » et « en plus ».', 'En fin de phrase, juste après le jugement.'], 0, '', 'Regardez 还不写汉字 et 也写得很漂亮.', rep='Devant le verbe ou la négation : 还不写汉字, 也写得很漂亮. Jamais 也她….'),
        Q('Et 但是, 所以 ?', ['Juste devant le verbe, comme 也 et 还.', 'En tête de la seconde partie, avant le sujet.', 'Entre le sujet et l’adjectif, comme 很.'], 1, '', 'Regardez 但是她… et 所以我….', rep='En tête de la seconde partie, avant le sujet : 但是她…, 所以我….'),
        Q('Maria aurait pu écrire 也不写汉字. Que change 还 ?', ['还 met les deux défauts à égalité, sans insister.', '还 annonce que la suite sera un compliment.', '还 ajoute un défaut au premier : « et en plus ».'], 2, '', 'Elle est mécontente : empile-t-elle les reproches ?', rep='也 = pareil ; 还 = en plus. Les deux sont justes, 还 empile.')],
    'regle': {'txt': '{0} et {1} collent au verbe : ils viennent après le sujet. {2} et {3} collent à la virgule : ils viennent avant le sujet.', 'chips': ['也', '还', '但是', '所以', '和'], 'ok': ['也', '还', '但是', '所以'], 'hint': 'Dans l’ordre : deux mots d’une syllabe (也, 还), puis deux mots de deux syllabes (但是, 所以).'},
    'fiche': {'gid': 'g211', 'suite': 'la réserve et la conséquence, puis trois remarques', 'cartes': [
        CARTE('Ajouter : 也, 还', S211, 'Du même ordre, ou en plus', '也', '<span class="zh">也</span> ajoute une remarque du même ordre, <span class="zh">还</span> en empile une de plus. Tous deux se placent <b>devant le verbe</b> ; le sujet ne revient pas.',
              anim('他很高，/tā_hěn_gāo, 还/hái 戴眼镜/dài_yǎn_jìng', 'n de c', ['Une première remarque : il est grand.', 'Une deuxième : il porte des lunettes.', '还 l’ajoute à la première : « et en plus ».', '他很高，还戴眼镜。', 'Le sujet 他 ne se répète pas.']), piege='on ne dit pas <span class="zh">也她很漂亮</span> : « aussi » et « en plus » ne vont jamais en tête.'),
        CARTE('Opposer, conclure', S211, '但是, 所以', '但', '<span class="zh">但是</span> annonce une réserve, <span class="zh">所以</span> une conséquence. Ils ouvrent la seconde partie, <b>avant le sujet</b>.',
              anim('她说得很慢，/tā_shuō_de_hěn_màn, 所以/suǒ_yǐ 我都能听懂/wǒ_dōu_néng_tīng_dǒng', 'n de c', ['Un fait : elle parle lentement.', 'Ce qui en découle : je comprends tout.', '所以 tire la conséquence.', '她说得很慢，所以我都能听懂。', 'Le nouveau sujet 我 vient après 所以.']), [M('他人很好，但是走得太慢了。', 'Tā rén hěn hǎo, dàn shì zǒu de tài màn le.', 'Il est gentil, mais il marche trop lentement.')]),
        CARTE('Trois remarques', S211, 'Enchaîner', '还', 'D’abord ce qui va ensemble (<span class="zh">也, 还</span>), puis la réserve (<span class="zh">但是</span>), enfin la conséquence (<span class="zh">所以</span>). À l’oral, la réserve s’adoucit : <span class="zh">人挺好的，就是有点儿磨蹭</span>. Vous entendrez aussi <span class="zh">可是</span>, de même sens que 但是.',
              ex=[M('她很年轻，也很热情，但是经常来得很晚。', 'Tā hěn nián qīng, yě hěn rè qíng, dàn shì jīng cháng lái de hěn wǎn.', 'Elle est jeune, chaleureuse aussi, mais elle arrive souvent en retard.')])]},
    'etapes': [
        {'type': 'choisir', 'nom': 'a · Choisir le lien', 'consigne': ['Lisez les deux remarques. Quel mot va dans le trou : il <b>ajoute</b>, <b>oppose</b> ou <b>conclut</b> ?', 'Touchez votre réponse, puis <b>Vérifier</b>.'], 'items': [
            Q('她很高，___很瘦。', ['但是', '也', '所以'], 1, 'Deux traits du même ordre : 也.', 'Deux traits physiques, côte à côte.', zh=True), Q('他教得很好，___太贵了。', ['但是', '还', '所以'], 0, 'Une qualité, puis un défaut : 但是.', 'La seconde remarque va-t-elle dans le même sens ?', zh=True),
            Q('老师说得太快了，___我没听懂。', ['但是', '也', '所以'], 2, 'Ne pas comprendre est la conséquence : 所以.', 'L’une est la cause de l’autre.', zh=True), Q('我戴眼镜，我妹妹___戴眼镜。', ['也', '还', '但是'], 0, 'Le sujet change, la remarque est la même : 也, « aussi ».', '« Ma sœur aussi ».', zh=True),
            Q('她会说英语，___会说法语。', ['所以', '但是', '还'], 2, 'Une langue de plus : 还, « et en plus ».', 'On empile les compétences.', zh=True), Q('他个子不高，___跑得很快。', ['所以', '但是', '也'], 1, 'On ne s’y attend pas : 但是.', 'Est-ce surprenant ?', zh=True),
            Q('她的包很大，___她走得很慢。', ['所以', '还', '也'], 0, 'Le sac explique la lenteur : 所以.', 'C’est l’explication de Xiao Zhou.', zh=True), Q('他不胖，___不瘦。', ['但是', '也', '所以'], 1, '不…，也不… : « ni… ni… ».', '« Ni… ni… ».', zh=True)]},
        {'type': 'ordre', 'nom': 'b · Placer le mot', 'consigne': C_ORDRE, 'items': [
            ET('Il est grand, et il porte aussi des lunettes.', '他/tā 很/hěn 高/gāo 还/hái 戴/dài 眼镜/yǎn_jìng', '和/hé 但是/dàn_shì 有/yǒu', '还 devant le verbe 戴.', '« Aussi » vient devant le verbe.'), ET('Ma petite sœur aussi parle vite.', '我/wǒ 妹妹/mèi_mei 也/yě 说/shuō 得/de 很/hěn 快/kuài', '还/hái 和/hé 的/de', '也 devant le verbe 说, après le sujet.', 'D’abord la personne, puis « aussi ».'),
            ET('Elle est gentille, mais elle est trop occupée.', '她/tā 人/rén 很/hěn 好/hǎo 但是/dàn_shì 她/tā 太/tài 忙/máng 了/le', '也/yě 所以/suǒ_yǐ 是/shì', '人很好，但是她太忙了 : 但是 avant le sujet.', '但是 ouvre la seconde partie.'), ET('Il arrive tard, donc nous l’attendons.', '他/tā 来/lái 得/de 很/hěn 晚/wǎn 所以/suǒ_yǐ 我们/wǒ_men 等/děng 他/tā', '但是/dàn_shì 的/de 也/yě', '所以 avant le nouveau sujet 我们.', '所以, puis « nous ».'),
            ET('Elle n’est ni vieille ni jeune.', '她/tā 不/bù 老/lǎo 也/yě 不/bù 年轻/nián_qīng', '和/hé 没/méi 还/hái', '不老，也不年轻.', '« Ni… ni… » : 不…，也不….', ['她不年轻也不老']), ET('Il n’écrit pas les caractères, et en plus il parle trop vite.', '他/tā 不/bù 写/xiě 汉字/Hàn_zì 还/hái 说/shuō 得/de 太/tài 快/kuài 了/le', '和/hé 但是/dàn_shì 很/hěn', '还 ajoute un reproche : 还说得太快了.', 'On empile deux défauts.')]},
        {'type': 'ordre', 'nom': 'c · Enchaîner trois remarques', 'sur': 'Réunissez les trois phrases', 'consigne': ['On vous donne trois phrases isolées. Faites-en <b>une seule</b>, bien reliée, avec les étiquettes.', 'Ici, les morceaux de phrase sont entiers : à vous de choisir <b>les liens</b> et leur place. Deux étiquettes sont en trop.'], 'items': [
            ET('Elle est jeune et chaleureuse, mais elle arrive tard.', '她很年轻/tā_hěn_nián_qīng 也/yě 很热情/hěn_rè_qíng 但是/dàn_shì 来得很晚/lái_de_hěn_wǎn', '所以/suǒ_yǐ 和/hé', 'Deux qualités avec 也, puis la réserve avec 但是.', 'Qu’est-ce qui va ensemble ? Qu’est-ce qui s’oppose ?', base=('她很年轻。她很热情。她来得很晚。', 'Tā hěn nián qīng. Tā hěn rè qíng. Tā lái de hěn wǎn.')),
            ET('Il parle trop vite, en plus il n’écrit pas, donc je ne comprends pas.', '他说得太快了/tā_shuō_de_tài_kuài_le 还/hái 不写汉字/bù_xiě_Hàn_zì 所以/suǒ_yǐ 我不懂/wǒ_bù_dǒng', '但是/dàn_shì 和/hé', 'Deux défauts avec 还, puis la conséquence avec 所以.', 'La troisième phrase est une conséquence.', base=('他说得太快了。他不写汉字。我不懂。', 'Tā shuō de tài kuài le. Tā bù xiě Hàn zì. Wǒ bù dǒng.')),
            ET('Elle porte un gros sac, donc elle marche lentement, mais elle est contente.', '她的包很大/tā_de_bāo_hěn_dà 所以/suǒ_yǐ 走得很慢/zǒu_de_hěn_màn 但是/dàn_shì 她很高兴/tā_hěn_gāo_xìng', '也/yě 还/hái', '所以 pour le résultat, 但是 pour la surprise.', 'D’abord une conséquence, puis une opposition.', base=('她的包很大。她走得很慢。她很高兴。', 'Tā de bāo hěn dà. Tā zǒu de hěn màn. Tā hěn gāo xìng.')),
            ET('Les cours sont intéressants et pas chers, donc j’aime beaucoup.', '课很有意思/kè_hěn_yǒu_yì_si 也/yě 不贵/bú_guì 所以/suǒ_yǐ 我很喜欢/wǒ_hěn_xǐ_huan', '但是/dàn_shì 和/hé', '也 pour la seconde qualité, 所以 pour la conclusion.', 'Deux bons points, puis une conclusion.', base=('课很有意思。课不贵。我很喜欢。', 'Kè hěn yǒu yì si. Kè bú guì. Wǒ hěn xǐ huan.')),
            ET('Mon ami est blond et porte des lunettes, mais il n’est pas français.', '我朋友是金头发/wǒ_péng_you_shì_jīn_tóu_fa 还/hái 戴眼镜/dài_yǎn_jìng 但是/dàn_shì 他不是法国人/tā_bú_shì_Fǎ_guó_rén', '所以/suǒ_yǐ 和/hé', '还 ajoute un trait, 但是 contredit ce qu’on imaginait.', 'Qu’est-ce qu’on pourrait croire, à tort ?', base=('我朋友是金头发。他戴眼镜。他不是法国人。', 'Wǒ péng you shì jīn tóu fa. Tā dài yǎn jìng. Tā bú shì Fǎ guó rén.'))]},
        {'type': 'oral', 'nom': 'd · Réagir au micro', 'consigne': ['Écoutez la remarque (bouton rouge), puis <b>ajoutez-en une</b> sur la même personne, avec le lien demandé.', 'Parlez au micro. Votre remarque peut être inventée.', C_VU], 'items': [
            OQ('他个子很高。', 'Tā gè zi hěn gāo.', 'Il est grand.', 'une remarque du même ordre, avec 也 ou 还', [('physique', 'Vous ajoutez un trait physique')], [('也|还', 'Vous employez 也 ou 还')], '他也很瘦。', sur='Ajoutez un trait avec 也 ou 还', aide='Par exemple sur ses cheveux, sa silhouette, ses lunettes.'),
            OQ('刘老师教得很好。', 'Liú lǎo shī jiāo de hěn hǎo.', 'Madame Liu enseigne bien.', 'une réserve, avec 但是', [], [('但是|可是|就是', 'Vous employez 但是')], '但是她经常来得很晚。', sur='Ajoutez une réserve avec 但是'),
            OQ('她说得太快了。', 'Tā shuō de tài kuài le.', 'Elle parle trop vite.', 'une conséquence, avec 所以', [], [('所以', 'Vous employez 所以')], '所以我没听懂。', sur='Ajoutez une conséquence avec 所以'),
            OQ('我朋友会说英语。', 'Wǒ péng you huì shuō Yīng yǔ.', 'Mon ami parle anglais.', 'une compétence de plus, avec 还', [], [('还|也', 'Vous employez 还 ou 也')], '他还会说法语。', sur='Ajoutez « et en plus » avec 还'),
            OQ('他人挺好的。', 'Tā rén tǐng hǎo de.', 'Il est sympa.', 'une petite réserve, avec 就是有点儿 ou 但是有点儿', [], [('就是|但是', 'Vous nuancez avec 就是 ou 但是')], '就是有点儿磨蹭。', sur='Ajoutez une petite réserve, comme entre amis')]}]}

CHASSE2 = {'id': 'p2-chasse', 'type': 'qcm', 'vf': 1, 'nom': 'Chasse aux erreurs', 'court_nom': 'la chasse aux erreurs', 'sous': 'Retenir', 'comp': 'Compréhension écrite', 'comp_aff': 'Grammaire', 'min': 4,
    'obj': 'repérer les erreurs typiques d’un francophone qui juge une action.', 'revoir': 'la place de 得 et de 不', 'consigne': ['Lucas a écrit douze phrases pour s’entraîner : <b>quatre sont fautives</b>.'] + C_CHASSE, 'items': [
        CH('她说得很慢。', 'Tā shuō de hěn màn.', 'Verbe + 得 + jugement : c’est juste.', 'Y a-t-il 得 après le verbe ?'),
        CH('他说得汉语很好。', 'Tā shuō de Hàn yǔ hěn hǎo.', 'L’objet ne peut pas suivre 得. On dit 他汉语说得很好, ou 他说汉语说得很好.', 'Où est l’objet ?', ([('他得说汉语很好。', 'Tā de shuō Hàn yǔ hěn hǎo.'), ('他说汉语很好得。', 'Tā shuō Hàn yǔ hěn hǎo de.'), ('他汉语说得很好。', 'Tā Hàn yǔ shuō de hěn hǎo.')], 2)),
        CH('他跑步跑得很快。', 'Tā pǎo bù pǎo de hěn kuài.', 'Le verbe se répète devant 得 : c’est juste.', 'Le verbe 跑 apparaît deux fois : est-ce normal ?'),
        CH('我走得不快。', 'Wǒ zǒu de bú kuài.', '不 nie le jugement, après 得.', 'Où est 不 ?'),
        CH('她不说得快。', 'Tā bù shuō de kuài.', '不 va après 得, devant l’adjectif : 她说得不快.', 'Que nie-t-on : l’action, ou la vitesse ?', ([('她说得不快。', 'Tā shuō de bú kuài.'), ('她说不得快。', 'Tā shuō bù de kuài.'), ('她不快说得。', 'Tā bú kuài shuō de.')], 0)),
        CH('你的家教教得怎么样？', 'Nǐ de jiā jiào jiāo de zěn me yàng?', '怎么样 prend la place du jugement.', 'Où irait la réponse ?'),
        CH('他汉字写得很漂亮。', 'Tā Hàn zì xiě de hěn piào liang.', 'L’objet est devant le verbe : c’est juste.', 'L’objet est-il bien placé ?'),
        CH('他跑很快。', 'Tā pǎo hěn kuài.', 'Il manque 得 entre le verbe et le jugement : 他跑得很快.', 'Qu’est-ce qui relie le verbe et le jugement ?', ([('他跑是很快。', 'Tā pǎo shì hěn kuài.'), ('他跑得很快。', 'Tā pǎo de hěn kuài.'), ('他很快跑得。', 'Tā hěn kuài pǎo de.')], 1)),
        CH('你说得太快了！', 'Nǐ shuō de tài kuài le!', '太…了 après 得 : c’est juste.', 'C’est la phrase de Dawei, à la gare.'),
        CH('她不说英语。', 'Tā bù shuō Yīng yǔ.', 'Ici, on nie l’action : 不 devant le verbe, sans 得.', 'Y a-t-il un jugement dans cette phrase ?'),
        CH('我写汉字得很漂亮。', 'Wǒ xiě Hàn zì de hěn piào liang.', '得 doit suivre un verbe, pas un nom : 我汉字写得很漂亮, ou 我写汉字写得很漂亮.', 'Quel mot précède 得 ?', ([('我写得汉字很漂亮。', 'Wǒ xiě de Hàn zì hěn piào liang.'), ('我汉字得写很漂亮。', 'Wǒ Hàn zì de xiě hěn piào liang.'), ('我写汉字写得很漂亮。', 'Wǒ xiě Hàn zì xiě de hěn piào liang.')], 2)),
        CH('我的家教教得很好，但是来得很晚。', 'Wǒ de jiā jiào jiāo de hěn hǎo, dàn shì lái de hěn wǎn.', 'Deux jugements reliés par 但是 : c’est juste.', 'Vérifiez chaque moitié.')]}

RELIER2 = {'id': 'p2-relier', 'type': 'relier', 'nom': 'Caractère, pinyin, sens : 快 / 块', 'court_nom': 'caractère, pinyin, sens', 'sous': 'Caractère, pinyin, sens', 'comp': 'Compréhension écrite', 'comp_aff': 'Lexique et tons', 'min': 4,
    'obj': 'reconnaître les mots des avis et distinguer deux caractères de même son.', 'revoir': '快 et 块', 'consigne': C_RELIER,
    'groupes': [[M('家教', 'jiā jiào', 'professeur particulier'), M('教', 'jiāo', 'enseigner'), M('慢', 'màn', 'lent'), M('坏', 'huài', 'mauvais, méchant'), M('时间', 'shí jiān', 'temps, durée')],
                [M('快', 'kuài', 'rapide'), M('长', 'cháng', 'long'), M('便宜', 'pián yi', 'bon marché'), M('经常', 'jīng cháng', 'souvent'), M('牛', 'niú', 'trop fort ! (oral)')],
                [M('块', 'kuài', 'yuan (à l’oral)'), M('年轻', 'nián qīng', 'jeune'), M('有意思', 'yǒu yì si', 'intéressant'), M('厉害', 'lì hai', 'très fort, impressionnant'), M('汉字', 'Hàn zì', 'caractère chinois')]],
    'indice': 'Les traits en pointillés rouges sont à revoir. Touchez le mot pour l’entendre. 快 a la clé 忄 du cœur, 块 la clé 土 de la terre.', 'bravo': '快 (rapide) et 块 (morceau, yuan) se disent tous deux kuài : 夬 donne le son, la clé donne le sens.'}

def EC(hz, py, o, a, why):
    return Q('Qu’avez-vous entendu ?', o, a, why, 'Réécoutez la fin de la phrase : le jugement vient après 得.', hz=hz, py=py, cache=1)
ECOUTE2 = {'id': 'p2-ecoute', 'type': 'choisir', 'nom': 'Écouter, puis choisir le sens', 'court_nom': 'écouter, puis choisir', 'sous': 'Écouter et choisir', 'comp': 'Compréhension orale', 'min': 4, 'obj': 'saisir à l’oreille un jugement et son petit mot de liaison.', 'revoir': '快, 慢 et la négation',
    'consigne': ['Touchez le haut-parleur : vous entendez un avis, <b>sans le voir</b>. Réécoutez autant que vous voulez.', 'Choisissez ce qu’il veut dire, puis <b>Vérifier</b>. La phrase s’affiche avec la correction.'], 'items': [
        EC('他说得不快。', 'Tā shuō de bú kuài.', ['Il parle trop vite.', 'Il ne parle pas vite.', 'Il parle très vite.'], 1, '不快 bú kuài : pas vite.'), EC('他的家教教得不太好。', 'Tā de jiā jiào jiāo de bú tài hǎo.', ['Son professeur n’enseigne pas très bien.', 'Son professeur enseigne vraiment bien.', 'Son professeur n’enseigne plus du tout.'], 0, '不太好 : « pas très bien », une critique polie.'),
        EC('他来得很晚。', 'Tā lái de hěn wǎn.', ['Il marche lentement.', 'Il repart très tard.', 'Il arrive très tard.'], 2, '来 + 得 + 很晚 : arriver tard.'), EC('我学得很慢，但是我很喜欢中文。', 'Wǒ xué de hěn màn, dàn shì wǒ hěn xǐ huan Zhōng wén.', ['J’apprends vite, donc j’aime beaucoup le chinois.', 'J’apprends lentement, mais j’aime le chinois.', 'J’apprends lentement, donc je n’aime pas ça.'], 1, '但是 : malgré la lenteur.'),
        EC('她汉字写得真漂亮！', 'Tā Hàn zì xiě de zhēn piào liang!', ['Elle écrit vraiment bien les caractères !', 'Elle connaît beaucoup de caractères !', 'Elle lit vraiment vite les caractères !'], 0, '写得真漂亮 : 真, « vraiment ».'), EC('这个家教人很好，课也很便宜。', 'Zhè ge jiā jiào rén hěn hǎo, kè yě hěn pián yi.', ['Le professeur est gentil, mais le cours est cher.', 'Le professeur est gentil, donc je prends le cours.', 'Le professeur est gentil, et c’est bon marché.'], 2, '也 : une deuxième qualité. 便宜 : bon marché.'),
        EC('他说得太快了，所以我没听懂。', 'Tā shuō de tài kuài le, suǒ yǐ wǒ méi tīng dǒng.', ['Il parlait trop vite, donc je n’ai pas compris.', 'Il parlait très vite, mais j’ai tout compris.', 'Il parlait trop bas, donc je n’ai rien entendu.'], 0, '所以我没听懂 : donc je n’ai pas compris.'), EC('你跑得快不快？', 'Nǐ pǎo de kuài bu kuài?', ['Est-ce que tu pars bientôt ?', 'Est-ce que tu cours vite ?', 'Pourquoi cours-tu si vite ?'], 1, '快不快 : une question « oui ou non ».'),
        EC('她做饭做得很好吃，还做得很快。', 'Tā zuò fàn zuò de hěn hǎo chī, hái zuò de hěn kuài.', ['Elle cuisine bien, mais très lentement.', 'Elle mange bien, et en plus très vite.', 'Elle cuisine bien, et en plus très vite.'], 2, '还 ajoute : « et en plus ».'), EC('张老师人不坏，就是有点儿磨蹭。', 'Zhāng lǎo shī rén bú huài, jiù shì yǒu diǎnr mó ceng.', ['Monsieur Zhang est gentil, juste un peu lent.', 'Monsieur Zhang est méchant, et en plus lent.', 'Monsieur Zhang est gentil et toujours pressé.'], 0, '就是有点儿 : « c’est juste qu’il est un peu… ». 磨蹭 : qui traîne.'),
        EC('他中文说得牛！', 'Tā Zhōng wén shuō de niú!', ['Il parle chinois beaucoup trop vite.', 'Il parle chinois comme un chef !', 'Il ne parle pas encore chinois.'], 1, '牛, très familier : « trop fort ! ». Neutre : 说得很好.'), EC('她走得不快，也不慢。', 'Tā zǒu de bú kuài, yě bú màn.', ['Elle marche vite, pas lentement.', 'Elle ne marche plus du tout.', 'Elle ne marche ni vite ni lentement.'], 2, '不…，也不… : ni… ni….')]}

TRAD2 = {'id': 'p2-trad', 'type': 'ordre', 'nom': 'Traduire en chinois, avec des étiquettes', 'court_nom': 'traduire en chinois', 'sous': 'Retenir', 'comp': 'Production écrite', 'comp_aff': 'Traduire', 'min': 7, 'obj': 'réunir la description et les jugements dans des phrases nouvelles.', 'revoir': '坏, 胖 et les couleurs',
    'consigne': C_ORDRE, 'note': 'Sous chaque étiquette, le pinyin du mot seul ; dans la phrase, 不 se dit bú devant un 4e ton.', 'items': [
        ET('Je cherche un professeur particulier de chinois.', '我/wǒ 想/xiǎng 找/zhǎo 一个/yí_ge 汉语/Hàn_yǔ 家教/jiā_jiào', '的/de 老/lǎo 是/shì', '汉语家教 : 汉语 dit de quelle sorte il s’agit, sans 的.', 'Le mot qui précise vient devant.'),
        ET('Ton professeur particulier est jeune ?', '你/nǐ 的/de 家教/jiā_jiào 年轻/nián_qīng 吗/ma', '是/shì 有/yǒu 老/lǎo', 'Avec 吗, l’adjectif peut rester seul, sans 很.', 'Une question « oui ou non ».', ['你的家教年轻吗']),
        ET('Il n’est pas méchant, mais il parle trop vite.', '他/tā 人/rén 不/bù 坏/huài 但是/dàn_shì 说/shuō 得/de 太/tài 快/kuài 了/le', '的/de 所以/suǒ_yǐ 很/hěn', '人不坏 : « pas méchant ». 不 se dit bú devant 坏.', 'Comme l’avis de Maria.'),
        ET('Elle n’est ni ronde ni mince.', '她/tā 不/bù 胖/pàng 也/yě 不/bù 瘦/shòu', '和/hé 很/hěn 没/méi', '不胖，也不瘦.', '« Ni… ni… » : 不…，也不….', ['她不瘦也不胖']),
        ET('Son professeur particulier porte des lunettes.', '他/tā 的/de 家教/jiā_jiào 戴/dài 眼镜/yǎn_jìng', '有/yǒu 眼睛/yǎn_jing 是/shì', '戴眼镜. 眼睛, ce sont les yeux.', 'Porter, pour des lunettes.'),
        ET('J’aime le vert, et aussi le marron.', '我/wǒ 喜欢/xǐ_huan 绿色/lǜ_sè 也/yě 喜欢/xǐ_huan 咖啡色/kā_fēi_sè', '和/hé 的/de 很/hěn', 'On répète le verbe après 也.', '« Et aussi » : 也 + verbe.', ['我喜欢咖啡色也喜欢绿色', '我喜欢绿色和咖啡色', '我喜欢咖啡色和绿色']),
        ET('Mon téléphone est en panne.', '我/wǒ 的/de 手机/shǒu_jī 坏/huài 了/le', '不/bù 是/shì 很/hěn', '坏了 : « s’est abîmé, est en panne ». 坏 ne se dit pas que des gens.', '« Être devenu mauvais » : l’adjectif et 了.'),
        ET('Il a les yeux marron, pas noirs.', '他/tā 的/de 眼睛/yǎn_jing 是/shì 咖啡色/kā_fēi_sè 的/de 不/bù 是/shì 黑色/hēi_sè 的/de', '很/hěn 有/yǒu', 'Deux fois 是 + couleur + 的.', 'Le même moule, deux fois.', ['他的眼睛不是黑色的是咖啡色的']),
        ET('Mon petit frère est rond, mais il court vite.', '我/wǒ 弟弟/dì_di 很/hěn 胖/pàng 但是/dàn_shì 跑/pǎo 得/de 很/hěn 快/kuài', '所以/suǒ_yǐ 的/de 是/shì', 'Une description, puis un jugement avec 得.', 'Deux parties, reliées par 但是.'),
        ET('Ses cheveux sont blonds, ses yeux sont verts.', '她/tā 的/de 头发/tóu_fa 是/shì 金色/jīn_sè 的/de 眼睛/yǎn_jing 是/shì 绿色/lǜ_sè 的/de', '很/hěn 有/yǒu', 'Deux couleurs, deux fois 是…的.', 'D’abord les cheveux, puis les yeux.'),
        ET('Il n’est pas méchant, juste un peu lambin.', '他/tā 人/rén 不/bù 坏/huài 就是/jiù_shì 有点儿/yǒu_diǎnr 磨蹭/mó_ceng', '一点儿/yì_diǎnr 很/hěn 还/hái', '就是有点儿… : la réserve adoucie de l’oral. 一点儿 ne se met pas devant un adjectif.', '« C’est juste que » : 就是.'),
        ET('Les professeurs particuliers ne sont pas chers ici.', '这儿/zhèr 的/de 家教/jiā_jiào 不/bù 贵/guì', '很/hěn 是/shì 坏/huài', '这儿的家教 : « les professeurs d’ici ». 不 se dit bú devant 贵.', 'Ce qui précise vient devant : « d’ici ».'),
        ET('Elle a les cheveux châtains, pas blonds.', '她/tā 的/de 头发/tóu_fa 是/shì 咖啡色/kā_fēi_sè 的/de 不/bù 是/shì 金色/jīn_sè 的/de', '很/hěn 有/yǒu', 'Deux fois 是 + couleur + 的.', 'Le même moule, deux fois.', ['她的头发不是金色的是咖啡色的']),
        ET('Mon père est un peu rond, mais il n’est pas méchant.', '我/wǒ 爸爸/bà_ba 有点儿/yǒu_diǎnr 胖/pàng 但是/dàn_shì 人/rén 不/bù 坏/huài', '一点儿/yì_diǎnr 所以/suǒ_yǐ 的/de', '有点儿胖 : la remarque adoucie. 人不坏 : pas méchant.', 'Deux parties, reliées par 但是.'),
        ET('Tu préfères le marron ou le noir ?', '你/nǐ 喜欢/xǐ_huan 咖啡色/kā_fēi_sè 还是/hái_shi 黑色/hēi_sè', '和/hé 的/de 吗/ma', '还是 pose un choix. Pas de 吗 à la fin.', '« Ou », dans une question.', ['你喜欢黑色还是咖啡色']),
        ET('Mon sac est marron.', '我/wǒ 的/de 包/bāo 是/shì 咖啡色/kā_fēi_sè 的/de', '很/hěn 有/yǒu 色/sè', '是 + couleur + 的.', 'La couleur se place entre 是 et 的.'),
        ET('Il n’est pas rond, et ses cheveux ne sont pas blonds non plus.', '他/tā 不/bù 胖/pàng 头发/tóu_fa 也/yě 不/bù 是/shì 金色/jīn_sè 的/de', '还/hái 很/hěn 没/méi', '也不 : « non plus ». 也 se place devant 不.', '« Non plus » : 也不.')]}

P2 = {'id': 'p2', 'titre': 'Sur une appli', 'meta': 'Écrit · ≈ 65 min', 'desc': 'Lucas lit une page sur son téléphone avant de se décider.',
      'fin': 'Vous savez dire ce que quelqu’un fait bien ou mal, et enchaîner plusieurs remarques.',
      'doc': {'nature': 'ecrit', 'perso': [MARTIN, ANNA, TOM, MARIA], 'lignes': D2, 'blocs': BLOCS2},
      'ouvre': {'mots': [], 'mots_aff': [M('家教', 'jiā jiào', 'professeur particulier'), M('快', 'kuài', 'rapide'), M('慢', 'màn', 'lent'), M('坏', 'huài', 'mauvais'), M('厉害', 'lì hai', 'très fort'), M('牛', 'niú', 'trop fort · oral')], 'chars': ['慢', '坏', '厉'],
                'gram': ['g302', 'g211'], 'gram_aff': [{'nom': '得', 'fr': 'juger une action'}, {'nom': '也, 还, 但是, 所以', 'fr': 'enchaîner'}]},
      'acts': [INTRO2, GLOB2, FICHE2, VF2, REP2, ATEL2, ATEL3, CHASSE2, RELIER2, TRAD2, ECOUTE2]}
