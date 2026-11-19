from flask import Flask, request
import main
from db import get_connection

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def hello_world():
    if request.method=="POST":
        username=request.form["username"]
    else:
        username="World"
    return f"""
    <h1>Page de connexion</h1>
    <p>Hello, {username}!</p>
    
    <div>coucou voici <b>un texte en gras</b> au revoir</div>
    <br>
    <form method="POST" action="/">
        <label for="user">Nom d'utilisateur</label>
        <input id="user" type="text" placeholder="World" name="username">
        <br>
        <label for="mdp">Mot de passe</label>
        <input id="mdp" type="text" placeholder="World" name="password">
        <br>
        <button type="submit">valider</button>
    </form>
    <br>
    <button type="submit"><a href="/menu">connexion supra-mega-magique</a></button>
    """
@app.route("/menu", methods=["GET","POST"])
def menu():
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


