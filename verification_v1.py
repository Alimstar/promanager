from modeles import Utilisateur
from gestionnaire import Gestionnaire


def refuse(action):

    try:
        action()

    except ValueError:
        return

    raise AssertionError("Une ValueError était attendue")


g = Gestionnaire()

a = Utilisateur(1, "Awa")

r = Utilisateur(2, "Moussa", "responsable")


# Création d'une première demande
d = g.creer("Incident réseau", a, "Haute")

assert d.id == 1 and d.statut == "Nouvelle"


# Refuser un titre vide
refuse(lambda: g.creer("", a))


# Vérifier que l'identifiant n'est pas consommé
e = g.creer("Ampoule défectueuse", a)

assert e.id == 2


# Refuser une recherche inexistante
refuse(lambda: g.obtenir(99))


# Refuser l'affectation à un collaborateur
refuse(lambda: g.affecter(1, a))


# Refuser la clôture d'une demande nouvelle
refuse(lambda: g.cloturer(1))


# Affecter la demande à un responsable
g.affecter(1, r)

assert d.responsable is r and d.statut == "En cours"


# Clôturer la demande
g.cloturer(1)

assert d.statut == "Clôturée"


# Refuser une deuxième clôture
refuse(lambda: g.cloturer(1))


# Refuser l'affectation d'une demande clôturée
refuse(lambda: g.affecter(1, r))


# Refuser une priorité invalide
refuse(lambda: setattr(d, "priorite", "Urgente"))


# Vérifier le filtrage
assert len(g.filtrer("Haute")) == 1


# Vérifier qu'un nouveau gestionnaire est vide
assert len(Gestionnaire().lister()) == 0


print("Tous les contrôles V1 réussissent")