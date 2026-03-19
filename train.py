from ultralytics import YOLO
import os

# 1. Charger un modèle de base (le "cerveau" vide)
# 'yolov8s.pt' est un modèle "Small", parfait pour débuter sur satellite
model = YOLO('yolov8s.pt')

if __name__ == '__main__':
    # 2. Lancer l'entraînement
    # C'est ici qu'on appelle ton fichier data.yaml !
    model.train(
        data='data.yaml',   # Ton fichier de configuration
        epochs=50,          # Nombre de fois que l'IA va réviser les images
        imgsz=768,          # Taille des images Airbus
        batch=4,            # Nombre d'images traitées en même temps (augmente si ton PC est puissant)
        name='Resulatat_Fianle' # Nom du dossier de résultats
    )