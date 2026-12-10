import pygame

# ---------- réglages ----------
N = 10
CASE = 50
TAILLE_GRILLE = N * CASE
LETTRES = "ABCDEFGHIJ"

EAU, BATEAU, TOUCHE, RATE = 0, 1, 2, 3

COUL_FOND = (15, 25, 45)
COUL_EAU = (30, 90, 150)
COUL_LIGNE = (20, 50, 90)
COUL_BATEAU = (130, 130, 140)
COUL_TOUCHE = (220, 50, 50)
COUL_RATE = (235, 235, 235)
COUL_SURVOL = (255, 255, 255)
COUL_TEXTE = (230, 230, 230)
COUL_OK = (80, 200, 120)
COUL_KO = (220, 60, 60)


# ---------- lien avec les classes du groupe ----------
def vers_cle(col, lig):
    """(0, 0) -> 'A1'"""
    return LETTRES[col] + str(lig + 1)


def depuis_cle(cle):
    """'J10' -> (9, 9)"""
    return LETTRES.index(cle[0]), int(cle[1:]) - 1


def etat_case(plateau, col, lig):
    """SEUL endroit qui lit le Plateau des autres."""
    deja_attaque, bateau = plateau.cases[vers_cle(col, lig)]
    if deja_attaque:
        return TOUCHE if bateau else RATE
    return BATEAU if bateau else EAU


# ---------- outils ----------
def rect_case(origine, col, lig):
    return pygame.Rect(origine[0] + col * CASE, origine[1] + lig * CASE, CASE, CASE)


def case_sous_souris(pos, origine):
    """Renvoie (col, lig) sous la souris, ou None. vers_cle() pour avoir 'A1'."""
    col = (pos[0] - origine[0]) // CASE
    lig = (pos[1] - origine[1]) // CASE
    if 0 <= col < N and 0 <= lig < N:
        return col, lig
    return None


# ---------- dessin ----------
def dessiner_grille(screen, police, plateau, origine, titre, cacher_bateaux=False):
    ox, oy = origine

    txt = police.render(titre, True, COUL_TEXTE)
    screen.blit(txt, txt.get_rect(midbottom=(ox + TAILLE_GRILLE / 2, oy - 35)))

    for i in range(N):
        lettre = police.render(LETTRES[i], True, COUL_TEXTE)
        screen.blit(lettre, lettre.get_rect(center=(ox + i * CASE + CASE / 2, oy - 15)))
        chiffre = police.render(str(i + 1), True, COUL_TEXTE)
        screen.blit(chiffre, chiffre.get_rect(center=(ox - 20, oy + i * CASE + CASE / 2)))

    for lig in range(N):
        for col in range(N):
            r = rect_case(origine, col, lig)
            v = etat_case(plateau, col, lig)
            pygame.draw.rect(screen, COUL_EAU, r)

            if (v == BATEAU and not cacher_bateaux) or v == TOUCHE:
                pygame.draw.rect(screen, COUL_BATEAU, r.inflate(-8, -8), border_radius=6)

            if v == TOUCHE:
                m = 12
                pygame.draw.line(screen, COUL_TOUCHE, (r.left + m, r.top + m), (r.right - m, r.bottom - m), 5)
                pygame.draw.line(screen, COUL_TOUCHE, (r.right - m, r.top + m), (r.left + m, r.bottom - m), 5)
            elif v == RATE:
                pygame.draw.circle(screen, COUL_RATE, r.center, CASE // 6)

            pygame.draw.rect(screen, COUL_LIGNE, r, 1)

    pygame.draw.rect(screen, COUL_TEXTE, (ox, oy, TAILLE_GRILLE, TAILLE_GRILLE), 2)


def dessiner_apercu(screen, origine, col, lig, longueur, horizontal, valide):
    couleur = COUL_OK if valide else COUL_KO
    calque = pygame.Surface((CASE, CASE), pygame.SRCALPHA)
    calque.fill((*couleur, 130))
    for i in range(longueur):
        c = col + i if horizontal else col
        l = lig if horizontal else lig + i
        if 0 <= c < N and 0 <= l < N:
            screen.blit(calque, rect_case(origine, c, l))


def dessiner_survol(screen, origine, col, lig):
    pygame.draw.rect(screen, COUL_SURVOL, rect_case(origine, col, lig), 3)


def dessiner_message(screen, police, texte, centre):
    t = police.render(texte, True, COUL_TEXTE)
    screen.blit(t, t.get_rect(center=centre))


# ======================================================================
# Démo : faux Plateau qui imite celui du groupe, juste pour tester
# ======================================================================
if __name__ == "__main__":
    import random

    class FauxPlateau:
        def __init__(self):
            # "A1": [déjà attaquée, bateau présent]
            self.cases = {vers_cle(c, l): [False, False] for c in range(N) for l in range(N)}

        def attaque_d_une_case(self, cle):
            self.cases[cle][0] = True

        def peut_placer(self, col, lig, longueur, horizontal):
            for i in range(longueur):
                c = col + i if horizontal else col
                l = lig if horizontal else lig + i
                if not (0 <= c < N and 0 <= l < N) or self.cases[vers_cle(c, l)][1]:
                    return False
            return True

        def placer(self, col, lig, longueur, horizontal):
            for i in range(longueur):
                c = col + i if horizontal else col
                l = lig if horizontal else lig + i
                self.cases[vers_cle(c, l)][1] = True

    pygame.init()
    screen = pygame.display.set_mode((1260, 700))
    pygame.display.set_caption("Bataille navale")
    police = pygame.font.SysFont(None, 30)
    clock = pygame.time.Clock()

    ORIGINE_JOUEUR = (100, 140)
    ORIGINE_ENNEMI = (700, 140)

    plateau_joueur = FauxPlateau()
    plateau_ennemi = FauxPlateau()

    for longueur in [5, 4, 3, 3, 2]:
        while True:
            h = random.choice([True, False])
            c, l = random.randrange(N), random.randrange(N)
            if plateau_ennemi.peut_placer(c, l, longueur, h):
                plateau_ennemi.placer(c, l, longueur, h)
                break

    a_placer = [5, 4, 3, 3, 2]
    horizontal = True
    running = True

    while running:
        souris = pygame.mouse.get_pos()
        case_j = case_sous_souris(souris, ORIGINE_JOUEUR)
        case_e = case_sous_souris(souris, ORIGINE_ENNEMI)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                horizontal = not horizontal
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if a_placer and case_j and plateau_joueur.peut_placer(*case_j, a_placer[0], horizontal):
                    plateau_joueur.placer(*case_j, a_placer.pop(0), horizontal)
                elif not a_placer and case_e:
                    plateau_ennemi.attaque_d_une_case(vers_cle(*case_e))

        screen.fill(COUL_FOND)
        dessiner_grille(screen, police, plateau_joueur, ORIGINE_JOUEUR, "Ta flotte")
        dessiner_grille(screen, police, plateau_ennemi, ORIGINE_ENNEMI, "Ennemi", cacher_bateaux=True)

        if a_placer:
            if case_j:
                ok = plateau_joueur.peut_placer(*case_j, a_placer[0], horizontal)
                dessiner_apercu(screen, ORIGINE_JOUEUR, *case_j, a_placer[0], horizontal, ok)
            dessiner_message(screen, police, f"Place ton bateau de {a_placer[0]} cases (R pour tourner)", (630, 670))
        else:
            if case_e:
                dessiner_survol(screen, ORIGINE_ENNEMI, *case_e)
            dessiner_message(screen, police, "Clique sur la grille ennemie pour tirer", (630, 670))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()