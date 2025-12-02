from pathlib import Path
import sys


def main():
    # Répertoire du projet (le dossier 00-setup)
    project_root = Path(__file__).resolve().parent

    # Affichage d'informations dans le terminal
    print("Hello, future data engineer !")
    print(f"Répertoire du projet : {project_root}")
    python_version = sys.version.split()[0]
    print(f"Version de Python : {python_version}")

    # Création du dossier data/
    data_dir = project_root / "data"
    data_dir.mkdir(exist_ok=True)  # ne plante pas si le dossier existe déjà

    # Création/écriture du fichier data/info.txt
    info_file = data_dir / "info.txt"

    content = (
        "Informations sur l'environnement de travail\n"
        f"Nom : Saifou-Addine\n"
        f"Répertoire du projet : {project_root}\n"
        f"Version de Python : {python_version}\n"
    )

    info_file.write_text(content, encoding="utf-8")
    print(f"Fichier info créé/écrasé ici : {info_file}")


if __name__ == "__main__":
    main()
