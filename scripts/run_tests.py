import subprocess
import sys
from pathlib import Path

def main():
    """Lance la suite de tests unitaires avec pytest et le rapport de couverture."""
    print("=== Lancement de la suite de tests pour PyDevOps Suite ===")
    
    project_root = Path(__file__).parent.parent
    
    command = [
        "pytest",
        "--cov=pydevops",
        "--cov-report=term-missing"
    ]
    
    try:
        subprocess.run(command, check=True, cwd=project_root)
        print("\n=== Tests terminés avec succès! ===")
    except subprocess.CalledProcessError:
        print("\n!!! Des tests ont échoué. Veuillez vérifier les erreurs ci-dessus. !!!")
        sys.exit(1)
    except FileNotFoundError:
        print("\nERREUR: La commande 'pytest' est introuvable.")
        print("Veuillez vous assurer que pytest est installé et que l'environnement virtuel est activé.")
        sys.exit(1)

if __name__ == "__main__":
    main()