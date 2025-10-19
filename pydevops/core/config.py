import os
import json
from pathlib import Path
from .exceptions import ConfigurationError

def load_config(environment: str = 'development') -> dict:
    """
    Charge la configuration pour un environnement donné.

    Args:
        environment (str): L'environnement cible (development, staging, production).

    Returns:
        dict: Le dictionnaire de configuration.

    Raises:
        ConfigurationError: Si le fichier de configuration est introuvable ou invalide.
    """
    config_file = Path(f"config/{environment}.json")

    if not config_file.is_file():
        raise ConfigurationError(f"Le fichier de configuration '{config_file}' est introuvable.")

    try:
        with open(config_file, 'r') as f:
            config = json.load(f)
    except json.JSONDecodeError:
        raise ConfigurationError(f"Le fichier de configuration '{config_file}' est mal formé (JSON invalide).")

    for key, value in config.items():
        env_var = os.getenv(key.upper())
        if env_var:
            config[key] = env_var
            
    return config