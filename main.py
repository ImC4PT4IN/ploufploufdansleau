import pygame

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0

player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)

# image du joueur : un carré rouge avec une flèche jaune qui pointe vers le haut
player_img = pygame.Surface((80, 80), pygame.SRCALPHA)
player_img.fill("red")
pygame.draw.polygon(player_img, "yellow", [(40, 5), (20, 35), (60, 35)])

angle = 0  # angle actuel en degrés

while running:
    # poll for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # rotation : une seule fois par appui sur R
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            angle = (angle + 90) % 360  # +90 = vers la gauche

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("purple")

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

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    dt = clock.tick(60) / 1000

pygame.quit()