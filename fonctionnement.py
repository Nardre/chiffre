import pygame
from pygame.locals import *
from reseau import *

black = (0, 0, 0)
white = (255, 255, 255)
grey = (127, 127, 127)
red = (255, 0, 0)
blue = (0, 0, 255)

k = 5
k1 = 2
k2 = 5

def affiche(fenetre, reseau, entree):
    expected, image = entree
    #fenetre.fill(black)

    for i in range(28):
        li = [e for e in image[i*28:(i+1)*28]]
        for j in range(28):
            pygame.draw.rect(fenetre, (li[j], li[j], li[j]), (500+j*k, i*k, k, k))
    pygame.display.flip()

def affiche2(fenetre, reseau, entree, resultat, expected):
    font = pygame.font.SysFont('mono', 50)
    s = pygame.Surface((1680, 920), pygame.SRCALPHA)
    fenetre.fill(black)

    texte = font.render(f"{resultat}", True, white)
    fenetre.blit(texte, (700, 50))
    if resultat!=expected:
        texte = font.render(f"{round((1-reseau.cout(resultat))*100, 2)}%", True, red)
    else:
        texte = font.render(f"{round((1-reseau.cout(resultat))*100, 2)}%", True, white)
    fenetre.blit(texte, (770, 50))


    for l in range(len(reseau.poids)):
        for i in range(len(reseau.poids[l])):
            for j in range(len(reseau.poids[l][i])):
                valeur = min(abs(reseau.poids[l][i][j]/0.5), 1)*255
                if reseau.poids[l][i][j]>0: color = (0, 0, 255, valeur)
                else: color = (255, 0, 0, valeur)
                pygame.draw.rect(s, color, (10+j*k1, 200+i*k1+l*300, k1, k1))

    for l in range(len(reseau.biais)):
        for i in range(len(reseau.biais[l])):
            valeur = min(abs(reseau.biais[l][i][0]/0.5), 1)*255
            if reseau.biais[l][i]>0: color = (0, 0, 255, valeur)
            else: color = (255, 0, 0, valeur)
            pygame.draw.rect(s, color, (10+i*k2, 550 + l*25, k2, k2))

    """
    for l in range(len(reseau.gradiant_poids)):
        for i in range(len(reseau.gradiant_poids[l])):
            for j in range(len(reseau.gradiant_poids[l][i])):
                valeur = min(abs(reseau.gradiant_poids[l][i][j]/1), 1)*255
                if reseau.gradiant_poids[l][i][j]>0: color = (0, 0, 255, valeur)
                else: color = (255, 0, 0, valeur)
                pygame.draw.rect(s, color, (10+j*k1, 300+200+i*k1+l*100, k1, k1))

    for l in range(len(reseau.gradiant_biais)):
        for i in range(len(reseau.gradiant_biais[l])):
            valeur = min(abs(reseau.gradiant_biais[l][i]/1), 1)*255
            if reseau.gradiant_biais[l][i]>0: color = (0, 0, 255, valeur)
            else: color = (255, 0, 0, valeur)
            pygame.draw.rect(s, color, (10+i*k2, 300+350 + l*25, k2, k2))
    """

    fenetre.blit(s, (0, 0))
    pygame.display.flip()
    #pygame.draw.rect(fenetre, ({r}, {g}, {b}), {rect})
    #circle(surface, color, center, radius, width=0)



