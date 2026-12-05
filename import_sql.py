"""Import transactionnel du CSV vers SQLite, sans dépendance externe."""
import csv
import sqlite3
from datetime import date
from pathlib import Path
from decimal import Decimal

BASE = Path(__file__).resolve().parent

def lire():
    with (BASE / 'petitions.csv').open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f, delimiter=';'))
    ids, urls = set(), set()
    for r in rows:
        for k, v in r.items():
            r[k] = v.strip() or None
        r['identifiant'] = int(r['identifiant'])
        if r['identifiant'] in ids or r['url'] in urls:
            raise ValueError('Identifiant ou URL en double')
        ids.add(r['identifiant']); urls.add(r['url'])
        for k in ('date_publication', 'date_limite_vote'):
            if r[k] is not None:
                r[k] = date.fromisoformat(r[k]).isoformat()
        if r['nb_votes'] is not None:
            n = Decimal(r['nb_votes'])
            if n < 0 or n != int(n):
                raise ValueError('Nombre de votes invalide')
            r['nb_votes'] = int(n)
    return rows

def importer():
    rows = lire()
    with sqlite3.connect(BASE / 'petitions.db') as db:
        db.executescript((BASE / 'schema.sql').read_text())
        refs = {}
        for table, champ, col in [('commission','nom','commission'), ('statut','libelle','statut'), ('legislature','periode','legislature')]:
            db.executemany(f'INSERT OR IGNORE INTO {table} ({champ}) VALUES (?)', [(v,) for v in sorted({r[col] for r in rows if r[col] is not None})])
            refs[col] = dict(db.execute(f'SELECT {champ}, id FROM {table}'))
        # Remplacement du contenu par le snapshot courant, dans une transaction.
        db.execute('DELETE FROM petition')
        db.executemany('INSERT INTO petition VALUES (?,?,?,?,?,?,?,?,?,?,?)', [(r['identifiant'],r['titre'],r['description'],r['date_publication'],r['nb_votes'],r['date_limite_vote'],refs['commission'].get(r['commission']),refs['statut'].get(r['statut']),refs['legislature'].get(r['legislature']),r['decision_commission'],r['url']) for r in rows])
        assert db.execute('SELECT COUNT(*) FROM petition').fetchone()[0] == len(rows)
        assert not db.execute('PRAGMA foreign_key_check').fetchall()
        print(f'{len(rows)} petitions importées ; intégrité référentielle vérifiée.')

if __name__ == '__main__':
    importer()
