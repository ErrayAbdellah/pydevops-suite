import subprocess
import sys
import os
from pathlib import Path


PROJECT_ROOT = Path(__file__).parent.parent

def run_command(command: list[str], cwd: str = '.'):
    """Exécute une commande système."""
    print(f"--- Exécution: {' '.join(command)} ---")
    try:
        subprocess.run(command, check=True, cwd=cwd)
    except subprocess.CalledProcessError as e:
        print(f"ERREUR: La commande a échoué avec le code {e.returncode}")
        sys.exit(1) 
    except FileNotFoundError:
        print(f"ERREUR: La commande '{command[0]}' est introuvable.")
        sys.exit(1)

def main():
    """Fonction principale pour configurer l'environnement."""
    print("=== Configuration de l'environnement de développement pour PyDevOps Suite ===")
    
    venv_path = PROJECT_ROOT / "venv"
    
    if not venv_path.exists():
        print(f"Création de l'environnement virtuel à: {venv_path}")
        run_command([sys.executable, "-m", "venv", str(venv_path)])
    else:
        print("L'environnement virtuel 'venv' existe déjà.")

    if sys.platform == "win32":
        pip_executable = str(venv_path / "Scripts" / "pip.exe")
    else:
        pip_executable = str(venv_path / "bin" / "pip")

    requirements_file = PROJECT_ROOT / "requirements.txt"
    if requirements_file.exists():
        print(f"Installation des dépendances depuis {requirements_file}...")
        run_command([pip_executable, "install", "-r", str(requirements_file)])
    else:
        print("ATTENTION: Le fichier 'requirements.txt' est introuvable.")

    print("\n=== Environnement configuré avec succès! ===")
    print("Pour l'activer, exécutez la commande suivante:")
    if sys.platform == "win32":
        print(f"> .\\venv\\Scripts\\activate")
    else:
        print(f"$ source venv/bin/activate")

if __name__ == "__main__":
    main()