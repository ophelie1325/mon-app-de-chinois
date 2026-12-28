# -*- coding: utf-8 -*-
"""De 2017 à 2021 (module 13B). Texte : textes/module-13B-2017-2021.md."""
from hist_lib import Module
from fonds import asie, fond_aj, lieua, lieuj, habiller, photo, oeuvre, WM, CC0, BYSA, BYSA2, BYSA3, BY2, BY3, BY4, DP, commons
LEX = {
'许章润': ('Xǔ Zhāngrùn', 'Xu Zhangrun, professeur de droit à Pékin.', 'n'), '华为': ('Huáwéi', 'Huawei, entreprise de téléphones et de réseaux.', 'n'),
'双循环': ('shuāng xúnhuán', 'La « double circulation » : compter davantage sur les acheteurs chinois, sans fermer la porte à l’étranger.', 'n'),
'战狼': ('Zhànláng', '« Loup guerrier », film d’action chinois.', 'n'), '新疆': ('Xīnjiāng', 'Le Xinjiang, région du Nord-Ouest.', 'n'), '维吾尔族': ('Wéiwú’ěrzú', 'Les Ouïghours, musulmans de langue turque.', 'n'),
'李文亮': ('Lǐ Wénliàng', 'Li Wenliang, ophtalmologue à Wuhan.', 'n'), '武汉': ('Wǔhàn', 'Wuhan, grande ville du centre de la Chine.', 'n'), '方方': ('Fāng Fāng', 'Fang Fang, romancière de Wuhan.', 'n'),
'健康码': ('jiànkāng mǎ', 'le code de santé', 'm'),
'环': ('huán', 'l’anneau, la boucle', 'm'), '王': ('wáng', 'Le roi ; ici, l’élément du jade.', 'n'), '环保': ('huánbǎo', 'l’écologie', 'm'), '循环': ('xúnhuán', 'la circulation', 'm'),
'战': ('zhàn', 'combattre', 'm'), '戈': ('gē', 'La hallebarde.', 'n'), '占': ('zhàn', 'Occuper ; ici, il donne le son.', 'n'), '戰': ('zhàn', 'Forme traditionnelle de 战.', 'n'), '战争': ('zhànzhēng', 'la guerre', 'm'), '挑战': ('tiǎozhàn', 'le défi', 'm'),
'内卷': ('nèijuǎn', 'la course épuisante où personne ne gagne', 'm'), '躺平': ('tǎngpíng', 's’allonger à plat, refuser la course', 'm'), '大白': ('dàbái', 'Le « grand blanc » : l’agent en combinaison, pendant la pandémie.', 'n'), '脱钩': ('tuōgōu', 'se séparer économiquement d’un pays', 'm'),
'粤港澳': ('Yuè-Gǎng-Ào', 'Guangdong, Hong Kong et Macao.', 'n'),
# lieux des cartes
'乌鲁木齐': ('Wūlǔmùqí', 'Urumqi, capitale du Xinjiang.', 'n'), '昆明': ('Kūnmíng', 'Kunming, capitale du Yunnan.', 'n'), '北京': ('Běijīng', 'Pékin, la capitale.', 'n'),
'香港': ('Xiānggǎng', 'Hong Kong.', 'n'), '澳门': ('Àomén', 'Macao.', 'n'),
}
M = Module('xi2', 'module-13B-2017-2021.md', LEX, montre='3', titre='De 2017 à 2021', sous='Quatre années de crises, vues par ceux qui les ont vécues')
B = lambda t, v, n: [t, v, n]

