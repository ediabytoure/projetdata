# Analyse du jeu de données : pétitions de l’Assemblée nationale

## Source et problématique
Source : [data.gouv.fr](https://www.data.gouv.fr/datasets/petitions-de-lassemblee-nationale). Notre fichier local contient 5 235 pétitions et 11 variables, publiées entre le 1er octobre 2020 et le 18 novembre 2026. L’objectif est de structurer les données pour étudier la mobilisation citoyenne et examiner les répétitions de textes.

## Questions d'analyse
- Quelles pétitions reçoivent le plus de votes ?
- Comment la mobilisation et les statuts se répartissent-ils entre commissions ?
- Quels titres ou descriptions se répètent exactement ?
- Peut-on dégager des profils de pétitions par classification non supervisée ?

## Dictionnaire des données
| Champ CSV | Sens / type | Valeurs manquantes |
|---|---|---:|
| identifiant | Identifiant entier de la pétition | 0 |
| titre | Titre textuel | 0 |
| description | Texte intégral fourni | 0 |
| date_publication | Date ISO | 0 |
| nb_votes | Compteur entier de votes | 22 |
| statut | État de la pétition | 0 |
| date_limite_vote | Date limite annoncée, pas nécessairement date réelle de clôture | 4 |
| commission | Nom de la commission | 21 |
| legislature | Période renseignée dans la source | 3781 |
| decision_commission | Texte de décision | 3479 |
| url | Adresse de la pétition | 0 |

## Qualité et préparation
Les 5 235 identifiants et URL sont distincts. En revanche, il existe seulement 5 121 titres distincts et 5 193 descriptions distinctes : des textes répétés ne prouvent pas que deux pétitions représentent le même dépôt. Nous conservons les identifiants distincts ; les textes répétés peuvent être examinés manuellement. Les 22 compteurs absents restent NULL (un zéro est une information différente). Les législatures et commissions manquantes ne sont pas déduites arbitrairement. Les quatre statuts observés sont ouverte (2368), archivee (1454), classee (1392), expiree (21).

La distribution des votes est asymétrique : médiane 64, moyenne environ 1744, maximum 2 131 368 parmi 5 213 compteurs connus. La moyenne seule est donc trompeuse. On peut utiliser la médiane et comparer les pétitions de durées comparables. Un seul instantané ne permet pas de mesurer la croissance quotidienne des votes ni la durée effective de collecte pour les pétitions closes.

## Variables pour l'analyse
- Texte : titre et description conservés intégralement. La longueur de la description peut servir de variable numérique, mais ne mesure pas le thème.
- Popularité : compteur observé.
- Temporalité : date de publication et ancienneté à une date de référence explicitement choisie ; ce n'est pas une durée réelle de collecte.
- Commission et statut : variables catégorielles, utiles aux agrégations mais la commission n'est pas une étiquette thématique parfaite.

Le pipeline est : CSV brut → validation → bases structurées → extraction des données pertinentes → sélection des variables numériques → classification/cartographie → interprétation. Les groupes automatiques sont exploratoires et doivent être validés en lisant les pétitions.
