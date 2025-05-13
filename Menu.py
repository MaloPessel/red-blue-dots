from pile import *
from file import *
from pygame import *
from graphics import *
from moviepy.editor import VideoFileClip

f = pygame.display.set_mode((1200, 600))
pygame.display.set_caption("Red Blue Dots")

fond = pygame.image.load("Red_Blue_dots_3.png").convert()
f.blit(fond, (0, 0))
pygame.display.flip()

def Menu():
    while 1:
        p1 = wait_clic()
        if 225 < p1[0] < 438 and 505 < p1[1] < 578:
            fond = pygame.image.load("red_blue_dots 2.png").convert()
            f = pygame.display.set_mode((1200, 600))
            f.blit(fond, (0, 0))
            pygame.display.flip()
            clip = VideoFileClip('chargement.mp4', target_resolution=(600, 1200))
            clip.preview()
            break

            f = pygame.display.set_mode((1200, 600))
            fond = pygame.image.load("Red_Blue_dots_3.png").convert()
            f.blit(fond, (0, 0))
            pygame.display.flip()

        elif 751 < p1[0] < 964 and 503 < p1[1] < 577:
            fond = pygame.image.load("Red_Blue_dots.png").convert()
            f = pygame.display.set_mode((1200, 600))
            f.blit(fond, (0, 0))
            pygame.display.flip()
            pygame.quit()

