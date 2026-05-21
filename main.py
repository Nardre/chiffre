#!/bin/python3
from mnist import *
from reseau import *
import numpy as np

if __name__ == "__main__":
    reseau = Reseau([784, 100, 10])
    nom = "resultat.txt"
    poids, biais = lire(nom)
    reseau.init(poids, biais)
    n = 10000
    total = 0
    entreess = get_entrees("mnist_test.csv", n)
    for i in range(n):
        reponse, image = entreess[i]
        resultat = reseau.test(image) 
        print(resultat, reponse, reseau.cout(reponse))
        input()
        if resultat==reponse: total += 1
    print(total, n)
    
