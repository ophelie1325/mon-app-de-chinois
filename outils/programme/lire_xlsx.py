"""Régénère programme.json à partir d’un export .xlsx du tableau « programme pédagogique ».

    python3 outils/programme/lire_xlsx.py export.xlsx outils/programme/programme.json

Les lignes calculées du tableau (« Nombre de mots », « Alerte lexique ») ne sont pas reprises :
le diagnostic les recalcule. Les seuils d’alerte sont lus dans l’onglet « Noyau du niveau ».
"""
import json
import re
import sys

import openpyxl

# Identifiants des étapes, dans l’ordre des onglets (ne jamais les changer : l’appli s’y réfère).
IDS = ["presenter", "decrire", "famille", "quotidien", "nourriture", "achats", "temps", "passe",
       "espace", "logement", "travail", "voyage", "sante", "projets", "avis", "relations",
       "culture", "nature", "societe"]
LIGNES = ["Grammaire", "Situations de communication", "Documents sources", "Lexique", "Caractères",
          "Phonétique et tons", "Formes orales", "Microfonctions", "Macrofonctions",
          "Compétence discursive", "Comparaison des langues"]
CALCULEES = {"Nombre de mots", "Alerte lexique"}


def texte(v):
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v).strip()


def niveau(entete):
    m = re.fullmatch(r"HSK\s*([1-6])", texte(entete))
    return f"HSK{m.group(1)}" if m else None


def lire(chemin):
    wb = openpyxl.load_workbook(chemin, data_only=True)
    onglets = wb.worksheets
    if len(onglets) != len(IDS) + 1:
        raise SystemExit(f"{len(onglets)} onglets : il en faut {len(IDS) + 1} (19 thèmes et le noyau)")
    etapes = []
    for num, (ident, ws) in enumerate(zip(IDS, onglets[:len(IDS)]), 1):
        titre = texte(ws.cell(1, 1).value)
        theme = re.sub(r"^\d+\.\s*", "", titre)
        niveaux = [niveau(c.value) for c in ws[2]]
        lignes = {}
        for row in ws.iter_rows(min_row=3):
            etiquette = texte(row[0].value)
            if not etiquette or etiquette in CALCULEES:
                continue
            if etiquette not in LIGNES:
                raise SystemExit(f"{ws.title} : rubrique inconnue « {etiquette} »")
            lignes[etiquette] = row
        manque = [r for r in LIGNES if r not in lignes]
        if manque:
            raise SystemExit(f"{ws.title} : rubriques absentes {manque}")
        par_niveau = {}
        for col, nv in enumerate(niveaux):
            if not nv:
                continue
            par_niveau[nv] = {r: texte(lignes[r][col].value) for r in LIGNES}
        etapes.append({"numero": num, "id": ident, "theme": theme, "niveaux": par_niveau})

    ws = onglets[-1]
    niveaux = [niveau(c.value) for c in ws[2]]
    noyau, seuils = {}, {}
    for row in ws.iter_rows(min_row=3):
        etiquette = texte(row[0].value)
        for col, nv in enumerate(niveaux):
            if not nv:
                continue
            v = texte(row[col].value) if col < len(row) else ""
            if etiquette == "Lexique":
                noyau[nv] = [l for l in v.split("\n") if l.strip()]
            elif etiquette.startswith("Seuil bas"):
                seuils.setdefault(nv, [None, None])[0] = int(float(v))
            elif etiquette.startswith("Seuil haut"):
                seuils.setdefault(nv, [None, None])[1] = int(float(v))
    return {
        "version": 2,
        "source_lexique": "Programme d’examen HSK de décembre 2025 (liste officielle par niveau)",
        "seuils_alerte_lexique": seuils,
        "lignes": LIGNES,
        "pistes": {"chinois": {"noyau": noyau, "etapes": etapes}},
    }


if __name__ == "__main__":
    P = lire(sys.argv[1])
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        json.dump(P, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{sys.argv[2]} : {len(P['pistes']['chinois']['etapes'])} étapes écrites")
