import sqlite3


connexion = sqlite3.connect("exo.db")

curseur = connexion.cursor()
curseur.execute("""CREATE TABLE artiste (
    artiste_id INTEGER NOT NULL PRIMARY KEY, 
    nom VARCHAR);""")


curseur.execute("""CREATE TABLE album (
    album_id INTEGER NOT NULL PRIMARY KEY, 
    artiste_id INTEGER REFERENCES artiste,
    titre VARCHAR,
    annee_sortie INTEGER);""")


curseur.execute("INSERT INTO artiste (nom) VALUES ('Michael Jackson');")
mick = curseur.lastrowid
curseur.execute("INSERT INTO album (artiste_id, titre, annee_sortie) VALUES ("+ str(mick) + ", 'Thriller', 1982);")

curseur.execute("INSERT INTO artiste (nom) VALUES ('Celine Dion');")
cel = curseur.lastrowid
curseur.execute("INSERT INTO album (artiste_id, titre, annee_sortie) VALUES ("+ str(cel) + " , 'Falling into you', 1996);")
curseur.execute("INSERT INTO album (artiste_id, titre, annee_sortie) VALUES ("+ str(cel) + ", 'Let''s Talk About Love', 1997)")
connexion.commit()
connexion.close()