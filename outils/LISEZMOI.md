# Outils de fabrication et de diagnostic des fiches de grammaire

- `gram_lib.py` — constructeurs (T, P, S, seg, hz, py, phrase/EX, liste, col, gab, tirages, combos, ecran), contrôles (port de pinyinCheck, sandhi de 一 et 不, lectures comparées à pypinyin, typographie française), émission JavaScript (val_js, jeton_js, fiche_js : seize lignes) et insertion gardée (poser).
- `fiches/gXXX.py` — une fiche par script. `python3 outils/fiches/gXXX.py` imprime quatre tirages par gabarit et les écarts à relire ; `--poser` l’insère dans data-gram.js.
- `diag.js` — contrôles statiques. Les 104 signalements des fiches anciennes (normes non rétroactives, g326/g327 au-delà de neuf écrans) ne sont pas des échecs.
- `pyfull.js` — toutes les phrases engendrées au contrôle de pinyin.
- `reprise.js` — reprise lexicale au bigramme ; `reprise-connus.txt` liste les cas relus et acceptés.
- `diagdom.js` — rendu des treize pages sous jsdom, et grammaire.html en détail (sommaires, écrans, piège, fiche, douze sessions de douze items).

Dépendances hors dépôt : `pip install pypinyin`, `npm install jsdom` dans un dossier à part, puis `NODE_PATH=<ce dossier>/node_modules node outils/diagdom.js`.

## Formes anciennes (écran Caractères)
- `formes/` : SVG des formes sur os, bronze et sceau, projet *Ancient Chinese Characters* de Wikimedia Commons (domaine public ou CC0), passés par svgo ; `formes/index.js` (window.FORMES) et `formes/CREDITS.md`.
- Récupération du 16 novembre 2026 : Wikimedia répond 429 à l’espace de travail, les fichiers ont donc été cherchés (API Commons, forme traditionnelle d’abord, puis simplifiée) et téléchargés depuis le navigateur de l’application de bureau.
- Un caractère absent de `window.FORMES` (ajouté après cette date) n’affiche pas la section « D’où il vient » ; une forme à `null` affiche « pas de forme connue ».
- `chars.py` — ajoute à CHARS les caractères nouveaux (clé, type, composants de sens et de son avec `ecart`, traits, structure). `python3 outils/chars.py 王新` montre les fiches calculées et ce qui manque ; on complète lectures et sens dans `chars-gloses.json` (`{"王":{"py":"wáng","fr":"roi"},"鱼":"poisson"}` : objet pour un caractère, chaîne pour le sens d’un composant), puis `--poser` Une notice « Variant of X » est traitée comme « Simplified from X » ; quand la source ne tranche pas (élément de son de la forme traditionnelle absent de la forme moderne), `"type": null` dans l’objet du caractère retire le type (26 novembre : 却, 质). Sources téléchargées dans /tmp/chars-src (makemeahanzi, kaikki.org pour Wiktionary, mapull pour les structures).

## Mots et caractères des fiches et des leçons (règle du 16 novembre 2026)
Toute nouvelle fiche de grammaire ou leçon verse, dans le même envoi, ses mots nouveaux dans WORDS et ses caractères nouveaux dans CHARS. Règles de fond : claude/prompt-continuite-20261112-words-chars.md (projet).
- `mots.py candidats gXXX` — mots nouveaux de la fiche (vrais mots, lecture de dictionnaire, niveau HSK, indications du dictionnaire, phrases de la fiche) et mots déjà présents à qui manque l’id de la fiche.
- Écrire `mots-a-verser.json` (sens, nature, classificateurs, thèmes, phrase d’exemple de la fiche), puis `mots.py poser` : contrôles, niveau HSK, id et champ `g` calculés ; ids de fiche ajoutés aux mots déjà présents ; imprime la commande `chars.py` des caractères nouveaux.
- `mots-regles.json` — règles de découpage (separer, forcer, ajouter, fragments, noms, pinyin_fixe) : les compléter quand une coupe fautive apparaît, ne pas les rouvrir.
- **Garde-fou** : `mots.py verifier` sort en échec si un mot d’une fiche n’est pas versé, si une fiche manque dans le champ `g`, si un mot (de leçon compris) n’a pas de nature ou si un caractère de WORDS n’a pas de fiche dans CHARS. À lancer avec les autres diagnostics : zéro échec exigé avant tout envoi.
- `diagmots.js` — sous jsdom : pinyinCheck de chaque mot, exemple et caractère, règle d’affichage (un mot ou un caractère n’apparaît qu’une fois sa leçon commencée ou sa fiche découverte), séances de vocabulaire, fiche de chaque mot.

