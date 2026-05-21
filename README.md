# Reconnaissance de chiffres MNIST

Réseau de neurones from scratch en Python pour reconnaître des chiffres manuscrits (dataset MNIST).

## Fonctionnement

Réseau fully connected avec rétropropagation et descente de gradient stochastique.
Architecture : 784 -> 100 -> 10 neurones.

## Installation

```bash
pip install numpy pygame
```

## Utilisation

- **Entraînement** : `python entrainement.py`
- **Visualisation** : `python graphic.py`
- **Test** : `python main.py`

## Données

Télécharge les fichiers MNIST et génère les CSV :
```bash
python generate_mnist_csv.py
```

## Structure

| Fichier | Rôle |
|---|---|
| `reseau.py` | Définition du réseau de neurones |
| `entrainement.py` | Boucle d'entraînement |
| `graphic.py` | Visualisation pygame |
| `fonctionnement.py` | Fonctions d'affichage |
| `mnist.py` | Lecture/écriture des données |
