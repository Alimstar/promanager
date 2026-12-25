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
---

# ProManager V1 - Programmation orientée objet

## Présentation

ProManager V1 est une évolution de ProManager V0.

Cette version utilise la programmation orientée objet
pour organiser les demandes internes d'une entreprise.

Elle repose sur trois classes principales :

- Utilisateur
- Demande
- Gestionnaire

## Architecture du projet

### modeles.py

Contient les classes :

- Utilisateur : représente un collaborateur ou un responsable.
- Demande : représente une demande et ses règles métier.

### gestionnaire.py

Contient la classe Gestionnaire.

Elle permet de :

- Créer une demande.
- Rechercher une demande.
- Lister les demandes.
- Filtrer par priorité.
- Affecter une demande.
- Clôturer une demande.

### app_v1.py

Contient l'interface console de ProManager V1.

### verification_v1.py

Contient les tests automatiques des règles métier.

## Lancement de ProManager V1

Depuis le dossier du projet :

Sous Windows :

```powershell
py app_v1.py
```

Sous macOS :

```bash
python3 app_v1.py
```

## Fonctionnalités disponibles

Le menu de ProManager V1 permet de :

1. Créer une demande.
2. Afficher toutes les demandes.
3. Rechercher une demande par identifiant.
4. Affecter une demande à un responsable.
5. Clôturer une demande.
6. Quitter l'application.

Le filtrage par priorité est disponible dans
la classe Gestionnaire, mais n'est pas encore
accessible depuis le menu de la V1.

## Règles métier

- Un titre doit contenir au moins cinq caractères.
- Les priorités autorisées sont Basse, Normale et Haute.
- Une nouvelle demande possède le statut Nouvelle.
- Une demande affectée passe au statut En cours.
- Seule une demande En cours peut être clôturée.
- Une demande clôturée ne peut plus être affectée.
- Seul un utilisateur ayant le rôle responsable peut
  recevoir une affectation.

## Vérification des règles métier

Pour exécuter les tests :

```powershell
py verification_v1.py
```

Résultat attendu :

Tous les contrôles V1 réussissent

## Limites du stockage

ProManager V1 utilise uniquement un stockage en mémoire.

Les demandes sont conservées pendant l'exécution
de l'application.

Lorsque le programme est fermé :

- Les demandes disparaissent.
- Les identifiants recommencent à 1.
- Les affectations et les statuts sont perdus.

Aucune base de données n'est utilisée dans cette version.

## Évolutions futures

Les prochaines versions pourront intégrer :

- Une base de données SQLite.
- Une sauvegarde permanente.
- Une organisation en packages Python.
- Des tests automatisés avec pytest.
---

# ProManager V2 - Architecture modulaire et SQLite

## Présentation

ProManager V2 est une évolution de ProManager V1.

Cette version introduit :
- Une architecture organisée en package Python.
- Une base de données SQLite.
- La persistance des demandes.
- La séparation entre les modèles, la base de données,
  le dépôt et l'interface console.

## Architecture

Le package `promanager` contient :

- `__init__.py` : identification du package Python.
- `modeles.py` : classes Utilisateur et Demande.
- `base.py` : connexion et initialisation SQLite.
- `depot.py` : opérations de stockage.
- `console.py` : interface utilisateur.

Le fichier `verification_v2.py` contient les tests automatiques.

## Lancement de ProManager V2

Depuis la racine du projet :

```powershell
py -m promanager.console
```

## Fonctionnalités disponibles

1. Créer une demande.
2. Afficher toutes les demandes.
3. Rechercher une demande par identifiant.
4. Affecter une demande à un responsable.
5. Clôturer une demande.
6. Quitter l'application.

Le filtrage par priorité est disponible dans la classe
Depot, mais n'est pas encore accessible depuis le menu.

## Base de données SQLite

La base de données est enregistrée dans :

`promanager.db`

Elle contient deux tables principales :

- `utilisateurs`
- `demandes`