# photos : fiches lues, images regardées
F = lambda n: WM + n.replace(' ', '_').replace("'", '%27').replace('"', '%22').replace('?', '%3F').replace('&', '%26')
V = lambda i, alt, leg, titre, lic=DP, auteur='', coupe=False: oeuvre(i, alt, leg, commons(auteur, coupe), F(titre), lic)
LIBRE = ('usage libre accordé par l’auteur', '')
COPER = ('données Copernicus modifiées, 2021', 'https://sentinels.copernicus.eu/web/sentinel/terms-conditions')
M.poser('1.1', 0, photo('Le jour du vote', V('anp-2018', 'Une immense salle rouge vue de haut, pleine de députés ; au premier plan, des photographes avec de gros objectifs.', 'Pékin, le 11 mars 2018 : l’Assemblée nationale populaire vote la révision de la Constitution.', '2018-03-11 第十三届全国人民代表大会第一次会议表决修宪案.jpg', auteur='Ye Bing, Voice of America')))
M.poser('1.2', 2, photo('Huawei, à Shenzhen', V('huawei-shenzhen', 'Un grand immeuble de verre courbe, derrière une pelouse et des arbres.', 'Un immeuble de bureaux de l’entreprise, en novembre 2017.', 'HuaweiShenzhen.jpg', CC0, 'Raysonho')))
M.poser('1.3', 2, photo('« Arrêtez la haine contre les Asiatiques »', V('stop-asian-hate', 'Des pancartes plantées dans l’herbe, écrites à la main en anglais.', 'Des pancartes à un rassemblement, dans le New Jersey, aux États-Unis, en mars 2021.', 'Stop the hate against Asians (51007749385).jpg', BY2, 'George Lou')))
M.poser('2.1', 1, photo('Une avenue pleine', V('hk-16-juin', 'Vue du ciel : entre les immeubles, une foule sombre remplit toute la rue, aussi loin que l’on voit.', 'Le 16 juin 2019, dans le quartier de Wan Chai.', 'Demonstration against extradition bill aerial view from Wan Chai Hennessy Road 20190616.jpg', BYSA, 'Wpcpey')),
  photo('Dire ce que l’on veut, sur un mur', V('hk-lennon', 'Le soir, des piliers et une rampe couverts de centaines de petits papiers de couleur.', 'Juillet 2019 : des habitants collent des messages près d’une station de métro. On appelle cela un « mur Lennon ».', '2019-07-20 Lennon Wall near Lok Fu MTR station.jpg', CC0, 'SCP-2000')))
M.poser('2.1', 2, photo('Le gaz et le feu', V('hk-gaz', 'Une large avenue entre des tours ; des nuages de fumée blanche au milieu des gens.', 'Le 12 juin 2019 : du gaz lacrymogène sur une grande avenue du centre.', 'Harcourt Road tear smoke view1 20190612.jpg', BYSA, 'Wpcpey'),
  V('hk-polyu', 'La nuit, un escalier couvert d’objets en feu.', 'Le 18 novembre 2019 : des étudiants retirés dans une université brûlent leurs barricades.', 'HKPU Entrance with fire 20191118.jpg', BY4, 'Pakkin Leung')),
  photo('Des deux côtés, des victimes', V('hk-yuen-long', 'Image un peu floue : dans une gare, des hommes en tee-shirt blanc devant les portes d’un train.', 'Le 21 juillet 2019, à la gare de Yuen Long : des hommes en blanc attaquent des passagers.', 'Yuen Long Station White Tee people attack citizen in platform 20190721.png', LIBRE, 'Stand News'),
  V('hk-luo', 'Des gens accrochent des affiches de deuil et des photos à une grille.', 'Mai 2020 : des habitants rendent hommage à l’agent d’entretien tué par une brique.', '民众悼念罗伯.jpg', BY3, 'China News Service')))
