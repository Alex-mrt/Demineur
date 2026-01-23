from tkinter import font
from demineur import*
from images_demineur import*
import tkinter as tk
######################################### Définition des constantes ###############################################################################
NB_LIGNES = 0
NB_COLONNES=0
jeu_en_cours=True
HAUTEUR_PLATEAU_JEU = NB_LIGNES*COTE_CASE
LARGEUR_PLATEAU_JEU = NB_COLONNES*COTE_CASE
nombre_de_mines=10
temps=0
premier_clique=False
ecran_jeux=False
####################################### Définition du canevas #####################################################################################
# Le canevas représente une surface pour dessiner.
# Avec Tkinter, on ne peut pas dessiner ni insérer d'image en dehors d'un canevas.
fen.configure(bg='LightGrey') #couleur d'arrière plan
fen.geometry("1400x850") #taille de la fenêtre

maPolice1=font.Font(family='Calibri', size=14, weight='bold') # police de caractère 
zone_affichage= Canvas(fen,height=50,width=700,bg='LightGrey') # permet de définir les dimensions du canevas zone affichage ou on mettras le temps la victoire ou defaite et le nombre de mine cette zone de 50 de largeur  et 700 de longeur
zone_affichage.grid(row=0,column=0,padx=0,pady=0)  # affiche le canevas zone affichage et définit sa place
mines=zone_affichage.create_text(150,25, text=f"Nombre de mines:{nombre_de_mines}", fill="black", font=maPolice1)# affiche le nombre de mines dans zone affichage
zone_affichage.grid_forget()

temps_secondes=zone_affichage.create_text(550, 25, text=f"Temps:{str(temps)}", fill="black", font=maPolice1)# affiche le temps dans zone affichage

jeu_fini= zone_affichage.create_text(350, 25, text="", fill="black", font=maPolice1)# affiche perdu ou gagné si c'est le cas dans zone affichage



difficultés= Canvas(fen,height=50,width=700,bg='LightGrey') # permet de définir les dimensions du canevas difficultés on y mettras les différentes difficultés et aussi rejouer de longueur 700 et de largeur 50
difficultés.grid(row=2,column=0,padx=0,pady=0)  # affiche le canevas et définit sa place
difficultés.grid_forget()
debutant = difficultés.create_rectangle(50,5,150,50,fill="LightGrey")#crée un rectangle dans le canevas difficulte qui commence a x=50 va a 150 et y=5 va a 50
zone_debutant=difficultés.create_text(100,25,text="débutant",fill="black",font=maPolice1)#crée un texte dans se rectangle et dit sa difficulte

intermediaire= difficultés.create_rectangle(200,5,320,50,fill="light gray")#crée un rectangle dans le canevas difficulte qui commence a x=200 va a 320 et y=5 va a 50
zone_intermediaire=difficultés.create_text(260,25,text="intermédiaire",fill="black",font=maPolice1)#crée un texte dans se rectangle et dit sa difficulte

expert= difficultés.create_rectangle(370,5,470,50,fill="light gray")#crée un rectangle dans le canevas difficulte qui commence a x=370 va a 470 et y=5 va a 50
zone_expert=difficultés.create_text(420,25,text="expert",fill="black",font=maPolice1)#crée un texte dans se rectangle et dit sa difficulte

rejouer=difficultés.create_rectangle(500,5,600,50,fill="light gray")#crée un rectangle dans le canevas difficulte qui commence a x=500 va a 600 et y=5 va a 50
zone_rejouer=difficultés.create_text(550,25,text="rejouer",fill="black",font=maPolice1)#crée un texte dans se rectangle et dit rejouer

niveaux_debut= Canvas(fen,height=250,width=500,bg='LightGrey') # permet de définir les dimensions du canevas niveaux_debut on y mettras les différentes difficultés et aussi rejouer de longueur 700 et de largeur 50
niveaux_debut.grid(row=2,column=0,padx=350,pady=225)  # affiche le canevas et définit sa place

debutant = niveaux_debut.create_rectangle(50,5,150,50,fill="LightGrey")#crée un rectangle dans le canevas niveaux_debut qui commence a x=50 va a 150 et y=5 va a 50
zone_debutant=niveaux_debut.create_text(100,25,text="débutant",fill="black",font=maPolice1)#crée un texte dans se rectangle et dit sa difficulte

niveaux_debut.create_text(250, 150, text="a quelle niveaux souhaitez vous jouer ?", fill="black", font=maPolice1)#crée une zone de texte qui demande le niveau souhaitez

