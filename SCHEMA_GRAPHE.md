# Modèle graphe (Neo4j)

Nous utilisons un graphe de propriétés : une pétition est un nœud, les référentiels sont des nœuds partagés et les associations deviennent des relations orientées.

```mermaid
graph LR
 P[Petition] -->|EXAMINEE_PAR| C[Commission]
 P -->|A_STATUT| S[Statut]
 P -->|APPARTIENT_A| L[Legislature]
```

| Nœud | Propriétés | Clé unique |
|---|---|---|
| Petition | identifiant, titre, description, dates, nb_votes, decision_commission, url | identifiant |
| Commission | nom | nom |
| Statut | libelle | libelle |
| Legislature | periode | periode |

Les relations correspondent aux cardinalités du modèle SQL. Les informations manquantes ne produisent ni nœud fictif ni relation ; une propriété absente représente un compteur inconnu. Le script `import_graphe.py` crée les contraintes d'unicité et charge les données par lots dans une transaction. Il faut une base Neo4j dédiée au projet. Les quatre requêtes de `requetes.cypher` correspondent aux quatre requêtes SQL.


Le choix de Neo4j et de Cypher est un choix technique pour réaliser la base graphe demandée ; les supports transmis ne prescrivent pas de logiciel de graphe. Aucun lien thématique n’est inventé.