## Programme pédagogique du parcours

Voir `outils/programme/LISEZMOI.md` : copie du tableau (`programme.json`), relecture d’un export .xlsx et diagnostic (`diag_programme.py`, zéro échec exigé).

## Leçons du parcours (11 décembre 2026)
- `lecons/lecon_lib.py` — fabrication et vérification d’une leçon (section 10 du cahier des charges : pinyin et tons, sandhi, typographie, items, explications, rang de la bonne réponse, longueur des distracteurs, non-révélation de la question 1, voix, temps). Émet `lecons/<id>.js` (chargé à la demande) et `lecons/resumes/<id>.json`. Zéro échec exigé : sinon rien n’est écrit.
- `lecons/<id>.py` — une leçon par script (`presenter2.py` : leçon 1, HSK 2). `python3 outils/lecons/presenter2.py`.
- `lecons/index.py` — produit `data-lecons.js` (window.PARCOURS : les 90 leçons HSK 2 à 6 et le résumé des leçons écrites). À relancer après chaque leçon.
- `diaglecon.js` — sous jsdom, téléphone et tablette : Parcours, aperçu, plan, puis chaque leçon parcourue entière (une erreur puis la bonne réponse à chaque item, reprise au milieu, déblocage des mots par partie, fin de partie, bilan). `NODE_PATH=<jsdom> node outils/diaglecon.js`.
- Moteur : `page-lecon.js` + `lecon.css` (reprise exacte des maquettes validées), Parcours : `page-parcours.js`.

## Mots et images des leçons, automatiques (11 décembre 2026)
- **Mots** : chaque script de leçon déclare `LEXIQUE` (mots glosés : py, fr, nature, classificateurs, thèmes ; `ex` seulement si la leçon n’a pas de phrase qui contient le mot), `NOMS` (noms de personne, jamais versés) et `FORMES` (forme du texte → mot du dictionnaire, ex. 拉拉家常 → 拉家常). À l’émission, `lecon_lib.versement` découpe tous les textes et exercices de la leçon (`mots.py`, découpage au moins de mots, les mots connus d’abord, 儿 de l’oral collé au mot) : un mot absent de WORDS et du lexique **bloque** l’émission. Puis les mots du lexique entrent dans WORDS (`src:['lecon']`, `l:[id de leçon]`), les caractères nouveaux dans CHARS (`chars.py --poser` ; s’il manque un sens, compléter `chars-gloses.json` et relancer), et chaque partie débloque tous ses mots (`ouvre.mots`). `python3 outils/mots.py lecon <id>` liste les mots à gloser. `mots.py verifier` contrôle aussi les leçons.
- **Images** : chaque script de leçon déclare `images` (`id`, `desc` en français, `prompt` en anglais, `verif` : traits vérifiables `{qen, oui}`, `seed`). La tâche GitHub « Images des leçons » (`.github/workflows/images-lecons.yml`, `outils/images/images.py`) génère gratuitement avec Cloudflare Workers AI (Flux Schnell), vérifie chaque trait avec un modèle de vision (3 essais), écrit `img/lecons/<id>/*.webp` et `images.js` ; `outils/images/rapport.json` signale les images « à revoir ». Secrets : `CLOUDFLARE_ACCOUNT_ID`, `CLOUDFLARE_API_TOKEN`. Dans le moteur, `lxImage(lid, id)` affiche l’image ou, en attendant, sa description. Claude regarde chaque image avant de valider la leçon.

## Leçons 2 et 3 : nouveaux types d’activité (16 décembre 2026)
- `page-lecon-types.js` — types `arbre` (écoute découpée, étiquettes à poser sur un arbre de famille), `casse` (casse-tête : deux fenêtres, l’arbre et les indices), `repondre` (messagerie : réponse écrite ou dictée, contrôles du code puis relecture par l’IA) ; publication 朋友圈 (`doc.forme='pyq'`, `doc.pyq={n,couv,photos,heure}`, `l.re` pour « 回复 ») ; messages vocaux (`it.voc`, texte montré à la correction seulement).
- `page-lecon.js` — activité en étapes (`type:'serie'`, ou `etapes` d’un atelier) ; `ecrit` à réponses fermées (`it.ok`) ; `ordre` avec une phrase de départ (`it.base`, titre `A.sur`) ; QCM à images (`it.oi`, `it.img`) ; conversation qui repart d’un texte de l’apprenante (`A.avec`) ; espaces insécables posés à l’affichage (`lxInsec`).
- `lecons/aides.py` — constructeurs et consignes communs à toutes les leçons (Q, VF, CH, ET, PF, OQ…). Une leçon longue se découpe en `<id>_p1.py`, `<id>_p2.py` et `<id>.py`.
- `lecons/cassetete.py` — liens de parenté calculés sur l’arbre, unicité de la solution, indices indispensables. Le même calcul est dans `lxLien` : modifier les deux ensemble.
- `lecons/rencontres.py` — `python3 outils/lecons/rencontres.py famille-2 舅舅 姑姑 …` : 10 rencontres au moins pour un mot exigé.
- Audio : `voix.json`, rubrique `messages`, donne la voix de chaque personnage des messages vocaux.