intermediaire=niveaux_debut.create_rectangle(200,5,320,50,fill="light gray")#crée un rectangle dans le canevas niveaux_debut qui commence a x=200 va a 320 et y=5 va a 50
zone_intermediaire=niveaux_debut.create_text(260,25,text="intermédiaire",fill="black",font=maPolice1)#crée un texte dans se rectangle et dit sa difficulte

expert= niveaux_debut.create_rectangle(370,5,470,50,fill="light gray")#crée un rectangle dans le canevas niveaux_debut qui commence a x=370 va a 470 et y=5 va a 50
zone_expert=niveaux_debut.create_text(420,25,text="expert",fill="black",font=maPolice1)#crée un texte dans se rectangle et dit sa difficulte




can=Canvas(fen,bg="LightGrey",height=HAUTEUR_PLATEAU_JEU,width=LARGEUR_PLATEAU_JEU) # permet de définir les dimensions du canevas les couleur et sa hauteur et largeur
can.grid(row=1,column=0,padx=0,pady=0) # affiche le canevas et définit sa place
can.grid_forget() #fait en sorte de ne pas afficher 
####################################### commencer une partie ##############################################################################


    
def difficulte_debut(event):
    
    global NB_LIGNES
    global NB_COLONNES
    global nombre_de_mines
    x=event.x
    y=event.y
        
    if 50 <= x <= 150 and 5 <= y <= 50:  #niveau débutant
        NB_LIGNES= 7
        NB_COLONNES=8
        nombre_de_mines =10
    elif 200 <= x <= 320 and 5 <= y <= 50:  #niveau intermédiaire
        NB_LIGNES= 10
        NB_COLONNES=16
        nombre_de_mines =40
    elif 370 <= x <= 470 and 5 <= y <= 50:  # niveau expert
        NB_LIGNES=16
        NB_COLONNES=31
        nombre_de_mines =99
    can.config(height=NB_LIGNES * COTE_CASE, width=NB_COLONNES * COTE_CASE)#créer  la grille
    recommencer_jeu()
    zone_affichage.grid(row=0,column=0,padx=200,pady=0) #affiche se qu'on avait fait en sorte de pas afficher avant
    can.grid(row=1, column=0, padx=200, pady=0)#affiche se qu'on avait fait en sorte de pas afficher avant
    niveaux_debut.grid_forget()#arrete d'affiche 
    difficultés.grid(row=2, column=0, padx=200, pady=0)
    

def recommencer_jeu():
    """
    sert à réinitialiser le jeu et recommencer tout
    elle reintialise certaines variable et certains texte et recrée une nouvelle grille avec les paramètre qu'on lui donnent
    """
    
    global jeu_en_cours
    global grille_jeu
    global plateau_jeu
    global nombre_de_mines
    global NB_LIGNES
    global NB_COLONNES
    global temps
    global premier_clique
    premier_clique=False
    temps=0
    jeu_en_cours=True # Réinitialiser l'état du jeu
    grille_jeu=generer_grille_jeu(NB_LIGNES, NB_COLONNES, nombre_de_mines)  # Générer une nouvelle grille de jeu
    plateau_jeu=[]  # Réinitialiser le plateau d'images
    for i in range(NB_LIGNES):
        ligne=[]
        for j in range(NB_COLONNES):
            ligne.append(can.create_image(COTE_CASE*j,COTE_CASE*i,anchor=NW, image=cache))# Remplacer chaque image de la case par l'image "cache" (avant que l'utilisateur ne joue)
        plateau_jeu.append(ligne)
    affichage(grille_jeu,plateau_jeu)
    zone_affichage.itemconfig(temps_secondes, text=f"Temps: {temps}")#permet de reaficher avec les nouvelle valeur
    zone_affichage.itemconfig(mines, text=f"Nombre de mines: {nombre_de_mines}")#permet de reaficher avec les nouvelle valeur
    zone_affichage.itemconfig(jeu_fini, text="", fill="Black")#permet de reaficher avec les nouvelle valeur
    durée_partie()
    
####################################### relancer une partie ##############################################################################

