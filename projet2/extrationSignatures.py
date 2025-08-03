import os
from descriteurs import bitdesc_feat_rgb
import numpy as np

def extraction_signatures(chemin_rep):
    list_carac = []
    for root, _, files in os.walk(chemin_rep):
        for file in files:
            if file.lower().endswith(('.png', '.jpg', 'jpeg', '.bmp')):
                relative_path = os.path.relpath(os.path.join(root, file), chemin_rep)
                path = os.path.join(root, file)

                cara = bitdesc_feat_rgb(path)  # 👈 ici on change le descripteur
                print(cara)

                class_name = os.path.dirname(relative_path)
                cara = cara + [class_name, relative_path]
                list_carac.append(cara)

    signatures = np.array(list_carac, dtype=object)
    print(signatures)
    np.save('Signatures_bit_rgb.npy', signatures)

if __name__ == '__main__':
    extraction_signatures('./dataset/')
