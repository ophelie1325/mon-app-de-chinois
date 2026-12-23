"""Diagnostic du programme pédagogique (programme.json).

    python3 outils/programme/diag_programme.py [programme.json]

Échecs (à zéro avant toute livraison) :
  - structure : 19 étapes, 11 rubriques remplies à chaque niveau ;
  - lexique : chaque mot officiel du HSK 1 à 6 présent une fois et une seule, au bon niveau ;
  - pinyin : une syllabe par caractère (儿 final compté avec sa syllabe), un ton au plus par
    syllabe, tons identiques à la liste officielle une fois admis le ton neutre et le
    changement de ton de 一 et 不 ;
  - grammaire : chaque fiche du programme de grammaire a une séquence principale et une seule ;
    aucune fiche inconnue n’est citée ;
  - mots avancés : « (HSK n, avancé) » admis à un niveau inférieur, niveau annoncé exact ;
    « (HSK 7-9) » admis au HSK 6 seulement ;
  - rubriques : tout « Réemploi » a au moins un mot, tout « Sans fiche » et « En reconnaissance » aussi ;
  - typographie : pas d’apostrophe droite, accord de « caractère(s) nouveau(x) ».
Avertissements (à examiner, pas bloquants) :
  - alerte lexique (seuils par niveau) ;
  - cases presque identiques entre deux niveaux voisins d’un même thème ;
  - fiches en réserve sans séquence (HSK 1).
"""
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ICI = Path(__file__).parent
P = json.load(open(sys.argv[1] if len(sys.argv) > 1 else ICI / "programme.json", encoding="utf-8"))
OFF = json.load(open(ICI / "hsk_officiel.json", encoding="utf-8"))["niveaux"]

NIVEAUX = [f"HSK{i}" for i in range(1, 7)]
RUBRIQUES = P["lignes"]
# Fiches du programme de grammaire (référence : artifact « programme de grammaire HSK 4 et au-delà »).
FICHES = ([f"g{n}" for n in range(101, 105)] + [f"g{n}" for n in range(201, 214)]
          + [f"g{n}" for n in range(301, 335)] + [f"g{n}" for n in range(401, 416)]
          + [f"g{n}" for n in range(501, 517)] + [f"g{n}" for n in range(601, 613)]
          + [f"gO{n}" for n in range(1, 7)])
RESERVE = {"gO1"}  # reprise orale du HSK 1 : en réserve, peut rester sans séquence
# Rubriques calculées ou propres au niveau : leur ressemblance d’un niveau à l’autre n’est pas suspecte.
SANS_COMPARAISON = {"Grammaire", "Lexique", "Caractères", "Phonétique et tons"}

echecs, avert = [], []
E, A = echecs.append, avert.append

etapes = P["pistes"]["chinois"]["etapes"]
noyau = P["pistes"]["chinois"]["noyau"]

# ---------- structure
if len(etapes) != 19:
    E(f"structure : {len(etapes)} étapes au lieu de 19")
for et in etapes:
    for nv, cell in et["niveaux"].items():
        for r in RUBRIQUES:
            if not cell.get(r, "").strip():
                E(f"structure : {et['id']} {nv} « {r} » vide")

# ---------- lexique
TONS = {"ā": 1, "á": 2, "ǎ": 3, "à": 4, "ē": 1, "é": 2, "ě": 3, "è": 4, "ī": 1, "í": 2, "ǐ": 3, "ì": 4,
        "ō": 1, "ó": 2, "ǒ": 3, "ò": 4, "ū": 1, "ú": 2, "ǔ": 3, "ù": 4, "ǖ": 1, "ǘ": 2, "ǚ": 3, "ǜ": 4,
        "ń": 2, "ň": 3, "ǹ": 4, "ḿ": 2}
VOY = set("aeiouüv")
ESPACE_TON = {**{c: "" for c in TONS}}


