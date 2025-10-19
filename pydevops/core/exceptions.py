class PyDevOpsError(Exception):
    """Classe de base pour les exceptions du projet."""
    pass

class ConfigurationError(PyDevOpsError):
    """Exception levée pour les erreurs de configuration."""
    pass

class MonitoringError(PyDevOpsError):
    """Exception levée pour les erreurs de monitoring."""
    pass

class DeploymentError(PyDevOpsError):
    """Exception levée pour les erreurs de déploiement."""
    pass