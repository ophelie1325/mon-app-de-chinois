# Programme pédagogique du parcours

Le tableau de travail est la Sheet « Coach Chinois — programme pédagogique HSK 2 à 6 »
(https://claude.ai/artifact/3pvCLFKFcva7a9oWSHbLTn). Ce dossier en garde une copie lisible par
les scripts, pour ne plus la perdre d’une session à l’autre.

| Fichier | Rôle |
| --- | --- |
| `programme.json` | le programme : 19 étapes × niveaux (11 rubriques), noyau de chaque niveau, seuils d’alerte |
| `hsk_officiel.json` | liste officielle des mots, HSK 1 à 6 (programme d’examen de décembre 2025) |
| `lire_xlsx.py` | régénère `programme.json` à partir d’un export .xlsx du tableau |
| `diag_programme.py` | diagnostic, à lancer après toute modification |

## Mettre à jour après une modification du tableau

    python3 outils/programme/lire_xlsx.py export.xlsx outils/programme/programme.json
    python3 outils/programme/diag_programme.py

Zéro échec exigé. Les lignes « Nombre de mots » et « Alerte lexique » du tableau sont calculées :
le script ne les reprend pas.

## Ce que vérifie le diagnostic

Échecs :
- les 5 181 mots officiels sont tous placés, une fois et une seule, au bon niveau ;
- pinyin : une syllabe par caractère (le 儿 final compte avec sa syllabe), tons identiques à la
  liste officielle ; le changement de ton de 一 et de 不 doit être noté dans le mot ;
- mots « Exigés ici par exception » (ligne Documents sources) : dans la liste officielle, niveau annoncé exact et supérieur à la case, pinyin conforme ;
- mots avancés, « (HSK n, avancé) » : admis dans une case d’un niveau inférieur, niveau annoncé exact ;
- mots « (HSK 7-9) » : hors de la liste suivie ici, admis au HSK 6 seulement ;
- aucune ligne « Réemploi », « Sans fiche » ou « En reconnaissance » vide, aucune fiche citée deux fois dans une case ;
- chaque fiche du programme de grammaire a une séquence principale et une seule ;
- pas d’apostrophe droite, accord de « caractère(s) nouveau(x) ».

Avertissements : alerte lexique (seuils par niveau, réglables dans l’onglet « Noyau du niveau »),
cases presque identiques entre deux niveaux voisins, fiche gO1 en réserve, exceptions de pinyin
admises (liste `EXCEPTIONS`, chaque ligne justifiée).

Limite connue : un ton neutre noté d’un seul côté (chez nous ou dans la liste officielle) est admis.

## Source

`hsk_officiel.json` vient de drkameleon/complete-hsk-vocabulary (`wordlists/exclusive/newest`),
sous licence MIT, © 2026 Yanis Zafirópulos.

## Ligne « Grammaire » d’une case (depuis le 23 décembre 2026)

- « Fiches de la séquence » et « À revoir » : le statut, puis ce que la case exige de la fiche (« partie HSK 2 : … »).
- « Sans fiche » : points du niveau qu’aucune fiche n’enseigne encore, à traiter dans la leçon.
- « En reconnaissance » : points au-dessus du niveau, jamais exigés en production.
- L’étiquette `hsk` d’une fiche dans `data-gram.js` suit le niveau de sa séquence principale, sauf pour les fiches g2xx rattachées à une case HSK 1, qui restent HSK 2.
