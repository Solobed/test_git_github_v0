"""
"Explique-moi" : une petite API qui explique n'importe quel sujet
à différents niveaux (enfant, lycéen, expert) grâce à Gemini.

Lancer en local :  uvicorn main:app --reload
Doc interactive :  http://localhost:8000/docs
"""

import os
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from google import genai
from pydantic import BaseModel, Field

# 1. Configuration : on lit la clé dans le fichier .env (en local)
#    ou dans les variables d'environnement (sur Render).
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-flash-latest")

client = genai.Client(api_key=GEMINI_API_KEY) if GEMINI_API_KEY else None

app = FastAPI(
    title="Explique-moi API",
    description="Explique n'importe quel sujet à trois niveaux grâce à Gemini.",
    version="1.0.0",
)


# 2. Les "modèles" de données : ce que l'API reçoit et ce qu'elle renvoie
class Demande(BaseModel):
    sujet: str = Field(..., min_length=2, max_length=200, examples=["les trous noirs"])
    niveau: Literal["enfant", "lycéen", "expert"] = "enfant"


class Reponse(BaseModel):
    sujet: str
    niveau: str
    explication: str


CONSIGNES = {
    "enfant": "Explique comme à un enfant de 8 ans, avec une image ou une comparaison simple.",
    "lycéen": "Explique comme à un lycéen, clairement, avec un exemple concret.",
    "expert": "Explique de façon technique et précise, comme à un spécialiste.",
}


# 3. Les routes (endpoints) de l'API
@app.get("/", include_in_schema=False)
def page_accueil():
    """Renvoie la petite page web qui utilise l'API."""
    return FileResponse("static/index.html")


@app.get("/health")
def health():
    """Route de santé : utile pour vérifier que le serveur tourne (Render l'utilise)."""
    return {"status": "ok", "gemini_configure": client is not None}


@app.post("/explique", response_model=Reponse)
def explique(demande: Demande):
    """Envoie le sujet à Gemini et renvoie l'explication."""
    if client is None:
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY n'est pas configurée.")

    prompt = (
        f"{CONSIGNES[demande.niveau]}\n"
        f"Réponds en français, en 5 phrases maximum.\n\n"
        f"Sujet : {demande.sujet}"
    )

    try:
        resultat = client.models.generate_content(model=GEMINI_MODEL, contents=prompt)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Erreur Gemini : {e}")

    return Reponse(sujet=demande.sujet, niveau=demande.niveau, explication=resultat.text or "")
