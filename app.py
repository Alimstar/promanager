# ==========================================
# PROJET : ProManager V0
# Gestion des demandes internes
# ==========================================


# Liste contenant les demandes
demandes = []

# Identifiant de la prochaine demande
prochain_id = 1


# ==========================================
# 1. NORMALISER UNE PRIORITE
# ==========================================

def normaliser_priorite(valeur):

    priorite = valeur.strip().capitalize()

    if priorite not in ("Basse", "Normale", "Haute"):
        raise ValueError(
            "Priorité attendue : Basse, Normale ou Haute"
        )

    return priorite


# ==========================================
# 2. RECHERCHER UNE DEMANDE
# ==========================================

def trouver_demande(demandes, identifiant):

    """Renvoie la demande trouvée, sinon None."""

    for demande in demandes:

        if demande["id"] == identifiant:
            return demande

    return None


# ==========================================
# 3. FILTRER PAR PRIORITE
# ==========================================

def filtrer_par_priorite(demandes, priorite):

    return [
        d for d in demandes
        if d["priorite"] == priorite
    ]


# ==========================================
# 4. CLOTURER UNE DEMANDE
# ==========================================

def cloturer_demande(demandes, identifiant):

    demande = trouver_demande(demandes, identifiant)

    if demande is None or demande["statut"] == "Clôturée":
        return False

    demande["statut"] = "Clôturée"

    return True


# ==========================================
# 5. LIRE UN IDENTIFIANT
# ==========================================

def lire_identifiant():

    while True:

        try:

            identifiant = int(
                input("Identifiant : ").strip()
            )

            if identifiant <= 0:

                print("L'identifiant doit être positif.")
                continue

            return identifiant

        except ValueError:

            print("Saisissez un entier, par exemple 1.")


# ==========================================
# 6. AJOUTER UNE DEMANDE
# ==========================================

def ajouter_demande():

    global prochain_id

    titre = input("Titre de la demande : ").strip()

    if not titre:

        print("Erreur : le titre est obligatoire.")
        return

    categorie = input(
        "Catégorie (Informatique/Maintenance/Logistique) : "
    ).strip()

    try:

        priorite = normaliser_priorite(
            input("Priorité : ")
        )

    except ValueError as erreur:

        print(erreur)
        return

    demande = {

        "id": prochain_id,
        "titre": titre,
        "categorie": categorie or "Autre",
        "priorite": priorite,
        "statut": "Nouvelle"

    }

    demandes.append(demande)

    print(
        f"Demande #{prochain_id} créée avec succès."
    )

    prochain_id += 1


# ==========================================
# 7. AFFICHER LES DEMANDES
# ==========================================

def afficher_demandes():

    if not demandes:

        print("Aucune demande enregistrée.")
        return

    for demande in demandes:

        print(
            f'#{demande["id"]} | '
            f'{demande["titre"]} | '
            f'{demande["categorie"]} | '
            f'{demande["priorite"]} | '
            f'{demande["statut"]}'
        )


# ==========================================
# 8. RECHERCHER PAR IDENTIFIANT
# ==========================================

def rechercher_demande():

    identifiant = lire_identifiant()

    demande = trouver_demande(
        demandes,
        identifiant
    )

    if demande is None:

        print("Demande introuvable.")

    else:

        print(demande)


# ==========================================
# 9. AFFICHER LES DEMANDES PAR PRIORITE
# ==========================================

def afficher_par_priorite():

    try:

        priorite = normaliser_priorite(
            input("Priorité à rechercher : ")
        )

    except ValueError as erreur:

        print(erreur)
        return

    resultat = filtrer_par_priorite(
        demandes,
        priorite
    )

    if not resultat:

        print("Aucune demande trouvée.")
        return

    for demande in resultat:

        print(
            f'#{demande["id"]} | '
            f'{demande["titre"]} | '
            f'{demande["priorite"]} | '
            f'{demande["statut"]}'
        )


# ==========================================
# 10. MENU PRINCIPAL
# ==========================================

def menu():

    while True:

        print("\n=== ProManager V0 avec suivi Git ===")

        print("1. Ajouter une demande")
        print("2. Afficher les demandes")
        print("3. Rechercher par identifiant")
        print("4. Clôturer une demande")
        print("5. Filtrer par priorité")
        print("0. Quitter")

        choix = input("Votre choix : ").strip()

        if choix == "1":

            ajouter_demande()

        elif choix == "2":

            afficher_demandes()

        elif choix == "3":

            rechercher_demande()

        elif choix == "4":

            identifiant = lire_identifiant()

            if cloturer_demande(demandes, identifiant):

                print("Demande clôturée.")

            else:

                print(
                    "Demande absente ou déjà clôturée."
                )

        elif choix == "5":

            afficher_par_priorite()

        elif choix == "0":

            print("Fin de ProManager. À bientôt !")
            break

        else:

            print("Choix invalide. Recommencez.")


# ==========================================
# POINT D'ENTREE DU PROGRAMME
# ==========================================

if __name__ == "__main__":

    menu()