from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import spotify
from app.routers import deezer_chart

app = FastAPI(
    title="OpenSound Analytics API",
    description="API pour analyser des données musicales",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Liste des routers de traitement ajoutés
app.include_router(spotify.router)
app.include_router(deezer_chart.router)

@app.get("/")
def read_root():
    """Page d'accueil de l'API OpenSound"""
    return {
        "message": "Bienvenue sur OpenSound Analytics",
        "version": "1.0.0"
    }

@app.get("/health")
def health_check():
    """Endpoint de vérification de l'état de l'application"""
    return {"status": "healthy"}
