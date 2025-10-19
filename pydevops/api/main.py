from fastapi import FastAPI, HTTPException
from . import endpoints

app = FastAPI(
    title="PyDevOps Suite API",
    description="Une API pour monitorer et gérer l'infrastructure DevOps.",
    version="1.0.0"
)

@app.get("/")
def read_root():
    """Endpoint de bienvenue."""
    return {"message": "Bienvenue sur l'API PyDevOps Suite"}

@app.get("/status", tags=["Monitoring"])
def get_status():
    """
    Endpoint pour récupérer les métriques système (CPU, Mémoire, Disque).
    """
    try:
        return endpoints.get_system_status()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/deploy", tags=["Deployment"])
def trigger_deployment():
    """
    Endpoint pour lancer un pipeline de déploiement.
    """
    result = endpoints.start_deployment()
    if result["status"] == "error":
        raise HTTPException(status_code=500, detail=result["message"])
    return result