Les demandes sont conservées après la fermeture
et le redémarrage de l'application.

## Règles métier

- Un titre doit contenir au moins cinq caractères.
- Les priorités autorisées sont Basse, Normale et Haute.
- Une nouvelle demande possède le statut Nouvelle.
- Une demande affectée passe au statut En cours.
- Seule une demande En cours peut être clôturée.
- Une demande clôturée ne peut plus être affectée.
- Seul un responsable peut recevoir une affectation.

## Tests automatiques

Pour exécuter les tests :

```powershell
py verification_v2.py
```

Résultat attendu :

`Tous les contrôles V2 réussissent`

Attention : les tests utilisent actuellement la base
SQLite du projet et ajoutent des données de test.

## Limites actuelles

- Les utilisateurs de démonstration sont définis dans le code.
- Il n'existe pas encore d'interface graphique.
- La base SQLite est locale.
- Les tests ne sont pas encore isolés dans une base temporaire.

## Évolutions possibles

- Ajouter une interface graphique.
- Utiliser une base temporaire pour les tests.
- Ajouter une authentification.
- Améliorer la gestion des utilisateurs.
---

# ProManager V3 - API web FastAPI

## Présentation

ProManager V3 ajoute une API REST développée avec FastAPI.

Cette version réutilise les modèles métier et la base
SQLite de ProManager V2.

## Technologies

- Python 3
- FastAPI
- Pydantic
- Uvicorn
- SQLite
- HTML et JavaScript

## Installation

Depuis le dossier principal du projet :

```powershell
python -m pip install "fastapi>=0.115,<1" "pydantic>=2,<3" uvicorn
```

## Initialisation de SQLite

```powershell
python -c "from promanager.base import initialiser; initialiser()"
```

## Démarrage du serveur

```powershell
python -m uvicorn promanager.api:app --reload --host 127.0.0.1
```

## Accès à l'application

Interface web :

http://127.0.0.1:8000/

Documentation Swagger :

http://127.0.0.1:8000/docs

Vérification du serveur :

http://127.0.0.1:8000/sante

## Routes disponibles

- GET /sante
- GET /demandes
- GET /demandes/{numero}
- POST /demandes
- PUT /demandes/{numero}/responsable
- POST /demandes/{numero}/cloture

## Fonctionnalités

- Consultation des demandes.
- Création d'une demande.
- Affectation à un responsable.
- Clôture d'une demande.
- Validation des données avec Pydantic.
- Gestion des erreurs HTTP.
- Conservation des données dans SQLite.

## Interface web

Le fichier promanager/index.html permet d'afficher
les demandes depuis un navigateur.

Le bouton Actualiser recharge la liste depuis l'API.

## Limites

- Application exécutée localement.
- Absence d'authentification.
- Utilisation de données fictives.
- Interface HTML limitée à la consultation.
- Base SQLite locale non publiée sur GitHub.
## Tableau de validation HTTP - ProManager V3

| Test | Code HTTP | Résultat observé |
|---|---|---|
| GET /sante | 200 | Service opérationnel |
| GET /demandes | 200 | Liste des demandes affichée |
| GET /demandes/99999 | 404 | Demande introuvable |
| POST /demandes | 201 | Demande créée |
| PUT /demandes/5/responsable | 200 | Demande affectée à Moussa |
| POST /demandes/5/cloture | 200 | Demande clôturée |
| Deuxième clôture de la demande 5 | 409 | Clôture refusée |
| Affectation après clôture | 409 | Affectation refusée |
| GET /demandes/5 | 200 | Statut Clôturée conservé |
| GET / | 200 | Interface HTML accessible |

### Vérification de l'actualisation

Une sixième demande intitulée
"Problème de connexion WiFi" a été créée.

Après affectation à Moussa, son statut est passé
à "En cours".

Le bouton Actualiser a permis de constater
le changement sans duplication.

Capture disponible :
`exercices/capture_v3.png`