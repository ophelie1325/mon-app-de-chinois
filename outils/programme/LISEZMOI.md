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
- chaque fiche du programme de grammaire a une séquence principale et une seule ;
- pas d’apostrophe droite, accord de « caractère(s) nouveau(x) ».

Avertissements : alerte lexique (seuils par niveau, réglables dans l’onglet « Noyau du niveau »),
cases presque identiques entre deux niveaux voisins, fiche gO1 en réserve, exceptions de pinyin
admises (liste `EXCEPTIONS`, chaque ligne justifiée).

Limite connue : un ton neutre noté d’un seul côté (chez nous ou dans la liste officielle) est admis.

## Source

`hsk_officiel.json` vient de drkameleon/complete-hsk-vocabulary (`wordlists/exclusive/newest`),
sous licence MIT, © 2026 Yanis Zafirópulos.
