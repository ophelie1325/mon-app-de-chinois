# -*- coding: utf-8 -*-
"""De 2012 à 2017 (module 13A). Texte : textes/module-13A-2012-2017.md."""
from hist_lib import Module
from fonds import asie, fond_ming, fond_aj, lieua, lieuj, habiller, AJ, photo, oeuvre, WM, CC0, BYSA, BYSA2, BYSA3, BY2, BY3, BY4, DP, commons
LEX = {
'习近平': ('Xí Jìnpíng', 'Xi Jinping, dirigeant de la Chine depuis 2012.', 'n'), '中国梦': ('Zhōngguó mèng', 'Le « rêve chinois ».', 'n'), '中华民族伟大复兴': ('Zhōnghuá mínzú wěidà fùxīng', '« Le grand renouveau de la nation chinoise ».', 'n'),
'打虎拍蝇': ('dǎ hǔ pāi yíng', '« Frapper les tigres et les mouches » : punir les grands et les petits.', 'n'), '周永康': ('Zhōu Yǒngkāng', 'Zhou Yongkang, ancien patron de la police et de la justice.', 'n'), '人民的名义': ('Rénmín de míngyì', '« Au nom du peuple », série de 2017.', 'n'),
'二维码': ('èrwéimǎ', 'le code QR', 'm'), '微信': ('Wēixìn', 'WeChat', 'm'), '红包': ('hóngbāo', 'l’enveloppe rouge, les étrennes', 'm'),
'精准扶贫': ('jīngzhǔn fúpín', 'Le « soutien ciblé contre la pauvreté ».', 'n'), '李克强': ('Lǐ Kèqiáng', 'Li Keqiang, Premier ministre.', 'n'),
'韬光养晦': ('tāoguāng yǎnghuì', 'Rester discret, ne pas se mettre en avant.', 'n'), '有所作为': ('yǒu suǒ zuòwéi', '« Et faire quelque chose ».', 'n'), '赵汀阳': ('Zhào Tīngyáng', 'Zhao Tingyang, philosophe.', 'n'), '天下': ('tiānxià', '« Tout ce qui est sous le ciel ».', 'n'),
'一带一路': ('yí dài yí lù', '« Une ceinture, une route » : les nouvelles routes de la soie.', 'n'), '南海': ('Nánhǎi', 'La mer de Chine méridionale.', 'n'),
'梦': ('mèng', 'le rêve', 'm'), '夕': ('xī', 'Le soir ; ici, l’élément de la nuit.', 'n'), '林': ('lín', 'Le bois, deux arbres ; ici, une simplification.', 'n'), '做梦': ('zuò mèng', 'rêver', 'm'), '白日梦': ('báirìmèng', 'la rêverie', 'm'),
'国': ('guó', 'le pays', 'm'), '國': ('guó', 'Forme traditionnelle de 国.', 'n'), '玉': ('yù', 'le jade', 'm'), '点赞': ('diǎn zàn', 'mettre un « j’aime »', 'm'), '网红': ('wǎnghóng', 'l’influenceur ; le lieu à la mode', 'm'), '正能量': ('zhèngnéngliàng', 'l’« énergie positive »', 'm'), '普通话': ('pǔtōnghuà', 'le mandarin commun', 'm'),
# lieux des cartes
'湖南': ('Húnán', 'Le Hunan, province du Sud.', 'n'), '汉班托塔': ('Hànbāntuōtǎ', 'Hambantota, au Sri Lanka.', 'n'), '马来西亚': ('Mǎláixīyà', 'La Malaisie.', 'n'), '瓜达尔': ('Guādá’ěr', 'Gwadar, au Pakistan.', 'n'),
}
M = Module('xi1', 'module-13A-2012-2017.md', LEX, montre='3', titre='De 2012 à 2017', sous='Téléphone, pauvreté, corruption, routes et mers')
B = lambda t, v, n: [t, v, n]

