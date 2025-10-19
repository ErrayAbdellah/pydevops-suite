import os
from abc import ABC, abstractmethod

from pydevops.core.exceptions import MonitoringError
from pydevops.core.logger import setup_logger

log = setup_logger('server_manager', 'server_manager.log', 'DEBUG')

class Server(ABC):
    """
    Classe de base abstraite pour représenter un serveur.
    On ne peut pas créer un objet "Server" directement, mais on peut en hériter.
    """
    def __init__(self, name: str, ip: str, environment: str):
        if not ip:
            raise MonitoringError("L'adresse IP ne peut pas être vide.")
        
        self.name = name
        self.ip = ip
        self.environment = environment
        self._services = []  
        self.is_active = False
        log.info(f"Serveur '{self.name}' ({self.ip}) initialisé pour l'environnement '{self.environment}'.")

    def ping(self) -> bool:
        """
        Simule un ping pour vérifier si le serveur est accessible.
        """
        response = os.system(f"ping -c 1 {self.ip}") 
        
        if response == 0:
            self.is_active = True
            log.info(f"Ping réussi pour le serveur '{self.name}' ({self.ip}).")
            return True
        else:
            self.is_active = False
            log.warning(f"Ping échoué pour le serveur '{self.name}' ({self.ip}).")
            return False

    def add_service(self, service_name: str):
        """Ajoute un service à la liste des services du serveur."""
        if service_name not in self._services:
            self._services.append(service_name)
            log.info(f"Service '{service_name}' ajouté au serveur '{self.name}'.")

    @abstractmethod
    def deploy(self):
        """
        Méthode abstraite pour le déploiement.
        Chaque type de serveur DOIT implémenter sa propre logique de déploiement.
        """
        pass

    def __str__(self):
        """Représentation textuelle de l'objet."""
        status = "Actif" if self.is_active else "Inactif"
        return f"Server(name={self.name}, ip={self.ip}, status={status}, services={self._services})"


class WebServer(Server):
    """
    Classe spécialisée pour un serveur Web.
    Hérite de la classe Server.
    """
    def deploy(self):
        """
        Implémentation spécifique du déploiement pour un serveur Web.
        Ceci est un exemple de Polymorphisme.
        """
        log.info(f"Déploiement d'une application web sur le serveur '{self.name}'...")
        print(f"1. Pull des sources depuis Git sur {self.name}")
        print(f"2. Installation des dépendances (npm/pip) sur {self.name}")
        print(f"3. Redémarrage du service Nginx/Apache sur {self.name}")
        log.info(f"Déploiement web sur '{self.name}' terminé avec succès.")

class DatabaseServer(Server):
    """
    Classe spécialisée pour un serveur de base de données.
    Hérite de la classe Server.
    """
    def deploy(self):
        """
        Implémentation spécifique du déploiement pour un serveur de base de données.
        """
        log.info(f"Déploiement d'une base de données sur le serveur '{self.name}'...")
        print(f"1. Application des migrations de la base de données sur {self.name}")
        print(f"2. Sauvegarde (backup) de l'ancienne version sur {self.name}")
        print(f"3. Redémarrage du service PostgreSQL/MySQL sur {self.name}")
        log.info(f"Déploiement de la base de données sur '{self.name}' terminé.")