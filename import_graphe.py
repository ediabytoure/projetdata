"""Import dans une base Neo4j 5 dédiée. Les nœuds du projet sont marqués DataPetitions."""
import os
from neo4j import GraphDatabase
from import_sql import lire

CONTRAINTES = [f'CREATE CONSTRAINT {label.lower()}_unique IF NOT EXISTS FOR (n:{label}) REQUIRE n.{prop} IS UNIQUE' for label,prop in [('Petition','identifiant'),('Commission','nom'),('Statut','libelle'),('Legislature','periode')]]
REQUETE = '''UNWIND $rows AS r
CREATE (p:Petition:DataPetitions {identifiant:r.identifiant, titre:r.titre, description:r.description, date_publication:date(r.date_publication), nb_votes:r.nb_votes, date_limite_vote:date(r.date_limite_vote), decision_commission:r.decision_commission, url:r.url})
MERGE (s:Statut:DataPetitions {libelle:r.statut})
CREATE (p)-[:A_STATUT]->(s)
FOREACH (_ IN CASE WHEN r.commission IS NULL THEN [] ELSE [1] END |
 MERGE (c:Commission:DataPetitions {nom:r.commission}) CREATE (p)-[:EXAMINEE_PAR]->(c))
FOREACH (_ IN CASE WHEN r.legislature IS NULL THEN [] ELSE [1] END |
 MERGE (l:Legislature:DataPetitions {periode:r.legislature}) CREATE (p)-[:APPARTIENT_A]->(l))'''

def charger(tx, rows):
    tx.run('MATCH (n:DataPetitions) DETACH DELETE n').consume()
    for i in range(0,len(rows),500):
        tx.run(REQUETE, rows=rows[i:i+500]).consume()
    return tx.run('MATCH (p:Petition:DataPetitions) RETURN count(p) AS n').single()['n']

if __name__ == '__main__':
    rows = lire()
    with GraphDatabase.driver(os.getenv('NEO4J_URI','bolt://localhost:7687'), auth=(os.getenv('NEO4J_USER','neo4j'),os.environ['NEO4J_PASSWORD'])) as driver:
        with driver.session(database=os.getenv('NEO4J_DATABASE','neo4j')) as session:
            for q in CONTRAINTES:
                session.run(q).consume()
            n = session.execute_write(charger,rows)
            assert n == len(rows)
            print(f'{n} pétitions importées')
