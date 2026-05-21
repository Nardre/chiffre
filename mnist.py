#!/bin/python3
import numpy as np
from reseau import *
def get_entrees(nom, k):
    entrees = []
    with open(nom, "r") as file:
        total = 0
        for line in file:
            li = list(map(int, line.strip().split(',')))
            label = li[0]
            pixels = [x for x in li[1:]]
            entrees.append((label, pixels))
            total += 1
            if total>=k: break
    file.close()
    return entrees

def enregistre(nom, reseau):
    ch = ""
    for poid in reseau.poids:
        for i in range(len(poid)):
            for j in range(len(poid[0])):
                ch += str(poid[i][j]) + ','
            ch = ch[:-1]
            ch+=' '
        ch += '\n'
    ch += '---\n'
    for biai in reseau.biais:
        biai = biai.T
        for i in range(len(biai)):
            for j in range(len(biai[i])):
                ch += str(biai[i][j]) + ','
            ch = ch[:-1]
        ch += '\n'
    
    with open(nom, 'w+') as file:
        file.write(ch)
    file.close()

def lire(nom):
    poids = []
    biais = []
    with open(nom, 'r') as file:
        for line in file:
            line = line.strip()
            if line=="---": break
            mat = line.split()
            poids.append([])
            for li in mat:
                li = list(map(float, li.split(',')))
                poids[-1].append(li)

        for line in file:
            line = line.strip()
            li = list(map(float, line.split(',')))
            biais.append(li)
    return poids, biais
        
    return (poids, biais)

                

