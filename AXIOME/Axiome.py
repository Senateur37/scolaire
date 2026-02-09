from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

axiom = Tk()
axiom.title("Axiome")
axiom.geometry("500x400")
axiom.configure(bg="#191970")
axiom.resizable(False, False)

import sys, os
def get_db_path():
    # Dossier AppData de l'utilisateur
    base_path = os.path.join(os.environ["APPDATA"], "GestionPresence")
    os.makedirs(base_path, exist_ok=True)
    return os.path.join(base_path, "presences1.db")
def resource_path(relative_path):
    """Get the absolute path to a resource, compatible with PyInstaller"""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)
# Load the image
image = Image.open(resource_path("Images/mg.jpg"))  # replace with your file
image = image.resize((500, 150))  # adjust size if necessary
bg_image = ImageTk.PhotoImage(image)

# Display the image in a Label
image_label = Label(axiom, image=bg_image, bg="#191970")
image_label.pack(pady=(0, 10))  # add space below the image


def login():
    username = "Sacko"
    password = "sacko123"
    entered_username = username_entry.get()
    entered_password = password_entry.get()
    if entered_username != username or entered_password != password:
        messagebox.showerror("Erreur", "Nom d'utilisateur ou mot de passe incorrect, veuillez réessayer !")
    else:
        messagebox.showinfo("Succès", "Connexion réussie, Félicitations !")

# Frame pour centrer les widgets
center_frame = Frame(axiom, bg="#191970")
center_frame.pack(expand=True)

# Label Nom
nom_label = Label(center_frame, text="Nom :", bg="#191970", fg="white", font=("Arial", 14, "bold"))
nom_label.grid(row=0, column=0, pady=10, padx=10, sticky="e")

# Champ Nom
# Champ Nom avec placeholder
username_entry = Entry(center_frame, width=30, border=0, font=("Arial", 12), bg="#f0f0f0", fg="grey")
username_entry.grid(row=0, column=1, pady=10, padx=10)
username_entry.insert(0, "Entrez votre nom")
# Fonction pour gérer le clic et le focus sur le champ Nom
def on_entry_click(event):
    if username_entry.get() == "Entrez votre nom":
        username_entry.delete(0, "end")
        username_entry.config(fg="black")

def on_focusout(event):
    if username_entry.get() == "":
        username_entry.insert(0, "Entrez votre nom")
        username_entry.config(fg="grey")

username_entry.bind('<FocusIn>', on_entry_click)
username_entry.bind('<FocusOut>', on_focusout)

# Label Mot de passe
password_label = Label(center_frame, text="Mot de passe :", bg="#191970", fg="white", font=("Arial", 14, "bold"))
password_label.grid(row=1, column=0, pady=10, padx=10, sticky="e")

# Champ Mot de passe avec placeholder
password_entry = Entry(center_frame, width=30, border=0, font=("Arial", 12), bg="#f0f0f0", fg="grey")
password_entry.grid(row=1, column=1, pady=10, padx=10)
password_entry.insert(0, "Entrez votre Mot de passe")

def on_password_entry_click(event):
    if password_entry.get() == "Entrez votre Mot de passe":
        password_entry.delete(0, "end")
        password_entry.config(fg="black", show="*")

def on_password_focusout(event):
    if password_entry.get() == "":
        password_entry.insert(0, "Entrez votre Mot de passe")
        password_entry.config(fg="grey", show="")

password_entry.bind('<FocusIn>', on_password_entry_click)
password_entry.bind('<FocusOut>', on_password_focusout)
# Bouton Connexion
button = Button(center_frame, text="Se Connecter", command=login, bg="#191970", fg="white", font=("Arial", 12, "bold"))
button.grid(row=2, column=0, columnspan=2, pady=20, sticky="E")

axiom.mainloop()