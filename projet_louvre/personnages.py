
from utils import charger_fichier

def _lire_personnages(nom_fichier):
    personnages = charger_fichier(nom_fichier)
    T = ()

    for p in personnages:
        T = T + ((p["code"], p["nom"], p["role"]),)

    return T


VISITEURS = _lire_personnages("visiteurs.json")
EMPLOYES = _lire_personnages("employes.json")

CODES = {}

for p in VISITEURS:
    CODES[p[0]] = p[1]

for p in EMPLOYES:
    CODES[p[0]] = p[1]