# photos : fiches lues, images regardées
F = lambda n: WM + n.replace(' ', '_').replace("'", '%27').replace('"', '%22').replace('?', '%3F').replace('&', '%26')
V = lambda i, alt, leg, titre, lic=DP, auteur='', coupe=False: oeuvre(i, alt, leg, commons(auteur, coupe), F(titre), lic)
M.poser('1.1', 1, photo('Des maisons creusées dans la terre', V('liangjiahe', 'Une cour de terre battue ; au fond, des façades en pierre avec de grandes portes arrondies, au pied d’une falaise.', 'Liangjiahe, au Shaanxi, en 2018 : le village de sa jeunesse. Aujourd’hui, on le visite.', '梁家河红色教育 09.jpg', BYSA, 'Liuxingy')))
M.poser('1.1', 2, photo('Le slogan dans un parc', V('reve-chinois', 'Une grande décoration rouge et jaune dans un parc, avec des caractères et une colombe blanche.', 'Au Guizhou, en 2019. À gauche : « rêve chinois ». À droite : un pays prospère, une nation qui se relève, un peuple heureux.', 'Chinese Dream, South Lake Park, Panzhou, Guizhou, China, 1 November 2019.jpg', BY3, 'Huangdan2060')))
M.poser('1.1', 3, photo('Canton, le 7 janvier 2013', V('fleurs-journal', 'Par terre, des dizaines de feuilles écrites à la main et des chrysanthèmes jaunes ; derrière, les pieds de gardiens.', 'Des fleurs et des messages pour le journal.', 'Southern Weekly flowers 2.JPG', BYSA3, 'Gzdavidwong')))
M.poser('1.2', 1, photo('Ceux qui enquêtent', V('inspection', 'Un portail gris à toit vert, avec des drapeaux rouges ; deux personnes passent sur des scooters.', 'À Pékin, le siège de la commission du Parti qui contrôle la discipline, en 2015.', '41 Ping\'anli West St (20151231140630).jpg', BYSA, 'N509FZ')))
M.poser('1.3', 0, photo('Payer sans billets', V('qr-2017', 'Deux personnes en doudoune devant le guichet d’un vendeur de brochettes ; des affichettes sur la vitre.', 'Pékin, décembre 2017 : des brochettes frites. Sous les horaires, une affichette invite à payer avec WeChat ou Alipay.', 'Fried kebab counter at Daoxiangcun Tieshizifen (20171216160343).jpg', BYSA, 'N509FZ')))
M.poser('1.3', 1, photo('L’enveloppe d’avant le téléphone', V('hongbao-2014', 'Une enveloppe rouge décorée de poissons dorés ; des billets roses en dépassent.', 'De vraies étrennes, le 30 janvier 2014, à la veille du Nouvel An.', "New Year's money 20140130.jpg", BYSA3, 'BreakdownDiode')))
M.poser('1.3', 3, photo('Des colis et des repas, partout', V('livraison-2016', 'Un scooter garé, avec une grosse boîte bleue à l’arrière.', 'Shanghai, 2016 : le scooter d’un livreur de repas.', 'Eleme e-bike.jpg', BYSA, 'Shwangtianyuan'),
  V('casiers-2017', 'Un mur de casiers verts avec un écran, dans une entrée d’immeuble.', '2017 : des casiers dans l’entrée d’un immeuble. On y prend ses colis.', '丰巢快递柜.jpg', BYSA, 'Ninedyz')))
M.poser('1.4', 0, photo('Le mot d’ordre, au bord d’une route', V('fupin-2017', 'Un panneau rouge avec de grands caractères blancs, au bord d’une route de campagne.', 'Au Shandong, en 2017 : 精准扶贫 (soutien ciblé), 就业点 (lieu d’embauche).', '精准扶贫就业点.jpg', BYSA, 'Ngguls')))
M.poser('1.4', 1, photo('Des maisons neuves', V('fugong', 'De hauts immeubles jaunes le long d’une avenue vide, au pied de montagnes vertes.', 'À Fugong, au Yunnan, en 2024 : un quartier construit pour des habitants déplacés.', '福贡县城江西易地扶贫搬迁安置点 - 2024-06-01 01.jpg', BYSA, '瑞丽江的河水')))
M.poser('1.4', 2, photo('Li Keqiang', V('li-keqiang', 'Un homme à lunettes, en costume sombre et cravate bleue, assis et souriant.', 'À Londres, en juin 2014.', 'Chinese Premier Li Keqiang (14429364116).jpg', BY2, 'Chatham House')))
M.poser('2.1', 0, photo('Une arme et son fourreau', V('epee-fourreau', 'Une longue épée droite, à côté de son fourreau sombre.', 'Une épée chinoise du XVIIIᵉ ou du XIXᵉ siècle. Dans l’image, on la range.', 'Sword with Scabbard MET DP119025.jpg', CC0, 'du Metropolitan Museum')))
M.poser('2.2', 0, photo('Une voie ferrée de la Chine au Laos', V('chantier-laos', 'Une route et un portique bleu écrit en deux langues ; à droite, un panneau en chinois.', 'Juillet 2018, au Laos : l’entrée du chantier. Les panneaux sont aussi en chinois.', 'China-Laos railway construction site.jpg', BYSA, 'thiphakone', True),
  V('train-laos', 'Un train blanc et rouge passe très haut sur un pont, au-dessus d’un large fleuve.', 'Octobre 2023 : le train passe le Mékong.', 'China-Laos train, going over the Mekong river north of Luang Prabang, Laos.jpg', BYSA2, 'Julia Denton-Barker')))
