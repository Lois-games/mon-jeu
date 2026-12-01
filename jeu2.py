import random
import math
import os
import sys
import pygame

def chemin_ressource(nom_fichier):
    # Si on est dans le .exe, on va chercher dans le dossier temporaire du .exe
    # Sinon, on va chercher dans le dossier du jeu
    if getattr(sys, 'frozen', False):
        base = sys._MEIPASS
    else:
        base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, nom_fichier)

pygame.init()

largeur, hauteur = 800, 600
fenetre = pygame.display.set_mode((largeur, hauteur))
pygame.display.set_caption("Attrape les étoiles")

# --- ICÔNE DE LA FENÊTRE ---
try:
    icone_fenetre = pygame.image.load(chemin_ressource("joueur.png"))
    pygame.display.set_icon(icone_fenetre)
except:
    pass

joueur_taille = 50

# --- JOUEUR EN IMAGE ---
try:
    image_joueur = pygame.image.load(chemin_ressource("joueur.png")).convert_alpha()
    image_joueur = pygame.transform.scale(image_joueur, (joueur_taille, joueur_taille))
    JOUEUR_EN_IMAGE = True
except:
    JOUEUR_EN_IMAGE = False
    print("joueur.png non trouve")

FICHIER_SCORES = "meilleurs_scores.py"

# --- GESTION DES SCORES ---
def charger_scores():
    if not os.path.exists(FICHIER_SCORES):
        return []
    try:
        with open(FICHIER_SCORES, "r", encoding="utf-8") as f:
            for ligne in f:
                if ligne.strip().startswith("scores ="):
                    local = {}
                    exec(ligne, {}, local)
                    return sorted(local.get("scores", []), reverse=True)
        return []
    except:
        return []

def sauvegarder_scores(scores):
    scores = sorted(scores, reverse=True)
    if os.path.exists(FICHIER_SCORES):
        with open(FICHIER_SCORES, "r", encoding="utf-8") as f:
            lignes = f.readlines()
        with open(FICHIER_SCORES, "w", encoding="utf-8") as f:
            remplace = False
            for ligne in lignes:
                if ligne.strip().startswith("scores =") and not remplace:
                    f.write("scores = " + str(scores) + "\n")
                    remplace = True
                else:
                    f.write(ligne)
            if not remplace:
                f.write("scores = " + str(scores) + "\n")
    else:
        with open(FICHIER_SCORES, "w", encoding="utf-8") as f:
            f.write("scores = " + str(scores) + "\n")

def ajouter_score(nouveau_score):
    scores = charger_scores()
    scores.append(nouveau_score)
    scores = sorted(scores, reverse=True)
    sauvegarder_scores(scores)
    return scores

def dessiner_etoile(surface, x, y, taille, couleur):
    points = []
    for i in range(10):
        angle = math.pi / 5 * i - math.pi / 2
        rayon = taille if i % 2 == 0 else taille // 2
        px = int(x + rayon * math.cos(angle))
        py = int(y + rayon * math.sin(angle))
        points.append((px, py))
    pygame.draw.polygon(surface, couleur, points)

