import functools
from pathlib import Path

import pygame

N = 8  # grille 8x8
# tout est en pixels
CASE = 48
MARGE = 32
PAD = 24
ENTETE = 40
LABELS = 24
BARRE = 96
GRILLE = N * CASE
# taille d'un panneau = marges + repères (A-H, 1-8) + grille
PANNEAU_L = PAD + LABELS + GRILLE + PAD
PANNEAU_H = PAD + ENTETE + LABELS + GRILLE + PAD
LARGEUR = MARGE * 3 + PANNEAU_L * 2
HAUTEUR = BARRE + PANNEAU_H + MARGE

# thème sombre, le bleu sert juste à montrer où cliquer
FOND = (13, 17, 23)
PANNEAU = (22, 27, 34)
BORD = (48, 54, 61)
EAU = (26, 36, 50)
LIGNE_EAU = (38, 50, 66)
COQUE = (139, 148, 158)
COULE = (92, 42, 42)
TEXTE = (230, 237, 243)
TEXTE_2 = (139, 148, 158)
ACCENT = (88, 166, 255)
TOUCHE = (248, 81, 73)
RATE = (110, 118, 129)

DUREE_ROTATION = 0.15  # s, ease-out

FLOTTE = [(5, "porte-avions"), (4, "croiseur"), (3, "contre-torpilleur"), (3, "sous-marin"), (2, "torpilleur")]

# sprites du pack "Sea Warfare Set" de Lowder2 (opengameart.org, domaine public), proue vers le haut
DOSSIER_IMG = Path(__file__).parent / "img"
IMAGES = {}


def charger_images():
    '''Charge l'image de chaque bateau de la flotte.
    pre: pygame.display.set_mode() a été appelé ; img/ contient un png par bateau (porte_avions.png, ...).
    post: IMAGES associe chaque nom de bateau à sa surface pygame.'''
    for _, nom in FLOTTE:
        IMAGES[nom] = pygame.image.load(DOSSIER_IMG / f"{nom.replace('-', '_')}.png").convert_alpha()


@functools.cache  # sinon on redimensionne les 10 bateaux à chaque frame
def sprite(nom, largeur, hauteur, horizontal, coule):
    '''Prépare l'image d'un bateau à la bonne taille.
    pre: nom est une clé de IMAGES ; largeur et hauteur sont des entiers > 0 ; horizontal et coule sont des booléens.
    post: renvoie une surface de largeur x hauteur, tournée si horizontal, assombrie en rouge si coule.'''
    img = IMAGES[nom]
    if horizontal:
        img = pygame.transform.rotate(img, -90)  # proue vers la droite
    img = pygame.transform.smoothscale(img, (largeur, hauteur))
    if coule:
        img.fill((150, 70, 70), special_flags=pygame.BLEND_RGB_MULT)
    return img


def polices():
    '''Charge les polices de l'interface.
    pre: pygame.init() a été appelé.
    post: renvoie un dict {'titre', 'sous_titre', 'texte', 'meta'} de pygame.font.Font.'''
    # pygame prend la 1re police qu'il trouve dans la liste (segoe ui sur windows)
    nom = "segoeui,helvetica,arial"
    return {
        "titre": pygame.font.SysFont("segoeuisemibold," + nom, 24),
        "sous_titre": pygame.font.SysFont("segoeuisemibold," + nom, 18),
        "texte": pygame.font.SysFont(nom, 16),
        "meta": pygame.font.SysFont(nom, 14),
    }


def rect_panneau(j):
    '''Calcule le rectangle du panneau d'un joueur.
    pre: j vaut 0 (joueur 1, à gauche) ou 1 (joueur 2, à droite).
    post: renvoie un pygame.Rect en pixels.'''
    return pygame.Rect(MARGE + j * (PANNEAU_L + MARGE), BARRE, PANNEAU_L, PANNEAU_H)


