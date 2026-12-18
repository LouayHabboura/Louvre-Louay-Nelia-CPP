
import os
import time
from utils import *

def verifier():
    if not os.path.exists(chemin("sauvegarde.json")):
        return False

    if os.path.getsize(chemin("sauvegarde.json")) == 0:
        return False

    D = charger_fichier("sauvegarde.json")

    for cle in ["detective", "contexte", "verite"]:
        if cle not in D:
            return False
        if D[cle] == None:
            return False

    return True


def charger():
    D = charger_fichier("sauvegarde.json")
    return D["detective"], D["contexte"], D["verite"]


def sauvegarder(detective, contexte, verite):
    D = {}
    D["detective"] = detective
    D["contexte"] = contexte
    D["verite"] = verite
    D["sauvegarde_le"] = time.strftime("%d/%m/%Y %H:%M:%S")

    ecrire_json(D, "sauvegarde.json")


def effacer():
    D = {}
    D["detective"] = None
    D["contexte"] = None
    D["verite"] = None
    D["sauvegarde_le"] = None

    ecrire_json(D, "sauvegarde.json")


