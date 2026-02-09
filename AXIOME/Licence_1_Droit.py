import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import calendar
from datetime import datetime
import sys, os



def get_db_path():
    # Dossier AppData de l'utilisateur
    base_path = os.path.join(os.environ["APPDATA"], "GestionPresence")
    os.makedirs(base_path, exist_ok=True)
    return os.path.join(base_path, "presences1d.db")


def resource_path(relative_path):
    """Obtenir le chemin absolu vers une ressource, compatible PyInstaller"""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)
ETATS = {
    "vide": {"bg": "white", "text": ""},
    "present": {"bg": "lightgreen", "text": "✓"},
    "absent": {"bg": "tomato", "text": "X"},
    "retard": {"bg": "orange", "text": "!"}
}

class GestionPresenced1:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestion des Étudiants")
        self.resource_path=resource_path

        self.root.iconbitmap(resource_path("images/geek.ico"))
        self.root.geometry(f"{self.root.winfo_screenwidth()}x{self.root.winfo_screenheight()}")
        self.root.configure(bg='#2F4F4F')




        self.db_path =get_db_path()
        self.conn = sqlite3.connect(self.db_path)
        self.cur = self.conn.cursor()
        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS presences1d (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                etudiant TEXT,
                jour INTEGER,
                mois TEXT,
                etat TEXT
            )
        """)
        self.conn.commit()

        ttk.Label(self.root, text="Licence 1 Droit", font=("Arial", 16, "bold")).pack(pady=10)

        self.mois = tk.StringVar(value="Mai")
        self.mois_box = ttk.Combobox(self.root, textvariable=self.mois, values=[
            "Janvier", "Février", "Mars", "Avril", "Mai", "Juin",
            "Juillet", "Août", "Septembre", "Octobre", "Novembre", "Décembre"
        ])
        self.mois_box.pack()
        self.mois_box.bind("<<ComboboxSelected>>", self.afficher_tableau)

        tk.Label(self.root, text="Nom de l'étudiant:", bg='#2F4F4F', fg='white', font=('arial', 12, 'bold')).pack(pady=5)
        self.entry_student = tk.Entry(self.root, width=20, font=('arial', 12, 'bold'))
        self.entry_student.pack()
        tk.Button(self.root, text="Ajouter", command=self.ajouter_etudiant, bg="lightblue").pack(pady=5)

        self.canvas = tk.Canvas(self.root, bg='#2F4F4F')
        self.scrollbar_y = ttk.Scrollbar(self.root, orient="vertical", command=self.canvas.yview)
        self.scrollbar_x = ttk.Scrollbar(self.root, orient="horizontal", command=self.canvas.xview)
        self.canvas.configure(yscrollcommand=self.scrollbar_y.set, xscrollcommand=self.scrollbar_x.set)
        self.scrollbar_y.pack(fill="y", side="right")
        self.scrollbar_x.pack(fill="x", side="bottom")
        self.canvas.pack(fill="both", expand=True)

        self.table = tk.Frame(self.canvas)
        self.table_id = self.canvas.create_window((0, 0), window=self.table, anchor="nw")
        self.table.bind("<Configure>", lambda event: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

        self.cells = {}
        self.totaux_labels = {}

        self.load_students_from_db()
        self.afficher_tableau()

    def ajouter_etudiant(self):
        name = self.entry_student.get().strip()
        self.load_students_from_db()
        if not name:
            messagebox.showwarning("Validation", "Veuillez entrer un nom.")
            return
        if name in self.etudiants:
            messagebox.showinfo("Info", "Étudiant déjà présent.")
            return

        self.cur.execute("INSERT INTO presences1d (etudiant, jour, mois, etat) VALUES (?, ?, ?, ?)", (name, 0, self.mois.get(), "vide"))
        self.conn.commit()
        self.entry_student.delete(0, tk.END)
        self.load_students_from_db()
        self.afficher_tableau()
        messagebox.showinfo("Succès", f"{name} ajouté.")

    def nb_jours_du_mois(self, mois_nom):
        mois_dict = {
            "Janvier": 1, "Février": 2, "Mars": 3, "Avril": 4, "Mai": 5, "Juin": 6,
            "Juillet": 7, "Août": 8, "Septembre": 9, "Octobre": 10, "Novembre": 11, "Décembre": 12
        }
        annee = datetime.now().year
        mois_num = mois_dict[mois_nom]
        return calendar.monthrange(annee, mois_num)[1]

    def load_students_from_db(self):
        self.cur.execute("SELECT DISTINCT etudiant FROM presences1d")
        rows = self.cur.fetchall()
        self.etudiants = [row[0] for row in rows]

    def get_presences(self, mois):
        self.cur.execute("SELECT etudiant, jour, etat FROM presences1d WHERE mois=?", (mois,))
        return self.cur.fetchall()

    def enregistrer_etat_cellule(self, i, j):
        etudiant = self.etudiants[i]
        jour = j + 1
        mois = self.mois.get()
        etat = self.cells[(i, j)]["etat"]
        self.cur.execute("DELETE FROM presences1d WHERE etudiant=? AND jour=? AND mois=?", (etudiant, jour, mois))
        self.cur.execute("INSERT INTO presences1d (etudiant, jour, mois, etat) VALUES (?, ?, ?, ?)", (etudiant, jour, mois, etat))
        self.conn.commit()

    def afficher_tableau(self, event=None):
        for widget in self.table.winfo_children():
            widget.destroy()

        self.cells = {}
        self.totaux_labels = {}
        jours = self.nb_jours_du_mois(self.mois.get())
        rows = self.get_presences(self.mois.get())
        data = {(r[0], r[1]): r[2] for r in rows}

        for j in range(jours):
            tk.Label(self.table, text=str(j + 1)).grid(row=0, column=j + 1)
        tk.Label(self.table, text="Totaux", font=("Arial", 10, "bold")).grid(row=0, column=jours + 1, padx=10)

        self.load_students_from_db()
        if not self.etudiants:
            tk.Label(self.table, text="Aucun étudiant.", width=12).grid(row=1, column=0, padx=5, pady=3)

        for i, etu in enumerate(self.etudiants):
            tk.Label(self.table, text=etu, width=12, anchor="w").grid(row=i + 1, column=0, padx=5, pady=3)
            for j in range(jours):
                btn = tk.Button(self.table, text="", width=3, relief="raised",
                                command=lambda i=i, j=j: self.toggle(i, j))
                btn.grid(row=i + 1, column=j + 1, padx=2, pady=2)
                etat = data.get((etu, j + 1), "vide")
                self.cells[(i, j)] = {"btn": btn, "etat": etat}
                self.mettre_a_jour_btn(i, j, etat)

            lbl = tk.Label(self.table, text="", width=20, anchor="w", fg="blue")
            lbl.grid(row=i + 1, column=jours + 1, padx=5)
            self.totaux_labels[i] = lbl

        self.mettre_a_jour_totaux()

    def toggle(self, i, j):
        etat_courant = self.cells[(i, j)]["etat"]
        etats = list(ETATS.keys())
        next_etat = etats[(etats.index(etat_courant) + 1) % len(etats)]
        self.cells[(i, j)]["etat"] = next_etat
        self.mettre_a_jour_btn(i, j, next_etat)
        self.mettre_a_jour_totaux()
        self.enregistrer_etat_cellule(i, j)

    def mettre_a_jour_btn(self, i, j, etat):
        btn = self.cells[(i, j)]["btn"]
        btn.config(text=ETATS[etat]["text"], bg=ETATS[etat]["bg"])

    def mettre_a_jour_totaux(self):
        for i, etu in enumerate(self.etudiants):
            present = sum(1 for (x, y), c in self.cells.items() if x == i and c["etat"] == "present")
            absent = sum(1 for (x, y), c in self.cells.items() if x == i and c["etat"] == "absent")
            retard = sum(1 for (x, y), c in self.cells.items() if x == i and c["etat"] == "retard")
            # show student name and totals
            self.totaux_labels[i].config(text=f" Présences: {present}    Absences: {absent}    Retards: {retard}")



if __name__ == "__main__":
    A1  = tk.Tk()
    app = GestionPresenced1(A1)
    A1.mainloop()