def rect_case(j, l, c):
    '''Calcule le rectangle d'une case de la grille d'un joueur.
    pre: j vaut 0 ou 1 ; l et c sont des entiers (0 <= l, c < N pour une case de la grille).
    post: renvoie un pygame.Rect de CASE x CASE pixels.'''
    p = rect_panneau(j)
    return pygame.Rect(p.x + PAD + LABELS + c * CASE, p.y + PAD + ENTETE + LABELS + l * CASE, CASE, CASE)


def case_sous_souris(pos):
    '''Trouve la case sous la souris.
    pre: pos est un tuple (x, y) en pixels.
    post: renvoie (j, (l, c)) si pos est sur une grille, sinon None.'''
    for j in range(2):
        # coin haut gauche de la grille j, puis // CASE pour avoir l'indice de la case
        g = rect_case(j, 0, 0)
        l, c = (pos[1] - g.y) // CASE, (pos[0] - g.x) // CASE
        if 0 <= l < N and 0 <= c < N:
            return j, (l, c)
    return None


def cases_bateau(depart, taille, horizontal):
    '''Liste les cases qu'occuperait un bateau.
    pre: depart est un tuple (l, c) ; taille est un entier > 0 ; horizontal est un booléen.
    post: renvoie une liste de taille tuples (l, c), vers la droite si horizontal, sinon vers le bas ; peut sortir de la grille.'''
    l, c = depart
    return [(l, c + i) if horizontal else (l + i, c) for i in range(taille)]


def rect_union(j, positions):
    '''Calcule le rectangle qui englobe des cases d'une grille.
    pre: j vaut 0 ou 1 ; positions est une liste de tuples (l, c).
    post: renvoie un pygame.Rect couvrant les cases dans la grille, ou None si aucune n'y est.'''
    rects = [rect_case(j, l, c) for l, c in positions if 0 <= l < N and 0 <= c < N]
    return rects[0].unionall(rects[1:]) if rects else None


