class Bateau:
    def __init__(self, taille, position, nom=None):
        '''Crée un bateau intact.
        pre: taille est un entier > 0 ; position est une liste de taille tuples (ligne, colonne) ; nom est un str ou None.
        post: le bateau a taille, position, nom et cases_restantes == taille.'''
        # position = liste de cases (ligne, colonne), une par case du bateau
        assert len(position) == taille, "position doit avoir autant de cases que la taille"
        self.taille = taille
        self.position = position
        self.nom = nom  # sert à l'affichage pour choisir l'image
        self.cases_restantes = taille

    def toucher(self):
        '''Enlève une case intacte au bateau quand un tir le touche.
        pre: le tir n'a pas déjà touché cette case (c'est le plateau qui vérifie).
        post: cases_restantes a diminué de 1.'''
        self.cases_restantes -= 1

    def est_coule(self):
        '''Dit si le bateau est coulé.
        pre: aucune.
        post: renvoie True si plus aucune case n'est intacte, sinon False.'''
        return self.cases_restantes <= 0
