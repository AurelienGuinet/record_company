from flask import Flask, request, redirect, url_for
import main
from db import get_connection
from config import JWT_CLE
import jwt
from datetime import UTC, timedelta, datetime

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def hello_world():
    connexion = get_connection()
    if request.method=="POST":
        username=request.form["username"]
        password=request.form["password"]
        if main.verif_identifiants(connexion,username,password):
            expiration = datetime.now(UTC) + timedelta(minutes=30)
            token = jwt.encode({"login":username, "exp":expiration}, JWT_CLE, algorithm="HS256")
            connexion.close()
            reponse = redirect(url_for("menu"))
            reponse.set_cookie("coucookie", token, httponly=True)
            return reponse
        else:
            error_text = "Mot de passe ou identifiant incorrect"
    else:
        error_text = ""
    connexion.close()
    return f"""
    <h1>Page de connexion</h1>
    <p>Hello, utilisateur!</p>
    
    <div>coucou voici <b>un texte en gras</b> au revoir</div>
    <br>
    <p>{error_text}</p>
    <form method="POST" action="/">
        <label for="user">Nom d'utilisateur</label>
        <input id="user" type="text" placeholder="World" name="username">
        <br>
        <label for="mdp">Mot de passe</label>
        <input id="mdp" type="password" placeholder="World" name="password">
        <br>
        <button type="submit">valider</button>
    </form>
    <br>
    <button type="submit"><a href="/menu">connexion supra-mega-magique</a></button>
    """
@app.route("/menu", methods=["GET","POST"])
def menu():
    token = request.cookies.get("coucookie")
    if token is None:
        return redirect(url_for("hello_world"))
    try:
        contenu = jwt.decode(token, JWT_CLE, algorithms=["HS256"])
    except jwt.InvalidTokenError:
        return redirect(url_for("hello_world"))
    bands=""
    for i in main.list_bands(get_connection()):
        bands+=f"<li>{i}</li>"
    mus=""
    for i in main.list_albums(get_connection()):
        mus+=f"<li>{i}</li>"
    return f"""
    <h1>hello world</h1>
    <form method="POST" action="/menu">
        <input id="search" type="search" placeholder="recherche" name="recherche">
        <button type="submit">chercher</button>
    </form>

    <ul>{mus}</ul>
    <br>
    <ul>{bands}</ul>

"""


