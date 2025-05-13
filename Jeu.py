from Generator import *
from pile import *
from file import *
from graphics import *
from moviepy.editor import VideoFileClip

"Module Moviepy qui nous permet de lire des .mp4 en vidéo"

f = pygame.display.set_mode((1200, 600))
pygame.display.set_caption("Red Blue Dots")
fond = pygame.image.load("Red_Blue_dots_3.png").convert()

n = 10
rayon_balle = 20
larg_fen = 1200
haut_fen = 600
nb_depl = 250
attente = 300
affiche_auto_off()
ones = False
settings = True
choisir = True
tuto = True

f = pygame.display.set_mode((1200, 600))
fill_screen(blanc, f)
pygame.display.flip()
colors = [rouge, bleu]  # les deux couleurs des bombes
groupe = pygame.sprite.Group()
pileR = Pile()
pileB = Pile()
rougeF = (139, 0, 0)
bleuF = (0, 0, 139)
démarrer = True

pygame.time.set_timer(USEREVENT, 1000)  # lié à self.time dans la classe Balle.


def anti0():
    """ Cette fonction définie la direction de la bombe """
    n = 0
    while n == 0:
        n = randint(-2, 2)
    return n


f = pygame.display.set_mode((1200, 600))
pygame.display.set_caption("Red Blue Dots")

fond = pygame.image.load("Red_Blue_dots_3.png").convert()
f.blit(fond, (0, 0))
pygame.display.flip()


