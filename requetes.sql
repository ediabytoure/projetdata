-- Q1 : pétitions les plus soutenues
SELECT identifiant, titre, nb_votes FROM petition WHERE nb_votes IS NOT NULL ORDER BY nb_votes DESC LIMIT 10;
-- Q2 : activité et mobilisation par commission
SELECT c.nom, COUNT(*) AS effectif, COUNT(p.nb_votes) AS votes_connus, SUM(p.nb_votes) AS total_votes, AVG(p.nb_votes) AS moyenne_votes
FROM petition p LEFT JOIN commission c ON c.id=p.id_commission GROUP BY c.id,c.nom ORDER BY effectif DESC;
-- Q3 : répartition des statuts
SELECT s.libelle, COUNT(*) AS effectif FROM petition p JOIN statut s ON s.id=p.id_statut GROUP BY s.libelle ORDER BY effectif DESC;
-- Q4 : pétitions partageant la commission d'une pétition donnée (9)
SELECT q.identifiant,q.titre FROM petition p JOIN petition q ON p.id_commission=q.id_commission WHERE p.identifiant=9 AND q.identifiant<>p.identifiant ORDER BY q.identifiant LIMIT 10;
