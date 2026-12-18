
from utils import charger_fichier, trier
from personnages import VISITEURS, CODES

def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        return ["I01", "I07", "I09", "I10"]

    L = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]

    if type_affaire == "mise_en_scene":
        L.append("I08")

    return L


def _cibles(role, verite):
    implique = []
    innocente = []

    coupable = verite["coupable_principal"]
    complice = verite["complice"]
    piege = verite["innocente"]

    if role == "contournement_alarme" or role == "temoignage_contradictoire":
        if complice != None:
            implique.append(complice)
        elif coupable != None:
            implique.append(coupable)

    elif role == "empreinte_gants" or role == "chronologie_trou":
        if coupable != None:
            implique.append(coupable)

    elif role == "extrait_camera":
        if verite["type_affaire"] == "mise_en_scene":
            if piege != None:
                implique.append(piege)
        elif coupable != None:
            implique.append(coupable)

    elif role == "mise_en_scene":
        if piege != None:
            implique.append(piege)

    elif role == "alibi_solide":
        for p in VISITEURS:
            if p[0] != coupable and p[0] != piege:
                innocente.append(p[0])

    elif role == "faux_vol":
        for p in VISITEURS:
            innocente.append(p[0])

    return implique, innocente


def cartes_trouvees(detective, verite):
    cartes = charger_fichier("indices.json")
    L = []

    for carte in cartes:
        if carte["id"] in detective["indices_trouves"]:
            implique, innocente = _cibles(carte["role"], verite)
            carte["implique"] = implique
            carte["innocente"] = innocente
            L.append(carte)

    return L


def analyser(detective, verite):
    scores = {}

    for code in verite["scores_de_base"]:
        scores[code] = verite["scores_de_base"][code]

    for carte in cartes_trouvees(detective, verite):
        for code in carte["implique"]:
            scores[code] = scores[code] + 15

        for code in carte["innocente"]:
            scores[code] = scores[code] - 20

    hypotheses = []

    for code in scores:
        if scores[code] > 100:
            scores[code] = 100
        elif scores[code] < 0:
            scores[code] = 0

        if scores[code] >= 70:
            hypotheses.append(CODES[code] + " : très suspect, concentrez vos recherches.")
        elif scores[code] >= 45:
            hypotheses.append(CODES[code] + " : suspect, à interroger en priorité.")
        elif scores[code] <= 10:
            hypotheses.append(CODES[code] + " : quasiment innocenté.")

    detective["hypotheses"] = hypotheses

    return scores


def afficher_cartes(detective, verite):
    for carte in cartes_trouvees(detective, verite):
        print(carte["id"], carte["titre"])
        print(carte["texte"])


def afficher_scores(scores):
    for code, score in trier(scores):
        print(CODES[code], ":", score, "/ 100")
