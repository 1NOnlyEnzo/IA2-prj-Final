Documentation de l'Application CBIR
1. Introduction
L'application CBIR permet de rechercher des images similaires à une image requête en utilisant différents descripteurs (GLCM, Haralick, BiT) et mesures de distance (Euclidienne, Manhattan, etc.).
2. Fonctionnalités
•	Téléchargement d'une image : L'utilisateur peut télécharger une image pour effectuer une recherche.
•	Sélection du descripteur : Choix du descripteur d'image (GLCM, Haralick, BiT, Concat).
•	Choix de la mesure de distance : Sélection d'une méthode de distance (Euclidienne, Manhattan, Chebyshev, Canberra).
•	Affichage des résultats : L'application montre les images les plus similaires selon la distance.
3. Étapes de Développement
1.	Extraction des caractéristiques : Extraction des descripteurs d'images.
2.	Calcul des distances : Comparaison des images avec les différentes mesures de distance.
3.	Interface utilisateur : Création de l'interface avec Streamlit.
4. Instructions pour Exécuter l'Application
Prérequis
1.	Installer les dépendances nécessaires avec la commande suivante :
pip install streamlit numpy pillow scikit-image mahotas scipy
Lancer l'Application
1.	Téléchargez le code du projet.
2.	Lancez l'application avec la commande :
streamlit run app.py
Utilisation de l'Application
1.	Connectez-vous avec le nom d'utilisateur "admin" et le mot de passe "1234".
2.	Téléchargez une image pour la recherche.
3.	Choisissez un descripteur et une mesure de distance.
4.	Cliquez sur "Lancer la recherche" pour voir les images similaires.

