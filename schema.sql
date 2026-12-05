PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS commission (id INTEGER PRIMARY KEY, nom TEXT NOT NULL UNIQUE);
CREATE TABLE IF NOT EXISTS statut (id INTEGER PRIMARY KEY, libelle TEXT NOT NULL UNIQUE);
CREATE TABLE IF NOT EXISTS legislature (id INTEGER PRIMARY KEY, periode TEXT NOT NULL UNIQUE);
CREATE TABLE IF NOT EXISTS petition (
 identifiant INTEGER PRIMARY KEY, titre TEXT NOT NULL, description TEXT NOT NULL,
 date_publication TEXT NOT NULL, nb_votes INTEGER CHECK(nb_votes >= 0),
 date_limite_vote TEXT, id_commission INTEGER REFERENCES commission(id),
 id_statut INTEGER NOT NULL REFERENCES statut(id), id_legislature INTEGER REFERENCES legislature(id),
 decision_commission TEXT, url TEXT NOT NULL UNIQUE,
 CHECK(date_limite_vote IS NULL OR date_limite_vote >= date_publication)
);
CREATE INDEX IF NOT EXISTS idx_commission ON petition(id_commission);
CREATE INDEX IF NOT EXISTS idx_statut ON petition(id_statut);
