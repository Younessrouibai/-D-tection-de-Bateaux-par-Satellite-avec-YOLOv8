# 🚢 Détection de Navires par Satellite (YOLOv8)

Ce projet de **Vision par Ordinateur (Computer Vision)** utilise l'intelligence artificielle pour détecter et encadrer automatiquement des navires sur des images satellites. Le modèle a été entraîné avec **YOLOv8**, l'algorithme de détection d'objets en temps réel le plus performant actuellement.

Les données proviennent du célèbre challenge Kaggle **[Airbus Ship Detection Challenge](https://www.kaggle.com/c/airbus-ship-detection)**.

---

## 📋 Table des matières
1. [Aperçu du Projet](#-aperçu-du-projet)
2. [Structure du Dépôt](#-structure-du-dépôt)
3. [Installation et Prérequis](#-installation-et-prérequis)
4. [Pipeline d'Exécution](#-pipeline-dexécution-de-a-à-z)
5. [Résultats](#-résultats)

---

## 🎯 Aperçu du Projet

Le défi principal de ce projet consistait à traiter un jeu de données brut complexe :
* **Décodage :** Les labels fournis par Airbus étaient sous forme de masques RLE (Run-Length Encoding) dans un fichier CSV.
* **Conversion YOLO :** Il a fallu créer un algorithme pour convertir ces masques en "Bounding Boxes" (Boîtes englobantes) avec des coordonnées précises et normalisées (Format texte `.txt`).
* **Entraînement :** Construction d'un pipeline complet et automatisé pour nettoyer les données, générer les fichiers de configuration (`data.yaml`), et entraîner le modèle YOLOv8.

---

## 📂 Structure du Dépôt

L'architecture du projet a été pensée pour être modulaire et facile à reproduire :

```text
📁 GIT_Project/
│
├── 📄 train_ship_segmentations_v2.csv   # Fichier brut Airbus (Labels)
├── 📁 train_images/                     # Dossier contenant les images satellites (.jpg)
│
├── 🐍 convert_airbus.py                 # Étape 1 : Convertit le CSV RLE en Bounding Boxes YOLO
├── 🐍 creer_validation.py               # Étape 2 : Extrait 20% des données pour la validation
├── 🐍 preparer_yolo.py                  # Étape 3 : Range les dossiers et génère le data.yaml
├── 🐍 train.py                          # Étape 4 : Script d'entraînement du modèle YOLOv8
├── 🐍 tester_modele.py                  # Étape 5 : Script d'inférence (Test sur une nouvelle image)
│
└── 📄 README.md                         # Documentation du projet
