from scipy.spatial.distance import canberra
import numpy as np

def manhattan(v1,v2):
    v1=np.array(v1).astype('float')
    v2=np.array(v2).astype('float')
    dist=np.sum(np.abs(v1-v2))
    return dist

def euclidienne(v1,v2):
    v1=np.array(v1).astype('float')
    v2=np.array(v2).astype('float')
    dist=np.sqrt(np.sum((v1-v2)**2))
    return dist

def chebyshev(v1,v2):
    v1=np.array(v1).astype('float')
    v2=np.array(v2).astype('float')
    dist=np.max(np.abs(v1-v2))
    return dist

def canberra_dist(v1,v2):
    v1=[float(x) for x in v1]
    v2=[float(x) for x in v2]
    return canberra(v1,v2)


def Recherche_images(bdd_siganture,requete,distances,K):
    liste_img=[]
    for x in bdd_siganture:
        cara,label,chemin=x[:-2],x[-2],x[-1]
        if distances=='manhattan':
            dist=manhattan(cara,requete)
        if distances=='euclidienne':
            dist=euclidienne(cara,requete)
        if distances=='chebyshev':
            dist=chebyshev(cara,requete)
        if distances=='canberra':
            dist=canberra_dist(cara,requete)
        liste_img.append((dist,chemin,label))
    liste_img.sort(key=lambda x:x[0])
    return liste_img[:K]
