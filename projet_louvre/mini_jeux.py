from utils import charger_fichier

def _charger_enigme(identifiant):
    enigmes = charger_fichier("enigmes.json")

    for e in enigmes:
        if e["id"] == identifiant:
            return e

    return {}