M.poser('2.1', 3, photo('Une longue file pour voter', V('hk-vote-2019', 'Une place entre des immeubles et une colline verte ; une très longue file de gens fait plusieurs tours.', 'Le 24 novembre 2019, devant un bureau de vote.', 'Lek Yuen Community Hall Polling Station queue 20191124.jpg', BY4, 'Wpcpey')))
M.poser('2.2', 0, photo('Le lendemain de la loi', V('hk-1er-juillet-2020', 'Une rue pleine de gens masqués ; l’un tient un drapeau noir écrit en chinois et en anglais.', 'Le 1er juillet 2020 : des habitants manifestent. Le slogan du drapeau, « Libérez Hong Kong, révolution de notre temps », est, pour les autorités, un appel à l’indépendance.', '1 july 2020 implementation Hong Kong Law streets in Causeway Bay.jpg', auteur='Iris Tong, Voice of America')))
M.poser('2.2', 1, photo('Le dernier numéro d’un journal', V('hk-apple-daily', 'La nuit, un homme charge des piles de journaux dans un camion.', 'Juin 2021 : on charge le dernier numéro d’Apple Daily, le journal de Jimmy Lai.', 'Apple Daily ready deliver 20210624.png', LIBRE, 'Stand News')))
M.poser('2.2', 2, photo('Un tribunal de Hong Kong', V('hk-cour', 'L’entrée d’un bâtiment de brique rouge, avec des colonnes et un emblème rond.', 'L’entrée de la Cour d’appel final, en 2006.', 'Court of Final Appeal.jpg', BYSA3, 'Simon Shek')))
M.poser('2.2', 4, photo('Hong Kong britannique, en mai 1967', V('hk-1967', 'Photo en couleurs : une rangée de policiers face à des manifestants, au bord d’une route ; des camions derrière.', 'Des policiers face à des manifestants.', '1967 Hong Kong riots-Communists and Police.jpg', BYSA2, 'Roger Wollstadt')))
M.poser('2.3', 1, photo('Urumqi, le 7 juillet 2009', V('urumqi-2009', 'Une foule d’hommes dans la rue ; certains sont assis sur une voiture, avec un drapeau chinois.', 'Deux jours après l’émeute, des groupes de Han parcourent la ville à la recherche d’Ouïghours, raconte l’auteur de la photo.', 'Riots in Urumqi (4152527744).jpg', BY2, 'David Vilder')),
  photo('Urumqi, le 25 mai 2014', V('urumqi-2014', 'Le soir, un véhicule blindé blanc derrière une barrière ; un soldat armé devant.', 'Trois jours après un attentat contre un marché : la police armée dans les rues.', 'May 2014 Ürümqi attack-VOA 04.jpg', auteur='Fred Wong, Voice of America')))
M.poser('2.3', 3, photo('Qui a dessiné cette carte ?', V('xinjiang-carte-2021', 'Une carte grise du Xinjiang avec de nombreux petits carrés de couleur ; la légende est en anglais.', 'Chaque carré est un centre ou une prison, selon une agence de renseignement américaine et un institut australien (2021). C’est leur relevé, pas une liste officielle.', 'Xinjiang Internment Map, US-Aus Gov Assessment.jpg', auteur='', lic=DP)))
M.poser('3.1', 0, photo('La lettre de la police', V('lettre-li-wenliang', 'Une feuille imprimée en chinois, avec des mots écrits à la main, des empreintes rouges et un cachet rond.', 'Le 3 janvier 2020, Li Wenliang doit signer cette lettre. On y lit deux fois sa réponse : « Je peux », « J’ai compris ».', '李文亮的训诫书.png')),
  photo('Une ville arrêtée', V('wuhan-vide', 'Une large route urbaine vide, sous un ciel pâle, avec des lanternes rouges au loin.', 'Wuhan, le 29 janvier 2020 : le boulevard circulaire, presque sans voitures.', 'Wuhan Second Ring Road during 2019-nCoV coronavirus outbreak.jpg', BYSA, 'Painjet')))
M.poser('3.1', 2, photo('Faire ses courses à travers une grille', V('wuhan-grille', 'Des gens debout devant une grille fermée, entre des palmiers ; au-dessus, une banderole rouge.', 'Wuhan, le 27 février 2020 : la résidence est fermée, on achète sa nourriture par-dessus la grille.', 'Community that is closed due to 2019–20 coronavirus outbreak in Wuhan on 27 February 2020.jpg', BYSA, 'Painjet')),
  photo('Venir soigner', V('medecins-wuhan', 'La nuit, des soignants en tenue militaire montent dans un gros avion.', 'Le 25 janvier 2020 : une équipe médicale de l’armée part en avion.', 'Third Military Medical University medical team boarding Il-76 aircraft.jpg', BY4, 'China News Service'),
  V('fangcang-stade', 'Une grande salle de sport bleue avec des dizaines de lits en rangs.', 'Le 11 février 2020 : un centre sportif de Wuhan devenu hôpital.', '塔子湖体育中心改造的方舱医院 07.jpg', BYSA, '汮汐')))