def sans_ton(s):
    out = []
    for c in s:
        if c in TONS:
            base = unicodedata.normalize("NFD", c)[0]
            out.append("ü" if c in "ǖǘǚǜ" else base)
        else:
            out.append(c)
    return "".join(out)


def tons_syllabe(s):
    return [TONS[c] for c in s if c in TONS]


def decouper(py_colle):
    """Découpe un pinyin sans espaces (forme officielle) en syllabes, guidé par les apostrophes."""
    py = py_colle.lower().replace("’", "'").replace("u:", "ü")
    py = re.sub(r"\d", "", py)  # « xiǎotōur5 » : chiffre parasite de la source
    morceaux = []
    for bloc in re.split(r"['\s\-·]+", py):
        if not bloc:
            continue
        if bloc == "r" and morceaux:  # liste officielle : « hái r » pour 孩儿
            morceaux[-1] += "r"
            continue
        morceaux += syllabes_glouton(bloc)
    return morceaux


INITIALES = ["zh", "ch", "sh", "b", "p", "m", "f", "d", "t", "n", "l", "g", "k", "h", "j", "q", "x",
             "r", "z", "c", "s", "y", "w", ""]
FINALES = sorted(["a", "o", "e", "ai", "ei", "ao", "ou", "an", "en", "ang", "eng", "ong", "er", "i", "ia",
                  "ie", "iao", "iu", "ian", "in", "iang", "ing", "iong", "u", "ua", "uo", "uai", "ui",
                  "uan", "un", "uang", "ueng", "ü", "üe", "üan", "ün", "ue", "n", "ng", "m", "r"],
                 key=len, reverse=True)
SYLL = set()
for i in INITIALES:
    for f in FINALES:
        SYLL.add(i + f)
SYLL |= {"r"}
SYLL |= {x + "r" for x in list(SYLL) if not x.endswith("r")}  # finales en -r (儿化)


def syllabes_glouton(bloc):
    """Découpe la plus longue d’abord, avec retour en arrière si la suite ne se découpe pas."""
    s = sans_ton(bloc)

    def dfs(i):
        if i == len(s):
            return []
        for L in range(min(6, len(s) - i), 0, -1):
            if s[i:i + L] in SYLL:
                suite = dfs(i + L)
                if suite is not None:
                    return [bloc[i:i + L]] + suite
        return None

    res = dfs(0)
    return res if res is not None else [bloc]


def nb_car_attendus(syllabes):
    """Une syllabe par caractère, plus un caractère 儿 pour chaque finale en -r (sauf er)."""
    n = 0
    for s in syllabes:
        base = sans_ton(s)
        n += 1
        if base.endswith("r") and base not in ("er", "r"):
            n += 1
    return n


def tons_mot(hanzi, syllabes):
    """Liste (caractère, ton) ; 0 = ton neutre. Le 儿 d’une finale en -r prend le ton 0."""
    out, k = [], 0
    for s in syllabes:
        t = tons_syllabe(s)
        out.append(t[0] if t else 0)
        base = sans_ton(s)
        if base.endswith("r") and base not in ("er", "r"):
            out.append(0)
    return out


# Lectures choisies à la main quand la liste officielle en propose une autre (justifier chaque ligne).
EXCEPTIONS = {
    "嗯": "ǹg, l’acquiescement « hm hm » ; la liste donne ēn/èn, lectures d’interjection rares à l’oral",
}
NEUTRES = []  # (mot, nous, officiel) : ton neutre noté d’un seul côté


def compatible(car, ours, theirs):
    if ours == theirs:
        return True
    if ours == 0 or theirs == 0:
        return True  # ton neutre noté d’un côté seulement
    if car in "一不":
        return True  # 一 et 不 : contrôlés à part (sandhi_attendu)
    return False