def relancer(event): 
    """
    Fonction liée à la détection d'un clic gauche sur le niveau de difficulté qu'on selectionne
    modifie les nb_lignes et nb_colonnes et nombre_de_mines en fonctions de la difficultés puis lance la fonction recommencer
    """
    global NB_LIGNES
    global NB_COLONNES
    global nombre_de_mines
    global can
    x=event.x  # Récupérer la position du clic
    y=event.y
    # Vérification des zones de clic pour chaque niveau de difficulté
    if 50<=x<=150 and 5<=y<=50:  # si clique sur la zone pour Débutant
        NB_LIGNES=7
        NB_COLONNES=8
        nombre_de_mines=10
        recommencer_jeu()

    elif 200<=x<=320 and 5<= y<=50: # si clique sur la zone pour Intermédiaire
        NB_LIGNES=16
        NB_COLONNES=16
        nombre_de_mines=40
        recommencer_jeu()

    elif 370<=x<=470 and 5<=y<= 50:#si clique sur la zone pour Expert
        NB_LIGNES=16
        NB_COLONNES=31
        nombre_de_mines=99
        recommencer_jeu()
    
    elif 500 <= x <= 600 and 5 <= y <= 50:#si clique sur la zone pour rejouer
        if NB_COLONNES==31:
            nombre_de_mines=99
        elif NB_COLONNES==16:
            nombre_de_mines=40
        elif NB_COLONNES==8:
            nombre_de_mines=10
        recommencer_jeu()
    can.config(height=NB_LIGNES*COTE_CASE,width=NB_COLONNES*COTE_CASE)#modifie les nombres ligne de la grille ainsi que le nombres de colonnes


def durée_partie():
    """
    permet de modifier le compteur à chaque seconde 
    """
    if premier_clique==True:#si on à fait le prmier clique compter le temps   
        global temps
        temps+= 1
        zone_affichage.itemconfig(temps_secondes, text=f"Temps: {temps}")
        fen.after(1000,durée_partie)#permet de rappeler la fonction durée_partie après 1000 milliseconde sois 1 secondes

def affichage(grille,plateau):
    """ La fonction affichage
        - prend pour paramètres une grille de jeu (liste de listes) et un plateau de jeu (liste de listes)
        - met à jour l'affichage du plateau de jeu avec les informations contenues dans la grille de jeu en fonction de l'état et de la valeur de chaque case        
    """

    for i in range(NB_LIGNES):
        for j in range(NB_COLONNES):
            case=grille[i][j] 
            if case['etat']==0: # cas où la case est cachée : on affiche l'image "cache"
                can.itemconfigure(plateau[i][j], image=cache)  
            elif case['etat']==1: # cas où la case est découverte : on affiche l'image en fonction de sa valeur
                if case['valeur']==-1:
                    can.itemconfigure(plateau[i][j], image=mine)
                elif case['valeur']==0:
                    can.itemconfigure(plateau[i][j], image=zero)
                elif case['valeur']==1:
                    can.itemconfigure(plateau[i][j], image=un)
                elif case['valeur']==2:
                    can.itemconfigure(plateau[i][j], image=deux)
                elif case['valeur']==3:
                    can.itemconfigure(plateau[i][j], image=trois)
                elif case['valeur']==4:
                    can.itemconfigure(plateau[i][j], image=quatre)
                elif case['valeur']==5:
                    can.itemconfigure(plateau[i][j], image=cinq)
                elif case['valeur']==6:
                    can.itemconfigure(plateau[i][j], image=six)
                elif case['valeur']==7:
                    can.itemconfigure(plateau[i][j], image=sept)
                elif case['valeur']==8:
                    can.itemconfigure(plateau[i][j], image=huit)
            elif case['etat']==2: # cas où la case comporte un drapeau : on affiche l'image "drapeau"
                can.itemconfigure(plateau[i][j], image=drapeau)

################################## fonctions liées à la détection d'un évènement souris (clic gauche ou clic droit) #############################################
                
def choix_case(event):
    """ La fonction choix_case :
             - prend pour paramètre un évènement souris
             - renvoie la ligne et la colonne liées à cet évènement dans la grille de jeu
    """
    # On récupère la position de la souris
    x = event.x  # abscisse
    y = event.y  # ordonnée
    ligne=y//COTE_CASE # on calcule la ligne correspondante dans la grille de jeu
    colonne=x//COTE_CASE # on calcule la colonne correspondante dans la grille de jeu    
    return ligne,colonne



                    
