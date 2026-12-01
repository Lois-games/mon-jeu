import random
import pygame
import math

def dessiner_etoile(surface, x, y, taille, couleur):
    points = []
    for i in range(10):
        angle = math.pi / 5 * i - math.pi / 2
        rayon = taille if i % 2 == 0 else taille // 2
        points.append((x + rayon * math.cos(angle), y + rayon * math.sin(angle)))
    pygame.draw.polygon(surface, couleur, points)
pygame.init()
largeur, hauteur = 800, 600
fenetre = pygame.display.set_mode((largeur, hauteur))
pygame.display.set_caption("Attrape les étoiles")

joueur_x = 400
joueur_y = 500
joueur_taille = 50
vitesse = 13

# Pour le saut
joueur_vy = 0
gravite = 0.8
sol_y = 500
en_saut = False

etoile_x = random.randint(0, 750)
etoile_y = -50
etoile_taille = 30
etoile_vitesse = 5

score = 0
police = pygame.font.Font(None, 36)

horloge = pygame.time.Clock()
en_cours = True

while en_cours:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            en_cours = False

    touches = pygame.key.get_pressed()
    if touches[pygame.K_LEFT] and joueur_x > 0:
        joueur_x -= vitesse
    if touches[pygame.K_RIGHT] and joueur_x < largeur - joueur_taille:
        joueur_x += vitesse

    # SAUT : ESPACE ou FLECHE HAUT
    if (touches[pygame.K_SPACE] or touches[pygame.K_UP]) and not en_saut:
        joueur_vy = -15
        en_saut = True

    # Physique du saut
    if en_saut:
        joueur_y += joueur_vy
        joueur_vy += gravite
        if joueur_y >= sol_y:
            joueur_y = sol_y
            en_saut = False

    etoile_y += etoile_vitesse
    if etoile_y > hauteur:
        etoile_y = -50
        etoile_x = random.randint(0, 750)

    
    joueur_rect = pygame.Rect(joueur_x, joueur_y, joueur_taille, joueur_taille)
    etoile_rect = pygame.Rect(etoile_x, etoile_y, etoile_taille, etoile_taille)
    if joueur_rect.colliderect(etoile_rect):
        score += 1
        print("Score :", score)
        etoile_y = -50
        etoile_x = random.randint(0, 750)
        etoile_vitesse += 0.3  

    # DESSIN
    fenetre.fill((0, 0, 0))
    pygame.draw.rect(fenetre, (0, 255, 0), joueur_rect)

    texte = police.render(f"Score : {score}", True, (255, 255, 255))
    fenetre.blit(texte, (10, 10))

    pygame.display.flip()
    horloge.tick(60)