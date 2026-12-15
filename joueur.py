class Joueur:
    def __init__ (self):
        self.liste_bateaux = []
        self.liste_pas_coules = []
        self.plateau = None

    def a_gagne(self):
        '''Cette méthode vérifie si ce joueur a tous ses bateaux coulés
        ex: >>> '''
        if self.liste_pas_coules == []:
            return True
        return False

    def get_bateaux(self):
        '''Cette méthode renvoie la liste des bateaux d'un joueur
        ex >>> J1.get_bateaux()
        >>>[Bateau1,Bateau2]'''
        return self.liste_bateaux

    def set_bateaux(self, set_list):
            self.liste_bateaux = set_list

    def set_plateau(self, plateau):
         self.plateau = plateau

    def get_plateau(self):
         '''Cette méthode renvoie l'instance du plateau du joueur
         ex: >>>J1.get_plateau
          >>>Plateau_joueur1'''
         return self.plateau

