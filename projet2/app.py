import streamlit as st
import numpy as np
from PIL import Image
from distances import Recherche_images
from descriteurs import glcm_rgb, haralick_feat_rgb, bitdesc_feat_rgb, concat_rgb 

st.title("Connexion")


utilisateur_attendu = "admin"
mdp = "1234"


nom = st.text_input("Nom d'utilisateur")
mdp_e = st.text_input("Mot de passe", type="password")




if nom == utilisateur_attendu and mdp_e == mdp:
    def charger_signatures(descripteur):
        if descripteur == "GLCM_RGB":
            return np.load("Signatures_glcm_rgb.npy", allow_pickle=True)
        elif descripteur == "Haralick_RGB":
            return np.load("Signatures_haralick_rgb.npy", allow_pickle=True)
        elif descripteur == "BiT_RGB":
            return np.load("Signatures_bit_rgb.npy", allow_pickle=True)
        elif descripteur == "Concat_RGB":
            return np.load("Signatures_concat_rgb.npy", allow_pickle=True)



    
    st.set_page_config(page_title="CBIR Application", layout="centered")
    st.title(" Content-Based Image Retrieval (CBIR)")

   
    img_file = st.file_uploader(" Téléversez une image pour la recherche", type=["png", "jpg", "jpeg", "bmp"])
   
    K = st.slider("Nombre d'images similaires à afficher", min_value=1, max_value=20, value=5)
    distance = st.selectbox("Mesure de distance", ['euclidienne', 'manhattan', 'chebyshev', 'canberra'])
    descripteur = st.selectbox("Descripteur à utiliser", ['GLCM_RGB', 'Haralick_RGB', 'BiT_RGB', 'Concat_RGB'])

   
    def extraire_features(image, descripteur):
        image_path = "requete.jpg"
        image.save(image_path)
        
        if descripteur == "GLCM_RGB":
            return glcm_rgb(image_path)
        elif descripteur == "Haralick_RGB":
            return haralick_feat_rgb(image_path)
        elif descripteur == "BiT_RGB":
            return bitdesc_feat_rgb(image_path)
        elif descripteur == "Concat_RGB":
            return concat_rgb(image_path)

   
    if img_file is not None:
        image = Image.open(img_file).convert("RGB")
        st.image(image, caption="Image requête", width=250)

        if st.button(" Lancer la recherche"):
            with st.spinner("Recherche en cours..."):
                requete_feat = extraire_features(image, descripteur)
                signatures = charger_signatures(descripteur)
                resultats = Recherche_images(signatures, requete_feat, distance, K)

            st.subheader(" Résultats similaires :")
            for dist, chemin, label in resultats:
                st.image(f"./dataset/{chemin}", caption=f"{chemin} (distance: {dist:.2f})", width=200)

else:
    st.warning("Veuillez entrer un nom d'utilisateur et un mot de passe valides.")                