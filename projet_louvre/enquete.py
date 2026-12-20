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


def interroger(detective, code, verite, contexte):
    categorie, nom,role=trouver_personne(code)
    if categorie==None:
        print("Personnage inconnu.")
        return
    temoignages=charger_fichier("temoignages.json")
    temoin=None
    for t in temoignages:
        if t["code"]==code:
            temoin=t
    if temoin==None:
        print("Aucun temoignage trouve.")
        return
    implique=False
    if code==verite["coupable_principal"] or code == verite["complice"]:
        implique=True
    if implique:
        texte= random.choice(temoin["coupable"])
        attitude="nerveux"
    else:
        texte =random.choice(temoin["innocent"])
        attitude ="calme"
    if random.randint(1, 10) <= 3:
        if attitude=="nerveux":
            attitude="calme"
        else:
            attitude= "nerveux"
    print("-----")
    print(nom+" ("+role+")")
    print(texte)
    print("Attitude : "+attitude)
    deja = False
    for c in contexte["interroges"]:
        if c==code:
            deja=True
    if not deja:
        contexte["interroges"].append(code)
        detective["score"] = detective["score"]0+5
    if categorie=="visiteur":
        deja_suspect=False
        for c in detective["suspects_identifies"]:
            if c==code:
                deja_suspect=True
        if not deja_suspect:
            detective["suspects_identifies"].append(code)