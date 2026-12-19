
import random
from utils import charger_fichier

def _charger_enigme(identifiant):
    enigmes = charger_fichier("enigmes.json")

    for e in enigmes:
        if e["id"] == identifiant:
            return e

    return {}


def _normaliser(texte):
    texte = texte.strip().lower()
    accents = "àâäéèêëîïôöùûüç"
    lettres = "aaaeeeeiioouuuc"

    for i in range(len(accents)):
        texte = texte.replace(accents[i], lettres[i])

    return texte


def enigme_logique(detective):
    e = _charger_enigme("E01")
    print(e["question"])

    for i in range(3):
        reponse = input("Entrez le code : ")

        if reponse == e["reponse"]:
            detective["score"] += 10
            return True

        print("Mauvaise réponse")

    print("Vous forcez la porte avec un pied-de-biche")
    detective["score"] -= 10
    return False


def mots_cles(detective):
    e = _charger_enigme("E02")
    print(e["texte"])

    for i in range(3):
        reponse = input("Mot clé : ")

        if _normaliser(reponse) == _normaliser(e["reponse"]):
            detective["score"] += 10
            return True

        detective["score"] -= 2
        print("Mauvaise réponse")

    print("La réponse était :", e["reponse"])
    return False


def incoherence(detective, verite):
    e = _charger_enigme("E03")
    version = None

    for v in e["versions"]:
        if v["type"] == verite["type_affaire"]:
            version = v

    if version == None:
        return False

    print(e["titre"])
    print(version["question"])

    for lettre in version["choix"]:
        print(lettre + " : " + version["choix"][lettre])

    essais = 0
    comp = False

    while essais < 3 and comp == False:
        rep = input("Quel est votre choix ? A, B ou C : ")
        rep = rep.strip().upper()

        if rep in version["choix"]:
            if rep == version["bonne_reponse"]:
                detective["score"] += 10
                print("Bonne réponse !")
                comp = True
            else:
                detective["score"] -= 3
                essais += 1
                print("Mauvaise réponse")
        else:
            print("Choix invalide")

    if comp == False:
        print("La bonne réponse était :", version["bonne_reponse"])

    return comp


def horaires(detective):
    e = _charger_enigme("E04")
    L = e["evenements"]
    ordre = ""

    for v in L:
        ordre += v["lettre"]

    random.shuffle(L)

    for v in L:
        print(v["lettre"], ":", v["evenement"])

    for i in range(3):
        rep = input("Ordre des lettres : ")
        rep = rep.lower().replace(" ", "")

        if rep == ordre:
            detective["score"] += 10
            print("Bonne réponse")
            print("Chronologie :", ordre)
            return True

        detective["score"] -= 3
        print("Mauvaise réponse")

    print("Chronologie :", ordre)
    return False
