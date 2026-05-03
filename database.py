import sqlite3
from config import Config

def get_db():
    conn = sqlite3.connect(Config.DATABASE)
    conn.row_factory = sqlite3.Row  # accès par nom de colonne
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()

    # Table joueurs
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS joueurs (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            prenom      TEXT NOT NULL,
            nom         TEXT NOT NULL,
            telephone   TEXT NOT NULL UNIQUE,
            date_inscription DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Table tournois
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tournois (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            nom             TEXT NOT NULL,
            jeu             TEXT NOT NULL,
            plateforme      TEXT NOT NULL,
            mise            INTEGER NOT NULL,
            prize_pool      INTEGER NOT NULL,
            max_joueurs     INTEGER NOT NULL,
            date_tournoi    TEXT NOT NULL,
            heure           TEXT NOT NULL,
            statut          TEXT DEFAULT 'ouvert'
        )
    ''')

    # Table inscriptions (jointure joueur <-> tournoi)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS inscriptions (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            joueur_id   INTEGER NOT NULL,
            tournoi_id  INTEGER NOT NULL,
            date_inscription DATETIME DEFAULT CURRENT_TIMESTAMP,
            statut_paiement  TEXT DEFAULT 'en_attente',
            FOREIGN KEY (joueur_id) REFERENCES joueurs(id),
            FOREIGN KEY (tournoi_id) REFERENCES tournois(id),
            UNIQUE(joueur_id, tournoi_id)
        )
    ''')

    # Données de départ : 6 tournois
    cursor.execute("SELECT COUNT(*) FROM tournois")
    if cursor.fetchone()[0] == 0:
        tournois_demo = [
            ('FC 26 Champion Cup',      'FC 26',        'PS5',          1000, 10000, 16, 'Sam 07 Jan', '15h00', 'ouvert'),
            ('eFootball Mobile League', 'eFootball',    'Mobile',        500,  5000, 32, 'Dim 08 Jan', '14h00', 'ouvert'),
            ('Call of Duty Warfare',    'COD Mobile',   'Mobile',       1500, 15000, 16, 'Sam 14 Jan', '16h00', 'bientot'),
            ('Fortnite Battle Arena',   'Fortnite',     'Mobile',        800,  8000, 20, 'Jeu 12 Jan', '20h00', 'ouvert'),
            ('eFootball Classic Cup',   'eFootball',    'PS4/PS5/PC',   1200, 12000, 16, 'Ven 10 Jan', '19h00', 'ouvert'),
            ('Xbox Elite Tournament',   'eFootball',    'Xbox',         2000, 20000, 16, 'Sam 21 Jan', '15h00', 'bientot'),
        ]
        cursor.executemany('''
            INSERT INTO tournois (nom, jeu, plateforme, mise, prize_pool, max_joueurs, date_tournoi, heure, statut)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', tournois_demo)

    conn.commit()
    conn.close()
    print("✅ Base de données initialisée")