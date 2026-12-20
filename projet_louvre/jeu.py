import random
from personnages import VISITEURS, EMPLOYES, CODES
from utils import charger_fichier, ecrire_json, noter_au_journal
from indices import choisir_indices
from mini_jeux import enigme_logique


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
    print("Score du détective :", detective["score"])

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
            print("Indice", code, "ajouté à votre dossier")


def _chapitre1(detective, contexte, verite):
    print("CHAPITRE 1 - DÉCOUVERTE DU VOL")
    print("Quatre bijoux ont disparu au musée du Louvre.")
    print("Le directeur vous demande de venir enquêter.")

    objets = charger_fichier("objets_voles.json")

    print("Liste des pièces disparues :")

    for objet in objets:
        print(objet["id"], objet["nom"])
        print("Vitrine :", objet["vitrine"])
        print("Emplacement :", objet["emplacement"])
        print("Valeur :", objet["valeur_estimee"], "euros")

    print("Valeur totale :", verite["vol_au_depart"], "euros")
    print("Vous arrivez dans la Galerie d'Apollon.")

    noter_au_journal("Découverte du vol des bijoux")

    detective["chapitre"] = 2

    entrer()


def _chapitre2(detective, contexte, verite):
    print("CHAPITRE 2 - INSPECTION DE LA SCÈNE")
    print("Vous examinez les vitrines V12, V14, V16 et V18.")
    print("Le système d'alarme a été neutralisé.")

    _relever_indice(detective, "I01", verite)

    if enigme_logique(detective):
        print("La porte s'ouvre avec le code.")
    else:
        print("La porte est forcée.")

    print("Vous accédez aux images des caméras.")
    print("Les images seront analysées au chapitre 4.")

    noter_au_journal("Inspection de la scène terminée")

    detective["chapitre"] = 3

    entrer()