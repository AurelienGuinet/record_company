# Record Company - Application CLI

Application en ligne de commande (Python) permettant d'interroger la base
de données `record_company` (groupes, albums, chansons), avec MariaDB
lancée via Docker Desktop.

## Fonctionnalités

1. Afficher les noms de groupes présents dans la BDD
2. Afficher la liste des albums avec leur année de publication et le groupe
3. Afficher les albums d'un groupe (recherche par nom du groupe)
4. Afficher les albums sortis pour une année donnée (recherche par année)

## Structure du projet

```
record_company_app/
├── docker-compose.yml      # Lance MariaDB dans Docker
├── db-init/
│   ├── 01-schema.sql       # Création des tables (bands, albums, songs)
│   └── 02-data.sql         # Données fournies (groupes, albums, chansons)
├── .env                    # Config de connexion (host, user, mdp...)
├── .env.example            # Modèle du fichier .env
├── requirements.txt        # Dépendances Python
├── config.py                # Lecture de la config depuis .env
├── db.py                    # Connexion à la base
├── main.py                  # Application principale (menu interactif)
└── README.md
```

## Prérequis

- Docker Desktop installé et lancé
- Python 3.9+ installé

## Installation et lancement

### 1. Démarrer la base de données (MariaDB dans Docker)

Depuis le dossier du projet :

```bash
docker compose up -d
```

Au tout premier démarrage, Docker crée automatiquement la base
`record_company` et exécute `01-schema.sql` puis `02-data.sql` pour créer
les tables et importer toutes les données fournies. Les démarrages
suivants ne relancent pas cet import (les données persistent dans un
volume Docker).

Tu peux vérifier que le conteneur tourne avec :

```bash
docker compose ps
```

### 2. Installer les dépendances Python

Idéalement dans un environnement virtuel :

```bash
python3 -m venv venv
source venv/bin/activate      # sous Windows : venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Lancer l'application

```bash
python main.py
```

Un menu s'affiche et te permet de choisir une action au clavier. Les
identifiants de connexion sont lus depuis le fichier `.env` (déjà rempli
avec des valeurs par défaut cohérentes avec `docker-compose.yml`).

### 4. Arrêter la base de données

```bash
docker compose down
```

Ajoute `-v` si tu veux aussi supprimer les données stockées
(`docker compose down -v`) pour repartir de zéro au prochain démarrage.

## Remarque sur le fichier .env

Le fichier `.env` fourni contient déjà des valeurs par défaut fonctionnelles
et est utilisé à la fois par `docker-compose.yml` (Docker Compose le lit
automatiquement) et par l'application Python (via `python-dotenv`). Dans un
vrai projet, ce fichier ne serait pas versionné sur Git (voir `.gitignore`) ;
`.env.example` sert alors de modèle pour savoir quelles variables définir.
