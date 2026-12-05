# Modèle relationnel (SQLite)

## Choix de conception
Nous retenons quatre relations : PETITION, COMMISSION, STATUT et LEGISLATURE. Le CSV fournit une seule description par pétition, sans attributs distincts sujet, arguments ou objectifs. Elle appartient donc directement à PETITION. La décision est également conservée comme texte associé à la pétition ; aucun identifiant de décision ou événement de réunion fiable n'est fourni. Des décisions textuellement identiques ne prouvent pas qu'il s'agit d'une même entité métier.

Les commissions (8 noms), statuts (4 libellés) et législatures (2 périodes renseignées) sont des référentiels réutilisables. Ils sont matérialisés par des tables, et les identifiants internes sont reliés par de véritables clés étrangères. Une commission ou législature inconnue est représentée par NULL.

```mermaid
erDiagram
 COMMISSION o|--o{ PETITION : examine
 STATUT ||--o{ PETITION : caracterise
 LEGISLATURE o|--o{ PETITION : rattache
 PETITION {
  int identifiant PK
  text titre
  text description
  date date_publication
  int nb_votes
  date date_limite_vote
  int id_commission FK
  int id_statut FK
  int id_legislature FK
  text decision_commission
  text url UK
 }
 COMMISSION { 
  int id PK
  text nom UK
 }
 STATUT {
  int id PK
  text libelle UK
 }
 LEGISLATURE {
  int id PK
  text periode UK
 }
```

Une pétition possède exactement un statut, au plus une commission et au plus une législature d'après la structure du CSV. Chaque élément d'un référentiel peut être associé à plusieurs pétitions.

## Dépendances fonctionnelles et troisième forme normale
- PETITION : identifiant → tous les autres attributs ; URL → tous les autres attributs (clé candidate unique et non nulle).
- COMMISSION : id → nom et nom → id.
- STATUT : id → libelle et libelle → id.
- LEGISLATURE : id → periode et periode → id.

1NF : les champs contiennent une valeur par cellule ; le texte de description est une valeur indivisible pour notre modèle, et non une liste de sujets structurés.

2NF : les clés candidates sont simples, donc aucune dépendance partielle à une partie d'une clé composée n'est possible.

3NF : sous les dépendances métier retenues, aucun attribut non-clé ne détermine un autre attribut non-clé. En particulier, nous ne stockons pas le nom de commission avec son identifiant dans PETITION : la dépendance transitive identifiant → id_commission → nom est éliminée. Même principe pour statut et législature. Les dates ne permettent pas de déduire une législature de manière fiable à partir de ce fichier incomplet. Les répétitions textuelles ponctuelles ne constituent pas une dépendance fonctionnelle métier. Le modèle respecte donc la 3NF sous ces hypothèses.

## Implémentation
Voir [schema.sql](schema.sql) pour les CREATE TABLE, clés, contraintes et index ; [import_sql.py](import_sql.py) pour l'alimentation ; [requetes.sql](requetes.sql) pour les interrogations. Les dates ISO sont stockées en TEXT dans SQLite et validées par Python. Les votes sont des entiers non négatifs ou NULL. L'URL est unique. Une contrainte vérifie que la date limite ne précède pas la publication.
