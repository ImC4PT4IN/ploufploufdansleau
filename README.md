# ploufploufdansleau

Bataille navale à deux joueurs sur le même PC, en Python avec pygame-ce. Projet de groupe à trois.

## Installation

Il faut Python 3 et pygame-ce :

```
pip install pygame-ce
```

## Lancer le jeu

```
python main.py
```

## Règles

Chaque joueur a une grille de 8x8 et cinq bateaux : un porte-avions (5 cases), un croiseur (4), un contre-torpilleur (3), un sous-marin (3) et un torpilleur (2).

Le joueur 1 place ses bateaux, puis le joueur 2. Clic gauche pour poser un bateau, R pour le tourner.

Ensuite on tire chacun son tour en cliquant sur une case de la grille adverse. Une croix rouge veut dire touché, un point gris veut dire raté. Un bateau coulé s'affiche en rouge sombre chez les deux joueurs. Le premier qui coule toute la flotte de l'autre gagne.

Pendant ton tour, tes bateaux sont visibles à l'écran, donc l'autre doit regarder ailleurs.

## Fichiers

- `main.py` : la boucle du jeu et l'affichage
- `bateau.py` : la classe `Bateau` (taille, position, cases restantes, coulé ou pas)
- `plateau.py` : la classe `Plateau` (la grille 8x8, chaque case garde le bateau qui l'occupe)
- `joueur.py` : la classe `Joueur`
