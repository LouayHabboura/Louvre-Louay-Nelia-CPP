
import json
import os

def chemin(nom):
    return os.path.join("data", nom)

def charger_fichier(nom):
    with open(chemin(nom), "r", encoding="utf-8") as f:
        donnees = json.load(f)
    return donnees

def ecrire_json(donnees, nom):
    with open(chemin(nom), "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=4)

def noter_au_journal(message):
    pass

def remplacer_rapport(contenu):
    pass

def trier(scores):
    pass
