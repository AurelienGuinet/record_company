"""Chargement de la configuration de connexion à la base de données.

Toutes les valeurs sont lues depuis le fichier .env (voir .env.example).
Des valeurs par défaut sont prévues si une variable est absente.
"""

import os

from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "127.0.0.1"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "user": os.getenv("DB_USER", "record_user"),
    "password": os.getenv("DB_PASSWORD", "record_password"),
    "database": os.getenv("DB_NAME", "record_company"),
}

JWT_CLE = os.getenv("JWT_SECRET")
