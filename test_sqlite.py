import sqlite3

print(sqlite3.sqlite_version)

from pathlib import Path
import sqlite3

# hyp: le script est place dans backend/ et la base dans backend/database/jeu_plateforme.db
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "jeu_plateforme.db"


def get_connection() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db() -> None:
    schema_sql = """
    CREATE TABLE IF NOT EXISTS joueurs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        pseudo TEXT NOT NULL UNIQUE,
        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
    );

    CREATE TABLE IF NOT EXISTS parties (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        joueur_id INTEGER NOT NULL,
        score INTEGER NOT NULL CHECK (score >= 0),
        duree_secondes INTEGER NOT NULL CHECK (duree_secondes >= 0),
        jouee_le TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (joueur_id) REFERENCES joueurs(id) ON DELETE CASCADE
    );

    CREATE VIEW IF NOT EXISTS classement_joueurs AS
    SELECT
        j.id AS joueur_id,
        j.pseudo,
        MAX(p.score) AS meilleur_score
        COUNT(p.id) AS nombre_parties,
        MIN(p.duree_secondes) AS meilleure_duree_secondes,
        MAX(p.jouee_le) AS derniere_partie
    FROM joueurs j
    LEFT JOIN parties p ON p.joueur_id = j.id
    GROUP BY j.id, j.pseudo
    ORDER BY meilleur_score DESC, meilleure_duree_secondes ASC;
    """
    with get_connection() as conn:
        conn.executescript(schema_sql)
        conn.commit()


def get_or_create_joueur(conn: sqlite3.Connection, pseudo: str) -> int:
    pseudo_clean = pseudo.strip()
    assert len(pseudo_clean) > 0, "Le pseudo ne peut pas etre vide"

    conn.execute(
        "INSERT OR IGNORE INTO joueurs (pseudo) VALUES (?);",
        (pseudo_clean,),
    )
    row = conn.execute(
        "SELECT id FROM joueurs WHERE pseudo = ?;",
        (pseudo_clean,),
    ).fetchone()
    assert row is not None
    return int(row["id"])


def enregistrer_partie(pseudo: str, score: int, duree_secondes: int) -> int:
    assert score >= 0, "Le score doit etre positif ou nul"
    assert duree_secondes >= 0, "La duree doit etre positive ou nulle"

    with get_connection() as conn:
        joueur_id = get_or_create_joueur(conn, pseudo)
        cursor = conn.execute(
            """
            INSERT INTO parties (joueur_id, score, duree_secondes)
            VALUES (?, ?, ?);
            """,
            (joueur_id, score, duree_secondes),
        )
        conn.commit()
        assert cursor.lastrowid is not None
        return int(cursor.lastrowid)


def lire_classement() -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM classement_joueurs;").fetchall()
        return [dict(r) for r in rows]


def lire_historique(limit: int = 20) -> list[dict]:
    assert limit > 0
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT
                p.id,
                j.pseudo,
                p.score,
                p.duree_secondes,
                p.jouee_le
            FROM parties p
            JOIN joueurs j ON j.id = p.joueur_id
            ORDER BY p.id DESC
            LIMIT ?;
            """,
            (limit,),
        ).fetchall()
        return [dict(r) for r in rows]


if __name__ == "__main__":
    init_db()
    enregistrer_partie("Mohammed", 1500, 38)
    enregistrer_partie("Mohammed", 1100, 46)
    enregistrer_partie("Alice", 1800, 32)
    print("Classement :", lire_classement())
    print("Historique :", lire_historique())