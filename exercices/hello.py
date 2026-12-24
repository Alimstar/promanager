

demande1 = { "id": 1001,  "titre": "Incident réseau","priorite": "Haute", "statut": "Nouvelle"} 
demande2 = { "id": 1002,  "titre": "Incident réseau","priorite": "Haute", "statut": "Nouvelle", "categorie": "Réseau"} 
def afficher_dictionnaire(**dictionnaire):
    for cle, val in dictionnaire.items():
        print(f"{cle}: {val}")

afficher_dictionnaire(**demande1)
afficher_dictionnaire(**demande2)