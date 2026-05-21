#!/bin/python3
from mnist import *
from reseau import *
from test import *
from random import *
import numpy as np

if __name__ == "__main__":
    reseau = Reseau([784, 100, 10])
    maxi = 60000
    n = 60000
    k = 10
    gen = 6000
    entreesss = get_entrees("mnist_train.csv", n)
    generation = 0

    for _ in range(gen):
        start = randint(0, n-1-k)
        shuffle(entreesss)
        entrees = entreesss[start: start+k]
        score = reseau.entrainement(entrees)
        generation += 1
        print(generation, k, start)
        print(score/k*100)

    #enregistre("resultat.txt", reseau)
    """
    reseau = Network([784, 100, 10])
    n = 60000
    entreesss = get_entrees("mnist_train.csv", n)
    entreesss = [(np.array(x).reshape(-1, 1), y) \
            for (y, x) in entreesss]
    test_data = [(np.array(x).reshape(-1, 1), y) \
                    for (y, x) in get_entrees("mnist_test.csv", 10000)]
    reseau.SGD(entreesss, 30, 10, 3, test_data=test_data)
    """