def sandhi_attendu(hz, tons):
    """Pour chaque 一 / 不 d’un mot, le ton attendu une fois le changement de ton appliqué.
    Renvoie [(position, tons admis)]. 0 (ton neutre) est toujours admis : 对不起, 差不多."""
    out = []
    for i, c in enumerate(hz):
        if c not in "一不":
            continue
        suivant = tons[i + 1] if i + 1 < len(tons) else None
        if c == "不":
            admis = {2} if suivant == 4 else {4}
        else:
            if suivant is None or suivant == 0:
                admis = {1}
            elif suivant == 4:
                admis = {2}
            else:
                admis = {4}
            admis |= {1} if hz in YI_ORDINAL else set()
        out.append((i, admis | {0}))
    return out


# 一 qui garde son ton premier (nombre, ordinal, énumération) : à compléter si besoin.
YI_ORDINAL = set()


attribution = defaultdict(list)  # mot -> [(lieu, niveau, pinyin)]
HORS = " (hors HSK)"
HORS79 = " (HSK 7-9)"  # mots de la bande 7-9 : hors de la liste officielle suivie ici, admis au HSK 6 seulement
hors = {}  # mot hors liste officielle -> (lieu, niveau, ligne sans la marque)
avances = {}  # mot avancé à un niveau inférieur (décision d’Ophélie) -> (lieu, niveau, niveau officiel annoncé)
for et in etapes:
    for nv, cell in et["niveaux"].items():
        for ligne in cell["Lexique"].split("\n"):
            if not ligne.strip():
                continue
            if ligne.endswith(HORS79) and nv != "HSK6":
                E(f"lexique : {ligne} ({et['id']} {nv}) : les mots HSK 7-9 ne vont qu’au HSK 6")
            if ligne.endswith((HORS, HORS79)):
                ligne = ligne[:-len(HORS if ligne.endswith(HORS) else HORS79)]
                hz = ligne.split(" ", 1)[0]
                if hz in hors:
                    E(f"lexique : {hz} (hors HSK) apparaît deux fois")
                hors[hz] = (et["id"], nv, ligne)
                continue
            m_av = re.search(r" \((HSK) (\d), avancé\)$", ligne)
            if m_av:
                ligne = ligne[:m_av.start()]
                avances[ligne.split(" ", 1)[0]] = (et["id"], nv, "HSK" + m_av.group(2))
            attribution[ligne.split(" ", 1)[0]].append((et["id"], nv, ligne))
for nv, lignes in noyau.items():
    for ligne in lignes:
        attribution[ligne.split(" ", 1)[0]].append(("noyau", nv, ligne))

officiel = {}
for nv in NIVEAUX:
    for hz, pys in OFF[nv]:
        officiel.setdefault(hz, (nv, pys))
total_off = sum(len(OFF[nv]) for nv in NIVEAUX)

for hz, lieux in attribution.items():
    if len(lieux) > 1:
        E(f"lexique : {hz} apparaît {len(lieux)} fois ({', '.join(l[0] + ' ' + l[1] for l in lieux)})")
    if hz not in officiel:
        E(f"lexique : {hz} n’est pas dans la liste officielle ({lieux[0][0]} {lieux[0][1]})")
        continue
    nv_off, pys = officiel[hz]
    for lieu, nv, ligne in lieux:
        if hz in avances and avances[hz][:2] == (lieu, nv):
            if avances[hz][2] != nv_off:
                E(f"lexique : {hz} ({lieu} {nv}) annoncé avancé depuis {avances[hz][2]}, la liste officielle dit {nv_off}")
            elif nv >= nv_off:
                E(f"lexique : {hz} ({lieu} {nv}) marqué avancé mais il n’est pas d’un niveau supérieur")
        elif nv != nv_off:
            E(f"lexique : {hz} est placé en {nv} ({lieu}) mais la liste officielle le met en {nv_off}")
manquants = [hz for hz in officiel if hz not in attribution]
for hz in manquants:
    E(f"lexique : {hz} ({officiel[hz][0]}) n’est dans aucune séquence ni dans le noyau")

