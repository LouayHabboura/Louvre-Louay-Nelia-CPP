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


def mots_cles(detective):
    e = _charger_enigme("E02")
    print(e["texte"])
    for i in range(3):
        reponse = input("Mot clé : ")
    if _normaliser(reponse) == _normaliser(e["reponse"]):
        detective["score"] += 10
    return True

def incoherence(detective, verite):
    e=_charger_enigme("E03")
    version=None
    for v in e["versions"]:
        if v["type"]==verite["type_affaire"]:
            version=v
    if version==None:
        return False
    print(e["titre"])
    print(version["question"])
    for lettre in version["choix"]:
        print(lettre+" : "+version["choix"][lettre])
    essais=0
    comp=False
    while essais< 3 and comp==False:
        rep=input("Quel est votre choix ? A,B ou C ?: ")
        rep=rep.strip().upper()
        if rep in version["choix"]:
            if rep==version["bonne_reponse"]:
                detective["score"]=detective["score"]+10
                print("Bonne réponse !")
                comp=True
            else:
                detective["score"]=detective["score"]-3
                essais+=1
                print("Mauvaise reponse")
        else:
            print("Choix invalide")
    if comp==False:
        print("La bonne réponse étais: "+version["bonne_reponse"])
    return comp

