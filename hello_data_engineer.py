from pathlib import Path
import sys

def main():
    project_root = Path(__file__).resolve().parent
    print("Hello, future data engineer !")
    print(f"Répertoire du projet : {project_root}")
    print(f"Version de Python : {sys.version.split()[0]}")

if __name__ == "__main__":
    main()