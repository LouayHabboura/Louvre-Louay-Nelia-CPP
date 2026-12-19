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
    def _
        def enigme_logique(detective):
            e = _charger_enigme("E01")
            print(e["question"])

                for i in range(3):
                    reponse = input("Code : ")
def mots_cles(detective):
    e = _charger_enigme("E02")
    print(e["texte"]
    for i in range(3):
        reponse = input("Mot clé : ")
     if _normaliser(reponse) == _normaliser(e["reponse"]):
        detective["score"] += 10
    return \True

    def enigme_logique(detectiv):
        e = _charger_enigme("E01")
        print(e["question"])

        for i in range(3):
            reponse = input("Entrez le code : ")

            if reponse == e["reponse"]:
                detective["score"] += 10
                return True

            print("Mauvaise réponse")

        print("Vous forcez la porte avec un pied-de-biche")
        detective["score"] -= 10
        return False
