import sqlite3


bdd="Mes_Base_de_donnees/dataeutg.sq3"

connexion=sqlite3.connect(bdd)

cursor=connexion.cursor()
cursor.execute("CREATE TABLE etudiants(id integer   auto_increment primary key,nom varchar,prenom varchar,age integer,sexe varchar,email varchar , filiere varchar , contact varchar,quartier varchar)")


