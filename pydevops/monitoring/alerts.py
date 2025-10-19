import json
from datetime import datetime
from pathlib import Path

from pydevops.core.exceptions import MonitoringError

def save_alert(message: str, level: str, file_path: str = "alerts.json"):
    """
    Sauvegarde une alerte dans un fichier JSON.

    Args:
        message (str): Le message de l'alerte.
        level (str): Le niveau de l'alerte (e.g., 'WARNING', 'CRITICAL').
        file_path (str): Le chemin vers le fichier de sauvegarde des alertes.
    
    Raises:
        MonitoringError: Si une erreur se produit lors de l'écriture du fichier.
    """
    alert = {
        "timestamp": datetime.now().isoformat(),
        "level": level,
        "message": message
    }

    try:
        if Path(file_path).exists():
            with open(file_path, 'r') as f:
                alerts = json.load(f)
        else:
            alerts = []
        
        alerts.append(alert)

        with open(file_path, 'w') as f:
            json.dump(alerts, f, indent=4)
            
    except (IOError, json.JSONDecodeError) as e:
        raise MonitoringError(f"Impossible de sauvegarder l'alerte: {e}")


def load_alerts(file_path: str = "alerts.json") -> list:
    """
    Charge les alertes depuis un fichier JSON.

    Args:
        file_path (str): Le chemin vers le fichier d'alertes.

    Returns:
        list: Une liste des alertes.
    
    Raises:
        MonitoringError: Si le fichier est introuvable ou illisible.
    """
    try:
        if not Path(file_path).exists():
            return []

        with open(file_path, 'r') as f:
            return json.load(f)
            
    except (IOError, json.JSONDecodeError) as e:
        raise MonitoringError(f"Impossible de charger les alertes: {e}")