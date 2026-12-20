import random
from personnages import VISITEURS, EMPLOYES, CODES
from utils import charger_fichier, ecrire_json
from indices import choisir_indices


def entrer():
    input("Appuyez sur Entrée pour continuer")


def _generer_partie():
    types = ["voleur_unique", "voleur_complice", "faux_vol", "mise_en_scene"]
    type_affaire = random.choice(types)

    coupable = None
    complice = None
    innocente = None

    if type_affaire != "faux_vol":
        coupable = random.choice(VISITEURS)[0]

    if type_affaire == "voleur_complice":
        complice = random.choice(EMPLOYES)[0]

    if type_affaire == "mise_en_scene":
        innocente = random.choice(VISITEURS)[0]

        while innocente == coupable:
            innocente = random.choice(VISITEURS)[0]

    scores = {}

    for code in CODES:
        scores[code] = random.randint(0, 30)

    total = 0

    for objet in charger_fichier("objets_voles.json"):
        total += objet["valeur_estimee"]

    verite = {
        "coupable_principal": coupable,
        "complice": complice,
        "type_affaire": type_affaire,
        "innocente": innocente,
        "vol_au_depart": total,
        "scores_de_base": scores
    }

    ecrire_json(verite, "verite_partie.json")

    return verite


def _afficher_etat(detective, verite):
    print("Chapitre :", detective["chapitre"])
    print("Score :", detective["score"])

    suspects = detective["suspects_identifies"]
    print("Suspects identifiés :", len(suspects), "/", len(VISITEURS))

    for code in suspects:
        print(CODES[code])

    indices = detective["indices_trouves"]
    total = choisir_indices(verite["type_affaire"])

    print("Indices trouvés :", len(indices), "/", len(total))

    for code in indices:
        print(code)


def _relever_indice(detective, code, verite):
    if code in choisir_indices(verite["type_affaire"]):
        if code not in detective["indices_trouves"]:
            detective["indices_trouves"].append(code)
            print("Nouvel indice trouvé :", code)


def _chapitre1(detective, contexte, verite):
    detective["chapitre"] = 1

    print("Chapitre 1 : Le vol des bijoux")
    print("Des bijoux ont disparu au musée du Louvre.")
    print("Vous devez découvrir ce qui s'est passé.")

    _afficher_etat(detective, verite)

    entrer()