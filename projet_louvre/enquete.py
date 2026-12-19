import random
from utils import charger_fichier
from personnages import VISITEURS,EMPLOYES

def trouver_personne(code):
    for p in VISITEURS:
        if p[0]==code:
            return ("visiteur",p[1],p[2])
    for p in EMPLOYES:
        if p[0]==code:
            return ("employe",p[1],p[2])
    return(None,None,None)