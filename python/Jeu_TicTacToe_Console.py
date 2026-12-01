
# coding: utf-8

#------------------------------------------------------------------------------#
# PROJET Tic-Tac-Toe
# ---------------------------------------------------------------------------- #
# Élèves :      Hugo Gibert ; Alexandre Tardy
# ---------------------------------------------------------------------------- #
# Création              :   02/11/2026      par Philippe THOMAS
#                           base de travail commune à tous les élèves
#                           - trois variables
#                             une quatrième variable est à définir
#                           - structure du programme
#                           - affichage dans la console
#                           * signature des fonctions à écrire avec une chaîne
#                             de documentation (docstring)
# ---------------------------------------------------------------------------- #
# Dernière modification :   16/11/2026      par Hugo Gibert
#------------------------------------------------------------------------------#

# ---------------------------------------------------------------------------- #
# Inventaire des variables du jeu :
# ---------------------------------------------------------------------------- #
#
#   etat   : int  :  état du jeu
#                     -1 : victoire du joueur 1 ;   1 : tour du joueur 1
#                     -2 : victoire du joueur 2 ;   2 : tour du joueur 2
#                     -3 : abandon              ;   0 : égalité
#
#   tour   : int  :  numéro du tour de jeu (au plus 9)
#
#   grille : list :  [0,0,0, 0,0,0, 0,0,0]
#                     grille[0], grille[1], grille[2] : première ligne
#                     grille[3], grille[4], grille[5] : deuxième ligne
#                     grille[6], grille[7], grille[8] : troisième ligne
#                     grille[3*(l-1) + c - 1 : case de coordonnées (l,c)
#
#   il manque une quatrième variable pour compter les points...
#
# ---------------------------------------------------------------------------- #

# ---------------------------------------------------------------------------- #
# CONSIGNES
# ---------------------------------------------------------------------------- #
#
#   compléter les parties de code manquantes :
#
#       - les points de suspension.
#
#   tester les fonctions en les appelant dans la console.
#
# ---------------------------------------------------------------------------- #


# ---------------------------------------------------------------------------- #
# Une fonction qui teste la présence d'un élément dans une séquence
# ---------------------------------------------------------------------------- #
import turtle

def is_in(element, sequence):
    """
    Renvoie True si element est dans sequence et False sinon
    (pour remplacer l'opérateur in ; pour préparer EP en Terminale)

    Parametres
    ------------
    element: int
        l'element a recherche dans la sequence
    sequence: tableau int
        tableau correspondant au status de chaque ligne / colonne / diagonale

    Renvoie
    --------
    True ou False
        True si element est dans sequence et False sinon
    """
    for i in range(len(sequence)):
        if sequence[i] == element:
            return True
    return False


# ---------------------------------------------------------------------------- #
# Une fonction d'affichage de la grille
# ---------------------------------------------------------------------------- #
def choisir_grille():
    affichage_grid_1_2 = 0
    while affichage_grid_1_2 != 1 and affichage_grid_1_2 != 2:
        affichage_grid_1_2 = int(input("Affichage dans Python taper 1, affichage avec interface taper 2 : "))
        if affichage_grid_1_2 != 1 and affichage_grid_1_2 != 2:
            print("Choix incorrect ! Tapez 1 ou 2.")
    return affichage_grid_1_2

