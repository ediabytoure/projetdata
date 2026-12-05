"""Cartographie ACP et classification k-means sur des variables du CSV."""
from datetime import date
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from import_sql import lire, BASE

rows = lire()
reference = max(date.fromisoformat(r['date_publication']) for r in rows)
valides = [r for r in rows if r['nb_votes'] is not None]
# Trois variables : votes, ancienneté relative au fichier et longueur du texte.
X = np.array([[r['nb_votes'], (reference-date.fromisoformat(r['date_publication'])).days,
               len(r['description'])] for r in valides], dtype=float)
# Centrer et réduire pour ne pas comparer directement des unités différentes.
Z = (X-X.mean(axis=0))/X.std(axis=0)
# ACP : projection sur deux axes principaux.
acp = PCA(n_components=2)
Y = acp.fit_transform(Z)
# K-means : groupes calculés dans l'espace initial standardisé, pas sur la projection.
modele = KMeans(n_clusters=3, random_state=42, n_init=10)
groupes = modele.fit_predict(Z)
with (BASE/'groupes.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f); w.writerow(['identifiant','axe1','axe2','groupe'])
    w.writerows((r['identifiant'], *y, int(g)) for r,y,g in zip(valides,Y,groupes))
fig,ax=plt.subplots(figsize=(9,6))
for g in range(3):
    ax.scatter(Y[groupes==g,0],Y[groupes==g,1],s=9,alpha=.55,label=f'Groupe {g}')
ax.set(xlabel='Composante principale 1',ylabel='Composante principale 2',title='Cartographie ACP des pétitions')
ax.legend(); fig.tight_layout(); fig.savefig(BASE/'cartographie.png',dpi=150)
lines=[f'Date de référence : {reference}',f'Pétitions analysées : {len(valides)} ; exclues : {len(rows)-len(valides)}',f'Variance expliquée : {acp.explained_variance_ratio_.sum():.2%}',f'Inertie k-means : {modele.inertia_:.2f}']
for g in range(3):
    a=X[groupes==g]; lines.append(f'Groupe {g} : {len(a)} pétitions ; médianes (votes, ancienneté en jours, longueur en caractères) : {np.median(a,axis=0).tolist()}')
(BASE/'resultats_analyse.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8'); print('\n'.join(lines))
