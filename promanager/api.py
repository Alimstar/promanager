from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from pathlib import Path
from fastapi.responses import FileResponse
from .base import initialiser
from .depot import Depot

# Création de l'application FastAPI
app = FastAPI(
    title="ProManager",
    version="3.0"
)


# Route de vérification du serveur
@app.get("/sante")
def sante():

    return {
        "service": "ProManager",
        "ok": True
    }
# ==========================================
# SCHEMAS PYDANTIC
# ==========================================


class Creation(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    titre: str = Field(
        min_length=5,
        max_length=120
    )

    demandeur_id: int = Field(
        gt=0,
        strict=True
    )

    priorite: Literal[
        "Basse",
        "Normale",
        "Haute"
    ] = "Normale"


class Affectation(BaseModel):

    model_config = ConfigDict(
        extra="forbid"
    )

    responsable_id: int = Field(
        gt=0,
        strict=True
    )


class Lecture(BaseModel):

    id: int
    titre: str
    priorite: str
    statut: str
    demandeur: str
    responsable: str | None


# ==========================================
# CONVERSION D'UNE DEMANDE EN REPONSE API
# ==========================================

def vue(d):

    return Lecture(
        id=d.id,
        titre=d.titre,
        priorite=d.priorite,
        statut=d.statut,
        demandeur=d.demandeur.nom,
        responsable=(
            d.responsable.nom
            if d.responsable
            else None
        )
    )
# ==========================================
# GESTION DES ERREURS
# ==========================================

def erreur(exc):

    message = str(exc)

    if message in (
        "Demande introuvable",
        "Demandeur introuvable",
        "Responsable introuvable"
        "Utilisateur introuvable",
    ):
        return HTTPException(
            status_code=404,
            detail=message
        )

    return HTTPException(
        status_code=409,
        detail=message
    )
# ==========================================
# GET : AFFICHER TOUTES LES DEMANDES
# ==========================================

@app.get("/demandes")
def lister() -> list[Lecture]:

    initialiser()

    depot = Depot()

    demandes = depot.lister()

    return [
        vue(demande)
        for demande in demandes
    ]


# ==========================================
# GET : RECHERCHER UNE DEMANDE
# ==========================================

@app.get("/demandes/{numero}")
def consulter(numero: int) -> Lecture:

    initialiser()

    depot = Depot()

    try:

        demande = depot.obtenir(numero)

        return vue(demande)

    except ValueError as exc:

        raise erreur(exc) from exc
# ==========================================
# POST : CREER UNE DEMANDE
# ==========================================

@app.post("/demandes", status_code=201)
def creer(donnees: Creation) -> Lecture:

    initialiser()

    depot = Depot()

    try:
        # Rechercher le demandeur
        auteur = depot.utilisateur(
            donnees.demandeur_id
        )

        # Créer la demande dans SQLite
        demande = depot.creer(
            donnees.titre,
            auteur,
            donnees.priorite
        )

        # Retourner la demande créée
        return vue(demande)

    except ValueError as exc:
        raise erreur(exc) from exc
# ==========================================
# PUT : AFFECTER UNE DEMANDE
# ==========================================

@app.put("/demandes/{numero}/responsable")
def affecter(numero: int, corps: Affectation) -> Lecture:

    initialiser()

    depot = Depot()

    try:
        # Rechercher le responsable
        personne = depot.utilisateur(
            corps.responsable_id
        )

        # Affecter la demande
        depot.affecter(
            numero,
            personne
        )

        # Relire la demande depuis SQLite
        return vue(depot.obtenir(numero))

    except ValueError as exc:
        raise erreur(exc) from exc


# ==========================================
# POST : CLOTURER UNE DEMANDE
# ==========================================

@app.post("/demandes/{numero}/cloture")
def cloturer(numero: int) -> Lecture:

    initialiser()

    depot = Depot()

    try:
        # Clôturer la demande
        depot.cloturer(numero)

        # Relire la demande depuis SQLite
        return vue(depot.obtenir(numero))

    except ValueError as exc:
        raise erreur(exc) from exc
@app.get("/", include_in_schema=False)
def accueil():
    return FileResponse(
        Path(__file__).with_name("index.html")
    )