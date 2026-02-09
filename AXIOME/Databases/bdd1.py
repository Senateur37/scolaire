import sqlite3

base = "Mes_Base_de_Donnees/L1_TECH.db"
connexion = sqlite3.connect(base)
cursor= connexion.cursor()

cursor.execute("CREATE TABLE licence1tech (ID INTEGER PRIMARY KEY AUTOINCREMENT, NOM VARCHAR, PRENOM VARCHAR, FILIERE VARCHAR)")
