"""Gestion de la connexion à la base de données MariaDB."""

import sys

import mysql.connector
from mysql.connector import Error

from config import DB_CONFIG


def get_connection():
    """Ouvre une connexion à la base de données.

    En cas d'échec (conteneur Docker non démarré, mauvais identifiants...),
    affiche un message clair et arrête proprement le programme.
    """
    try:
        return mysql.connector.connect(**DB_CONFIG)
    except Error as exc:
        print("\nImpossible de se connecter à la base de données.")
        print(f"   Détail : {exc}")
        print("   Vérifie que le conteneur est bien démarré avec :")
        print("     docker compose up -d")
        print("   et que les identifiants du fichier .env sont corrects.\n")
        sys.exit(1)
