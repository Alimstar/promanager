# ==========================================
# PROJET : ProManager V2
# MODULE : depot.py
# Gestion de la persistance SQLite
# ==========================================

import sqlite3

from .base import connexion
from .modeles import Utilisateur, Demande


class Depot:
    """
    Gère les opérations de stockage des demandes
    et des utilisateurs dans SQLite.
    """

    # ======================================
    # 1. ENREGISTRER UN UTILISATEUR
    # ======================================

    def enregistrer_utilisateur(self, utilisateur):

        if not isinstance(utilisateur, Utilisateur):
            raise ValueError("Utilisateur invalide")

        with connexion() as con:

            con.execute(
                """
                INSERT OR IGNORE INTO utilisateurs
                (id, nom, role)
                VALUES (?, ?, ?)
                """,
                (
                    utilisateur.id,
                    utilisateur.nom,
                    utilisateur.role
                )
            )
    def utilisateur(self, identifiant):
        """Recherche un utilisateur dans SQLite."""

        with connexion() as con:
            con.row_factory = sqlite3.Row

            ligne = con.execute(
                """
                SELECT id, nom, role
                FROM utilisateurs
                WHERE id = ?
                """,
                (identifiant,)
            ).fetchone()

        if ligne is None:
            raise ValueError("Utilisateur introuvable")

        return Utilisateur(
            ligne["id"],
            ligne["nom"],
            ligne["role"]
        )

    # ======================================
    # 2. CREER UNE DEMANDE
    # ======================================

    def creer(self, titre, demandeur, priorite="Normale"):

        # Vérifier le demandeur
        if not isinstance(demandeur, Utilisateur):
            raise ValueError("Demandeur invalide")

        # Vérifier le titre
        if not isinstance(titre, str):
            raise ValueError("Titre invalide")

        titre = titre.strip()

        if len(titre) < 5:
            raise ValueError(
                "Le titre doit contenir au moins 5 caractères"
            )

        # Vérifier la priorité
        if not isinstance(priorite, str):
            raise ValueError("Priorité invalide")

        priorite = priorite.strip().capitalize()

        if priorite not in Demande.PRIORITES:
            raise ValueError(
                "Priorité attendue : Basse, Normale ou Haute"
            )

        # Enregistrer le demandeur
        self.enregistrer_utilisateur(demandeur)

        # Enregistrer la demande
        with connexion() as con:

            curseur = con.execute(
                """
                INSERT INTO demandes
                (titre, priorite, statut, demandeur_id)
                VALUES (?, ?, ?, ?)
                """,
                (
                    titre,
                    priorite,
                    "Nouvelle",
                    demandeur.id
                )
            )

            identifiant = curseur.lastrowid

        return self.obtenir(identifiant)

    # ======================================
    # 3. RECHERCHER UNE DEMANDE
    # ======================================

    def obtenir(self, identifiant):

        with connexion() as con:

            con.row_factory = sqlite3.Row

            ligne = con.execute(
                """
                SELECT *
                FROM demandes
                WHERE id = ?
                """,
                (identifiant,)
            ).fetchone()

            if ligne is None:
                raise ValueError("Demande introuvable")

            # Récupérer le demandeur
            demandeur_ligne = con.execute(
                """
                SELECT *
                FROM utilisateurs
                WHERE id = ?
                """,
                (ligne["demandeur_id"],)
            ).fetchone()

            if demandeur_ligne is None:
                raise ValueError("Demandeur introuvable")

            demandeur = Utilisateur(
                demandeur_ligne["id"],
                demandeur_ligne["nom"],
                demandeur_ligne["role"]
            )

            # Reconstruire la demande
            demande = Demande(
                ligne["id"],
                ligne["titre"],
                demandeur,
                ligne["priorite"]
            )

            demande._statut = ligne["statut"]

            # Récupérer le responsable
            if ligne["responsable_id"] is not None:

                responsable_ligne = con.execute(
                    """
                    SELECT *
                    FROM utilisateurs
                    WHERE id = ?
                    """,
                    (ligne["responsable_id"],)
                ).fetchone()

                if responsable_ligne is None:
                    raise ValueError(
                        "Responsable introuvable"
                    )

                demande._responsable = Utilisateur(
                    responsable_ligne["id"],
                    responsable_ligne["nom"],
                    responsable_ligne["role"]
                )

            return demande

    # ======================================
    # 4. LISTER LES DEMANDES
    # ======================================

    def lister(self):

        with connexion() as con:

            lignes = con.execute(
                """
                SELECT id
                FROM demandes
                ORDER BY id
                """
            ).fetchall()

            identifiants = [
                ligne[0]
                for ligne in lignes
            ]

        return tuple(
            self.obtenir(identifiant)
            for identifiant in identifiants
        )

    # ======================================
    # 5. FILTRER PAR PRIORITE
    # ======================================

    def filtrer(self, priorite):

        if not isinstance(priorite, str):
            raise ValueError("Priorité invalide")

        priorite = priorite.strip().capitalize()

        if priorite not in Demande.PRIORITES:
            raise ValueError("Priorité invalide")

        return tuple(
            demande
            for demande in self.lister()
            if demande.priorite == priorite
        )

    # ======================================
    # 6. AFFECTER UNE DEMANDE
    # ======================================

    def affecter(self, identifiant, responsable):

        if not isinstance(responsable, Utilisateur):
            raise ValueError("Responsable invalide")

        # Récupérer la demande
        demande = self.obtenir(identifiant)

        # Appliquer les règles métier
        demande.affecter(responsable)

        # Enregistrer le responsable
        self.enregistrer_utilisateur(responsable)

        # Mettre à jour SQLite
        with connexion() as con:

            con.execute(
                """
                UPDATE demandes
                SET statut = ?,
                    responsable_id = ?
                WHERE id = ?
                """,
                (
                    demande.statut,
                    responsable.id,
                    identifiant
                )
            )

        return demande

    # ======================================
    # 7. CLOTURER UNE DEMANDE
    # ======================================

    def cloturer(self, identifiant):

        # Récupérer la demande
        demande = self.obtenir(identifiant)

        # Vérifier les règles métier
        demande.cloturer()

        # Enregistrer le nouveau statut
        with connexion() as con:

            con.execute(
                """
                UPDATE demandes
                SET statut = ?
                WHERE id = ?
                """,
                (
                    demande.statut,
                    identifiant
                )
            )

        return demande