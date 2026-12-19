from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from Backend.init_db import (
    enregistrer_partie,
    init_db,
    lire_classement,
    lire_historique,
)

app = FastAPI(title="API Jeu de Plateforme")

# hyp: frontend servi localement via Live Server (5500) ou un serveur dev classique (3000 / 8080)
origins = [
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "http://127.0.0.1:3000",
    "http://localhost:3000",
    "http://127.0.0.1:8080",
    "http://localhost:8080",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class PartieCreate(BaseModel):
    pseudo: str = Field(..., min_length=1, max_length=50)
    score: int = Field(..., ge=0)
    duree_secondes: int = Field(..., ge=0)


@app.on_event("startup")
def on_startup() -> None:
    init_db()


@app.get("/")
def racine() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/parties", status_code=201)
def creer_partie(partie: PartieCreate) -> dict:
    try:
        partie_id = enregistrer_partie(
            pseudo=partie.pseudo,
            score=partie.score,
            duree_secondes=partie.duree_secondes,
        )
        return {"id": partie_id, "status": "enregistree"}
    except AssertionError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/classement")
def classement() -> list[dict]:
    return lire_classement()


@app.get("/historique")
def historique(limit: int = 20) -> list[dict]:
    if limit <= 0:
        raise HTTPException(status_code=400, detail="limit doit etre strictement positif")
    return lire_historique(limit=limit)