M.poser('2.2', 2, photo('Hambantota, au Sri Lanka', V('hambantota-2010', 'Un immense chantier de terre et de pierres sous un ciel bleu, avec une grue.', 'Le port en construction, en 2010.', 'Hambantota, Harbour Construction - panoramio.jpg', BY3, 'Banja-Frans Mulder'),
  V('hambantota-2018', 'Vue du ciel : une côte verte, une longue plage et l’entrée d’un port.', 'Le même port, vu du ciel, en 2018.', 'Hambantota International Port View.jpg', BYSA, 'Dilshanhettihewa')))
M.poser('2.3', 1, photo('Le récif de Fiery Cross, en 2000', V('recif-2000', 'Image de satellite : un anneau vert pâle sous l’eau, dans une mer presque noire.', 'Un récif des Spratleys, presque entièrement sous l’eau.', 'Fiery Cross Reef LANDSAT 2000.jpg', auteur='NASA')),
  photo('Le même récif, en 2020', V('recif-2020', 'Image de satellite : une île toute construite, avec une longue piste d’avion, des bâtiments et un port.', 'La Chine en a fait une île : une piste d’avion, des bâtiments, un port.', 'Fiery Cross Reef 2020.jpg', BY2, 'SkySat, Planet')))
M.poser('2.3', 2, photo('La carte de la République de Chine, 1947', V('carte-1947', 'Une carte ancienne en noir et blanc de la mer de Chine méridionale, avec des noms en chinois.', 'La ligne est faite de gros traits séparés, près des côtes voisines. C’est la position d’un gouvernement, pas une frontière reconnue.', '1947 Nanhai Zhudao.png')))
M.poser('2.3', 3, photo('Une barque de pêche vietnamienne', V('barque-lang-co', 'Une barque rouge et noire, à la proue relevée, sur une plage.', 'Sur la plage de Lang Co, au Vietnam, en 2008.', 'Vietnamese fishing boat, Lang Co, Vietnam.jpg', BY4, 'Vyacheslav Argenberg')))
M.poser('2.3', 4, photo('Un navire américain', V('destroyer-2024', 'Le pont gris d’un navire de guerre, avec un canon, en pleine mer.', 'Le destroyer Halsey en mer de Chine méridionale, le 10 mai 2024.', 'U S Navy Destroyer Conducts Freedom of Navigation Operation in the South China Sea (8395630).jpg', auteur='Ismael Martinez, U.S. Navy')))
M.poser('3.1', 0, photo('Rêver, il y a trois mille ans', V('meng-oracle', 'Un caractère ancien : à gauche, une personne avec un grand œil ; à droite, un lit dressé.', '夢 sur les os des Shang : à gauche, la personne et son œil ; à droite, le lit.', '夢-oracle.svg')))
M.poser('3.1', 4, photo('Une règle peinte sur l’école', V('putonghua-guangdong', 'Un mur d’école avec deux lignes de caractères bleus.', 'Au Guangdong, vers 2010 : « Parlez putonghua, s’il vous plaît. Écrivez des caractères corrects. »', 'Standard Chinese promotion school.jpg', auteur='Cheezexyz')))
M.poser('4.1', 1, photo('Un train de conteneurs, en Allemagne', V('train-europe', 'Un long train de conteneurs bleus et rouges passe au milieu des arbres.', 'Août 2016 : ce train porte des conteneurs chinois.', 'Container train crosses BAB 42.jpg', CC0, 'Spielvogel')),
  photo('Le port de Gwadar', V('gwadar-port', 'Vue de haut : quelques grues au bord d’une mer turquoise, une falaise sèche et des maisons basses.', 'Quelques grues, la ville au premier plan, le désert autour. La date de la photo n’est pas connue.', 'Gwadar Port.jpg', BYSA3, 'Paranda')))

