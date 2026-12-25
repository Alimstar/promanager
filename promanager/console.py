from .base import initialiser
from .depot import Depot
from .modeles import Utilisateur


def main():

    # Initialisation de la base SQLite
    initialiser()

    # Création du dépôt
    depot = Depot()

    # Utilisateurs de démonstration
    demandeur = Utilisateur(1, "Awa")

    responsable = Utilisateur(
        2,
        "Moussa",
        "responsable"
    )

    while True:

        print("\n=== ProManager V2 - SQLite ===")
        print("1. Créer une demande")
        print("2. Afficher les demandes")
        print("3. Rechercher une demande")
        print("4. Affecter une demande")
        print("5. Clôturer une demande")
        print("0. Quitter")

        choix = input("Votre choix : ").strip()

        try:

            if choix == "0":

                print("Fin de ProManager V2.")
                break

            elif choix == "1":

                titre = input("Titre : ")

                priorite = input(
                    "Priorité (Basse/Normale/Haute) : "
                )

                demande = depot.creer(
                    titre,
                    demandeur,
                    priorite
                )

                print("Demande créée :", demande)

            elif choix == "2":

                demandes = depot.lister()

                if not demandes:
                    print("Aucune demande enregistrée.")

                for demande in demandes:
                    print(demande)

            elif choix in ("3", "4", "5"):

                identifiant = int(
                    input("Identifiant : ").strip()
                )

                if choix == "3":

                    print(depot.obtenir(identifiant))

                elif choix == "4":

                    depot.affecter(
                        identifiant,
                        responsable
                    )

                    print("Affectation effectuée.")

                elif choix == "5":

                    depot.cloturer(identifiant)

                    print("Clôture effectuée.")

            else:

                print("Choix invalide.")

        except ValueError as erreur:

            print(f"Erreur : {erreur}")


if __name__ == "__main__":
    main()