M.poser('3.2', 0, photo('Tester', V('test-pekin-2020', 'Des gens masqués attendent sur un terrain de sport ; au fond, des tentes.', 'Pékin, le 16 juin 2020 : les employés des restaurants d’un quartier attendent leur test.', '2020年6月16日北京市海淀区北下关街道核酸检测现场 01.jpg', BYSA, '舞月書生')),
  photo('Isoler', V('camp-quarantaine', 'Trois images de satellite du même lieu : des champs, puis des rangées de bâtiments blancs, puis d’autres encore.', 'Janvier 2021, près de Shijiazhuang : en dix jours, un camp de quarantaine sort des champs. Images du 12, du 17 et du 22.', 'Quarantine camp outside Shijiazhuang, China.jpg', COPER, 'Union européenne, Sentinel-2')))
M.poser('3.2', 2, photo('« Montrez votre code de santé »', V('code-sante-gare', 'Deux grands panneaux bleus avec des flèches, dans une gare.', 'Shanghai, mars 2021. À droite : « Voyageurs à l’arrivée, montrez votre code de santé ». À gauche, la file pour ceux qui n’ont pas de téléphone.', 'Health code access at Shanghai Railway Station.jpg', BYSA, 'Shwangtianyuan')))
M.poser('3.2', 3, photo('Le visage comme billet', V('visage-hangzhou', 'Des portillons en métal avec un petit écran et une caméra ; au sol, deux empreintes de pieds.', 'La gare de Hangzhou, en juillet 2019 : des portillons à reconnaissance faciale, pour prendre le train.', '201907 FaceID Barriers at Hangzhou Station.jpg', BYSA, 'MNXANL')))
M.poser('4.1', 0, photo('Un disque de jade percé', V('bi-dragons', 'Un disque de jade clair, percé au centre, avec un dragon de chaque côté.', 'Un disque des Royaumes combattants, au musée de Shanghai.', 'Bi with two dragons and grain pattern.jpg', BYSA3)))
M.poser('4.1', 1, photo('Une hallebarde', V('ge-tigre', 'Une lame de bronze ajourée, avec un petit tigre sur le dessus.', '戈, en bronze : la lame se fixe en travers d’un long manche. Zhou de l’Est, musée du Henan.', 'Eastern Zhou Bronze Ge Dagger-axe.jpg', CC0, 'Gary Todd')))
M.poser('4.1', 4, photo('粤, 港 et 澳 sur des plaques', V('plaques-gang-ao', 'Deux plaques noires à lettres blanches : l’une finit par 港, l’autre par 澳.', 'Modèles officiels de 2007, pour les voitures qui passent la frontière. En haut, Hong Kong ; en bas, Macao.', 'China border license plate Guangdong 粤Z 港 for Hong Kong GA36-2007 C.6.1.jpg', auteur='')))

# figures : uniquement des chiffres et des dates du texte
M.poser('1.1', 0, {'type': 'chiffres', 't': 'Le vote de mars 2018', 'l': [['2 958', 'voix pour'], ['2', 'voix contre'], ['3', 'abstentions']]})
M.poser('1.2', 3, {'type': 'frise', 't': 'Trois ans de bras de fer', 'pts': [['2018', 'Droits de douane américains. La Chine répond aussitôt.'], ['Décembre 2018', 'Meng Wanzhou est arrêtée au Canada. Deux Canadiens sont ensuite arrêtés en Chine.'], ['Janvier 2020', 'Un accord partiel arrête l’escalade.'], ['Mai 2020', 'La Chine annonce la « double circulation ».'], ['2021', 'Tous les trois sont libérés le même jour.']]})
M.poser('2.1', 1, {'type': 'barres', 't': 'Une même foule, deux comptes', 'l': [B('Selon les organisateurs', 'près de 2 millions', 2000), B('Selon la police', '338 000', 338)], 'max': 2020})
M.poser('2.1', 3, {'type': 'barres', 't': 'Les voix aux élections locales', 'l': [B('Opposition', '57 %', 57), B('Camp favorable à Pékin', '42 %', 42)], 'max': 58, 'n': 'Plus de 71 % des électeurs ont voté.'})
M.poser('2.2', 1, {'type': 'frise', 't': 'De la promesse à la loi', 'pts': [['1984', 'La promesse que l’opposition invoque.'], ['2019', 'Les grandes manifestations.'], ['30 juin 2020', 'La loi sur la sécurité nationale entre en vigueur à 23 heures.'], ['2021', 'Il faut être reconnu « patriote » pour être candidat.'], ['Février 2026', 'Jimmy Lai est condamné à vingt ans de prison.']]})
M.poser('2.3', 0, asie('Les lieux de ce récit', [
  lieua('urumqi', 'Urumqi', 0, -9, 'middle', '乌鲁木齐', 'Capitale du Xinjiang. Des émeutes en 2009 : 197 morts selon le bilan officiel. Puis des attentats.'),
  lieua('pekin', 'Pékin', 8, 4, 'start', '北京', 'Un des trois lieux touchés par des attentats en 2013 et 2014.'),
  lieua('kunming', 'Kunming', 0, 18, 'middle', '昆明', 'Un des trois lieux touchés par des attentats en 2013 et 2014.')], '', [['l', 82, 128, 'Xinjiang'], ['e', 160, 137, 'Fleuve Jaune'], ['e', 206, 184, 'Yangtze']]))