# ---------- pinyin
for hz, lieux in attribution.items():
    for lieu, nv, ligne in lieux:
        parts = ligne.split(" ", 1)
        if len(parts) < 2 or not parts[1].strip():
            E(f"pinyin : {hz} ({lieu} {nv}) n’a pas de pinyin")
            continue
        syl = parts[1].split()
        if any(len(tons_syllabe(s)) > 1 for s in syl):
            E(f"pinyin : {ligne} ({lieu} {nv}) : deux tons dans une syllabe")
        if parts[1] != parts[1].lower():
            E(f"pinyin : {ligne} ({lieu} {nv}) : majuscule")
        if nb_car_attendus(syl) != len(hz):
            E(f"pinyin : {ligne} ({lieu} {nv}) : {len(syl)} syllabes pour {len(hz)} caractères")
            continue
        if hz not in officiel:
            continue
        nos_tons = tons_mot(hz, syl)
        ok = False
        for py in officiel[hz][1]:
            so = decouper(py)
            if nb_car_attendus(so) != len(hz):
                continue
            leurs = tons_mot(hz, so)
            if len(leurs) == len(nos_tons) and all(compatible(c, a, b) for c, a, b in zip(hz, nos_tons, leurs)) \
                    and [sans_ton(s) for s in syl] == [sans_ton(s).lower() for s in so]:
                ok = True
                break
        for i, admis in sandhi_attendu(hz, nos_tons):
            if nos_tons[i] not in admis:
                E(f"pinyin : {ligne} ({lieu} {nv}) : le changement de ton de {hz[i]} n’est pas noté")
        if not ok and hz in EXCEPTIONS:
            A(f"pinyin : {ligne} : exception admise ({EXCEPTIONS[hz]})")
        elif not ok:
            E(f"pinyin : {ligne} ({lieu} {nv}) diffère de la liste officielle ({' / '.join(officiel[hz][1])})")

# ---------- mots hors liste officielle
try:
    from pypinyin import pinyin as _pinyin, Style as _Style
except ImportError:
    _pinyin = None
    A("pinyin hors HSK : pypinyin absent (pip install pypinyin), pinyin non comparé à une référence")
for hz, (lieu, nv, ligne) in hors.items():
    if hz in officiel:
        E(f"lexique : {hz} est marqué hors HSK mais la liste officielle le met en {officiel[hz][0]} ({lieu} {nv})")
    if hz in attribution:
        E(f"lexique : {hz} est à la fois hors HSK et dans la liste ({lieu} {nv})")
    parts = ligne.split(" ", 1)
    if len(parts) < 2:
        E(f"pinyin : {hz} (hors HSK, {lieu} {nv}) n’a pas de pinyin")
        continue
    syl = parts[1].split()
    if not all("\u4e00" <= c <= "\u9fff" for c in hz):
        E(f"lexique : {hz} (hors HSK, {lieu} {nv}) contient autre chose que des caractères")
    if nb_car_attendus(syl) != len(hz):
        E(f"pinyin : {ligne} (hors HSK, {lieu} {nv}) : {len(syl)} syllabes pour {len(hz)} caractères")
        continue
    nos = tons_mot(hz, syl)
    for i, admis in sandhi_attendu(hz, nos):
        if nos[i] not in admis:
            E(f"pinyin : {ligne} (hors HSK) : le changement de ton de {hz[i]} n’est pas noté")
    if _pinyin:
        ref = [x[0] for x in _pinyin(hz, style=_Style.TONE)]
        rt = [ (tons_syllabe(r) or [0])[0] for r in ref ]
        if [sans_ton(s) for s in syl] != [sans_ton(r) for r in ref] or \
                not all(compatible(c, a, b) for c, a, b in zip(hz, nos, rt)):
            E(f"pinyin : {ligne} (hors HSK, {lieu} {nv}) diffère de la référence pypinyin ({' '.join(ref)})")

