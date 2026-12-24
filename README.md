# ProManager V0

## 1. Présentation du projet

ProManager est une application console développée
en Python dans le cadre du cours de programmation
avancée avec Python.

Elle permet de gérer les demandes internes d'une
entreprise.

Les demandes peuvent concerner :
- L'informatique
- La maintenance
- La logistique
- D'autres services

## 2. Technologies utilisées

- Python 3
- Visual Studio Code
- Environnement virtuel Python (.venv)

## 3. Structure du projet

- app.py : programme principal
- verification.py : tests automatiques
- README.md : documentation du projet
- .venv : environnement virtuel

## 4. Lancement de l'application

Ouvrir un terminal dans le dossier promanager.

Sous Windows :

```powershell
py app.py
```

Sous macOS :

```bash
python3 app.py
```

## 5. Fonctionnalités disponibles

L'application propose les fonctionnalités suivantes :

1. Ajouter une nouvelle demande.
2. Afficher toutes les demandes.
3. Rechercher une demande par identifiant.
4. Clôturer une demande.
5. Filtrer les demandes par priorité.
6. Quitter l'application.

Chaque demande possède :
- Un identifiant unique
- Un titre
- Une catégorie
- Une priorité
- Un statut

Les priorités autorisées sont :
- Basse
- Normale
- Haute

Le statut initial d'une demande est "Nouvelle".

## 6. Vérification du programme

Pour exécuter les tests automatiques :

Sous Windows :

```powershell
py verification.py
```

Résultat attendu :

Tous les contrôles réussissent.

## 7. Limites du stockage en mémoire

ProManager V0 utilise une liste Python pour
stocker les demandes.

Les données sont conservées uniquement pendant
l'exécution du programme.

Lorsque l'application est fermée :
- Les demandes enregistrées sont perdues.
- Les identifiants recommencent à 1.
- Les modifications des statuts disparaissent.

Cette version ne possède pas encore de système
de sauvegarde permanent.

## 8. Améliorations futures

Les prochaines versions pourront intégrer :

- Git pour le versionnement.
- La programmation orientée objet.
- Des classes Python.
- Une base de données.
- La sauvegarde permanente des demandes.

## 9. Conclusion

ProManager V0 constitue une première application
fonctionnelle de gestion des demandes internes.

Elle permet de mettre en pratique les fondamentaux
de la programmation Python.