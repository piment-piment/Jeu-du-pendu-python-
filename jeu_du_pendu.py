import random
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z ']
mots = ['python', 'programmation', 'ordinateur', 'jeu', 'pendu', 'developpeur', 'algorithme', 'variable', 'fonction', 'boucle']


def dessin(compteur):
    ligne_1 = "  __________ "
    ligne_2 = "    | /    | "
    ligne_3 = "    |        "
    ligne_4 = "    |        "
    ligne_5 = "    |        "
    ligne_6 = "    |        "
    ligne_7 = "    |        "
    ligne_8 = "  __|_______ "
    if compteur >= 1:
        ligne_3 = "    |      O"
    if compteur >= 2:
        ligne_4 = "    |      |"
    if compteur >= 3:
        ligne_5 = "    |      |"
    if compteur >= 4:
        ligne_4 = "    |     /|"
    if compteur >= 5:
        ligne_4 = "    |     /|\\"
    if compteur >= 6:
        ligne_6 = "    |     /"
    if compteur >= 7:
        ligne_6 = "    |     / \\"
    print(ligne_1, ligne_2, ligne_3, ligne_4, ligne_5, ligne_6, ligne_7, ligne_8, sep="\n")

def affiche_mot_secret(mot_secret, lettres_trouver):
    mot = ""
    for lettre in mot_secret:
        if lettre in lettres_trouver:   
            mot += lettre
        else:
            mot += "_"
    print(mot)
    return mot
        
def jeu_du_pendu(compteur, mot):
    mot_secret = random.choice(mots)
    lettres_trouver = []
    compteur = 0
    for i in range(7):
        essaie = input()
        while essaie in mot_secret:
            lettres_trouver.append(essaie)
            dessin(compteur)
            print(f"{essaie} est dans le mot !")
            mot = affiche_mot_secret(mot_secret, lettres_trouver)
            if mot == mot_secret:
                print("Félicitation tu as trouvé le mot")
                return jeu_du_pendu
            essaie = input()
        if essaie not in mot_secret:
            compteur += 1
            dessin(compteur)
            print(f"{essaie} n'est pas dans le mot ...")
            affiche_mot_secret(mot_secret, lettres_trouver)


jeu_du_pendu(compteur=0 , mot='')