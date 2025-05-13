from graphics import *
from pygame.time import *
from pygame.sprite import Sprite
from Generator import*
from pile import*


n=10
rayon_balle=20
larg_fen=1200
haut_fen=600
nb_depl=250
attente=100
affiche_auto_off()
ones=False


f=pygame.display.set_mode((1200,600))
fill_screen(blanc,f)
pygame.display.flip()
colors = [rouge, bleu]
groupe = pygame.sprite.Group()
pileR = Pile()
pileB = Pile()
rougeF=(139,0,0)
bleuF=(0,0,139)


def anti0():
    """ Cette fonction définie la direction de la bombe """
    n = 0
    while(n == 0):
        n = randint(-2,2)
    return n


def gameover():
    print("tu as perdu")


class Balle(pygame.sprite.Sprite):
    """ Une classe pour faire rebondir des balles sur les bords de l'écran """
    def __init__(self,a):
        super().__init__()
        self.moving=False
        self.rayon=rayon_balle
        self.coul=colors[randint(0,(len(colors)-1))]
        self.dx=anti0()
        self.dy=anti0()
        self.inbox=False
        self.a=a
        if a==1:
            self.image = pygame.image.load("Blue bomb.png")
        else:
            self.image = pygame.image.load("Red bomb.png")
        self.image = pygame.transform.scale(self.image, (90,90))
        self.rect = self.image.get_rect()
        self.rect.center = (600, 20)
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
            self.rect.center=(self.rect.center[0]+self.dx, self.rect.center[1]+self.dy)

    def rebondir(self):
        """ Cette fonction permet de faire rebondir la bombe """
        if(self.rect.center[0] >=900-self.rayon):
            self.dx=-2
            self.deplacer()
        if(self.rect.center[0] <= 300+self.rayon):
            self.dx=+2
            self.deplacer()
        if(self.rect.center[1] >= 600 - self.rayon):
            self.dy=-1
            self.deplacer()
        if(self.rect.center[1] <= self.rayon):
            self.dy=+1
            self.deplacer()


def Mini():
    global ones
    i=0
    a=randint(10,50)
    o = 0
    while 1: # Affichage de l'image de fond
        fond = pygame.image.load("Background RaBD.jpg").convert()
        f.blit(fond,(0,0))
        scoreR = "SCORE : " + str(pileR.nb_elts())
        scoreB = "SCORE : " + str(pileB.nb_elts())
        for j in range(len(L)):
            L[j].afficher()
            L[j].deplacer()
            L[j].rebondir()
            if o<10: # Apparition de UNE bombe
                if a==i:
                    L.append(Balle(file.nb_premier()))
                    file.retirer()
                    i=0
                    a=randint(10,50)
                    o+=1
            elif o<20: # Apparition de DEUX bombes
                if a==i:
                    L.append(Balle(file.nb_premier()))
                    file.retirer()
                    L.append(Balle(file.nb_premier()))
                    file.retirer()
                    i=0
                    a=randint(10,50)
                    o+=1
            else: # Apparition de TROIS bombes
                if a==i:
                    L.append(Balle(file.nb_premier()))
                    file.retirer()
                    L.append(Balle(file.nb_premier()))
                    file.retirer()
                    L.append(Balle(file.nb_premier()))
                    file.retirer()
                    i=0
                    a=randint(10,50)
                    o+=1
        i+=1
        ecrire(scoreB,(20,5),60,rougeF,f)
        ecrire(scoreR,(920,5),60,bleuF,f)
        pygame.display.flip()
        for event in pygame.event.get(): # L'image suit le curseur de la souris
            for k in L:
                if event.type == pygame.MOUSEBUTTONDOWN :
                    x,y = event.pos
                    if k.rect.collidepoint(x,y) and ones is False:
                        k.moving=True
                        ones=True
                elif event.type == pygame.MOUSEMOTION : # Change le centre de la bombe balle
                    if k.moving is True:
                        k.rect.center=event.pos
                        pygame.display.flip()
                elif event.type == MOUSEBUTTONUP: # Place la bombe dans une pile
                    if k.moving is True:
                        k.rect.center=event.pos
                        if k.rect.center[0] >= 900-rayon_balle:
                            coul = 0
                            for j in groupe:
                                if j == k:
                                    coul = j.a
                            if coul == 1:
                                pileR.empiler(coul)
                                groupe.remove(k)
                                print(pileR.nb_elts())
                            else:
                                groupe.remove(k)
                                gameover()


                        if k.rect.center[0] <= 300-rayon_balle:
                            coul = 0
                            for j in groupe:
                                if j == k:
                                    coul = j.a
                            if coul == 2:
                                pileB.empiler(coul)
                                groupe.remove(k)
                                print(pileB.nb_elts())
                            else:
                                groupe.remove(k)
                                gameover()


                    k.moving=False
                    ones=False


file = File()
creat(file)
L = [Balle(file.nb_premier())]
file.retirer()
Mini()