M.poser('2.3', 5, {'type': 'frise', 't': 'Les dates à retenir', 'pts': [['Juillet 2009', 'Des émeutes à Urumqi.'], ['2013 et 2014', 'Des attentats à Pékin, à Kunming et à Urumqi.'], ['2014', 'Ilham Tohti est condamné à la prison à vie.'], ['À partir de 2017', 'L’État ouvre un vaste réseau de centres fermés.'], ['2022', 'L’ONU rend son rapport.']]})
M.poser('3.1', 0, asie('Wuhan, au centre du pays', [
  lieua('wuhan', 'Wuhan', 0, 20, 'middle', '武汉', 'Onze millions d’habitants. La ville est fermée le 23 janvier 2020, pour 76 jours.'),
  lieua('pekin', 'Pékin', -7, -2, 'end'), lieua('shanghai', 'Shanghai', 8, 4)], '', [['e', 160, 137, 'Fleuve Jaune'], ['e', 176, 180, 'Yangtze']]))
M.poser('3.1', 4, {'type': 'chiffres', 't': 'Le confinement de Wuhan', 'l': [['11 millions', 'd’habitants enfermés'], ['76 jours', 'de fermeture'], ['40 000', 'soignants et plus, venus de tout le pays']]})
M.poser('3.2', 1, {'type': 'barres', 't': 'Décès en plus de la normale, 2020 et 2021', 'l': [B('Chine', 'moins de 1', 1), B('France', '124', 124), B('États-Unis', '179', 179)], 'max': 181, 'n': 'Pour 100 000 habitants, selon une grande étude.'})
M.poser('4.1', 4, fond_aj('delta', 'Trois caractères, trois lieux', [
  lieuj('delta', 'hongkong', 'Hong Kong', 9, 5, 'start', '香港', 'Son nom d’un seul caractère est 港, dans l’expression du cours.'),
  lieuj('delta', 'macao', 'Macao', -8, 12, 'end', '澳门', 'Son nom d’un seul caractère est 澳, dans l’expression du cours.')], '', [['l', 96, 60, 'Guangdong']]))
habiller(M, {'环': [['王', 'yù', 'le sens', 'le jade'], ['不', 'bù', 'une simplification', 'remplace la partie du son']], '战': [['占', 'zhàn', 'le son', 'occuper'], ['戈', 'gē', 'le sens', 'la hallebarde']]},
  {'1.1': '法', '1.2': '芯', '1.3': '狼', '2.1': '港', '2.2': '律', '2.3': '疆', '3.1': '医', '3.2': '码', '4.1': '卷', '5.1': '声'})
if __name__ == '__main__':
    import sys
    if 'blocs' in sys.argv:
        import re
        for P in M.parties:
            for e in P['ecrans']:
                print(e['id'], [(i, b['k'], re.sub('<[^>]+>', '', b.get('t', '') or b.get('h', '') or b.get('c', ''))[:28], len(b.get('_', []))) for i, b in enumerate(e['blocs'])])
        sys.exit()
    M.emettre(figs_mots=('乌鲁木齐', '昆明', '北京', '香港', '澳门'))
