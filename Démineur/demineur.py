from random import randint


def placer_mines(grille,nb_mines):
    """
     La fonction placer_mines prend pour paramètres une grille de jeu grille et un
    nombre de mines nb_mines et place aléatoirement le nombre de mines souhaité dans la grille
    """
    mines_placer=0
    hauteur= len(grille)  #prend en compte la hauteur  de la grille qui est la liste 
    largeur= len(grille[0])#prend en compte la longueur de la grille  qui est une sous liste 
    while nb_mines>mines_placer:
        h=randint(0,hauteur-1) #choisi aleatoirement une une sous liste
        l=randint(0,largeur-1)# choisi aleatoirement dans une sous liste un emplacement
        if grille[h][l]["valeur"] != -1:
            grille[h][l]["valeur"]=-1# si la case choisie ne possede pas de bombe alors la bombe y est placer
            mines_placer+=1
               
grille_test=[[{"valeur":0,"etat":0},{"valeur":0,"etat":0},{"valeur":0,"etat":0},{"valeur":0,"etat":0},{"valeur":0,"etat":0}],\
        [{"valeur":0,"etat":0},{"valeur":0,"etat":0},{"valeur":0,"etat":0},{"valeur":0,"etat":0},{"valeur":0,"etat":0}],\
        [{"valeur":0,"etat":0},{"valeur":0,"etat":0},{"valeur":0,"etat":0},{"valeur":0,"etat":0},{"valeur":0,"etat":0}],\
        [{"valeur":0,"etat":0},{"valeur":0,"etat":0},{"valeur":0,"etat":0},{"valeur":0,"etat":0},{"valeur":0,"etat":0}]]


def valeur_case(grille,l,c):
    """
    La fonction valeur_case prend pour paramètres une grille de jeu grille, un numéro de
    ligne l et numéro de colonne c, et renvoie la valeur de la case correspondante, c'est à dire le nombre de
    mines présentes dans les cases voisines.

    """
    hauteur = len(grille)
    largeur = len(grille[0])
    nb_mines_voisines = 0  # chaque case prend la valeur 0 avant d'etre modifier si besoins
    for i in range(l-1,l+2):    #regarde les cases du dessus et du dessous de la case choisie 
        for j in range(c-1,c+2):  #regarde les cases de gauche et de droite de la case choisie
            if 0 <= i < hauteur and 0 <= j < largeur:#sert pour verifier que on sort pas de la grille 
                if grille[i][j]['valeur'] == -1:#si dans les grilles voisines il y à des bombes ajouter 1 a nb_mines_voisines
                    nb_mines_voisines+= 1
                    
    return nb_mines_voisines
grille_jeu=[[{"valeur":-1,"etat":0},{"valeur":0,"etat":0},{"valeur":-1,"etat":0}],
           [{"valeur":0,"etat":0},{"valeur":-1,"etat":0},{"valeur":-1,"etat":0}]]
assert valeur_case(grille_jeu,0,1)==4
assert valeur_case(grille_jeu,1,0)==2

def generer_grille_jeu(hauteur,largeur,nb_mines):
    """
    La fonction generer_grille_jeu prend pour paramètres la hauteur de
    la grille de jeu hauteur,la largeur de la grille de jeu largeur et un nombre de mines nb_mines, et
    renvoie une grille de jeu.
    """
    grille = [[{"valeur": 0, "etat": 0} for j in range(largeur)] for i in range(hauteur)] #crée une grille avec que les valeurs 0 et l'etat 0
    placer_mines(grille, nb_mines) # place aleatoirement les mines 
    for l in range(hauteur):
        for c in range(largeur):
            if grille[l][c]["valeur"] !=-1:  
                grille[l][c]["valeur"]=valeur_case(grille,l,c)#permet de mettre les valeurs des cases qui sont voisines au mines
    return grille
def marquer(grille,l,c):
    """
    la fonction marquer prend pour paramètres une grille de jeu grille, un numéro de
    ligne l et numéro de colonne c, et marque la case correspondante
    d'un drapeau (à condition que la case ne soit pas ouverte) et
    enlève la marque si la case est déjà marquée d'un drapeau
    """
    if grille[l][c]["etat"]==0:#si la case n'est pas ouvert marquer la d'un drapeau        
        grille[l][c]["etat"]=2
    elif grille[l][c]["etat"]==2: #si la case est marquer d'un drapeau enlever le drapeau 
        grille[l][c]["etat"]=0
        
        
