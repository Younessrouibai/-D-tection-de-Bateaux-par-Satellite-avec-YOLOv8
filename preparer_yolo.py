import os
import shutil
import glob

# 1. On utilise ton NOUVEAU chemin !
dossier_base = r"C:\Users\Youness\Desktop\GIT_Project"
dossier_base = dossier_base.replace('\\', '/') # Formatage pour YOLO

print("1️⃣ Nettoyage des fichiers cache...")
caches = glob.glob(os.path.join(dossier_base, "**/*.cache"), recursive=True)
for c in caches:
    os.remove(c)
    print(f"🗑️ Supprimé : {c}")

print("\n2️⃣ Création de l'arborescence stricte YOLO...")
dossiers = ["images/train", "images/val", "labels/train", "labels/val"]
for d in dossiers:
    os.makedirs(os.path.join(dossier_base, d), exist_ok=True)

def deplacer_contenu(ancien, nouveau):
    chemin_ancien = os.path.join(dossier_base, ancien)
    chemin_nouveau = os.path.join(dossier_base, nouveau)
    if os.path.exists(chemin_ancien):
        for fichier in os.listdir(chemin_ancien):
            src = os.path.join(chemin_ancien, fichier)
            dst = os.path.join(chemin_nouveau, fichier)
            if os.path.isfile(src):
                # On DÉPLACE (move) au lieu de copier pour ne rien laisser traîner
                shutil.move(src, dst) 

print("📦 Rangement des fichiers dans les bons dossiers...")
deplacer_contenu("train_images", "images/train")
deplacer_contenu("val_images", "images/val")
deplacer_contenu("train_labels", "labels/train")
deplacer_contenu("val_labels", "labels/val")

print("\n3️⃣ Création du fichier data.yaml parfait...")
yaml_content = f"""path: {dossier_base}
train: images/train
val: images/val

nc: 1
names: ['bateau']
"""
with open(os.path.join(dossier_base, "data.yaml"), "w", encoding='utf-8') as f:
    f.write(yaml_content)

print("✅ TOUT EST PRÊT ! La structure est parfaite.")