def tracer_grid():

    global grid, sums, status, round_of_play

    turtle.speed(0)
    turtle.hideturtle()

    # Tracer les lignes horizontales
    for i in range(2):
        turtle.penup()
        turtle.goto(-300, -100 + i * 200)
        turtle.setheading(0)
        turtle.pendown()
        turtle.forward(600)

    # Tracer les lignes verticales
    for i in range(2):
        turtle.penup()
        turtle.goto(-100 + i * 200, -300)
        turtle.setheading(90)
        turtle.pendown()
        turtle.forward(600)

    turtle.penup()

    def jouer_clic(x, y):

        global status, round_of_play

        if status <= 0:
            return

        if x < -300 or x > 300 or y < -300 or y > 300:
            return

        col = int((x + 300) // 200)
        row = int((300 - y) // 200)

        if grid[row * 3 + col] != 0:
            return

        player = status

        grid, sums = mettre_a_jour_grille_et_sommes(grid, sums, row, col, player)

        centre_x = -200 + col * 200
        centre_y = 200 - row * 200

        if player == 1:
            tracer_croix(centre_x, centre_y)
        else:
            tracer_rond(centre_x, centre_y)

        status = 2 if player == 1 else 1

        status, round_of_play = controler_etat_du_jeu(round_of_play, sums, status)

        if status <= 0:
            afficher_message_de_fin(status)

    turtle.onscreenclick(jouer_clic)
    turtle.done()


# Les caractères ASCII étendu (8859-1) pour les bordures
#
# - Bordures simples  - - - - - - - - - - - -
# 179 180 191 192 193 194 195 196 197 217 218
#  │   ┤   ┐   └   ┴   ┬   ├   ─   ┼   ┘   ┌
# - Bordures doubles  - - - - - - - - - - - -
# 185 186 187 188 200 201 202 203 204 205 206
#  ╣   ║   ╗   ╝   ╚   ╔   ╩   ╦   ╠   ═   ╬
# - - - - - - - - - - - - - - - - - - - - - -
#
# - Dessins des bordures de la grille - - - -
#
#    ' ┌───┬───┬───┐ '
#    ' │ . │ . │ . │ '
#    ' ├───┼───┼───┤ '
#    ' │ . │ . │ . │ '
#    ' ├───┼───┼───┤ '
#    ' │ . │ . │ . │ '
#    ' └───┴───┴───┘ '
# - - - - - - - - - - - - - - - - - - - - - -

def afficher_grille(grid, affichage_grid_1_2,marks=' XO'):
    """
    Affiche la grille grid dans la console en utilisant la chaîne marks pour
    les symboles des deux joueurs.
    Ne renvoie rien.
    """
    if affichage_grid_1_2 == 1:
        # Définition des bordures de la grille
        t_line = ' ┌───┬───┬───┐ '          # Bordure supérieure
        p_line = ' │ {0} │ {1} │ {2} │ '    # Ligne pour les cases des joueurs
        s_line = ' ├───┼───┼───┤ '          # Séparateur horizontal
        b_line = ' └───┴───┴───┘ '          # Bordure inférieure

        # Affichage effectif de la grille, avec les marques des joueurs
        print(t_line)
        print(p_line.format(marks[grid[0]], marks[grid[1]], marks[grid[2]]))
        print(s_line)
        print(p_line.format(marks[grid[3]], marks[grid[4]], marks[grid[5]]))
        print(s_line)
        print(p_line.format(marks[grid[6]], marks[grid[7]], marks[grid[8]]))
        print(b_line)

    elif affichage_grid_1_2 == 2:
        tracer_grid()





#tracer_grid()

#turtle.onscreenclick(clic)

#turtle.done()


# ---------------------------------------------------------------------------- #
# Une fonction de saisie des coordonnées
# ---------------------------------------------------------------------------- #

def saisir_coordonnees(grid, status):
    """
    Renvoie :
    - l'état de la partie (type int), égal au numéro de l'autre joueur
      ou à -3 (abandon) si 'Q' ou 'q' a été saisi ;
    - les coordonnées saisies L, C d'une case valide de la grille.
    Les coordonnées sont entrées sous la forme L,C.
    """
    input_valide = False #creation d'une variable qui check si la saisie est soit 1, 2, 3 ou q, Q

    while input_valide == False:
        saisie = input("Entrez les coordonnées (Ligne,Colonne) ou Q pour quitter : ")

        if saisie == "Q" or saisie == "q":
            status = -3
            row = 0
            col = 0
            input_valide = True

        elif len(saisie) == 3 and saisie[1] == "," and is_in(saisie[0], "123") and is_in(saisie[2], "123"):
            row = int(saisie[0]) - 1
            col = int(saisie[2]) - 1

            if grid[row * 3 + col] == 0:
                if status == 1:
                    status = 2
                else:
                    status = 1
                input_valide = True
            else:
                print("Case déjà occupée !")
        else:
            print("Saisie incorrecte ! Exemple : 2,3")

    return status, row, col


# ---------------------------------------------------------------------------- #
# Une fonction de mise à jour de la grille et des sommes associées
# ---------------------------------------------------------------------------- #

def mettre_a_jour_grille_et_sommes(grid, sums, row, col, player):
    """

    Renvoie

        - la grille grid mise à jour ;

        - les sommes associées sums associées à la grille grid mises à jour.

    """

    # Conversion du joueur en valeur pour les sommes
    if player == 1:
        valeur = 1
    else:
        valeur = -1

    # Maj la case de la grille
    grid[row * 3 + col] = player

    # Maj lignes
    sums[row] += valeur

    # Maj colonnes
    sums[3 + col] += valeur

    # Maj diagonales
    if row == col:
        sums[6] += valeur

    if row + col == 2:
        sums[7] += valeur

    return grid, sums


# ---------------------------------------------------------------------------- #
# Une fonction de contrôle de l'état de la partie (victoire, égalité, continuer)
# ---------------------------------------------------------------------------- #

def controler_etat_du_jeu(round_of_play, sums, status):
    """
    Renvoie :
    - l'état de la partie (type int), égal :
      au numéro du joueur (1 ou 2) du tour suivant ;
      à 0 si il y a égalité ;
      à -1 si le joueur 1 a gagné ;
      à -2 si le joueur 2 a gagné ;
    - le tour de jeu, mis à jour si nécessaire.
    """
    round_of_play += 1

    if is_in(3, sums):
        return -1, round_of_play

    elif is_in(-3, sums):
        return -2, round_of_play

    elif round_of_play == 9:
        return 0, round_of_play

    else:
        return status, round_of_play


# ---------------------------------------------------------------------------- #
# Une fonction d'affichage en fin de partie (victoire, égalité, interruption)
# ---------------------------------------------------------------------------- #

def afficher_message_de_fin(status):
    """
    Affiche le message de fin de partie d'après l'état de la partie status,
    égal à :
    -3 si la partie a été interrompue par 'Q' ou 'q' ;
    -2 si le joueur 2 a gagné ;
    -1 si le joueur 1 a gagné ;
    0 si il y a égalité ;
    Une erreur si la valeur de status est incorrecte.
    Ne renvoie rien.
    """
    tab = ["Egalité", "La partie a été interrompue", "Le joueur 2 a gagné" ,"Le joueur 1 a gagné"]
    print(tab[status])

def tictactoe():
    """
    Fonction principale du jeu (main)
    """

    # Initialisations
    global grid, sums, status, round_of_play
    grid = [0, 0, 0, 0, 0, 0, 0, 0, 0]
    sums = [0, 0, 0, 0, 0, 0, 0, 0]
    status = 1
    round_of_play = 0


    # Affichage de la grille
    affichage_grid_1_2 = choisir_grille()

    if affichage_grid_1_2 == 2:
        tracer_grid()

    else:
        afficher_grille(grid, affichage_grid_1_2)

    # Boucle de jeu
    while status > 0:

        print("Tour du joueur", status)

        # Sauvegarde du joueur qui joue
        player = status

        # Saisie des coordonnées
        status, row, col = saisir_coordonnees(grid, status)

        # Mise à jour de la grille uniquement si la partie continue
        if status != -3:

            # Mise à jour de la grille
            grid, sums = mettre_a_jour_grille_et_sommes(grid, sums, row, col, player)

            # Contrôle de l'état du jeu
            status, round_of_play = controler_etat_du_jeu(round_of_play, sums, status)

            # Affichage de la grille
            afficher_grille(grid, affichage_grid_1_2)

    # Fin de partie
    afficher_message_de_fin(status)


# -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  - #
# Programme principal (appel de la fonction tictactoe()                        #
# -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  - #

tictactoe()




