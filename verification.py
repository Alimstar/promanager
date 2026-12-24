# ==========================================
# VERIFICATION DU PROJET PROMANAGER
# ==========================================

from app import (
    trouver_demande,
    filtrer_par_priorite,
    cloturer_demande,
    normaliser_priorite
)


# Données utilisées pour les tests
donnees = [

    {
        "id": 1,
        "titre": "Réseau",
        "priorite": "Haute",
        "statut": "Nouvelle"
    },

    {
        "id": 2,
        "titre": "Ampoule",
        "priorite": "Normale",
        "statut": "Nouvelle"
    }

]


# ==========================================
# TEST 1 : RECHERCHE
# ==========================================

assert trouver_demande(donnees, 99) is None

assert trouver_demande(donnees, 1) is not None


# ==========================================
# TEST 2 : FILTRAGE
# ==========================================

assert len(
    filtrer_par_priorite(donnees, "Haute")
) == 1


# ==========================================
# TEST 3 : CLOTURE
# ==========================================

assert cloturer_demande(donnees, 1) is True

assert donnees[0]["statut"] == "Clôturée"

assert cloturer_demande(donnees, 1) is False

assert cloturer_demande(donnees, 99) is False


# ==========================================
# TEST 4 : CONSERVATION DES DONNEES
# ==========================================

assert len(donnees) == 2


# ==========================================
# TEST 5 : VALIDATION DES PRIORITES
# ==========================================

assert normaliser_priorite("haute") == "Haute"

assert normaliser_priorite(" Normale ") == "Normale"

assert normaliser_priorite("BASSE") == "Basse"

try:

    normaliser_priorite("urgente")

except ValueError:

    pass

else:

    raise AssertionError(
        "Une priorité invalide doit être refusée."
    )


# ==========================================
# RESULTAT FINAL
# ==========================================

print("Tous les contrôles réussissent.")