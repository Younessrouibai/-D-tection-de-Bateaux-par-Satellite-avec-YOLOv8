import os
import shutil
import random

# --- CONFIGURATION ---
dossier_toutes_images = 'train_images' 
dossier_tous_labels = 'labels'         

dossier_val_img = 'val_images'
dossier_val_lbl = 'val_labels'

os.makedirs(dossier_val_img, exist_ok=True)
os.makedirs(dossier_val_lbl, exist_ok=True)

# 1. Lister SEULEMENT les images que tu as VRAIMENT dans ton dossier
images_physiques = [f for f in os.listdir(dossier_toutes_images) if f.endswith('.jpg')]

print(f"🔍 J'ai trouvé {len(images_physiques)} images dans ton dossier '{dossier_toutes_images}'.")

# 2. Parmi ces images, lesquelles ont des bateaux (lesquelles ont un .txt existant) ?
images_avec_bateaux = []
for img in images_physiques:
    nom_txt = img.replace('.jpg', '.txt')
    chemin_txt = os.path.join(dossier_tous_labels, nom_txt)
    
    # Si le .txt existe, ça veut dire qu'il y a un bateau dessus !
    if os.path.exists(chemin_txt):
        images_avec_bateaux.append(img)

print(f"🚢 Parmi elles, {len(images_avec_bateaux)} images contiennent des bateaux.")

if len(images_avec_bateaux) == 0:
    print("\n❌ AÏE ! Les quelques images que tu as choisies ne contiennent AUCUN bateau.")
    print("👉 Solution : Ajoute plus d'images dans 'train_images' ou cherche spécifiquement des images avec des bateaux.")
    exit()

# 3. Prendre quelques images (jusqu'à 10, selon ce que tu as) pour la validation
nb_a_prendre = min(len(images_avec_bateaux), 10)
random.shuffle(images_avec_bateaux)
images_choisies = images_avec_bateaux[:nb_a_prendre]

print(f"\n⚡ Transfert de {nb_a_prendre} images vers la validation...")

compteur = 0
for img_name in images_choisies:
    txt_name = img_name.replace('.jpg', '.txt')
    
    # Chemins
    source_img = os.path.join(dossier_toutes_images, img_name)
    source_txt = os.path.join(dossier_tous_labels, txt_name)
    dest_img = os.path.join(dossier_val_img, img_name)
    dest_txt = os.path.join(dossier_val_lbl, txt_name)
    
    # Copie
    shutil.copy(source_img, dest_img)
    shutil.copy(source_txt, dest_txt)
    compteur += 1

print(f"✅ Mission accomplie ! {compteur} images et labels ont été placés dans tes dossiers 'val_images' et 'val_labels'.")