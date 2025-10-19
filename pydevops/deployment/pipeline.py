import subprocess
import sys
from pydevops.core.logger import setup_logger

log = setup_logger('deployment_pipeline', 'deployment.log', 'INFO')

def run_command(command: list[str]) -> bool:
    """Exécute une commande système et logge la sortie."""
    try:
        log.info(f"Exécution de la commande: {' '.join(command)}")
        result = subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        log.info(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        log.error(f"La commande a échoué avec le code {e.returncode}.")
        log.error(e.stdout)
        return False
    except FileNotFoundError:
        log.error(f"Erreur: La commande '{command[0]}' est introuvable. Assurez-vous qu'elle est installée.")
        return False

def deploy_application():
    """
    Simule un pipeline de déploiement complet.
    """
    print("--- Démarrage du pipeline de déploiement ---")
    log.info("--- Démarrage du pipeline de déploiement ---")

    if not run_command(["git", "pull"]):
        log.error("Échec de la mise à jour du code. Annulation du déploiement.")
        print("Pipeline échoué à l'étape 'git pull'.")
        print("Simulation de rollback...")
        log.warning("Simulation de rollback...")
        return
        
    pip_executable = sys.executable.replace("python", "pip") 
    if not run_command([pip_executable, "install", "-r", "requirements.txt"]):
        log.error("Échec de l'installation des dépendances. Annulation du déploiement.")
        print("Pipeline échoué à l'étape 'pip install'.")
        return

    print("--- Déploiement terminé avec succès! ---")
    log.info("--- Déploiement terminé avec succès! ---")