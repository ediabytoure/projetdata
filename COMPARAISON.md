# Comparaison SQL / graphe

| Critère | SQLite relationnel | Neo4j graphe |
|---|---|---|
| Structure | Tables, clés primaires et étrangères | Nœuds, relations, propriétés |
| Cohérence | Contraintes SQL et intégrité référentielle | Unicité des nœuds ; cardinalités contrôlées par l'import |
| Valeurs absentes | NULL | Propriété ou relation absente |
| Agrégations | GROUP BY, SUM, AVG | Agrégations Cypher |
| Pétitions d'une même commission | Auto-jointure sur id_commission | Chemin de longueur deux via Commission |
| Déploiement | Fichier local sans serveur | Serveur et pilote nécessaires |

## Comparaison concrète
Les requêtes Q1 à Q4 sont disponibles dans les deux langages. Q1 et Q3 utilisent des agrégations ou tris simples : le modèle SQL est bien adapté. Q4 exprime naturellement un parcours dans le graphe, tandis que SQL utilise une auto-jointure.

Sur 5 235 pétitions, rien ne permet d'affirmer que Neo4j sera plus rapide. Aucun benchmark comparatif n'a été exécuté. La vérification proposée est de comparer les effectifs, résultats Q1–Q4, puis éventuellement mesurer les temps sur la même machine et les mêmes données, après échauffement, en répétant chaque requête.

## Conclusion
SQLite constitue notre stockage principal pour les données structurées et les statistiques. Neo4j offre une représentation complémentaire pour l'exploration des relations. Il n'est pas nécessaire de remplacer SQL pour bénéficier du graphe.
