#!/bin/python3
import pygame
from pygame.locals import *
from fonctionnement import *
from mnist import *
from reseau import *
from test import *
from random import *
import numpy as np

# fenetre
pygame.init()
fenetre = pygame.display.set_mode((1680, 920))
pygame.display.set_caption('Chiffres')

AUTOFPS = USEREVENT + 1
pygame.time.set_timer(AUTOFPS, 16)


n = 10000
entreess = get_entrees("mnist_test.csv", n)
shuffle(entreess)
reseau = Reseau([784, 100, 10])
nom = "resultat.txt"
poids, biais = lire(nom)
reseau.init(poids, biais)

i = 0
image = entreess[0][1]
reponse = entreess[0][0]
resultat = reseau.test(image)
affiche2(fenetre, reseau, entreess[0], resultat, reponse)

# boucle infini
continuer = True
while continuer:
    for event in pygame.event.get():
        if event.type == QUIT:
            continuer = False

        if event.type == AUTOFPS:
            affiche(fenetre, reseau, entreess[i])

        if event.type == KEYDOWN:
            if event.key == K_o:
                i += 1
                image = entreess[i][1]
                reponse = entreess[i][0]
                resultat = reseau.test(image)
                affiche2(fenetre, reseau, entreess[i], resultat, reponse)

            if event.key == K_p:
                reseau._update()
                affiche2(fenetre, reseau, entreess[i], resultat, reponse)

# quit
pygame.quit()

"""
# texte
{self}_font = pygame.font.SysFont('mono', 25)
{self}_text = {self}_font.render("{texte}", True, ({r}, {g}, {b}), ({r}, {g}, {b})

#affichage
fenetre.blit({self}, {self_position})
pygame.draw.rect(fenetre, ({r}, {g}, {b}), {rect})
{}.fill({r}, {g}, {b})
pygame.display.flip()
circle(surface, color, center, radius, width=0, draw_top_right=None, draw_top_left=None, draw_bottom_left=None, draw_bottom_right=None)
"""
