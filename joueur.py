from bateau import Bateau
class Joueur:
    def __init__ (self):
        '''Méthode constructeur pour la classe Joueur'''
        self.liste_bateaux = []
        self.plateau = None

    def a_perdu(self):
        '''Cette méthode vérifie si ce joueur a tous ses bateaux coulés
        pre: self est une instance de la classe joueur
        post: renvoie True si tous les bateaux du joueur sont coulés
        ex: >>>J1.a_perdu()
        >>>True'''
        compteur = 0
        for i in range(len(self.liste_bateaux)):
            if self.liste_bateaux[i].est_coule == True:
                compteur = compteur + 1
        if compteur == len(self.liste_bateaux):
            return True
        return False

    def get_bateaux(self):
        '''Cette méthode renvoie la liste des bateaux d'un joueur
        pre: une instance de la classe joueur
        post: renvoie une liste contenant des instances de la classe Bateau
        ex >>> J1.get_bateaux()
        >>>[Bateau1,Bateau2]'''
        return self.liste_bateaux

    def set_bateaux(self, set_list):
        '''Définit la liste des bateaux à une liste définie
        pre: instance de la classe joueur et liste de bateaux ou vide
        post: ne renvoie rien, modifie seulement l'attribut liste_bateaux
        ex: >>>J1.set_bateux([])
        >>>'''
        self.liste_bateaux = set_list

    def set_plateau(self, plateau):
         self.plateau = plateau

    def get_plateau(self):
         '''Cette méthode renvoie l'instance du plateau du joueur
         ex: >>>J1.get_plateau
          >>>Plateau_joueur1'''
         return self.plateau

    def attaque(self, Joueur, case):
        '''Cette methode modifie l'état d'une case en touchée et demande au plateau si un bateau est présent sur ces cases
        dans ce cas il lui enlève un point de vie.
        pre: les instances de deux joueurs, l'instance de la classe plateau de l'adversaire, les intances de la classe bateau de l'adversaire 
        post: renvoie touché, coulé, ou dans l'eau
        ex: >>>J1.attaque(J2)
        >>>"Coulé !"'''
        if case[0]==True:
            return("Case déjà attaquée")
        elif case[1]==True:
            case[0]= True
            case[2].cases_restantes = case[2].cases_restantes - 1
            return("Touché")
        else:
            case[0]=True
            return("A l'eau")
