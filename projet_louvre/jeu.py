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
    d = len(detective["indices_trouves"])
    _relever_indice(detective, "I02", contexte)
    if d<len(detective["indices_trouves"]):
        print("[+ Indice I02 ajoute a votre dossier]")
    d=len(detective["indices_trouves"])
    _relever_indice(detective, "I06", contexte)
    if d<len(detective["indices_trouves"]):
        print("[+ Indice I06 ajoute a votre dossier]")
    d=len(detective["indices_trouves"])
    _relever_indice(detective, "I08", contexte)
    if d<len(detective["indices_trouves"]):
        print("[+ Indice I08 ajoute a votre dossier]")
    afficher_cartes(detective, contexte)
    incoherence(detective, contexte)
    d=analyser(detective, contexte)
    afficher_scores(d)
    noter_au_journal("Chapitre 4 : analyse des indices.")
    entrer()
    detective["chapitre"]=5


def _chapitre5(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 5 - RECONSTITUTION CHRONOLOGIQUE")
    print("==============================================================")
    print("Les journaux techniques de la nuit sont enfin exploitables.")
    print("Reconstituez le deroule des faits pour comprendre la mecanique du vol.")
    d=horaires(detective)
    if d:
        e=len(detective["indices_trouves"])
        _relever_indice(detective, "I07",contexte)
        if e<len(detective["indices_trouves"]):
            print("[+ Indice I07 ajoute a votre dossier]")
        if contexte["type_affaire"]=="faux_vol":
            e=len(detective["indices_trouves"])
            _relever_indice(detective, "I09",contexte)
            if e<len(detective["indices_trouves"]):
                print("[+ Indice I09 ajoute a votre dossier]")
    afficher_cartes(detective,contexte)
    noter_au_journal("Chapitre 5 : reconstitution chronologique.")
    entrer()
    detective["chapitre"]=6


def _chapitre6(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 6 - ACCUSATION FINALE")
    print("==============================================================")
    if contexte["type_affaire"]=="faux_vol":
        d=len(detective["indices_trouves"])
        _relever_indice(detective,"I10",contexte)
        if len(detective["indices_trouves"])>d:
            print("[+ Indice I10 ajoute a votre dossier]")
    d=analyser(detective,contexte)
    afficher_scores(d)
    print("Le procureur attend votre mandat. Qui est le coupable ?")
    print("Codes : V01 a V07 - ou 'aucun' si vous pensez qu'il n'y a pas de vol.")
    e=None
    f=True
    while f:
        g=input("Coupable (V01 a V07, ou 'aucun') : ")
        g=g.strip().upper()
        if g=="AUCUN":
            e=None
            f=False
        else:
            h=False
            for i in VISITEURS:
                if i[0]==g:
                    h=True
            if h:
                e=g
                f=False
            else:
                print("Code inconnu. Reessayez.")
    j=None
    if e!=None:
        print("Le coupable a-t-il agi avec un complice ?")
        print("Codes : E01 a E05 - ou 'aucun' s'il a agi seul.")
        f=True
        while f:
            g=input("Complice (E01 a E05, ou 'aucun') : ")
            g=g.strip().upper()
            if g=="AUCUN":
                j=None
                f=False
            else:
                h=False
                for i in EMPLOYES:
                    if i[0]==g:
                        h=True
                if h:
                    j=g
                    f=False
                else:
                    print("Code inconnu. Reessayez.")
    _conclure(detective,contexte,verite,e,j)


def _conclure(detective, contexte, verite, accuse, complice_accuse):
    f=verite["coupable_principal"]
    g=verite["complice"]
    h=verite["type_affaire"]
    if h=="faux_vol":
        if accuse==None:
            i="affaire_resolue"
            j=60
        else:
            i="erreur_judiciaire"
            j=10
    else:
        if accuse==None:
            i="affaire_non_resolue"
            j=5
        elif accuse==f:
            if g==None:
                if complice_accuse==None:
                    i="affaire_resolue"
                    j=60
                else:
                    i="erreur_judiciaire"
                    j=10
            else:
                if complice_accuse==g:
                    i="affaire_resolue"
                    j=60
                else:
                    i="coupable_trouve_complice_manquant"
                    j=30
        else:
            i="erreur_judiciaire"
            j=10
    detective["score"]=detective["score"]+j
    print("==============================================================")
    print("VERDICT")
    print("==============================================================")
    if i=="affaire_resolue":
        if h=="faux_vol":
            print("Vous avez compris : aucun vol n'a eu lieu.")
            print("Les bijoux n'ont jamais quitte le musee et sont retrouves.")
        else:
            print("Accusation brillante. Le coupable est confondu.")
            print("Les bijoux sont retrouves et la justice est rendue au Louvre.")
    elif i=="coupable_trouve_complice_manquant":
        print("Le coupable est identifie, mais son complice court toujours.")
        print("Une partie de l'affaire reste irresolue.")
    elif i=="erreur_judiciaire":
        print("Erreur judiciaire : une personne innocente a ete accusee a tort.")
        print("Le veritable coupable court toujours.")
    else:
        print("Faute d'accusation, le parquet classe l'affaire sans suite.")
        print("L'affaire du Louvre restera non resolue.")
    print("Type d'affaire reel : "+h)
    if f!=None:
        print("Coupable reel : "+CODES[f])
    else:
        print("Coupable reel : aucun")
    if g!=None:
        print("Complice reel : "+CODES[g])
    print("Score final du detective : "+str(detective["score"]))
    if accuse!=None:
        k=CODES[accuse]
    else:
        k="aucun"
    if complice_accuse!=None:
        l=CODES[complice_accuse]
    else:
        l="aucun"
    m=""
    m=m+"Rapport final de l'enquete\n"
    m=m+"Detective : "+detective["nom"]+"\n"
    m=m+"Type d'affaire : "+h+"\n"
    if f!=None:
        m=m+"Coupable reel : "+CODES[f]+"\n"
    else:
        m=m+"Coupable reel : aucun\n"
    if g!=None:
        m=m+"Complice reel : "+CODES[g]+"\n"
    else:
        m=m+"Complice reel : aucun\n"
    m=m+"Accuse par le detective : "+k+"\n"
    m=m+"Complice accuse : "+l+"\n"
    m=m+"Denouement : "+i+"\n"
    m=m+"Score final : "+str(detective["score"])+"\n"
    remplacer_rapport(m)
    noter_au_journal("Fin de partie : "+i+", score "+str(detective["score"]))
    print("Rapport final enregistre dans data/rapport_final.txt")
    print("Journal de bord enregistre dans data/journal_enquete.txt")
    print("Merci d'avoir enquete, Detective "+detective["nom"]+".")


def debuter_enquete(detective):
    b=charger_fichier("sauvegarde.json")
    c=False
    d=None
    e=None
    if b["detective"]!=None:
        f=input("Une sauvegarde existe. Reprendre la partie ? (o/n) : ")
        if f.strip().lower()=="o":
            c=True
            for g in b["detective"]:
                detective[g]=b["detective"][g]
            d=b["contexte"]
            e=b["verite"]
    if not c:
        e=_generer_partie()
        d={"interroges":[]}
    if c:
        _afficher_etat(detective,e)
        entrer()
    while detective["chapitre"]<6:
        f=detective["chapitre"]
        if f==1:
            _chapitre1(detective,d,e)
        elif f==2:
            _chapitre2(detective,d,e)
        elif f==3:
            _chapitre3(detective,d,e)
        elif f==4:
            _chapitre4(detective,d,e)
        elif f==5:
            _chapitre5(detective,d,e)
        b={"detective":detective,"contexte":d,"verite":e,"sauvegarde_le":time.strftime("%d/%m/%Y %H:%M:%S")}
        ecrire_json(b,"sauvegarde.json")
    _chapitre6(detective,d,e)
    b={"detective":None,"contexte":None,"verite":None,"sauvegarde_le":None}
    ecrire_json(b,"sauvegarde.json")