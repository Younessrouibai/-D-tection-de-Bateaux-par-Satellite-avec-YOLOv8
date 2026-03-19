import pandas as pd
import numpy as np
import os

# --- FONCTIONS UTILES ---

def rle_decode(mask_rle, shape=(768, 768)):
    ''' Décode le format RLE en une image matricielle (masque) '''
    s = mask_rle.split()
    starts, lengths = [np.asarray(x, dtype=int) for x in (s[0:][::2], s[1:][::2])]
    starts -= 1
    ends = starts + lengths
    img = np.zeros(shape[0]*shape[1], dtype=np.uint8)
    for lo, hi in zip(starts, ends):
        img[lo:hi] = 1
    return img.reshape(shape).T

def get_yolo_format(mask, img_w=768, img_h=768):
    ''' Trouve le rectangle autour du masque et convertit pour YOLO '''
    rows = np.any(mask, axis=1)
    cols = np.any(mask, axis=0)
    if not np.any(rows) or not np.any(cols):
        return None
    
    # Trouver les limites (min et max)
    ymin, ymax = np.where(rows)[0][[0, -1]]
    xmin, xmax = np.where(cols)[0][[0, -1]]
    
    # Calculer centre, largeur et hauteur relative (entre 0 et 1)
    w = (xmax - xmin) / img_w
    h = (ymax - ymin) / img_h
    x_center = (xmin + (xmax - xmin) / 2) / img_w
    y_center = (ymin + (ymax - ymin) / 2) / img_h
    
    return f"0 {x_center:.6f} {y_center:.6f} {w:.6f} {h:.6f}"

# --- SCRIPT PRINCIPAL ---

csv_path = 'train_ship_segmentations_v2.csv'
output_dir = 'labels/' # Dossier où créer les fichiers .txt

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

df = pd.read_csv(csv_path)

# On ne garde que les images qui ont des bateaux (pour commencer)
df_with_ships = df.dropna(subset=['EncodedPixels'])

print("Conversion en cours...")

for img_id, group in df_with_ships.groupby('ImageId'):
    label_path = os.path.join(output_dir, img_id.replace('.jpg', '.txt'))
    
    with open(label_path, 'w') as f:
        for rle in group['EncodedPixels']:
            mask = rle_decode(rle)
            yolo_line = get_yolo_format(mask)
            if yolo_line:
                f.write(yolo_line + '\n')

print(f"Terminé ! Les fichiers sont dans le dossier {output_dir}")