# Construction et alimentation des bases

## SQLite
Depuis le dossier du projet, avec Python 3 :
```bash
python3 import_sql.py
```
Le script lit `petitions.csv` (séparateur point-virgule), valide identifiants, URL, dates et compteurs, crée les tables, remplit les référentiels, puis insère les pétitions. Les données manquantes sont converties en NULL. La transaction empêche une importation partielle des données en cas d'erreur. Un nouvel import remplace l'instantané des pétitions sans dupliquer les entrées de référentiel ; d'anciens référentiels inutilisés peuvent subsister si le CSV change.

```bash
sqlite3 petitions.db < requetes.sql
```
Si le client sqlite3 n'est pas installé, Python suffit pour ouvrir la base.

## Neo4j
Dans une instance Neo4j 5 locale, vide et dédiée au projet, démarrer le serveur et définir le mot de passe de l'utilisateur neo4j. Installer le pilote :
```bash
python3 -m pip install neo4j
export NEO4J_PASSWORD='votre_mot_de_passe'
python3 import_graphe.py
```
URI par défaut : bolt://localhost:7687. Le script remplace les nœuds marqués DataPetitions (et leurs relations), donc ne pas l'utiliser sur une base partagée. Les requêtes Cypher peuvent être copiées dans Neo4j Browser.

## Vérification
SQLite : 5 235 lignes importées, aucune violation de clé étrangère. Neo4j : script fourni mais non exécuté sur un serveur dans l'environnement de préparation. Vérifier le nombre de nœuds Petition (5235), Commission (8), Statut (4), Legislature (2), puis comparer les requêtes des deux modèles.

## Complément : ACP et k-means
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 analyse.py
```
Les choix de variables et les résultats sont explicités dans ANALYSE.md. SQLite est fourni avec Python ; Neo4j est un choix de réalisation de la demande de base graphe, pas une technologie imposée par les supports.