class Balle(pygame.sprite.Sprite):
    """ Une classe pour faire rebondir des balles sur les bords de l'écran """

    def __init__(self, a):
        super().__init__()
        self.moving = False
        self.rayon = rayon_balle
        self.coul = colors[randint(0, (len(colors) - 1))]  # random entre chacune des couleurs.
        self.dx = anti0()
        self.dy = anti0()
        self.time = 10  # Lié à Pygame. Permet d'effectuer un timer autrement qu'avec attendre qui stop les fonctions pour marcher. 10 pour 10sec
        self.a = a
        if a == 1:
            self.image = pygame.image.load(
                "Blue bomb.png").convert_alpha()  # Nous permet d'avoir un choix entre les deux sprites
        else:
            self.image = pygame.image.load("Red bomb.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (90, 90))
        self.rect = self.image.get_rect()  # l'ensemble de ses fonctions définissent les sprites par rapport à leurs "rect" elles ont un masque qui permet de définir les limites du sprite
        self.rect.center = (600, 20)
        self.mask = pygame.mask.from_surface(self.image)
        self.mrect = self.mask.get_rect(center=self.rect.center)
        groupe.add(self)

    def afficher(self):
        """ Cette fonction affiche la bombe """
        groupe.draw(f)

    def effacer(self):
        """ Cette fonction efface la bombe """
        draw_fill_circle(self.rect.center, 60, blanc, f)

    def deplacer(self):
        """ Cette fonction permet à la bombe de se déplacer """
        if self.moving is False:
            self.rect.center = (self.rect.center[0] + self.dx, self.rect.center[1] + self.dy)
            self.mrect = self.rect

    def rebondir(self):
        """ Cette fonction permet de faire rebondir la bombe """
        if (self.rect.center[0] >= 900 - self.rayon):
            self.dx = -2
            self.deplacer()
        if (self.rect.center[0] <= 300 + self.rayon):
            self.dx = +2
            self.deplacer()
        if (self.rect.center[1] >= 600 - self.rayon):
            self.dy = -1
            self.deplacer()
        if (self.rect.center[1] <= self.rayon):
            self.dy = +1
            self.deplacer()


file = File()
creat(file, 50)  # On créer une file avant le début de la fonction pour que celle ci puisse la modifier
file.retirer()
L = [Balle(file.nb_premier())]


def Menu():
    global file  # on import la file définie auparavant
    global settings
    while 1:  # La fonction entière est basé sur ce while
        p1 = wait_clic()
        if 225 < p1[0] < 438 and 505 < p1[1] < 578:  # par rapport au dimensions de la page du menu, on clique sur les bonnes dimensions
            fond = pygame.image.load("red_blue_dots 2.png").convert()
            f = pygame.display.set_mode((1200, 600))
            f.blit(fond, (0, 0))
            pygame.display.flip()
            clip = VideoFileClip('chargement.mp4', target_resolution=(600, 1200))
            clip.preview()
            f = pygame.display.set_mode((1200, 600))
            fond = pygame.image.load("Red_Blue_dots_3.png").convert()
            f.blit(fond, (0, 0))
            pygame.display.flip()
            Jeu()  # Bouche pour passer de la fonction jeu à la fonction Menu
        elif 795 < p1[0] < 909 and 30 < p1[1] < 138:  # Page du podium, c.a.d changer la difficulté (taille de la file)
            fond = pygame.image.load("podium.jpg").convert()
            f = pygame.display.set_mode((1200, 600))
            f.blit(fond, (0, 0))
            pygame.display.flip()  # renouveler la page maj...
            while settings:
                p2 = wait_clic()
                if 208 < p2[0] < 347 and 190 < p2[1] < 599:
                    fond = pygame.image.load("podium_jaune.jpg").convert()
                    f = pygame.display.set_mode((1200, 600))
                    f.blit(fond, (0, 0))
                    pygame.display.flip()
                    file = File()
                    creat(file, 500)
                    print(file.nb_elts())
                if 564 < p2[0] < 708 and 102 < p2[1] < 599:
                    fond = pygame.image.load(
                        "podium vert chargement.png").convert()  # vu que la file est longue , on met une page pour dire qu'elle charge.
                    f = pygame.display.set_mode((1200, 600))
                    f.blit(fond, (0, 0))
                    pygame.display.flip()
                    file = File()
                    creat(file, 500000)
                    print(file.nb_elts())
                    fond = pygame.image.load("podium_vert.jpg").convert()
                    f = pygame.display.set_mode((1200, 600))
                    f.blit(fond, (0, 0))
                    pygame.display.flip()
                if 868 < p2[0] < 1049 and 228 < p2[1] < 599:
                    fond = pygame.image.load("podium_rouge.jpg").convert()
                    f = pygame.display.set_mode((1200, 600))
                    f.blit(fond, (0, 0))
                    pygame.display.flip()
                    file = File()
                    creat(file, 100)
                    print(file.nb_elts())
                if 22 < p2[0] < 96 and 499 < p2[1] < 566:  # Retour au menu
                    f = pygame.display.set_mode((1200, 600))
                    pygame.display.set_caption("Red Blue Dots")
                    fond = pygame.image.load("Red_Blue_dots_3.png").convert()
                    f.blit(fond, (0, 0))
                    pygame.display.flip()
                    Menu()
        elif 751 < p1[0] < 964 and 503 < p1[1] < 577:  # Quitter le jeu
            fond = pygame.image.load("Red_Blue_dots.png").convert()
            f = pygame.display.set_mode((1200, 600))
            f.blit(fond, (0, 0))
            pygame.display.flip()
            pygame.quit()
            break
        elif 306 < p1[0] < 401 and 5 < p1[1] < 145:  # tutoriel
            fond = pygame.image.load("tuto.png").convert()
            f = pygame.display.set_mode((1200, 600))
            f.blit(fond, (0, 0))
            pygame.display.flip()
            p2 = wait_clic()
            if 317 < p2[0] < 370 and 541 < p2[1] < 583:
                f = pygame.display.set_mode((1200, 600))
                pygame.display.set_caption("Red Blue Dots")
                fond = pygame.image.load("Red_Blue_dots_3.png").convert()
                f.blit(fond, (0, 0))
                pygame.display.flip()
                Menu()


def GameOver():
    clip = VideoFileClip('Game Over.mp4', target_resolution=(600, 1200))
    clip.preview()
    f = pygame.display.set_mode((1200, 600))
    pygame.display.set_caption("Red Blue Dots")
    fond = pygame.image.load("Red_Blue_dots_3.png").convert()
    f.blit(fond, (0, 0))
    pygame.display.flip()
    a = pileR.nb_elts()
    b = pileB.nb_elts()
    print("votre score est de: " + str(a + b) + " essaye encore !")
    for i in range(a):  # on vide chacune des piles par rapport à leur nombre restant.
        pileR.depiler()
    for i in range(b):
        pileB.depiler()
    Menu()  # Boucle pour retourner au menu


def Win():
    """
    clip = VideoFileClip('GG.mp4', target_resolution=(600, 1200))           #Pas de vidéo mais vous avez l'idée.
    clip.preview()
    """
    f = pygame.display.set_mode((1200, 600))
    pygame.display.set_caption("Red Blue Dots")
    fond = pygame.image.load("Red_Blue_dots_3.png").convert()
    f.blit(fond, (0, 0))
    pygame.display.flip()
    a = pileR.nb_elts()
    b = pileB.nb_elts()
    print("votre score est de: " + str(a + b))  # Même chose que la fonction game over
    for i in range(a):
        pileR.depiler()
    for i in range(b):
        pileB.depiler()
    Menu()


def Jeu():
    global ones  # global ones et démarrer permet d'utiliser des "clées" pour permettre de lancer tel bout de la fonction par rapport à son autorisation
    global démarrer
    i = 0
    a = randint(50, 100)
    o = 0
    for k in groupe:  # remove tout les sprites avant la prochaine game
        groupe.remove(k)
    while démarrer is True:  # Affichage de l'image de fond         "faire un while sur le démarrer qui a été global permet de stop la boucle après un game over
        fond = pygame.image.load("Background RaBD.jpg").convert()
        f.blit(fond, (0, 0))
        scoreR = "SCORE : " + str(pileR.nb_elts())
        scoreB = "SCORE : " + str(pileB.nb_elts())
        for j in range(len(
                L)):  # on crée une liste avec des éléments identiques à la pile de départ. Les valeurs sont affichées au tour par tour.
            L[j].afficher()
            L[j].deplacer()
            L[j].rebondir()
            if o < 10:  # Apparition de UNE bombe           Après un certain temps, elle sont envoyés en double et en triple.
                if a == i:
                    L.append(Balle(file.nb_premier()))
                    file.retirer()
                    i = 0
                    a = randint(50, 100)  # défini l'intervalle d'apparition entre chaques balles
                    o += 1
            elif o < 100:  # Apparition de DEUX bombes
                if a == i:
                    L.append(Balle(file.nb_premier()))
                    file.retirer()
                    pygame.time.wait(10)
                    L.append(Balle(file.nb_premier()))
                    file.retirer()
                    i = 0
                    a = randint(50, 100)  # défini l'intervalle d'apparition entre chaques balles
                    o += 1
            elif o < 500:  # Apparition de TROIS bombes
                if a == i:
                    L.append(Balle(file.nb_premier()))
                    file.retirer()
                    pygame.time.wait(10)
                    L.append(Balle(file.nb_premier()))
                    file.retirer()
                    pygame.time.wait(10)
                    L.append(Balle(file.nb_premier()))
                    file.retirer()
                    i = 0
                    a = randint(100, 150)  # défini l'intervalle d'apparition entre chaques balles
                    o += 1
        pygame.time.wait(5)
        i += 1
        ecrire(scoreB, (20, 10), 60, rougeF, f)  # On écrit le score
        ecrire(scoreR, (920, 10), 60, bleuF, f)
        pygame.display.flip()
        if file.nb_premier() == None:  # Si la file est vide , c'est que vous avez gagnés. lancement de la fonction win
            Win()
        for event in pygame.event.get():  # On liste plusieurs apparitions d'event dans pygame.
            if event.type == USEREVENT:  # un event de l'utilisateur
                for k in groupe:  # pour tout les sprites dans le groupe
                    if k.time == 0:  # si le timer est rendu à 0 vous perdez.
                        GameOver()
                        démarrer = False  # démarrer sert de clée pour empecher de relancer le premier while de la fonction.
                    k.time -= 1
            if event.type == pygame.MOUSEBUTTONDOWN:  # event du bouton appuyé.
                x, y = event.pos  # recherche de la position ou le bouton a été appuyé
                for k in groupe:
                    # print(k.mrect.center) simple test
                    if k.mrect.collidepoint(x,
                                            y) and ones is False:  # si le bouton est appuyé sur un sprite//// Ones sert à choisir un seul sprite à la fois.
                        k.moving = True  # sert à garder la mouvement de la balle si on la relache dans la zone de lancer.
                        ones = True  # pouvoir reclicker sur une balle.
                        k.rect.center = event.pos  # Le centre du sprite devient le même que votre souris si vous restez appuyés.
                        pygame.display.flip()
            if event.type == pygame.MOUSEMOTION:  # Suivre le mouvement de la souris.
                for k in groupe:
                    if k.moving is True:  # Si la bombe bouge
                        k.rect.center = event.pos  # sa position devient celle de la souris.
                        pygame.display.flip()
            if event.type == MOUSEBUTTONUP:  # relacher le bouton souris.
                for k in groupe:
                    if k.moving is True:
                        k.rect.center = event.pos
                        if k.rect.center[
                            0] >= 900 - rayon_balle:  # Ces if permettent de définir l'envoie de la balle dans chaque piles.
                            coul = 0
                            for j in groupe:
                                if j == k:  # analyse de la bonne couleur.
                                    coul = j.a
                            if coul == 1:  # si elle est du bon coté ,elle s'empile et disparaît
                                pileR.empiler(coul)
                                groupe.remove(k)
                            else:  # sinon...
                                groupe.remove(k)
                                GameOver()
                                démarrer = False
                        if k.rect.center[0] <= 300 - rayon_balle:  # Pareille pour la couleur rouge
                            coul = 0
                            for j in groupe:
                                if j == k:
                                    coul = j.a
                            if coul == 2:
                                pileB.empiler(coul)
                                groupe.remove(k)
                            else:
                                groupe.remove(k)
                                GameOver()
                                démarrer = False

                    k.moving = False
                    ones = False

Menu()
