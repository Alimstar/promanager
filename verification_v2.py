# ==========================================
# PROJET : ProManager V2
# TESTS AUTOMATIQUES SQLITE
# ==========================================

import sqlite3

from promanager.base import connexion, initialiser
from promanager.depot import Depot
from promanager.modeles import Utilisateur


def refuse(action):

    try:
        action()

    except ValueError:
        return

    raise AssertionError(
        "Une ValueError était attendue"
    )


# ==========================================
# 1. INITIALISER SQLITE
# ==========================================

initialiser()

depot = Depot()

demandeur = Utilisateur(
    100,
    "Utilisateur Test"
)

responsable = Utilisateur(
    101,
    "Responsable Test",
    "responsable"
)


# ==========================================
# 2. VERIFIER LES TABLES
# ==========================================

with connexion() as con:

    tables = {
        ligne[0]
        for ligne in con.execute(
            """
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            """
        )
    }

assert "utilisateurs" in tables
assert "demandes" in tables


# ==========================================
# 3. VERIFIER LES VALIDATIONS
# ==========================================

refuse(
    lambda: depot.creer(
        "abc",
        demandeur
    )
)

refuse(
    lambda: depot.creer(
        "Incident test",
        demandeur,
        "Urgente"
    )
)


# ==========================================
# 4. CREER UNE DEMANDE
# ==========================================

demande = depot.creer(
    "Incident réseau test",
    demandeur,
    "Haute"
)

identifiant = demande.id

assert demande.statut == "Nouvelle"


# ==========================================
# 5. VERIFIER LA RECHERCHE
# ==========================================

demande_retrouvee = depot.obtenir(
    identifiant
)

assert demande_retrouvee.id == identifiant

assert demande_retrouvee.titre == "Incident réseau test"


# ==========================================
# 6. VERIFIER L'AFFECTATION
# ==========================================

depot.affecter(
    identifiant,
    responsable
)

demande = depot.obtenir(
    identifiant
)

assert demande.statut == "En cours"

assert demande.responsable.nom == "Responsable Test"


# ==========================================
# 7. VERIFIER LA CLOTURE
# ==========================================

depot.cloturer(identifiant)

demande = depot.obtenir(identifiant)

assert demande.statut == "Clôturée"


# ==========================================
# 8. VERIFIER LES REFUS
# ==========================================

refuse(
    lambda: depot.cloturer(identifiant)
)

refuse(
    lambda: depot.affecter(
        identifiant,
        responsable
    )
)


# ==========================================
# 9. VERIFIER LA PERSISTANCE
# ==========================================

nouveau_depot = Depot()

demande_persistante = nouveau_depot.obtenir(
    identifiant
)

assert demande_persistante.statut == "Clôturée"

assert demande_persistante.responsable.nom == "Responsable Test"


# ==========================================
# RESULTAT FINAL
# ==========================================

print("Tous les contrôles V2 réussissent")