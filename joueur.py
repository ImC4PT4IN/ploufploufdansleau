from bateau import Bateau

class Joueur:
    def __init__(self):
        '''Méthode constructeur pour la classe Joueur'''
        self.liste_bateaux = []
        self.plateau = None

    def ajouter_bateau(self, taille, position, nom=None):
        '''Crée un bateau et l'ajoute à la flotte du joueur
        pre: taille est un entier > 0 ; position est une liste de taille tuples (ligne, colonne) ; nom est un str ou None
        post: renvoie le Bateau créé, ajouté à la fin de liste_bateaux
        ex: >>>J1.ajouter_bateau(2, [(0, 0), (0, 1)], "torpilleur")
        >>><Bateau>'''
        bateau = Bateau(taille, position, nom)
        self.liste_bateaux.append(bateau)
        return bateau

    def a_perdu(self):
        '''Cette méthode vérifie si ce joueur a tous ses bateaux coulés
        pre: self est une instance de la classe joueur
        post: renvoie True si tous les bateaux du joueur sont coulés
        ex: >>>J1.a_perdu()
        >>>True'''
        compteur = 0
        for i in range(len(self.liste_bateaux)):
            if self.liste_bateaux[i].est_coule():  # avec les (), sinon on compare la méthode et pas son résultat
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
        ex: >>>J1.set_bateaux([])
        >>>'''
        self.liste_bateaux = set_list

    def set_plateau(self, plateau):
        '''Associe un plateau au joueur
        pre: plateau est une instance de la classe Plateau
        post: ne renvoie rien, modifie seulement l'attribut plateau'''
        self.plateau = plateau

    def get_plateau(self):
        '''Cette méthode renvoie l'instance du plateau du joueur
        ex: >>>J1.get_plateau()
        >>>Plateau_joueur1'''
        return self.plateau

    def attaque(self, adversaire, case):
        '''Cette methode modifie l'état d'une case en touchée et, si un bateau est dessus, lui enlève un point de vie.
        pre: adversaire est le Joueur attaqué ; case est une liste [déjà attaquée (bool), bateau présent (bool), Bateau ou None]
        post: renvoie "Case déjà attaquée", "A l'eau", "Touché" ou "Coulé !"
        ex: >>>J1.attaque(J2, case)
        >>>"Coulé !"'''
        if case[0]:
            return "Case déjà attaquée"
        case[0] = True
        if case[1]:
            case[2].toucher()
            if case[2].est_coule():
                return "Coulé !"
            return "Touché"
        return "A l'eau"


if __name__ == "__main__":
    j1, j2 = Joueur(), Joueur()
    b = j2.ajouter_bateau(2, [(0, 0), (0, 1)], "torpilleur")
    c1, c2, eau = [False, True, b], [False, True, b], [False, False, None]
    assert j1.attaque(j2, eau) == "A l'eau"
    assert j1.attaque(j2, c1) == "Touché"
    assert j1.attaque(j2, c1) == "Case déjà attaquée"
    assert not j2.a_perdu()
    assert j1.attaque(j2, c2) == "Coulé !"
    assert j2.a_perdu()
    print("ok")
