// Q1
MATCH (p:Petition) WHERE p.nb_votes IS NOT NULL RETURN p.identifiant,p.titre,p.nb_votes ORDER BY p.nb_votes DESC LIMIT 10;
// Q2
MATCH (p:Petition) OPTIONAL MATCH (p)-[:EXAMINEE_PAR]->(c:Commission) RETURN c.nom,count(*) AS effectif,count(p.nb_votes) AS votes_connus,sum(p.nb_votes) AS total_votes,avg(p.nb_votes) AS moyenne_votes ORDER BY effectif DESC;
// Q3
MATCH (p:Petition)-[:A_STATUT]->(s:Statut) RETURN s.libelle,count(*) AS effectif ORDER BY effectif DESC;
// Q4
MATCH (p:Petition {identifiant:9})-[:EXAMINEE_PAR]->(c)<-[:EXAMINEE_PAR]-(q:Petition) WHERE q.identifiant<>p.identifiant RETURN q.identifiant,q.titre ORDER BY q.identifiant LIMIT 10;