# figures : uniquement des chiffres et des dates du texte
M.poser('1.2', 1, {'type': 'chiffres', 't': 'Cinq ans de campagne, selon le Parti', 'l': [['1,5 million', 'et plus de personnes sanctionnées'], ['58 000', 'envoyées devant la justice']]})
M.poser('1.3', 4, {'type': 'frise', 't': 'Le téléphone, année par année', 'pts': [['De 2010 à 2013', 'Sur Weibo, on enquête et on se moque.'], ['2011', 'WeChat est né.'], ['2012', 'On paie encore en billets.'], ['Nouvel An 2014', 'Les enveloppes rouges passent par le téléphone.'], ['2017', 'On scanne un code pour une crêpe. Une loi sur la cybersécurité s’applique.']]})
M.poser('1.4', 0, asie('Le village de 2013', [
  lieua('shibadong', 'Hunan', 9, 5, 'start', '湖南', 'En 2013, dans un village miao de cette province, Xi Jinping parle de « soutien ciblé contre la pauvreté ».'),
  lieua('pekin', 'Pékin', -7, -2, 'end')], 'Les villages pauvres se trouvaient surtout dans les montagnes de l’Ouest et du Sud-Ouest.', [['l', 104, 160, 'Ouest'], ['l', 156, 226, 'Sud-Ouest'], ['e', 160, 137, 'Fleuve Jaune'], ['e', 206, 184, 'Yangtze']]))
M.poser('1.4', 2, {'type': 'chiffres', 't': 'Trois chiffres à tenir ensemble', 'l': [['99 millions', 'de ruraux ne sont plus comptés comme pauvres, annonce l’État en 2021'], ['10 millions', 'de personnes, presque, ont quitté leur village pour une maison neuve'], ['600 millions', 'de Chinois vivent avec environ 1 000 yuans par mois, rappelle Li Keqiang en 2020']]})
O = AJ['pO']; C = fond_ming('ocean', 'Trois lieux dont on discute', [
  [*O['pekin'], 'Pékin', -7, 5, 'end'],
  [*O['gwadar'], 'Gwadar', -9, 4, 'end', '瓜达尔', 'Au Pakistan. On présente ce port comme une grande porte vers la mer. Il reste presque vide.'],
  [*O['hambantota'], 'Hambantota', 0, 23, 'middle', '汉班托塔', 'Un port du Sri Lanka, loué 99 ans à une entreprise chinoise. Il appartient toujours au Sri Lanka.'],
  [*O['malaisie'], 'Malaisie', 9, 4, 'start', '马来西亚', 'Comme d’autres pays, elle a renégocié.']], '', [['l', 172, 92, 'Inde'], ['l', 44, 132, 'Afrique de l’Est']])
C.pop('route'); M.poser('2.2', 1, C)
M.poser('2.2', 2, {'type': 'foule', 't': 'À qui le Sri Lanka doit-il de l’argent, en 2016 ?', 'l': [['À la Chine', 'environ 9 sur 100', 100, 9]], 'n': 'En foncé : la part de la dette publique détenue par la Chine.'})
M.poser('2.3', 0, fond_aj('mer', 'Qui borde cette mer ?', [
  lieuj('mer', 'paracels', 'Îles Paracels', 0, -9, 'middle'), lieuj('mer', 'spratleys', 'Îles Spratleys', 0, -9, 'middle')], 'Aucune limite n’est tracée en mer : la zone est disputée.',
  [['l', 170, 24, 'Chine'], ['l', 334, 34, 'Taïwan'], ['l', 126, 196, 'Vietnam'], ['l', 322, 132, 'Philippines'], ['l', 40, 320, 'Malaisie'], ['l', 262, 330, 'Malaisie'], ['l', 226, 302, 'Brunei']]))
M.poser('2.3', 2, {'type': 'frise', 't': 'Des traits, puis des îles', 'pts': [['1947', 'La République de Chine trace une ligne de onze traits.'], ['2013', 'La Chine commence à construire des îles artificielles.'], ['2016', 'Un tribunal international juge que la ligne ne donne pas de droits sur les ressources. Pékin et Taïwan rejettent la décision.'], ['Depuis 2021', 'Le Vietnam remblaie beaucoup lui aussi.']]})
M.poser('3.1', 4, {'type': 'foule', 't': 'Qui parle putonghua en 2020 ?', 'l': [['Les Chinois', '80 sur 100', 100, 80]], 'n': 'En foncé : ceux qui le parlent.'})
habiller(M, {'梦': [['林', 'lín', 'une simplification', 'deux arbres'], ['夕', 'xī', 'ajouté plus tard', 'la nuit']], '国': [['囗', 'wéi', 'le sens', 'une enceinte'], ['玉', 'yù', 'écriture populaire', 'le jade']]},
  {'1.1': '梦', '1.2': '虎', '1.3': '码', '1.4': '村', '2.1': '剑', '2.2': '路', '2.3': '海', '3.1': '网', '4.1': '看'})
M.emettre(figs_mots=('湖南', '汉班托塔', '马来西亚', '瓜达尔'))
