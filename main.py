"""Application en ligne de commande pour la base de données record_company.

Fonctionnalités :
  1. Afficher les noms de groupes présents dans la BDD
  2. Afficher la liste des albums avec leur année de publication et le groupe
  3. Afficher les albums d'un groupe (recherche par nom du groupe)
  4. Afficher les albums sortis pour une année (recherche par année)
"""

from db import get_connection
from mysql.connector import Error
import hashlib

MENU = """
==============================
   RECORD COMPANY - MENU
==============================
1. Afficher les groupes
2. Afficher tous les albums (année + groupe)
3. Rechercher les albums d'un groupe
4. Rechercher les albums sortis une année donnée
0. déconnexion
==============================
"""

ECRAN = """
==============================
RECORD COMPANY - ECRAN DE CONNEXION
==============================
1. s'identifier
2. créer un compte
0. Quitter
==============================
"""


def print_table(headers, rows):
    """Affiche une liste de tuples sous forme de tableau texte aligné."""
    if not rows:
        print("Aucun résultat trouvé.\n")
        return

    str_rows = [
        [("N/A" if value is None else str(value)) for value in row] for row in rows
    ]

    widths = [len(header) for header in headers]
    for row in str_rows:
        for i, value in enumerate(row):
            widths[i] = max(widths[i], len(value))

    def format_row(values):
        return " | ".join(value.ljust(widths[i]) for i, value in enumerate(values))

    print(format_row(headers))
    print("-+-".join("-" * w for w in widths))
    for row in str_rows:
        print(format_row(row))
    print(f"\n({len(rows)} résultat(s))\n")


def list_bands(connection):
    """1. Affiche les noms de tous les groupes présents dans la BDD."""
    cursor = connection.cursor()
    cursor.execute("SELECT name FROM bands ORDER BY name;")
    rows = cursor.fetchall()
    cursor.close()

    """print("--- Groupes ---")
    print_table(["Nom du groupe"], rows)"""

    result=["\n--- Groupes ---"]
    result.append("Nom du groupe")
    for i in rows:
        result.append(i[0])
    print(result)
    return(result)


def list_albums(connection):
    """2. Affiche tous les albums avec leur année et leur groupe."""
    cursor = connection.cursor()
    cursor.execute(
        """
        SELECT albums.name, albums.release_year, bands.name
        FROM albums
        JOIN bands ON albums.band_id = bands.id
        ORDER BY bands.name, albums.release_year;
        """
    )
    rows = cursor.fetchall()
    cursor.close()

    """print("\n--- Tous les albums ---")
    print_table(["Album", "Année", "Groupe"], rows)"""

    result=["\n--- Tous les albums ---"]
    result.append('"Album", "Année", "Groupe"')
    for i in rows:
        result.append(i[0])
    print(result)
    return(result)

    


def search_albums_by_band(connection, band_name):
    """3. Recherche les albums d'un groupe, par nom (recherche partielle)."""
    if not band_name:
        print("Le nom saisi est vide.\n")
        return

    cursor = connection.cursor()
    cursor.execute(
        """
        SELECT albums.name, albums.release_year, bands.name
        FROM albums
        JOIN bands ON albums.band_id = bands.id
        WHERE bands.name LIKE %s
        ORDER BY albums.release_year;
        """,
        (f"%{band_name}%",),
    )
    rows = cursor.fetchall()
    cursor.close()

    """print(f"\n--- Albums correspondant au groupe « {band_name} » ---")
    print_table(["Album", "Année", "Groupe"], rows)"""

    result=[f"--- Albums correspondant au groupe « {band_name} » ---"]
    result.append('"Album", "Année", "Groupe"')
    for i in rows:
        result.append(f"{i[0]} + {i[1]} + {i[2]}")


def search_albums_by_year(connection):
    """4. Recherche les albums sortis une année donnée."""
    year_input = input("Année recherchée (ex : 2010) : ").strip()
    if not year_input.isdigit():
        print("Merci de saisir une année valide (nombre entier).\n")
        return

    year = int(year_input)
    cursor = connection.cursor()
    cursor.execute(
        """
        SELECT albums.name, albums.release_year, bands.name
        FROM albums
        JOIN bands ON albums.band_id = bands.id
        WHERE albums.release_year = %s
        ORDER BY bands.name;
        """,
        (year,),
    )
    rows = cursor.fetchall()
    cursor.close()

    print(f"\n--- Albums sortis en {year} ---")
    print_table(["Album", "Année", "Groupe"], rows)


def user_exists(connection, login):
    """Vérifie si un login existe déjà dans la table users."""
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT 1 FROM users WHERE login = %s LIMIT 1;", (login,))
        row = cursor.fetchone()
        cursor.close()
        return row is not None
    except Error:
        return False

def hash_mdp(mdp):
    return hashlib.sha256((mdp+sel).encode("utf-8")).hexdigest()

def verif_identifiants(connection, login, mdp):
    cursor = connection.cursor()

    cursor.execute("SELECT password FROM users WHERE login = %s;", (login,))
    row = cursor.fetchone()
    cursor.close()
    if row is None:
        return False
    return hash_mdp(mdp)==row[0]

def authentification(connection):
    user = input("entrez votre nom d'utilisateur : ")
    if user_exists(connection, user):
        mdp = input("entrez votre mot de passe : ")
        m = hashlib.sha256()
        m.update((mdp+sel).encode("utf-8"))
        mdp_hash = m.hexdigest()

        cursor = connection.cursor()
        cursor.execute("SELECT password FROM users WHERE login = %s;", (user,))
        row = cursor.fetchone()
        cursor.close()

        if mdp_hash == row[0]:
            menu(connection)
        else:
            print("mot de passe incorrect")
            return()

    else:
        print("le nom n'éxiste pas")
        return()


def enregistrement(connection):
    user = input("entrez votre nom d'utilisateur : ")
    if user_exists(connection, user):
        return("le nom d'utilisateur existe déjà")
    else:
        mdp = input("entrez votre mot de passe : ")
        m = hashlib.sha256()
        m.update((mdp+sel).encode("utf-8"))
        mdp_hash = m.hexdigest()

        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO users (login, password) VALUES (%s, %s);",
            (user, mdp_hash)
        )
        connection.commit()
        cursor.close()
        print("enregistrement réussi")
        return()

ACTIONS = {
    "1": list_bands,
    "2": list_albums,
    "3": search_albums_by_band,
    "4": search_albums_by_year
}

ACTIONS_AUT = {
    "1": authentification,
    "2": enregistrement

}

def menu(connection):
    try:
        while True:
            print(MENU)
            choice = input("Choix : ").strip()

            if choice == "0":
                print("Au revoir !")
                break

            action = ACTIONS.get(choice)
            if action is None:
                print("Choix invalide, merci de réessayer.\n")
                continue

            action(connection)
    except KeyboardInterrupt:
        print("\nInterruption détectée, fermeture du programme.")
    finally:
        connection.close()


def main():
    connection = get_connection()
    print("Connexion à la base de données réussie.")
    
    try:
        while True:
            print(ECRAN)
            choice = input("Choix : ").strip()

            if choice == "0":
                print("Au revoir!")
                break

            action = ACTIONS_AUT.get(choice)
            if action is None:
                print("Choix invalide, merci de réessayer.\n")
                continue
            action(connection)


    except KeyboardInterrupt:
        print("\nInterruption détectée, fermeture du programme.")
    finally:
        connection.close()


sel="jojoXEnrydrater"

if __name__ == "__main__":
    main()
