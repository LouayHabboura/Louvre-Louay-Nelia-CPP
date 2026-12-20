import random
import time
from personnages import VISITEURS, EMPLOYES, CODES
from utils import charger_fichier, ecrire_json, noter_au_journal,remplacer_rapport
from indices import choisir_indices,analyser,afficher_cartes,afficher_scores
from mini_jeux import enigme_logique,mots_cles,incoherence,horaires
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
    print("==============================================================")
    print("CHAPITRE 1 — DÉCOUVERTE DU VOL")
    print("==============================================================")
    print()
    print("Paris, 8 h 05. Une nuit froide de mars vient de s'achever.")
    print("Le téléphone sonne : le directeur du musée du Louvre est au bout du fil.")
    print()
    print("« Détective " + detective["nom"] + ", il faut venir immédiatement ! Cette nuit, la Galerie")
    print("d'Apollon a été dérobée. Quatre pièces majeures ont disparu »")
    print()
    print("Liste des pièces disparues :")

    objets = charger_fichier("objets_voles.json")
    total = 0

    for objet in objets:
        valeur = format(objet["valeur_estimee"], ",").replace(",", " ")
        print("  •", objet["id"], "—", objet["nom"], "— vitrine", objet["vitrine"] + ",", objet["emplacement"], "—", valeur, "€")
        total += objet["valeur_estimee"]

    print("  Valeur totale estimée :", format(total, ",").replace(",", " "), "€")
    print()
    print("Vous gagnez la Galerie d'Apollon : quatre vitrines vides, un sas d'alarme")
    print("neutralisé, et un personnel sous le choc. L'enquête commence.")
    print()

    noter_au_journal("Chapitre 1 : découverte du vol.")
    entrer()
    detective["chapitre"] = 2