def dessiner_panneau(screen, f, j, cases, tirs, montrer, actif):
    '''Dessine le panneau d'un joueur : titre, compteur, repères, grille, bateaux et tirs.
    pre: screen est la surface d'affichage ; f vient de polices() ; j vaut 0 ou 1 ; cases est un dict (l, c) -> Bateau ; tirs est un set de (l, c) ; montrer et actif sont des booléens.
    post: screen contient le panneau ; on voit les bateaux si montrer est vrai ou s'ils sont coulés ; le contour est bleu si actif.'''
    p = rect_panneau(j)
    pygame.draw.rect(screen, PANNEAU, p, border_radius=12)
    pygame.draw.rect(screen, ACCENT if actif else BORD, p, 1, border_radius=12)

    screen.blit(f["sous_titre"].render(f"Joueur {j + 1}", True, TEXTE), (p.x + PAD, p.y + PAD))
    restants = sum(not b.est_coule() for b in set(cases.values()))
    info = f["meta"].render(f"{restants} bateau{'x' if restants > 1 else ''} à flot", True, TEXTE_2)
    screen.blit(info, info.get_rect(topright=(p.right - PAD, p.y + PAD + 4)))

    for i in range(N):
        haut, gauche = rect_case(j, 0, i), rect_case(j, i, 0)
        # 65 = 'A' en ascii
        lettre = f["meta"].render(chr(65 + i), True, TEXTE_2)
        screen.blit(lettre, lettre.get_rect(center=(haut.centerx, haut.top - LABELS // 2)))
        chiffre = f["meta"].render(str(i + 1), True, TEXTE_2)
        screen.blit(chiffre, chiffre.get_rect(center=(gauche.left - LABELS // 2, gauche.centery)))

    grille = rect_case(j, 0, 0).union(rect_case(j, N - 1, N - 1))
    pygame.draw.rect(screen, EAU, grille, border_radius=6)
    # que les lignes intérieures, sinon elles dépassent des coins arrondis
    for i in range(1, N):
        x, y = grille.x + i * CASE, grille.y + i * CASE
        pygame.draw.line(screen, LIGNE_EAU, (x, grille.top), (x, grille.bottom - 1))
        pygame.draw.line(screen, LIGNE_EAU, (grille.left, y), (grille.right - 1, y))

    # le même bateau est dans toutes ses cases, le set évite de le dessiner 5 fois
    for b in set(cases.values()):
        if montrer or b.est_coule():  # un bateau coulé se voit même chez l'adversaire
            if b.nom in IMAGES:
                r = rect_union(j, b.position).inflate(-6, -6)
                horizontal = b.position[0][0] == b.position[-1][0]  # même ligne = horizontal
                screen.blit(sprite(b.nom, r.w, r.h, horizontal, b.est_coule()), r)
            else:  # bateau sans nom : on garde la pilule grise
                r = rect_union(j, b.position).inflate(-12, -12)
                pygame.draw.rect(screen, COULE if b.est_coule() else COQUE, r, border_radius=min(r.size) // 2)

    for l, c in tirs:
        r = rect_case(j, l, c)
        if (l, c) in cases:  # touché : croix
            d = 10
            pygame.draw.line(screen, TOUCHE, (r.centerx - d, r.centery - d), (r.centerx + d, r.centery + d), 4)
            pygame.draw.line(screen, TOUCHE, (r.centerx - d, r.centery + d), (r.centerx + d, r.centery - d), 4)
        else:  # raté : petit point
            pygame.draw.circle(screen, RATE, r.center, 5)


def dessiner_apercu(screen, j, depart, taille, angle, valide):
    '''Dessine l'aperçu du bateau à placer, tourné de angle degrés autour de sa 1re case.
    pre: screen est la surface d'affichage ; j vaut 0 ou 1 ; depart est une case (l, c) de la grille ; taille est un entier > 0 ; angle va de 0 (horizontal) à -90 (vertical) ; valide est un booléen.
    post: screen contient l'aperçu, bleu si valide, rouge sinon, coupé aux bords de la grille.'''
    # pilule dessinée à plat puis tournée autour de la 1re case (angle 0 = horizontal, -90 = vertical)
    couleur = ACCENT if valide else TOUCHE
    w, h = taille * CASE - 12, CASE - 12
    calque = pygame.Surface((w, h), pygame.SRCALPHA)
    pygame.draw.rect(calque, (*couleur, 70), calque.get_rect(), border_radius=h // 2)
    pygame.draw.rect(calque, couleur, calque.get_rect(), 2, border_radius=h // 2)
    tourne = pygame.transform.rotozoom(calque, angle, 1)  # rotozoom lisse mieux les bords que rotate
    # on décale le centre pour que ça tourne autour de la 1re case et pas du milieu
    # (Vector2.rotate tourne dans l'autre sens que rotozoom, d'où le -angle)
    centre = pygame.Vector2(rect_case(j, *depart).center) + pygame.Vector2((w - h) / 2, 0).rotate(-angle)
    # coupe ce qui sort de la grille pendant la rotation
    screen.set_clip(rect_case(j, 0, 0).union(rect_case(j, N - 1, N - 1)))
    screen.blit(tourne, tourne.get_rect(center=centre))
    screen.set_clip(None)


def dessiner_survol(screen, j, case):
    '''Encadre la case visée par la souris.
    pre: screen est la surface d'affichage ; j vaut 0 ou 1 ; case est un tuple (l, c) de la grille.
    post: la case a un contour bleu sur screen.'''
    pygame.draw.rect(screen, ACCENT, rect_case(j, *case).inflate(-8, -8), 2, border_radius=6)


def dessiner_barre(screen, f, texte, aide):
    '''Dessine la barre d'état en haut de la fenêtre.
    pre: screen est la surface d'affichage ; f vient de polices() ; texte et aide sont des str.
    post: screen affiche texte (la consigne) et aide (les touches) en haut à gauche.'''
    screen.blit(f["titre"].render(texte, True, TEXTE), (MARGE, 24))
    screen.blit(f["texte"].render(aide, True, TEXTE_2), (MARGE, 60))


if __name__ == "__main__":
    from bateau import Bateau

    pygame.init()
    screen = pygame.display.set_mode((LARGEUR, HAUTEUR))
    pygame.display.set_caption("Plouf plouf")
    f = polices()
    charger_images()
    clock = pygame.time.Clock()

    # shortcut: dicos à la place de Plateau (vide pour l'instant), à remplacer par plateau.cases / plateau.tirs
    joueurs = [{"cases": {}, "tirs": set(), "flotte": []} for _ in range(2)]
    tour, horizontal, phase, message = 0, True, "placement", ""
    # rotation de l'aperçu : t_rot va de 0 à 1 pendant DUREE_ROTATION
    angle_depart, angle_cible, t_rot = 0, 0, 1.0
    dt = 0
    running = True

    while running:
        moi, adv = joueurs[tour], joueurs[1 - tour]
        t_rot = min(1.0, t_rot + dt / DUREE_ROTATION)
        angle = angle_depart + (angle_cible - angle_depart) * (1 - (1 - t_rot) ** 3)  # ralentit sur la fin
        survol = case_sous_souris(pygame.mouse.get_pos())
        pos, valide, cible = [], False, None
        if phase == "placement":
            taille, nom = FLOTTE[len(moi["flotte"])]  # prochain bateau à poser
            if survol and survol[0] == tour:
                pos = cases_bateau(survol[1], taille, horizontal)
                # valide si toutes les cases sont dans la grille et libres
                valide = all(0 <= l < N and 0 <= c < N and (l, c) not in moi["cases"] for l, c in pos)
        # on ne vise que la grille adverse, et pas une case déjà jouée
        elif phase == "tir" and survol and survol[0] == 1 - tour and survol[1] not in adv["tirs"]:
            cible = survol[1]

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                horizontal = not horizontal
                # on repart de l'angle actuel, au cas où on rappuie pendant la rotation
                angle_depart, angle_cible, t_rot = angle, 0 if horizontal else -90, 0.0
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if phase == "placement" and valide:
                    b = Bateau(taille, pos, nom)
                    moi["flotte"].append(b)
                    for case in pos:
                        moi["cases"][case] = b
                    valide = False  # évite un double placement dans la même frame
                    if len(moi["flotte"]) == len(FLOTTE):
                        tour = 1 - tour
                        if tour == 0:  # les 2 ont fini de placer
                            phase = "tir"
                elif phase == "tir" and cible:
                    adv["tirs"].add(cible)
                    b = adv["cases"].get(cible)
                    if b:
                        b.toucher()
                    message = "Raté." if not b else ("Coulé !" if b.est_coule() else "Touché !")
                    phase = "fin" if all(x.est_coule() for x in adv["flotte"]) else "resultat"
                    cible = None
                elif phase == "resultat":  # le clic sert juste à passer la main
                    tour = 1 - tour
                    phase = "tir"

        screen.fill(FOND)
        for j in range(2):
            # contour bleu sur la grille où il faut cliquer
            actif = (phase == "placement" and j == tour) or (phase == "tir" and j == 1 - tour)
            dessiner_panneau(screen, f, j, joueurs[j]["cases"], joueurs[j]["tirs"], j == tour or phase == "fin", actif)

        if phase == "placement":
            if pos:
                dessiner_apercu(screen, tour, pos[0], taille, angle, valide)
            dessiner_barre(screen, f, f"Joueur {tour + 1} : place ton {nom} ({taille} cases)", "Clic pour poser · R pour tourner")
        elif phase == "tir":
            if cible:
                dessiner_survol(screen, 1 - tour, cible)
            dessiner_barre(screen, f, f"Joueur {tour + 1} : à toi de tirer", f"Clique une case de la grille du joueur {2 - tour}")
        elif phase == "resultat":
            dessiner_barre(screen, f, message, f"Clique pour passer la main au joueur {2 - tour}")
        else:
            dessiner_barre(screen, f, f"Joueur {tour + 1} a gagné !", "Ferme la fenêtre pour quitter")

        pygame.display.flip()
        dt = clock.tick(60) / 1000

    pygame.quit()
