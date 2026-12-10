import pygame
from pathlib import Path

# pygame setup
pygame.init()
screen = pygame.display.set_mode((720, 720))
clock = pygame.time.Clock()
running = True
dt = 0

BASE = Path(__file__).parent

# --- quadrillage ---
TAILLE_CASE = 80                 # 720 / 80 = 9 cases de côté
COULEUR_FOND = (240, 240, 240)
COULEUR_LIGNE = (160, 160, 160)

background = pygame.Surface(screen.get_size())
background.fill(COULEUR_FOND)
largeur, hauteur = screen.get_size()

for x in range(0, largeur + 1, TAILLE_CASE):    # lignes verticales
    pygame.draw.line(background, COULEUR_LIGNE, (x, 0), (x, hauteur), 2)
for y in range(0, hauteur + 1, TAILLE_CASE):    # lignes horizontales
    pygame.draw.line(background, COULEUR_LIGNE, (0, y), (largeur, y), 2)

# --- son ---
meow = pygame.mixer.Sound(BASE / "sounds" / "scratch-cat-meow.mp3")

# --- joueur ---
player_pos = pygame.Vector2(largeur / 2, hauteur / 2)

# carré rouge avec une flèche jaune qui pointe vers le haut
player_img = pygame.Surface((TAILLE_CASE, TAILLE_CASE), pygame.SRCALPHA)
player_img.fill("red")
pygame.draw.polygon(player_img, "yellow", [(40, 5), (20, 35), (60, 35)])

angle = 0  # angle actuel en degrés

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # rotation : une seule fois par appui sur R
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            angle = (angle + 90) % 360  # +90 = vers la gauche
            meow.play()

    # on affiche le quadrillage (efface aussi la frame d'avant)
    screen.blit(background, (0, 0))

    rotated = pygame.transform.rotate(player_img, angle)
    rect = rotated.get_rect(center=player_pos)
    screen.blit(rotated, rect)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_pos.y -= 300 * dt
    if keys[pygame.K_s]:
        player_pos.y += 300 * dt
    if keys[pygame.K_a]:
        player_pos.x -= 300 * dt
    if keys[pygame.K_d]:
        player_pos.x += 300 * dt

    pygame.display.flip()
    dt = clock.tick(60) / 1000

pygame.quit()