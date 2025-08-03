from skimage.feature import graycomatrix,graycoprops # 06 descriteurs
from BiT import bio_taxo # 14 descriteurs
from mahotas.features import haralick # 13 descriteurs

import cv2
import numpy as np

def glcm(chemin):
    data=cv2.imread(chemin,0)
    co_ocuurence=graycomatrix(data,[1],[np.pi/2],symmetric=False,normed=False)
    contrast=graycoprops(co_ocuurence,'contrast')[0,0]
    homogeneity=graycoprops(co_ocuurence,'homogeneity')[0,0]
    energy=graycoprops(co_ocuurence,'energy')[0,0]
    dissimilarity=graycoprops(co_ocuurence,'dissimilarity')[0,0]
    correlation=graycoprops(co_ocuurence,'correlation')[0,0]
    ASM=graycoprops(co_ocuurence,'ASM')[0,0]
    features=[contrast,homogeneity,energy,dissimilarity,correlation,ASM]
    features=[float(x) for x in features ]
    return features 

# Extraction à partir des images RGB

def glcm_rgb(chemin):
    data=cv2.imread(chemin)
    data=cv2.cvtColor(data,cv2.COLOR_BGR2RGB)
    list_cara=[]
    for i in range(3):
        canal=data[:,:,i]    
        co_ocuurence=graycomatrix(canal,[1],[np.pi/2],symmetric=False,normed=False)
        contrast=graycoprops(co_ocuurence,'contrast')[0,0]
        homogeneity=graycoprops(co_ocuurence,'homogeneity')[0,0]
        energy=graycoprops(co_ocuurence,'energy')[0,0]
        dissimilarity=graycoprops(co_ocuurence,'dissimilarity')[0,0]
        correlation=graycoprops(co_ocuurence,'correlation')[0,0]
        ASM=graycoprops(co_ocuurence,'ASM')[0,0]
        features=[contrast,homogeneity,energy,dissimilarity,correlation,ASM]
        features=[float(x) for x in features ]
        list_cara.extend(features)
    return list_cara 

def haralick_feat_rgb(chemin):
    data=cv2.imread(chemin)
    data=cv2.cvtColor(data,cv2.COLOR_BGR2RGB)
    list_cara=[]
    for i in range(3):
        canal=data[:,:,i]
        features=haralick(canal).mean(0).tolist()
        features=[float(x) for x in features ]
        list_cara.extend(features)
    return list_cara

def bitdesc_feat_rgb(chemin):
    data=cv2.imread(chemin)
    data=cv2.cvtColor(data,cv2.COLOR_BGR2RGB)
    list_cara=[]
    for i in range(3):
        canal=data[:,:,i]
        features=bio_taxo(canal)
        features=[float(x) for x in features ]
        list_cara.extend(features)
    return list_cara

def concat_rgb(chemin):
    return glcm_rgb(chemin)+haralick_feat_rgb(chemin)+bitdesc_feat_rgb(chemin)


