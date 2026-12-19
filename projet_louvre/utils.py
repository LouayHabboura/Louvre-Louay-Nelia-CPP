
import json
import os

def chemin(nom):
    return "data/"+nom

def charger_fichier(nom):
    with open(chemin(nom), "r", encoding="utf-8") as f:
        return json.load(f)

def ecrire_json(donnees, nom):
    with open(chemin(nom), "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=4)

def noter_au_journal(message):
    with open(chemin("rapport_final.txt"),"w",encoding="utf_8") as f:
        f.write(message+"\n")

def remplacer_rapport(contenu):
    with open(chemin("rapport_final.txt"),"w",encoding="utf-8") as f:
        f.write(contenu)

def trier(scores):
    liste=[]
    for code in scores:
        liste.append((code,scores[code]))
    n=len(liste)
    for i in range(n):
        for j in range(i+1,n):
            if liste[i][1]<liste[j][1]:
                tmp=liste[i]
                liste[i]=liste[j]
                liste[j]=tmp
    return liste