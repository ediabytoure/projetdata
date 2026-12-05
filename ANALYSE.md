# Cartographie et classification (complément exploratoire)

Le support Cartographie_Classification présente l'ACP (diapositives 1 à 6), le principe de l'inertie (10 à 17) et k-means (18). Nous appliquons ces deux algorithmes aux données numériques disponibles, sans introduire de méthode de traitement automatique du texte non présentée dans les supports.

## Préparation
Chaque pétition est représentée par trois variables : nombre de votes, ancienneté en jours par rapport à la date de publication maximale du fichier (18 novembre 2026), longueur de la description en caractères. Ces variables sont centrées et réduites afin de comparer des unités différentes : c'est un choix de préparation explicite. Les 22 pétitions sans compteur sont exclues uniquement de cette analyse ; elles restent dans la base.

## ACP
Nous projetons le nuage sur les deux axes principaux, associés aux deux plus grandes valeurs propres de la matrice de covariance des données préparées. Ils expliquent ensemble 71,91 % de la variance. La figure est une projection, pas une carte géographique.

## K-means
Nous fixons k=3 à titre exploratoire. Les points sont affectés au barycentre le plus proche, puis les barycentres sont recalculés jusqu'à convergence (principe de la diapositive 18). Le calcul porte sur les trois variables préparées, et non sur la seule projection ACP. L'algorithme cherche à réduire l'inertie intra-classe. Le choix de trois groupes n'est pas une conclusion du cours ni un optimum démontré.

| Groupe | Effectif | Votes médians | Ancienneté médiane (jours) | Longueur médiane |
|---|---:|---:|---:|---:|
| 0 | 3808 | 74 | 336 | 1760 |
| 1 | 4 | 899497,5 | 217 | 3011,5 |
| 2 | 1401 | 39 | 1409 | 985 |

Le deuxième groupe (numéro 1) isole quatre pétitions très populaires. Les autres groupes diffèrent notamment par leur ancienneté. Les valeurs extrêmes influencent le résultat. Cette classification ne permet pas de déduire les thèmes des pétitions. Le cours relationnel évoque la similarité cosinus sur des vecteurs de documents, mais les supports fournis ne détaillent pas comment construire ces vecteurs à partir de textes bruts : nous ne proposons donc pas de classification thématique automatique ici.

![Projection ACP](cartographie.png)

Exécution : `python3 analyse.py` après installation de numpy, matplotlib et scikit-learn. Les résultats sont dans `groupes.csv` et `resultats_analyse.txt`.
