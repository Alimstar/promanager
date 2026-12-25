import sqlite3
from pathlib import Path


# Chemin de la base de données
CHEMIN_BD = Path(__file__).resolve().parent.parent / "promanager.db"


def connexion():
    """Ouvre une connexion à la base SQLite."""

    con = sqlite3.connect(CHEMIN_BD)
    con.execute("PRAGMA foreign_keys = ON")

    return con


def initialiser():
    """Crée les tables si elles n'existent pas."""

    with connexion() as con:

        con.execute("""
            CREATE TABLE IF NOT EXISTS utilisateurs (
                id INTEGER PRIMARY KEY,
                nom TEXT NOT NULL,
                role TEXT NOT NULL
            )
        """)

        con.execute("""
            CREATE TABLE IF NOT EXISTS demandes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titre TEXT NOT NULL,
                priorite TEXT NOT NULL,
                statut TEXT NOT NULL,
                demandeur_id INTEGER NOT NULL,
                responsable_id INTEGER,
                FOREIGN KEY (demandeur_id)
                    REFERENCES utilisateurs(id),
                FOREIGN KEY (responsable_id)
                    REFERENCES utilisateurs(id)
            )
        """)