# ---------- réemplois (Documents sources : « Réemploi (situation) : a, b (HSK 4, en avance) »)
for et in etapes:
    for nv, cell in et["niveaux"].items():
        for m in re.finditer(r"Réemploi \([^)]*\) : ([^\n]*)", cell["Documents sources"]):
            for item in re.split(r", (?![^()]*\))", m.group(1)):
                item = item.strip()
                hz = item.split(" ", 1)[0]
                avance = "en avance" in item
                if hz in hors:
                    nv_mot = hors[hz][1]
                elif hz in attribution:
                    nv_mot = attribution[hz][0][1]
                else:
                    E(f"réemploi : {hz} ({et['id']} {nv}) n’est nulle part dans le programme")
                    continue
                if nv_mot > nv and not avance:
                    E(f"réemploi : {hz} ({et['id']} {nv}) est un mot de {nv_mot} : préciser « en avance »")
                if avance and nv_mot <= nv:
                    E(f"réemploi : {hz} ({et['id']} {nv}) noté en avance mais il est de {nv_mot}")
                if avance and f"({nv_mot[:3]} {nv_mot[3:]}, en avance)" not in item:
                    E(f"réemploi : {hz} ({et['id']} {nv}) : niveau annoncé faux (c’est {nv_mot})")

# ---------- mots exigés par exception (Documents sources : « Exigés ici par exception : 挣 zhèng (HSK 5), … »)
# Mot d’un niveau supérieur rendu exigé dans une case, avec l’accord d’Ophélie (cahier des charges, section 6).
for et in etapes:
    for nv, cell in et["niveaux"].items():
        for m in re.finditer(r"Exigés ici par exception : ([^\n]*)", cell["Documents sources"]):
            for item in re.split(r", (?![^()]*\))", m.group(1)):
                item = item.strip()
                mm = re.fullmatch(r"(\S+) ([^()]+) \(HSK (\d)\)", item)
                if not mm:
                    E(f"exception : « {item} » ({et['id']} {nv}) : forme attendue « mot pinyin (HSK n) »")
                    continue
                hz, py, n = mm.group(1), mm.group(2).strip(), "HSK" + mm.group(3)
                if hz not in officiel:
                    E(f"exception : {hz} ({et['id']} {nv}) n’est pas dans la liste officielle")
                    continue
                if officiel[hz][0] != n:
                    E(f"exception : {hz} ({et['id']} {nv}) : niveau annoncé {n}, la liste officielle dit {officiel[hz][0]}")
                if n <= nv:
                    E(f"exception : {hz} ({et['id']} {nv}) est de {n} : ce n’est pas une exception")
                syl = py.split()
                if nb_car_attendus(syl) != len(hz):
                    E(f"exception : {hz} {py} ({et['id']} {nv}) : {len(syl)} syllabes pour {len(hz)} caractères")
                    continue
                nos = tons_mot(hz, syl)
                if not any(nb_car_attendus(decouper(o)) == len(hz)
                           and [sans_ton(s) for s in syl] == [sans_ton(s).lower() for s in decouper(o)]
                           and all(compatible(c, a, b) for c, a, b in zip(hz, nos, tons_mot(hz, decouper(o))))
                           for o in officiel[hz][1]):
                    E(f"exception : {hz} {py} ({et['id']} {nv}) diffère de la liste officielle ({' / '.join(officiel[hz][1])})")

# ---------- grammaire
principales = Counter()
citees = set()
for et in etapes:
    for nv, cell in et["niveaux"].items():
        g = cell["Grammaire"]
        citees |= set(re.findall(r"\bg(?:\d{3}|O\d)\b", g))
        for ligne in g.split("\n"):
            if ligne.startswith("Fiches de la séquence"):
                for f in re.findall(r"\bg(?:\d{3}|O\d)\b", ligne):
                    principales[f] += 1
for f in sorted(citees - set(FICHES)):
    E(f"grammaire : fiche {f} citée mais absente du programme de grammaire")
for f in FICHES:
    if principales[f] == 0:
        (A if f in RESERVE else E)(f"grammaire : {f} n’a pas de séquence principale"
                                    + (" (en réserve)" if f in RESERVE else ""))
    elif principales[f] > 1:
        E(f"grammaire : {f} est fiche principale de {principales[f]} séquences")

