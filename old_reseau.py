#!/bin/python3
from random import uniform
import numpy as np

def RELU(li):
    n = len(li)
    for i in range(n):
        if li[i]<0: li[i] = 0
    return li

def RELUD(li):
    n = len(li)
    for i in range(n):
        if li[i]<0: li[i] = 0
        else: li[i] = 1
    return li

def moyenne(li):
    return sum(li)/len(li)

class Reseau:
    def __init__(self, tailles):
        self.tailles = tailles
        self.poids = []
        self.biais = []

        self.activations = []
        self.zs = []

        self.deltas = []
        self.gradiant = [[], [], 0]
        self.initialisation()

    def initialisation(self):
        n = len(self.tailles)
        for i in range(n-1):
            self.poids.append(np.random.randn(self.tailles[i], self.tailles[i+1]) \
                            * np.sqrt(2 / self.tailles[i]))
            self.biais.append(np.random.randn(self.tailles[i], self.tailles[i+1]) \
                            * np.sqrt(2 / self.tailles[i]))
            self.gradiant[0].append(np.zeros((self.tailles[i], self.tailles[i+1])))
            self.gradiant[1].append(np.zeros(self.tailles[i+1]))
            self.activations.append(np.array([None]*self.tailles[i]))
            self.zs.append(np.array([None]*self.tailles[i]))
            self.deltas.append(np.array([None]*self.tailles[i]))
        self.activations.append(np.array([None]*self.tailles[n-1]))
        self.zs.append(np.array([None]*self.tailles[n-1]))
        self.deltas.append(np.array([None]*self.tailles[n-1]))

    def init(self, poids, biais):
        for i in range(len(poids)):
            for j in range(len(poids[i])):
                for k in range(len(poids[i][j])):
                    self.poids[i][j][k] = poids[i][j][k]

        for i in range(len(biais)):
            for j in range(len(biais[i])):
                self.biais[i][j] = biais[i][j]


    def reset_gradiant(self):
        for l in range(len(self.gradiant[0])):
            for i in range(len(self.gradiant[0][l])):
                for j in range(len(self.gradiant[0][l][i])):
                    self.gradiant[0][l][i][j] = 0.
        self.gradiant[2] = 0

        for l in range(len(self.gradiant[1])):
            for i in range(len(self.gradiant[1][l])):
                self.gradiant[1][l][i] = 0.

    def reset(self):
        self.activations = []
        self.zs = []
        n = len(self.tailles)
        for i in range(n):
            self.activations.append(np.array([None]*self.tailles[i]))
            self.zs.append(np.array([None]*self.tailles[i]))



    def propagation(self, valeurs):
        n = len(self.tailles)
        self.zs[0] = valeurs
        # self.activations[0] = sigmoid(valeurs)
        self.activations[0] = valeurs
        for i in range(0, n-1):
            self.zs[i+1] = np.dot(self.activations[i], self.poids[i]) + self.biais[i]
            self.activations[i+1] = RELU(self.zs[i+1])

    def score(self, expected):
        sortie = self.activations[-1]
        resultat = (sortie-expected)**2
        return sum(resultat)

    def calcule_gradiant(self, expected):
        n = len(self.tailles)
        self.deltas[-1] = 2*(self.activations[-1] - expected) * RELUD(self.zs[-1])

        for l in range(n-2, -1, -1):
            self.deltas[l] = np.dot(self.poids[l], self.deltas[l+1]) * \
                             RELUD(self.zs[l])

        for l in range(n-1):
            for i in range(self.tailles[l]):
                for j in range(self.tailles[l+1]):
                    self.gradiant[0][l][i][j] -= self.activations[l][i] * \
                                                 self.deltas[l+1][j]

            for j in range(self.tailles[l+1]):
                self.gradiant[1][l][j] -= self.deltas[l+1][j]

        self.gradiant[2] += 1

    def backpropagation(self):
        n = len(self.tailles)-1
        m = self.gradiant[2]
        for l in range(n-1, -1, -1):
            for i in range(self.tailles[l]):
                for j in range(self.tailles[l+1]):
                    self.poids[l][i][j] += (self.gradiant[0][l][i][j])/m

            for j in range(self.tailles[l+1]):
                self.biais[l][j] += (self.gradiant[1][l][j])/m
        self.reset_gradiant()

    def stochastique(self, images, expecteds):
        n = len(images)
        score = 0
        for i in range(n):
            self.reset()
            self.propagation(images[i])
            self.calcule_gradiant(expecteds[i])
            score += self.score(expecteds[i])
        print(self.poids[0])
        print(self.gradiant[0][0])
        self.backpropagation()
        return score

    def training(self, entrees):
        n = len(entrees)
        images = [entrees[i][1]/255 for i in range(n)]
        expecteds = [np.zeros(10) for _ in range(n)]
        for i in range(n): expecteds[i][entrees[i][0]] = 1
        score = 0
        score = self.stochastique(images, expecteds)
        return score

    def test(self, image):
        self.reset()
        image /= 255
        self.propagation(image)
        proba = [(1-self.activations[-1][i])*100 for i in range(10)]
        return sorted(zip(proba, [i for i in range(10)]))[-1]

   
if __name__ == "__main__":
    reseau = Reseau([4, 3, 2])
    reseau.propagation(np.array([0, 1, 0.4, 0.2]))
    reseau.backpropagation(np.array([1, 0]))
    print("poids")
    print(*reseau.poids, sep='\n')
    print("biais")
    print(*reseau.biais, sep='\n')
    print("activations")
    print(*reseau.activations, sep='\n')
    print("zs")
    print(*reseau.zs, sep='\n')
    print("expected")
    print(*reseau.expected, sep='\n')