## Histoire et société (23 décembre 2026)
- `histoire/textes/*.md` — le texte validé, tel qu’il est dans le projet (`claude/histoire/`), sans les notes de travail, sauf les sources. On ne corrige un texte que là, puis on relance le script.
- `histoire/hist_lib.py` — lit le texte et le découpe : paragraphes, encadrés (`ENC` : le titre décide de la couleur), listes datées (frise), fiches de caractère, sources. Bloque l’émission si un mot chinois manque au lexique, si son pinyin diffère du texte ou de pypinyin, si une apostrophe est droite ou un lien illisible.
- `histoire/qing.py` — un script par module : lexique (`'n'` nom propre, `'m'` mot qui peut se garder), figures (`poser(écran, bloc, figure…)`), filigranes. Figures : frise, barres, foule, duo, chiffres, chaine, carte, glisse. **Uniquement des chiffres et des dates du texte ; jamais de point inventé entre deux valeurs connues.** Une ville ne réagit au toucher que si le cours en parle.
- `histoire/index.py` — catalogue `data-histoire.js` (époques, familles, modules codés). À relancer après chaque module, avec le sceau du module dans `SCEAU`.
- `histoire/cartes/` — `qing.json` (tracés), `traces.py` et `relief.py` (comment ils ont été obtenus). Frontières : Cliopatria (Bennett et al., 2025, CC BY 4.0, à citer sous chaque carte) ; côtes et fleuves : Natural Earth ; relief : image de Natural Earth fournie par le paquet basemap-data. Toujours comparer les contours au texte et dire l’écart.
- `histoire/fonds.py` — fonds de carte partagés : `plaine()` (Chine du Nord et du Yangtze, lieux nommés dans `cartes/plaine.py`) et `asie()` (l’espace des Qing) ; `lieu()` pose un point, avec caractères et texte seulement si l’écran parle de ce lieu ; `habiller()` pose filigranes et composants. **Pas de frontières avant 221 av. J.-C.** : contrôle du 26 décembre 2026, Cliopatria y place mal les États.
- `cartes/empires.py` et `empires.json` (26 décembre 2026) : contours de Qin, des Han et des dynasties du Nord et du Sud, fond `ouest()` (de Xi’an à la Bactriane). `glisse(fond, clé, légendes, dates)` dans `fonds.py` change un fond en carte qui glisse, sources comprises : six dates exactement (la barre a six cases). Les périodes où Cliopatria contredit le texte sont écartées, voir l’en-tête du script.
- `cartes/dynasties.py` et `dynasties.json` (26 décembre 2026) : contours des Tang et de l’Empire tibétain, des Song et de leurs voisins, des Mongols ; tracé schématique du Grand Canal ; lieux sur les trois fonds (`DA`, `DO`, et `lieu()` pour la plaine). Dates écartées et écarts avec le texte : en-tête du script.
- Figure `durees` (une barre du début à la fin, même échelle) et bloc citation (`> ` dans le texte). `Module(..., titre=, sous=)` : nom court du catalogue et sous-titre.
- **Photos** (figure `photo`, une ou deux `oeuvre()` de `fonds.py`) : fichiers dans `img/histoire/oeuvres/` (webp, 960 px de large au plus, qualité 82), crédit et licence écrits et liés sous chaque image, « (recadrée) » si on a coupé. `histoire/images.py` cherche et télécharge (Commons, Cleveland, Met). Règles : `methode-codage-modules.md`, section 4, dans les documents du projet.
- `histoire/vues.py` — `python3 outils/histoire/vues.py <dossier> <id>…` : photographie chaque écran dans Chrome, téléphone et tablette, et échoue sur un débordement, une image absente, des noms de carte qui se chevauchent ou un bouton illisible. Les planches se regardent une par une.
- `diaghist.js` — `NODE_PATH=<jsdom> node outils/diaghist.js` : zéro échec exigé.
