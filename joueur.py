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
        ex >>> J1.get_bateaux()
        >>>[Bateau1,Bateau2]'''
        return self.liste_bateaux

    def set_bateaux(self, set_list):
        '''Définit la liste des bateaux à une liste définie'''
            self.liste_bateaux = set_list

    def set_plateau(self, plateau):
         self.plateau = plateau

    def get_plateau(self):
         '''Cette méthode renvoie l'instance du plateau du joueur
         ex: >>>J1.get_plateau
          >>>Plateau_joueur1'''
         return self.plateau