def _chapitre2(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 2 — INSPECTION DE LA SCÈNE")
    print("==============================================================")
    print()
    print("La scène est bouclée, rubalises déployées. Vous examinez les vitrines :")
    print("les serrures V12, V14, V16 et V18 présentent des micro-rayures récentes,")
    print("et le système d'alarme a été neutralisé de 23 h 52 à 00 h 01.")

    avant = len(detective["indices_trouves"])
    _relever_indice(detective, "I01", verite)

    if len(detective["indices_trouves"]) > avant:
        print("[+ Indice I01 ajouté à votre dossier]")

    print()
    print("Seule une personne connaissant le code de maintenance a pu agir ainsi.")
    print("Le directeur vous confie les accès : « Ouvrez la salle des caméras pour")
    print("consulter les enregistrements de la nuit. »")
    print()

    enigme_logique(detective)

    print()
    print("La salle des caméras est ouverte. Les images sont copiées ; leur analyse")
    print("demandera quelques heures (elle sera disponible au chapitre 4).")
    print()

    noter_au_journal("Chapitre 2 : inspection de la scène.")
    entrer()
    detective["chapitre"] = 3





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
    avant=len(detective["indices_trouves"])
    _relever_indice(detective, "I02", verite)
    if len(detective["indices_trouves"])>avant:
        print("[+ Indice I02 ajoute a votre dossier]")
    avant=len(detective["indices_trouves"])
    _relever_indice(detective, "I06", verite)
    if len(detective["indices_trouves"])>avant:
        print("[+ Indice I06 ajoute a votre dossier]")
    avant=len(detective["indices_trouves"])
    _relever_indice(detective, "I08", verite)
    if len(detective["indices_trouves"])>avant:
        print("[+ Indice I08 ajoute a votre dossier]")
    afficher_cartes(detective, verite)
    incoherence(detective, verite)
    scores=analyser(detective, verite)
    afficher_scores(scores)
    noter_au_journal("Chapitre 4 : analyse des indices.")
    entrer()
    detective["chapitre"]=5


def _chapitre5(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 5 - RECONSTITUTION CHRONOLOGIQUE")
    print("==============================================================")
    print("Les journaux techniques de la nuit sont enfin exploitables.")
    print("Reconstituez le deroule des faits pour comprendre la mecanique du vol.")
    if horaires(detective):
        avant=len(detective["indices_trouves"])
        _relever_indice(detective, "I07", verite)
        if len(detective["indices_trouves"])>avant:
            print("[+ Indice I07 ajoute a votre dossier]")
        if verite["type_affaire"]=="faux_vol":
            avant=len(detective["indices_trouves"])
            _relever_indice(detective, "I09", verite)
            if len(detective["indices_trouves"])>avant:
                print("[+ Indice I09 ajoute a votre dossier]")
    afficher_cartes(detective, verite)
    noter_au_journal("Chapitre 5 : reconstitution chronologique.")
    entrer()
    detective["chapitre"]=6


def _chapitre6(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 6 - ACCUSATION FINALE")
    print("==============================================================")
    if verite["type_affaire"]=="faux_vol":
        avant=len(detective["indices_trouves"])
        _relever_indice(detective, "I10", verite)
        if len(detective["indices_trouves"])>avant:
            print("[+ Indice I10 ajoute a votre dossier]")
    scores=analyser(detective, verite)
    afficher_scores(scores)
    print("Le procureur attend votre mandat. Qui est le coupable ?")
    print("Codes : V01 a V07 - ou 'aucun' si vous pensez qu'il n'y a pas de vol.")
    code_accuse=None
    continuer=True
    while continuer:
        rep=input("Coupable (V01 a V07, ou 'aucun') : ")
        rep=rep.strip().upper()
        if rep=="AUCUN":
            code_accuse=None
            continuer=False
        else:
            valide=False
            for visiteur in VISITEURS:
                if visiteur[0]==rep:
                    valide=True
            if valide:
                code_accuse=rep
                continuer=False
            else:
                print("Code inconnu. Reessayez.")
    code_complice=None
    if code_accuse!=None:
        print("Le coupable a-t-il agi avec un complice ?")
        print("Codes : E01 a E05 - ou 'aucun' s'il a agi seul.")
        continuer=True
        while continuer:
            rep=input("Complice (E01 a E05, ou 'aucun') : ")
            rep=rep.strip().upper()
            if rep=="AUCUN":
                code_complice=None
                continuer=False
            else:
                valide=False
                for employe in EMPLOYES:
                    if employe[0]==rep:
                        valide=True
                if valide:
                    code_complice=rep
                    continuer=False
                else:
                    print("Code inconnu. Reessayez.")
    _conclure(detective, contexte, verite, code_accuse, code_complice)


def _conclure(detective, contexte, verite, code_accuse, code_complice):
    coupable_reel=verite["coupable_principal"]
    complice_reel=verite["complice"]
    type_affaire=verite["type_affaire"]
    if type_affaire=="faux_vol":
        if code_accuse==None:
            denouement="affaire_resolue"
            points=60
        else:
            denouement="erreur_judiciaire"
            points=10
    else:
        if code_accuse==None:
            denouement="affaire_non_resolue"
            points=5
        elif code_accuse==coupable_reel:
            if complice_reel==None:
                if code_complice==None:
                    denouement="affaire_resolue"
                    points=60
                else:
                    denouement="erreur_judiciaire"
                    points=10
            else:
                if code_complice==complice_reel:
                    denouement="affaire_resolue"
                    points=60
                else:
                    denouement="coupable_trouve_complice_manquant"
                    points=30
        else:
            denouement="erreur_judiciaire"
            points=10
    detective["score"]=detective["score"]+points
    print("==============================================================")
    print("VERDICT")
    print("==============================================================")
    if denouement=="affaire_resolue":
        if type_affaire=="faux_vol":
            print("Vous avez compris : aucun vol n'a eu lieu.")
            print("Les bijoux n'ont jamais quitte le musee et sont retrouves.")
        else:
            print("Accusation brillante. Le coupable est confondu.")
            print("Les bijoux sont retrouves et la justice est rendue au Louvre.")
    elif denouement=="coupable_trouve_complice_manquant":
        print("Le coupable est identifie, mais son complice court toujours.")
        print("Une partie de l'affaire reste irresolue.")
    elif denouement=="erreur_judiciaire":
        print("Erreur judiciaire : une personne innocente a ete accusee a tort.")
        print("Le veritable coupable court toujours.")
    else:
        print("Faute d'accusation, le parquet classe l'affaire sans suite.")
        print("L'affaire du Louvre restera non resolue.")
    print("Type d'affaire reel : "+type_affaire)
    if coupable_reel!=None:
        print("Coupable reel : "+CODES[coupable_reel])
    else:
        print("Coupable reel : aucun")
    if complice_reel!=None:
        print("Complice reel : "+CODES[complice_reel])
    print("Score final du detective : "+str(detective["score"]))
    if code_accuse!=None:
        noms_accuses=CODES[code_accuse]
    else:
        noms_accuses="aucun"
    if code_complice!=None:
        noms_complices=CODES[code_complice]
    else:
        noms_complices="aucun"
    rapport=""
    rapport=rapport+"Rapport final de l'enquete\n"
    rapport=rapport+"Detective : "+detective["nom"]+"\n"
    rapport=rapport+"Type d'affaire : "+type_affaire+"\n"
    if coupable_reel!=None:
        rapport=rapport+"Coupable reel : "+CODES[coupable_reel]+"\n"
    else:
        rapport=rapport+"Coupable reel : aucun\n"
    if complice_reel!=None:
        rapport=rapport+"Complice reel : "+CODES[complice_reel]+"\n"
    else:
        rapport=rapport+"Complice reel : aucun\n"
    rapport=rapport+"Accuse par le detective : "+noms_accuses+"\n"
    rapport=rapport+"Complice accuse : "+noms_complices+"\n"
    rapport=rapport+"Denouement : "+denouement+"\n"
    rapport=rapport+"Score final : "+str(detective["score"])+"\n"
    remplacer_rapport(rapport)
    noter_au_journal("Fin de partie : "+denouement+", score "+str(detective["score"]))
    print("Rapport final enregistre dans data/rapport_final.txt")
    print("Journal de bord enregistre dans data/journal_enquete.txt")
    print("Merci d'avoir enquete, Detective "+detective["nom"]+".")


def debuter_enquete(detective):
    sauvegarde=charger_fichier("sauvegarde.json")
    reprise=False
    contexte=None
    verite=None
    if sauvegarde["detective"]!=None:
        rep=input("Une sauvegarde existe. Reprendre la partie ? (o/n) : ")
        if rep.strip().lower()=="o":
            reprise=True
            for cle in sauvegarde["detective"]:
                detective[cle]=sauvegarde["detective"][cle]
            contexte=sauvegarde["contexte"]
            verite=sauvegarde["verite"]
    if not reprise:
        verite=_generer_partie()
        contexte={"interroges":[]}
    if reprise:
        _afficher_etat(detective, verite)
        entrer()
    while detective["chapitre"]<6:
        chapitre=detective["chapitre"]
        if chapitre==1:
            _chapitre1(detective, contexte, verite)
        elif chapitre==2:
            _chapitre2(detective, contexte, verite)
        elif chapitre==3:
            _chapitre3(detective, contexte, verite)
        elif chapitre==4:
            _chapitre4(detective, contexte, verite)
        elif chapitre==5:
            _chapitre5(detective, contexte, verite)
        sauvegarde={"detective":detective,"contexte":contexte,"verite":verite,"sauvegarde_le":time.strftime("%d/%m/%Y %H:%M:%S")}
        ecrire_json(sauvegarde, "sauvegarde.json")
    _chapitre6(detective, contexte, verite)
    sauvegarde={"detective":None,"contexte":None,"verite":None,"sauvegarde_le":None}
    ecrire_json(sauvegarde, "sauvegarde.json")
