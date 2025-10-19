from pydevops.monitoring import system_monitor
from pydevops.deployment import pipeline

def get_system_status():
    """
    Récupère les métriques système et les retourne.
    """
    return {
        "cpu_usage_percent": system_monitor.get_cpu_usage(),
        "memory_info": system_monitor.get_memory_info(),
        "disk_usage_percent": system_monitor.get_disk_usage()['percent']
    }

def start_deployment():
    """
    Lance le pipeline de déploiement.
    """
    try:
        pipeline.deploy_application()
        return {"status": "success", "message": "Déploiement démarré. Vérifiez les logs pour le statut."}
    except Exception as e:
        return {"status": "error", "message": str(e)}