def dessiner_coeur(surface, x, y, taille, couleur):
    pygame.draw.circle(surface, (255, 255, 255), (x, y), taille // 2 + 2)
    pygame.draw.circle(surface, (255, 255, 255), (x + taille, y), taille // 2 + 2)
    pygame.draw.polygon(surface, (255, 255, 255), [(x - taille // 2 - 2, y + 2), (x + taille + taille // 2 + 2, y + 2), (x + taille // 2, y + taille + 6)])
    pygame.draw.circle(surface, couleur, (x, y), taille // 2)
    pygame.draw.circle(surface, couleur, (x + taille, y), taille // 2)
    pygame.draw.polygon(surface, couleur, [(x - taille // 2, y + 2), (x + taille + taille // 2, y + 2), (x + taille // 2, y + taille + 4)])

nuages = []
for _ in range(5):
    nuages.append([random.randint(0, 800), random.randint(30, 180), random.randint(60, 120), random.randint(1, 3)])

arbres_devant = []
for i in range(8):
    arbres_devant.append(i * 110 + random.randint(-20, 20))

temps = 0

def dessiner_fond(surface, temps):
    surface.fill((255, 140, 50))
    pygame.draw.rect(surface, (255, 90, 120), (0, 250, largeur, 220))
    soleil_y = 150 + int(math.sin(temps * 0.002) * 30)
    pygame.draw.circle(surface, (255, 220, 80), (650, soleil_y), 55)
    pygame.draw.circle(surface, (255, 240, 150), (650, soleil_y), 40)
    for nuage in nuages:
        nuage[0] += nuage[3]
        if nuage[0] > 850:
            nuage[0] = -150
            nuage[1] = random.randint(30, 180)
        pygame.draw.ellipse(surface, (255, 200, 180), (nuage[0], nuage[1], nuage[2], 25))
    pygame.draw.rect(surface, (30, 80, 30), (0, 470, largeur, 130))
    pygame.draw.rect(surface, (45, 110, 40), (0, 470, largeur, 15))
    for i, x in enumerate(arbres_devant):
        balancement = int(math.sin(temps * 0.003 + i) * 3)
        pygame.draw.rect(surface, (60, 35, 20), (x + 20, 500, 12, 70))
        pygame.draw.polygon(surface, (20, 90, 30), [(x + balancement, 520), (x + 26 + balancement, 420), (x + 52 + balancement, 520)])
        pygame.draw.polygon(surface, (25, 110, 35), [(x + balancement, 480), (x + 26 + balancement, 390), (x + 52 + balancement, 480)])

def lancer_partie():
    return {
        "joueur_x": 400, "joueur_y": 500, "joueur_vy": 0, "en_saut": False,
        "etoile_x": 400, "etoile_y": 100, "etoile_vitesse": 5,
        "score": 0, "vies": 10, "score_sauve": False
    }

partie = lancer_partie()
vitesse = 13
gravite = 0.8
sol_y = 500
police = pygame.font.Font(None, 36)
police_petite = pygame.font.Font(None, 28)
police_grosse = pygame.font.Font(None, 72)
horloge = pygame.time.Clock()
en_cours = True
game_over = False
confirmation_effacer = False
meilleurs_scores = charger_scores()

bouton_nettoyer = pygame.Rect(300, 500, 200, 45)
bouton_oui = pygame.Rect(220, 400, 140, 50)
bouton_non = pygame.Rect(440, 400, 140, 50)
bouton_rejouer = pygame.Rect(300, 440, 200, 45)

while en_cours:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            en_cours = False
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mx, my = event.pos
            if game_over and confirmation_effacer:
                if bouton_oui.collidepoint(mx, my):
                    sauvegarder_scores([])
                    meilleurs_scores = []
                    confirmation_effacer = False
                elif bouton_non.collidepoint(mx, my):
                    confirmation_effacer = False
            elif game_over and not confirmation_effacer:
                if bouton_nettoyer.collidepoint(mx, my):
                    confirmation_effacer = True
                elif bouton_rejouer.collidepoint(mx, my):
                    partie = lancer_partie()
                    game_over = False
        if game_over and event.type == pygame.KEYDOWN and event.key == pygame.K_r and not confirmation_effacer:
            partie = lancer_partie()
            game_over = False

    if not game_over:
        touches = pygame.key.get_pressed()
        if touches[pygame.K_LEFT] and partie["joueur_x"] > 0:
            partie["joueur_x"] -= vitesse
        if touches[pygame.K_RIGHT] and partie["joueur_x"] < largeur - joueur_taille:
            partie["joueur_x"] += vitesse
        if (touches[pygame.K_SPACE] or touches[pygame.K_UP]) and not partie["en_saut"]:
            partie["joueur_vy"] = -15
            partie["en_saut"] = True
        if partie["en_saut"]:
            partie["joueur_y"] += partie["joueur_vy"]
            partie["joueur_vy"] += gravite
            if partie["joueur_y"] >= sol_y:
                partie["joueur_y"] = sol_y
                partie["en_saut"] = False
        partie["etoile_y"] += partie["etoile_vitesse"]
        if partie["etoile_y"] > hauteur:
            partie["vies"] -= 1
            partie["etoile_y"] = -50
            partie["etoile_x"] = random.randint(50, 700)
            if partie["vies"] <= 0:
                game_over = True
                if not partie["score_sauve"]:
                    meilleurs_scores = ajouter_score(partie["score"])
                    partie["score_sauve"] = True
        joueur_rect = pygame.Rect(partie["joueur_x"], partie["joueur_y"], joueur_taille, joueur_taille)
        etoile_rect = pygame.Rect(partie["etoile_x"], partie["etoile_y"], 30, 30)
        if joueur_rect.colliderect(etoile_rect):
            partie["score"] += 1
            partie["etoile_y"] = -50
            partie["etoile_x"] = random.randint(50, 700)
            partie["etoile_vitesse"] += 0.05
        temps += 16

    # DESSIN
    dessiner_fond(fenetre, temps)
    if not game_over:
        joueur_rect = pygame.Rect(partie["joueur_x"], partie["joueur_y"], joueur_taille, joueur_taille)
        if JOUEUR_EN_IMAGE:
            fenetre.blit(image_joueur, (partie["joueur_x"], partie["joueur_y"]))
        else:
            pygame.draw.rect(fenetre, (0, 255, 0), joueur_rect)
        dessiner_etoile(fenetre, partie["etoile_x"] + 15, partie["etoile_y"] + 15, 25, (255, 215, 0))

    texte = police.render(f"Score : {partie['score']}", True, (255, 255, 255))
    fenetre.blit(texte, (10, 10))

    for i in range(10):
        coeur_x = 500 + i * 28
        if i < partie["vies"]:
            dessiner_coeur(fenetre, coeur_x, 20, 20, (255, 30, 60))
        else:
            dessiner_coeur(fenetre, coeur_x, 20, 20, (80, 80, 80))

    if game_over:
        voile = pygame.Surface((800, 600))
        voile.set_alpha(180)
        voile.fill((0, 0, 0))
        fenetre.blit(voile, (0, 0))
        texte_fin = police_grosse.render("GAME OVER", True, (255, 255, 255))
        fenetre.blit(texte_fin, (240, 40))
        texte_score = police.render(f"Score final : {partie['score']}", True, (255, 215, 0))
        fenetre.blit(texte_score, (300, 120))
        titre_classement = police.render("Meilleurs scores :", True, (255, 255, 255))
        fenetre.blit(titre_classement, (300, 170))
        y_classement = 210
        for i, s in enumerate(meilleurs_scores[:3]):
            texte_class = police.render(f"{i+1} : {s}", True, (255, 255, 255))
            fenetre.blit(texte_class, (350, y_classement))
            y_classement += 35
        if len(meilleurs_scores) == 0:
            texte_vide = police_petite.render("Aucun score pour l'instant", True, (200, 200, 200))
            fenetre.blit(texte_vide, (290, 210))
        if not confirmation_effacer:
            pygame.draw.rect(fenetre, (0, 200, 0), bouton_rejouer, border_radius=10)
            texte_rejouer = police.render("Rejouer (R)", True, (255, 255, 255))
            fenetre.blit(texte_rejouer, (330, 448))
            pygame.draw.rect(fenetre, (200, 30, 30), bouton_nettoyer, border_radius=10)
            texte_nettoyer = police.render("Nettoyer", True, (255, 255, 255))
            fenetre.blit(texte_nettoyer, (345, 508))
        else:
            pygame.draw.rect(fenetre, (255, 255, 255), (150, 280, 500, 220), border_radius=15)
            pygame.draw.rect(fenetre, (200, 0, 0), (150, 280, 500, 220), 3, border_radius=15)
            t1 = police_petite.render("Voulez-vous vraiment effacer", True, (0, 0, 0))
            fenetre.blit(t1, (240, 300))
            t2 = police_petite.render("toutes ces donnees ?", True, (0, 0, 0))
            fenetre.blit(t2, (290, 330))
            t3 = police_petite.render("Les donnees supprimees ne sont pas", True, (200, 0, 0))
            fenetre.blit(t3, (210, 360))
            t4 = police_petite.render("recuperables.", True, (200, 0, 0))
            fenetre.blit(t4, (330, 382))
            pygame.draw.rect(fenetre, (200, 30, 30), bouton_oui, border_radius=10)
            texte_oui = police.render("OUI", True, (255, 255, 255))
            fenetre.blit(texte_oui, (265, 412))
            pygame.draw.rect(fenetre, (0, 180, 0), bouton_non, border_radius=10)
            texte_non = police.render("NON", True, (255, 255, 255))
            fenetre.blit(texte_non, (485, 412))

    pygame.display.flip()
    horloge.tick(60)

pygame.quit()