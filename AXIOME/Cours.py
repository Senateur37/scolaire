from pickle import FRAME
from tkinter import Tk, Button
from tkinter import Frame
from tkinter import Label
from tkinter import *
from tkinter import messagebox
from tkinter import simpledialog
from PIL import Image, ImageTk

import sys, os


def resource_path(relative_path):
    """Get the absolute path to a resource, compatible with PyInstaller"""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)
def get_db_path():
    # Dossier AppData de l'utilisateur
    base_path = os.path.join(os.environ["APPDATA"], "GestionPresence")
    os.makedirs(base_path, exist_ok=True)
    return os.path.join(base_path, "presences1.db")

class Cours:
    def __init__(self,root):
        self.root = root
        self.root.title("COURS")
        self.resource_path= resource_path

        self.root.iconbitmap(resource_path("images/geek.ico"))

        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        self.root.iconbitmap("C:/Users/USER/Desktop/Mes_Projet/AXIOME/Images/geek.ico")

        self.root.geometry('%dx%d' % (screen_width, screen_height))
        self.root.configure(bg='#2F4F4F')












root = Tk()
A1 = Cours(root)
root.mainloop()