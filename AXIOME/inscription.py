import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
import re
import sys, os
def validate_email(email):
    """verifier si l'email utilise ce caracterre."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def resource_path(relative_path):
    """Get absolute path to a resource, compatible with PyInstaller."""
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)
def get_db_path():
    # Dossier AppData de l'utilisateur
    base_path = os.path.join(os.environ["APPDATA"], "GestionPresence")
    os.makedirs(base_path, exist_ok=True)
    return os.path.join(base_path, "dataeutg.sq3")
class GestionEtudiants:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestion des étudiants")

        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        self.root.iconbitmap(resource_path("images/geek.ico"))

        self.root.geometry('%dx%d' % (screen_width, screen_height))
        self.root.configure(bg='#2F4F4F')


        # attach to instance so other methods can call self.resource_path(...)
        self.resource_path = resource_path

        self.creer_bdd()


        # === Zone Formulaire ===
        tk.Label(self.root, text="Nom", bg='#2F4F4F', fg='white', font=("arial", 14, 'bold')).grid(row=0, column=0, padx=10, pady=5, sticky=tk.W)
        self.nom_entry = tk.Entry(self.root, width=40)
        self.nom_entry.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(self.root, text="Prénom", bg='#2F4F4F', fg='white', font=("arial", 14, 'bold')).grid(row=1, column=0, padx=10, pady=5, sticky=tk.W)
        self.prenom_entry = tk.Entry(self.root, width=40)
        self.prenom_entry.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(self.root, text="Âge", bg='#2F4F4F', fg='white', font=("arial", 14, 'bold')).grid(row=2, column=0, padx=10, pady=5, sticky=tk.W)
        self.age_entry = tk.Entry(self.root, width=20)
        self.age_entry.grid(row=2, column=1, padx=10, pady=5)

        tk.Label(self.root, text="Sexe", bg='#2F4F4F', fg='white', font=("arial", 14, 'bold')).grid(row=3, column=0, padx=10, pady=5, sticky=tk.W)
        self.sexe_combo = ttk.Combobox(self.root, values=["Homme", "Femme"], width=18, state="readonly")
        self.sexe_combo.grid(row=3, column=1, padx=10, pady=5)

        tk.Label(self.root, text="Email", bg='#2F4F4F', fg='white', font=("arial", 14, 'bold')).grid(row=4, column=0, padx=10, pady=5, sticky=tk.W)
        self.email_entry = tk.Entry(self.root, width=40)
        self.email_entry.grid(row=4, column=1, padx=10, pady=5)

        tk.Label(self.root, text="Filière", bg='#2F4F4F', fg='white', font=("arial", 14, 'bold')).grid(row=5, column=0, padx=10, pady=5, sticky=tk.W)
        self.filiere_combo = ttk.Combobox(self.root, values=["Licence_1", "Licence_2", "Licence_3"], width=18, state="readonly")
        self.filiere_combo.grid(row=5, column=1, padx=10, pady=5)

        tk.Label(self.root, text="Contact", bg='#2F4F4F', fg='white', font=("arial", 14, 'bold')).grid(row=6, column=0, padx=10, pady=5, sticky=tk.W)
        self.contact_entry = tk.Entry(self.root, width=40)
        self.contact_entry.grid(row=6, column=1, padx=10, pady=5)

        tk.Label(self.root, text="Quartier", bg='#2F4F4F', fg='white', font=("arial", 14, 'bold')).grid(row=7, column=0, padx=10, pady=5, sticky=tk.W)
        self.quartier_entry = tk.Entry(self.root, width=40)
        self.quartier_entry.grid(row=7, column=1, padx=10, pady=5)

        # === Boutons ===
        tk.Button(self.root, text="Ajouter", command=self.ajouter_etudiant, width=15, font=("arial", 14, 'bold')).grid(row=8, column=0, padx=10, pady=10)
        tk.Button(self.root, text="Modifier", command=self.modifier_etudiant, width=15, font=("arial", 14, 'bold')).grid(row=8, column=1, padx=10, pady=10)
        tk.Button(self.root, text="Supprimer", command=self.supprimer_etudiant, width=15, font=("arial", 14, 'bold')).grid(row=8, column=2, padx=10, pady=10)

        # === Zone Recherche ===
        tk.Label(self.root, text="Recherche (Nom/Email)", bg='#2F4F4F', fg='white', font=("arial", 14, 'bold')).grid(row=9, column=0, padx=10, pady=10, sticky=tk.W)
        self.recherche_entry = tk.Entry(self.root, width=25)
        self.recherche_entry.grid(row=9, column=1, padx=10, pady=10)
        tk.Button(self.root, text="Rechercher", command=self.rechercher_etudiant, width=15, font=("arial", 14, 'bold')).grid(row=9, column=2, padx=10, pady=10)
        tk.Button(self.root, text="Réinitialiser", command=self.afficher_etudiants, width=15, font=("arial", 14, 'bold')).grid(row=9, column=3, padx=10, pady=10)

        # === Tableau Treeview ===
        colonnes = ("id", "nom", "prenom", "age", "sexe", "email", "filiere", "contact", "quartier")
        self.etudiantstable = ttk.Treeview(self.root, columns=colonnes, show="headings", height=12)
        for col in colonnes:
            self.etudiantstable.heading(col, text=col.capitalize())
            self.etudiantstable.column(col, width=100)
        self.etudiantstable.grid(row=10, column=0, columnspan=4, sticky="nsew", padx=10, pady=10)

        # Scrollbars
        scrollbar_y = ttk.Scrollbar(self.root, orient="vertical", command=self.etudiantstable.yview)
        scrollbar_y.grid(row=10, column=4, sticky="ns")
        self.etudiantstable.configure(yscrollcommand=scrollbar_y.set)

        scrollbar_x = ttk.Scrollbar(self.root, orient="horizontal", command=self.etudiantstable.xview)
        scrollbar_x.grid(row=11, column=0, columnspan=4, sticky="ew")
        self.etudiantstable.configure(xscrollcommand=scrollbar_x.set)

        self.etudiantstable.bind("<ButtonRelease-1>", self.recuperer_donnees)
        self.afficher_etudiants()



    def creer_bdd(self):
        # Use the same resource path logic as other methods and ensure directory exists
        self.db_path = self.resource_path("Databases/Mes_Base_de_donnees/dataeutg.sq3")
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        connexion = sqlite3.connect(self.db_path)
        cursor = connexion.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS etudiants (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT,
                prenom TEXT,
                age INTEGER,
                sexe TEXT,
                email TEXT UNIQUE,
                filiere TEXT,
                contact TEXT,
                quartier TEXT
            )
        """)
        connexion.commit()
        cursor.close()
        connexion.close()
        self.selected_id = None
    def ajouter_etudiant(self):
        if not validate_email(self.email_entry.get()):
            messagebox.showerror("Erreur", "Email invalide")
            return

        try:
            age = int(self.age_entry.get())
        except ValueError:
            messagebox.showerror("Erreur", "L'âge doit être un nombre entier.")
            return

        bdd = self.resource_path("Databases/Mes_Base_de_donnees/dataeutg.sq3")
        connexion = sqlite3.connect(bdd)
        cursor = connexion.cursor()

        data = (
            self.nom_entry.get(),
            self.prenom_entry.get(),
            age,
            self.sexe_combo.get(),
            self.email_entry.get(),
            self.filiere_combo.get(),
            self.contact_entry.get(),
            self.quartier_entry.get()
        )
        try:
            cursor.execute("""INSERT INTO etudiants
                              (nom, prenom, age, sexe, email, filiere, contact, quartier)
                              VALUES (?, ?, ?, ?, ?, ?, ?, ?)""", data)
            connexion.commit()
            messagebox.showinfo("Succès", "Étudiant ajouté avec succès")
            self.rafraichir_etudiant()
            self.afficher_etudiants()
        except sqlite3.IntegrityError:
            messagebox.showerror("Erreur", "Cet email existe déjà.")
        finally:
            cursor.close()
            connexion.close()

    def recuperer_donnees(self, event):
        selected = self.etudiantstable.focus()
        if not selected:
            return
        ligne = self.etudiantstable.item(selected)['values']
        if not ligne:
            return

        self.selected_id = ligne[0]
        self.nom_entry.delete(0, tk.END)
        self.nom_entry.insert(0, ligne[1])
        self.prenom_entry.delete(0, tk.END)
        self.prenom_entry.insert(0, ligne[2])
        self.age_entry.delete(0, tk.END)
        self.age_entry.insert(0, ligne[3])
        self.sexe_combo.set(ligne[4])
        self.email_entry.delete(0, tk.END)
        self.email_entry.insert(0, ligne[5])
        self.filiere_combo.set(ligne[6])
        self.contact_entry.delete(0, tk.END)
        self.contact_entry.insert(0, ligne[7])
        self.quartier_entry.delete(0, tk.END)
        self.quartier_entry.insert(0, ligne[8])

    def modifier_etudiant(self):
        if not self.selected_id:
            messagebox.showerror("Erreur", "S5électionnez un étudiant à modifier")
            return

        if not validate_email(self.email_entry.get()):
            messagebox.showerror("Erreur", "Email invalide")
            return

        try:
            age = int(self.age_entry.get())
        except ValueError:
            messagebox.showerror("Erreur", "L'âge doit être un nombre entier.")
            return

        bdd = self.resource_path("Databases/Mes_Base_de_donnees/dataeutg.sq3")
        connexion = sqlite3.connect(bdd)
        cursor = connexion.cursor()

        cursor.execute("SELECT id FROM etudiants WHERE id != ? AND email = ?", (self.selected_id, self.email_entry.get()))
        if cursor.fetchone():
            messagebox.showerror("Erreur", "Cet email est déjà utilisé par un autre étudiant.")
            cursor.close()
            connexion.close()
            return

        data = (
            self.nom_entry.get(),
            self.prenom_entry.get(),
            age,
            self.sexe_combo.get(),
            self.email_entry.get(),
            self.filiere_combo.get(),
            self.contact_entry.get(),
            self.quartier_entry.get(),
            self.selected_id
        )
        cursor.execute("""UPDATE etudiants
                          SET nom=?, prenom=?, age=?, sexe=?, email=?, filiere=?, contact=?, quartier=?
                          WHERE id=?""", data)
        connexion.commit()
        cursor.close()
        connexion.close()

        messagebox.showinfo("Succès", "Étudiant modifié avec succès")
        self.rafraichir_etudiant()
        self.afficher_etudiants()

    def supprimer_etudiant(self):
        if not self.selected_id:
            messagebox.showerror("Erreur", "Sélectionnez un étudiant à supprimer")
            return

        supp = messagebox.askyesno("Confirmation", "Voulez-vous vraiment supprimer cet étudiant ?")
        if supp:
            bdd =self.resource_path("Databases/Mes_Base_de_donnees/dataeutg.sq3")
            connexion = sqlite3.connect(bdd)
            cursor = connexion.cursor()
            cursor.execute("DELETE FROM etudiants WHERE id=?", (self.selected_id,))
            connexion.commit()
            cursor.close()
            connexion.close()
            messagebox.showinfo("Succès", "Étudiant supprimé")
            self.rafraichir_etudiant()
            self.afficher_etudiants()

    def rechercher_etudiant(self):
        mot_cle = self.recherche_entry.get().strip()
        if mot_cle == "":
            messagebox.showwarning("Attention", "Veuillez entrer un nom ou un email pour rechercher.")
            return

        for i in self.etudiantstable.get_children():
            self.etudiantstable.delete(i)

        bdd = self.resource_path("Databases/Mes_Base_de_donnees/dataeutg.sq3")
        connexion = sqlite3.connect(bdd)
        cursor = connexion.cursor()
        cursor.execute("""SELECT * FROM etudiants 
                          WHERE nom LIKE ? OR email LIKE ?""", (f"%{mot_cle}%", f"%{mot_cle}%"))
        rows = cursor.fetchall()
        for row in rows:
            self.etudiantstable.insert("", tk.END, values=row)
        cursor.close()
        connexion.close()

    def rafraichir_etudiant(self):
        for champ in [self.nom_entry, self.prenom_entry, self.age_entry,
                      self.email_entry, self.contact_entry, self.quartier_entry]:
            champ.delete(0, tk.END)
        self.sexe_combo.set("")
        self.filiere_combo.set("")
        self.selected_id = None

    def afficher_etudiants(self):
        for i in self.etudiantstable.get_children():
            self.etudiantstable.delete(i)

        bdd = self.resource_path("Databases/Mes_Base_de_donnees/dataeutg.sq3")
        connexion = sqlite3.connect(bdd)
        cursor = connexion.cursor()
        cursor.execute("SELECT * FROM etudiants")
        rows = cursor.fetchall()
        for row in rows:
            self.etudiantstable.insert("", tk.END, values=row)
        cursor.close()
        connexion.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = GestionEtudiants(root)
    root.mainloop()