def clic_gauche(event):
    """ La fonction clic_gauche est liée à la détection d'un click sur le bouton gauche de la souris  
              - elle prend pour paramètre un évènement souris
              - elle "découvre" la case correspondante 
              - et met à jour l'affichage du plateau de jeu
              -elle peut etre utilisé a condition que le jeux soit en cours
              -elle permet de modifier le texte de jeu_fini si le jeu est terminer
              -elle lance la duree_partie des qu'on fait le premier clique du jeu
    """
    global jeu_en_cours
    global premier_clique
    if jeu_en_cours==True:#si le jeu et en cours jouer
        if premier_clique==False:#si le jeu est en cours et qu'on fait le premier clique mettre premier clique en True et lancer durée_partie
            premier_clique=True
            durée_partie()
            ligne,colonne=choix_case(event)
            if grille_jeu[ligne][colonne]["valeur"]==-1:
                recommencer_jeu()
            premier_coup(grille_jeu,ligne,colonne)
            affichage(grille_jeu,plateau_jeu)
        ligne,colonne=choix_case(event)
        if grille_jeu[ligne][colonne]["etat"]==2:#si l'état de la grille est un drapeau ne rien faire ,permet de faire en sorte qu'il n'écrit pas perdu si on clique droit sur un drapeau
            return
        ouvrir(grille_jeu,ligne,colonne)
        affichage(grille_jeu,plateau_jeu)
        if terminer(grille_jeu,ligne,colonne)==False:#si la fonction terminer est egal a false arreter le jeux et ecrire gagné dans jeu_fini
            zone_affichage.itemconfig(jeu_fini, text="Gagné", fill="Black")#affiche gagné    
            jeu_en_cours=False#arreter le jeux
            premier_clique=False#mets premier clique a faux
        elif terminer(grille_jeu,ligne,colonne)==True:#si la fonction terminer est egal a True arreter le jeux et ecrire perdu dans jeu_fini
            zone_affichage.itemconfig(jeu_fini, text="Perdu", fill="Black")#affiche perdu
            jeu_en_cours=False#arreter le jeux 
            premier_clique=False#mets premier clique a faux
def clic_droit(event): # fonction liée à la détection d'un click sur le bouton droit de la souris
    """ La fonction clic_droit est liée à la détection d'un click sur le bouton droit de la souris  
              - elle prend pour paramètre un évènement souris
              - elle mets des drapeaux ou enlever des drapeaux es drapeaux servent à definir les lieux ou ont pensent qu'il y a une bombes
              - et met à jour l'affichage du plateau de jeu
              -elle mets à jour le nombre de texte nombre de mines
    """
    global jeu_en_cours
    if jeu_en_cours==True:#si le jeu et en cours jouer 
        ligne,colonne=choix_case(event)
        global nombre_de_mines
        marquer(grille_jeu,ligne,colonne)
        if grille_jeu[ligne][colonne]["etat"]==0:
            nombre_de_mines += 1#si on clique sur une case non ouverte et qu'il y a un drapeau on ajoute une mine  au compteur
            zone_affichage.itemconfig(mines, text=f"Nombre de mines: {nombre_de_mines}")#on fait en sorte que le nombre de mines qui est modifié se modifie aussi sur le texte
        elif grille_jeu[ligne][colonne]["etat"]==2:#si on clique sur une case non ouverte et qu'il y a pas de drapeau on supprime une mine au compteur
            nombre_de_mines -= 1
            zone_affichage.itemconfig(mines, text=f"Nombre de mines: {nombre_de_mines}")#on fait en sorte que le nombre de mines qui est modifié se modifie aussi sur le texte
        affichage(grille_jeu,plateau_jeu)
        

# Pour détecter un click sur le bouton gauche de la souris, on va relier (bind en anglais) cet évenement (<Button-1>) à une fonction   
can.bind("<Button-1>", clic_gauche)
 
# Pour détecter un click sur le bouton droit de la souris, on va relier cet évenement (<Button-3>) à une fonction 
can.bind("<Button-3>", clic_droit)

difficultés.bind("<Button-1>",relancer)#pour detecter un click gauche de la souris on va relier à relancer et on précise que se clique doit etre dans la zone difficultés    

niveaux_debut.bind("<Button-1>",difficulte_debut)#pour detecter un click gauche de la souris on va relier a difficulte_debut et on prise que le clique doit etre dans la zone niveaux_debut


fen.mainloop() 
# A partir de cette instruction, Tkinter est en alerte et réceptionne plusieurs fois par secondes les événements clavier et souris,
# il regarde tout ce qui se passe et vous avertit lorsqu'il détecte un des événements que vous lui aurez demandé de surveiller
# (pour l'instant on n'a encore rien demandé donc il observe simplement).
# C'est pourquoi on met cette instruction en dernier: on démarre la surveillance une fois que tous les objets ont étés correctement placés.
    
        


