#!/bin/python3
import numpy as np
from collections import deque
from mnist import *

def sigmoid(z):
    return 1/(1+np.exp(-z))

def sigmoidd(z):
    s = sigmoid(z)
    return s*(1-s)


class Reseau:
    def __init__(self, tailles):
        self.tailles = tailles
        self.poids = [np.random.randn(i, j)* 0.1 for (j, i) in \
                        zip(tailles[:-1], tailles[1:])]
        self.biais = [np.random.randn(i, 1)* 0.1 for i in tailles[1:]]

        self.n = 0
        self.zs = []
        self.activations = []
        self.deltas = None
        self.total = 0

        self.gradiant_poids = [np.zeros(p.shape) for p in self.poids]
        self.gradiant_biais = [np.zeros(b.shape) for b in self.biais]

    def cout(self, y):
        a = self.activations[-1]
        y_array = np.zeros((10,1))
        y_array[y] = 1.
        resultat = np.sum((y_array-a)**2)/2
        return resultat

    def costd(self, y):
        a = self.activations[-1]
        y_array = np.zeros((10,1))
        y_array[y] = 1.
        resultat = a - y_array
        return resultat

    def _reset(self):
        self.zs = []
        self.activations = []
        self.deltas = 0
        self.n = 0

    def _reset_gradiant(self):
        self.gradiant_poids = [np.zeros(p.shape) for p in self.poids]
        self.gradiant_biais = [np.zeros(b.shape) for b in self.biais]
        self.total = 0

    def _propagation(self, entree):
        n = len(self.poids)
        self.activations.append(entree)
        for i in range(n):
            self.zs.append(np.dot(self.poids[i], self.activations[-1]) \
                                + self.biais[i])
            self.activations.append(sigmoid(self.zs[-1]))

    def _erreur_sortie(self, y):
        delta = (self.costd(y)*sigmoidd(self.zs[-1]))
        self.gradiant_poids[-1] += np.dot(delta, self.activations[-2].transpose())
        self.gradiant_biais[-1] += delta
        self.deltas = delta

    def _erreur_etages(self):
        n = len(self.tailles)
        delta = self.deltas
        for l in range(2, n):
            delta =  np.dot(self.poids[-l+1].transpose(), delta) * \
                                     sigmoidd(self.zs[-l])

            self.gradiant_poids[-l] += np.dot(delta, \
                                              self.activations[-l-1].transpose())

            self.gradiant_biais[-l] += delta

    def _backpropagation(self, image, expected):
        self._reset()
        self._propagation(image)
        self._erreur_sortie(expected)
        self._erreur_etages()
        self.n += 1

    def _update(self, n=None, lr=0.1):
        if n==None: n = self.n
        for i in range(len(self.poids)):
            self.poids[i] -= (lr/(self.n+0.000001)*self.gradiant_poids[i])
        for i in range(len(self.biais)):
            self.biais[i] -= (lr/(self.n+0.000001)*self.gradiant_biais[i])
        self._reset_gradiant()

    def _test(self, expected):
        a = self.activations[-1]
        maxi = a[0]
        imaxi = 0
        for i in range(1, len(a)):
            if a[i]>maxi:
                maxi = a[i]
                imaxi = i
        if imaxi==expected: self.total += 1

    def entrainement(self, entrees):
        score = 0
        self._reset_gradiant()
        n = len(entrees)
        for expected, image in entrees:
            self._reset()
            image = np.array(image).reshape((784, 1))/255
            self._backpropagation(image, expected)
            score += self.cout(expected)
            self._test(expected)
        print("score:", score/n, self.total, n)
        print(self.activations[-1], entrees[-1][0])
        self._update(n)
        self._reset()
        self._reset_gradiant()
        return score

    def meilleur(self):
        a = self.activations[-1]
        maxi = a[0]
        imaxi = 0
        for i in range(1, len(a)):
            if a[i]>maxi:
                maxi = a[i]
                imaxi = i
        return imaxi

    def test(self, image):
        image = np.array(image).reshape((784, 1))/255
        self._reset()
        self._reset_gradiant()
        self._propagation(image)
        return self.meilleur()

    def init(self, poids, biais):
        for l in range(len(self.poids)):
            for i in range(len(self.poids[l])):
                for j in range(len(self.poids[l][i])):
                    self.poids[l][i][j] = poids[l][i][j]

        for i in range(len(self.biais)):
            for j in range(len(self.biais[i])):
                self.biais[i][j] = biais[i][j]


if __name__=="__main__":
    reseau = Reseau([4, 3, 2])
    #enregistre("resultat3.txt", reseau)
    poids, biais = lire("resultat3.txt")
    print(*reseau.poids, sep='\n')
    print(*reseau.biais, sep='\n')
    reseau.init(poids, biais)
    print()
    print(*poids, sep='\n')
    print()
    print(*biais, sep='\n')
    print()
    print(*reseau.poids, sep='\n')
    print(*reseau.biais, sep='\n')