grille_jeu = [[{"valeur":-1,"etat":0},{"valeur":4,"etat":0},{"valeur":-1,"etat":0}],
             [{"valeur":2,"etat": 0},{"valeur":-1,"etat":2},{"valeur":-1,"etat": 0}]]
marquer(grille_jeu, 0, 1)
assert grille_jeu == [[{"valeur":-1,"etat":0},{"valeur":4,"etat":2},{"valeur":-1,"etat":0}],
                     [{"valeur":2,"etat":0},{"valeur":-1,"etat":2},{"valeur":-1,"etat": 0}]]

marquer(grille_jeu, 1, 1)
assert grille_jeu == [[{"valeur":-1,"etat":0},{"valeur":4,"etat":2},{"valeur":-1,"etat":0}],
                     [{"valeur":2,"etat":0},{"valeur":-1,"etat":0},{"valeur":-1,"etat": 0}]]

def ouvrir(grille,l,c):
    """
    La fonction ouvrir prend pour paramètres une grille de jeu grille, un numéro de ligne
    l et numéro de colonne c, et  ouvre la case correspondante. Si le joueur ouvre une case vide (qui n'est entourée
    d'aucune mine), l'ouverture se propage à toutes les cases adjacentes jusqu'aux premières cases non
    vides comprises.
    """
    if (l<0 or l>=len(grille) or c<0 or c >=len(grille[0])) or grille[l][c]["etat"]!=0 :#si la ligne ou la colonne est en dehors de la grille ne rien faire ou si la grille est deja ouverte ou a un drapeau
        return
    grille[l][c]["etat"]=1#ouvrir la grille
    if grille[l][c]["valeur"]!=0:#si il y a une bombes dans les cases voisines arreter
        return
    ouvrir(grille,l- 1,c)#ouvrirs les cases voisines
    ouvrir(grille,l+1,c)
    ouvrir(grille,l,c-1)
    ouvrir(grille,l,c+1)

def terminer(grille,l,c):
    """
    pour terminer la partie la fonction terminer renvoie perdu  lorsque
    le joueur ouvre une case comportant une mine ou gagné  lorsque
    le joueur a réussi à découvrir toutes les cases ne contenant pas de mines
    """
    ouvrir(grille,l,c)
    if grille[l][c]["valeur"]==-1: #si la case ouverte est une bombe la fonction terminer devient True si la fonction est egal a true dans l'interface on ne peux plus jouer et sa nous dit perdu
        return True
    for i in range(len(grille)):
        for j in range(len(grille[i])):
            if grille[i][j]["valeur"]!=-1 and grille[i][j]["etat"]==0:#si dans l'ensemble de toutes les cases il y à encore des cases non ouvertes et dont la valeur n'est pas celle d'une bombes continuer a jouer 
                return
    return False #sinon si il n'y a plus de cases differentes des bombes qui sont pas ouvert return false afin que dans l'interface on puisse dire qu'il a gagner et ne plus pouvoir jouer
          
    
def premier_coup(grille,l,c):
    """
    Ouvre automatiquement plusieurs cases lors du premier coup.
    Entre 8 et 15 cases sont ouvertes aléatoirement (sans mines).
    """
    nb_a_ouvrir = randint(8, 15)
    hauteur = len(grille)
    largeur = len(grille[0])

    # ouvrir la première case
    ouvrir(grille,l,c)
    ouverts = 1

    while ouverts < nb_a_ouvrir:
        for i in range(hauteur):
            for j in range(largeur):
                if grille[i][j]["etat"] == 1:
                    # essayer d'ouvrir une case voisine
                    for di, dj in [(-1,0),(1,0),(0,-1),(0,1)]:
                        ni = i + di
                        nj = j + dj
                        if 0 <= ni < hauteur and 0 <= nj < largeur:
                            if grille[ni][nj]["etat"] == 0 and grille[ni][nj]["valeur"] != -1:
                                ouvrir(grille,ni,nj)
                                ouverts += 1
                                if ouverts >= nb_a_ouvrir:
                                    return