# Création d'une matrice 1000x1000 remplie de zéros
N = 1000

grille = []
i = 0
while i < N:
    ligne = []  # nouvelle ligne vide
    j = 0
    while j < N:
        ligne = ligne + [0]  # ajouter un 0 à la ligne
        j = j + 1
    grille = grille + [ligne]  # ajouter la ligne à la grille
    i = i + 1

def appliquer_commande(commande, x1, y1, x2, y2):
    i = x1
    while i <= x2:
        j = y1
        while j <= y2:
            if commande == "turn on":
                grille[i][j] = 1
            elif commande == "turn off":
                grille[i][j] = 0
            elif commande == "toggle":
                if grille[i][j] == 0:
                    grille[i][j] = 1
                else:
                    grille[i][j] = 0
            j = j + 1
        i = i + 1

# Fonction pour allumer
def allumer(x1, y1, x2, y2):
    i = x1
    while i <= x2:
        j = y1
        while j <= y2:
            grille[i][j] = 1
            j = j + 1
        i = i + 1

# Fonction pour éteindre
def eteindre(x1, y1, x2, y2):
    i = x1
    while i <= x2:
        j = y1
        while j <= y2:
            grille[i][j] = 0
            j = j + 1
        i = i + 1

# Fonction pour inverser
def inverser(x1, y1, x2, y2):
    i = x1
    while i <= x2:
        j = y1
        while j <= y2:
            if grille[i][j] == 0:
                grille[i][j] = 1
            else:
                grille[i][j] = 0
            j = j + 1
        i = i + 1

# Fonction pour compter le total des lumières allumées
def total():
    somme = 0
    i = 0
    while i < N:
        j = 0
        while j < N:
            somme = somme + grille[i][j]
            j = j + 1
        i = i + 1
    return somme

print("Nombre de lumières allumées :", total())

# Appliquer les commandes
allumer(887, 9, 959, 629)       # allumer les lumières de 887,9 à 959,629
allumer(454, 398, 844, 448)     # allumer les lumières de 454,398 à 844,448
eteindre(539, 243, 559, 965)    # éteindre les lumières de 539,243 à 559,965
eteindre(370, 819, 676, 868)    # éteindre les lumières de 370,819 à 676,868
eteindre(145, 40, 370, 997)     # éteindre les lumières de 145,40 à 370,997
eteindre(301, 3, 808, 453)      # éteindre les lumières de 301,3 à 808,453
allumer(351, 678, 951, 908)     # allumer les lumières de 351,678 à 951,908
inverser(720, 196, 897, 994)    # inverser l'état des lumières de 720,196 à 897,994
inverser(831, 394, 904, 860)    # inverser l'état des lumières de 831,394 à 904,860

# Afficher le nombre total de lumières allumées
print("Nombre de lumières allumées :", total())
