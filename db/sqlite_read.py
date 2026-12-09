import sqlite3

connexion = sqlite3.connect("exo.db")

curseur = connexion.cursor()
curseur.execute('SELECT * FROM artiste')
liste_art = curseur.fetchall()
print(liste_art)
curseur.close()