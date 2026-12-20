import random
from personnages import VISITEURS, EMPLOYES, CODES
from utils import charger_fichier, ecrire_json,noter_au_journal,remplacer_rapport
from mini_jeux import incoherence,enigme_logique,mots_cles,horaires
from indices import choisir_indices,analyser,afficher_cartes,afficher_scores
from enquete import interroger,trouver_personne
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

def _chapitre3(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 3 - INTERROGATOIRES")
    print("==============================================================")
    print("Sept visiteurs etaient presents au musee durant la nuit :")
    for v in VISITEURS:
        print(" "+v[0]+" - "+v[1]+" ("+v[2]+")")
    print("Cinq employes etaient de service :")
    for e in EMPLOYES:
        print(" " + e[0] + " - " +e[1] + " ("+e[2]+")")
    print("Interrogez les personnes une a une. Tapez un code (V01 a V07, E01 a E05),")
    print("'aide' pour rappeler la liste, ou 'suite' pour passer au chapitre suivant.")
    continuer = True
    while continuer:
        rep=input("Code : ")
        rep=rep.strip().upper()
        if rep=="SUITE":
            continuer = False
        elif rep=="AIDE":
            print(" Visiteurs : V01 a V07. Employes : E01 a E05.")
        else:
            categorie,nom,role=trouver_personne(rep)
            if categorie==None:
                print("Code inconnu. Reessayez.")
            else:
                interroger(detective,rep,verite,contexte)
    print("Avant de quitter le musee, un gardien vous remet le registre de nuit")
    print("retrouve sur une cle USB dans le bureau de la securite.")
    avant=len(detective["indices_trouves"])
    _relever_indice(detective,"I03",verite)
    if avant<len(detective["indices_trouves"]):
        print("[+ Indice I03 ajoute a votre dossier]")
    reussite=mots_cles(detective)
    if reussite:
        avant=len(detective["indices_trouves"])
        _relever_indice(detective,"I04",verite)
        if avant<len(detective["indices_trouves"]):
            print("[+ Indice I04 ajoute a votre dossier]")
    else:
        print("Le registre reste inexploitable.")
    avant=len(detective["indices_trouves"])
    _relever_indice(detective,"I05",verite)
    if avant<len(detective["indices_trouves"]):
        print("[+ Indice I05 ajoute a votre dossier]")
    noter_au_journal("Chapitre 3 : interrogatoires.")
    entrer()
    detective["chapitre"]=4


def _chapitre4(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 4 - ANALYSE DES INDICES")
    print("==============================================================")
    print("Le laboratoire et le service video rendent leurs conclusions :")
    d = len(a["indices_trouves"])
    _relever_indice(a, "I02", c)
    if d<len(a["indices_trouves"]):
        print("[+ Indice I02 ajoute a votre dossier]")
    d=len(a["indices_trouves"])
    _relever_indice(a, "I06", c)
    if d<len(a["indices_trouves"]):
        print("[+ Indice I06 ajoute a votre dossier]")
    d=len(a["indices_trouves"])
    _relever_indice(a, "I08", c)
    if d<len(a["indices_trouves"]):
        print("[+ Indice I08 ajoute a votre dossier]")
    afficher_cartes(a, c)
    incoherence(a,c)
    d=analyser(a,c)
    afficher_scores(d)
    noter_au_journal("Chapitre 4 : analyse des indices.")
    entrer()
    a["chapitre"]=5


def _chapitre5(detective, contexte, verite):
    pass

def _chapitre6(detective, contexte, verite):
    pass

def _conclure(detective, contexte, verite, code_accuse, code_complice):
    pass

def debuter_enquete(detective):
    pass