# ---------- rubriques vides, fiche citée à la fois comme principale et « à revoir »
for et in etapes:
    for nv, cell in et["niveaux"].items():
        for r in ("Grammaire", "Documents sources"):
            for ligne in cell[r].split("\n"):
                if re.search(r" : *$", ligne):
                    E(f"rubrique : ligne sans contenu dans {et['id']} {nv} « {r} » : {ligne}")
        roles = defaultdict(list)
        for ligne in cell["Grammaire"].split("\n"):
            if ligne.startswith(("Fiches de la séquence", "À revoir")):
                for f in re.findall(r"(?:: |· )(g(?:\d{3}|O\d)) ", ligne):
                    roles[f].append(ligne.split(" :")[0])
        for f, ou in roles.items():
            if len(ou) > 1:
                E(f"grammaire : {f} citée {len(ou)} fois dans {et['id']} {nv}")

# ---------- typographie
for et in etapes:
    for nv, cell in et["niveaux"].items():
        for r, v in cell.items():
            if r != "Lexique" and "'" in v:
                E(f"typographie : apostrophe droite dans {et['id']} {nv} « {r} »")
            if r != "Lexique" and "  " in v:
                A(f"typographie : double espace dans {et['id']} {nv} « {r} »")
        m = re.match(r"(\d+) caract(è|e)res? nouveaux?", cell["Caractères"])
        if m:
            n = int(m.group(1))
            attendu = "caractère nouveau" if n <= 1 else "caractères nouveaux"
            if not cell["Caractères"].startswith(f"{n} {attendu}"):
                E(f"typographie : {et['id']} {nv} « {cell['Caractères'].splitlines()[0]} » (accord)")

# ---------- avertissements : alerte lexique
seuils = P.get("seuils_alerte_lexique", {})
alertes = Counter()
for et in etapes:
    for nv, cell in et["niveaux"].items():
        n = len([l for l in cell["Lexique"].split("\n") if l.strip()])
        if nv in seuils:
            bas, haut = seuils[nv]
            if n < bas:
                A(f"alerte lexique : {et['id']} {nv} : {n} mots (seuil bas {bas})")
                alertes["trop peu"] += 1
            elif n > haut:
                A(f"alerte lexique : {et['id']} {nv} : {n} mots (seuil haut {haut})")
                alertes["beaucoup"] += 1

# ---------- avertissements : niveaux voisins presque identiques


def elements(v):
    return {x.strip() for x in re.split(r"\s·\s|\n", v) if x.strip()}


voisins = 0
for et in etapes:
    nvs = [nv for nv in NIVEAUX if nv in et["niveaux"]]
    for a, b in zip(nvs, nvs[1:]):
        for r in RUBRIQUES:
            if r in SANS_COMPARAISON:
                continue
            ea, eb = elements(et["niveaux"][a][r]), elements(et["niveaux"][b][r])
            if ea and eb:
                j = len(ea & eb) / len(ea | eb)
                if j >= 0.5:
                    voisins += 1
                    A(f"niveaux voisins : {et['id']} {a}/{b} « {r} » : {int(j * 100)} % d’éléments communs")

# ---------- bilan
mots = sum(len(l) for l in attribution.values())
print(f"Programme : {len(etapes)} étapes, {sum(len(e['niveaux']) for e in etapes)} séquences, "
      f"{mots} mots placés pour {total_off} mots officiels, "
      f"{sum(1 for f in FICHES if principales[f])} fiches de grammaire sur {len(FICHES)} placées.")
print(f"Alertes lexique : {alertes['trop peu']} « trop peu », {alertes['beaucoup']} « beaucoup ». "
      f"Cases proches entre niveaux voisins : {voisins}.")
for x in avert:
    print("  avertissement :", x)
for x in echecs:
    print("  ÉCHEC :", x)
print(f"{len(echecs)} échec(s), {len(avert)} avertissement(s).")
sys.exit(1 if echecs else 0)
