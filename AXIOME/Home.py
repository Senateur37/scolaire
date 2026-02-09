from tkinter import Tk, Button, Frame, Label, Toplevel, messagebox, simpledialog
from PIL import Image, ImageTk
import sqlite3
import importlib, sys, os


from Licence_1_Gestion import GestionPresenceg1
from Licence_1_GMP import GestionPresencegm1
from Licence_1_Droit import GestionPresenced1
from Licence_1_Journalisme import GestionPresencej1
from Licence_1_Technique import GestionPresencet1

from Licence_2_Droit import GestionPresenced2
from Licence_2_Gestion import GestionPresenceg2
from Licence_2_GMP import GestionPresencegm2
from Licence_2_Journalisme import GestionPresencej2
from Licence_2_Technique import GestionPresencet2

from Licence_3_Droit import GestionPresenced3
from Licence_3_Gestion import GestionPresenceg3
from Licence_3_GMP import GestionPresencegm3
from Licence_3_Journalisme import GestionPresencej3
from Licence_3_Technique import GestionPresencet3
from inscription import GestionEtudiants
import sys, os


def resource_path(relative_path):
    """Obtenir le chemin absolu vers une ressource, compatible PyInstaller"""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)
def get_db_path():
    # Dossier AppData de l'utilisateur
    base_path = os.path.join(os.environ["APPDATA"], "GestionPresence")
    os.makedirs(base_path, exist_ok=True)
    return os.path.join(base_path, "presences.db")
# cspell:words licence Licence Licence_1_Droit Erreur Fichier introuvable depuis

class Home:
    def __init__(self,root):
        self.root = root
        self.root.title("HOME")
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        self.resource_path =resource_path
     


        # icon may not exist on all systems, guard it
        try:
            self.root.iconbitmap(resource_path("images/geek.ico"))
        except Exception:
            pass

        self.root.geometry('%dx%d' % (screen_width, screen_height))
        self.root.configure(bg='#00353F')

        self.text= Label(root, text="Bienvenu dans les systemes des Gestions des Etudiants ",font=("Arial",14,'bold'))
        self.text.pack(side="top" ,pady=10)
        # image
        try:
            img_path = resource_path("Images/senateur.jpg")  # Replace with your file
            image = Image.open(img_path)
            image = image.resize((500, 180))  # Adjust size if needed
            self.bg_image = ImageTk.PhotoImage(image)

            # Display the image in a Label
            image_label = Label(root, image=self.bg_image)
            image_label.pack()  # Add spacing
        except Exception:
            # if image is missing, show a placeholder label
            image_label = Label(root, text="Image not found", font=("Arial", 12), bg="#00353F", fg="white")
            image_label.pack()

        #frame gauche
        self.frameg= Frame(root , width=0.25*screen_width , height=0.9*screen_height,bg="#516F7E")
        self.frameg.place( x=0,y=0)

        self.text1= Label(self.frameg,text="E-U-T-G",font=("Arial",14,'bold'),bg="#516F7E",fg="white")
        self.text1.place(x=80,y=15)

        self.text2 = Label(self.frameg, text="Ecole Universitaire de Technologie et de Gestion", font=("Arial", 10,'bold'), bg="#516F7E", fg="white")
        self.text2.place(x=0, y=50)

        self.text3 = Label(self.frameg, text="Surveillant General :", font=("Arial", 14, 'bold'), bg="#516F7E", fg="white")
        self.text3.place(x=30, y=100)

        self.text4 = Label(self.frameg, text="Abddou Toure ", font=("Arial", 14, 'bold'), bg="#516F7E",
                           fg="white")
        self.text4.place(x=35, y=160)

        #inscription
        self.bouton9 = Button(self.frameg, text="Inscription", command=self.Gestion, font=("Arial", 14, 'bold'),
                              cursor='hand2')
        self.bouton9.place(x=40, y=200)

        #les boutons gestion
        self.bouton1= Button(root, text="Licence 1 Gestion" ,command=self.open_gestion_presence,font=("Arial", 14, 'bold'),cursor='hand2')
        self.bouton1.place(x=390,y=250)

        # les boutons
        self.bouton2 = Button(root, text="Licence 2 Gestion",command=self.licence2gestion, font=("Arial", 14, 'bold'), cursor='hand2')
        self.bouton2.place(x=600, y=250)
        # les boutons
        self.bouton3 = Button(root, text="Licence 3 Gestion",command=self.licence3gestion, font=("Arial", 14, 'bold'), cursor='hand2')
        self.bouton3.place(x=800, y=250)

        # les boutons techniques
        self.bouton4 = Button(root, text="Licence 3 Technic",command=self.licence3technique, font=("Arial", 14, 'bold'), cursor='hand2')
        self.bouton4.place(x=800, y=300)

        # les boutons
        self.bouton5 = Button(root, text="Licence 2 Technic",command=self.licence2technique, font=("Arial", 14, 'bold'), cursor='hand2')
        self.bouton5.place(x=600, y=300)

        # les boutons
        self.bouton6 = Button(root, text="Licence 1 Technic",command=self.licence1technique, font=("Arial", 14, 'bold'), cursor='hand2')
        self.bouton6.place(x=390, y=300)

        # les boutons GMP
        self.bouton7 = Button(root, text="Licence 3 GMP/GC",command=self.licence3gmp, font=("Arial", 14, 'bold'), cursor='hand2')
        self.bouton7.place(x=800, y=350)

        # les boutons
        self.bouton8 = Button(root, text="Licence 2 GMP/GC",command=self.licence2gmp, font=("Arial", 14, 'bold'), cursor='hand2')
        self.bouton8.place(x=600, y=350)

        # les boutons
        self.bouton9 = Button(root, text="Licence 1 GMP/GC",command=self.licence1gmp, font=("Arial", 14, 'bold'), cursor='hand2')
        self.bouton9.place(x=390, y=350)

        # les boutons journal
        self.bouton7 = Button(root, text="Licence 3 Journal",command=self.licence3journal,  font=("Arial", 14, 'bold'), cursor='hand2')
        self.bouton7.place(x=800, y=400)

        # les boutons
        self.bouton8 = Button(root, text="Licence 2 Journal",command=self.licence2journal,  font=("Arial", 14, 'bold'), cursor='hand2')
        self.bouton8.place(x=600, y=400)

        # les boutons
        self.bouton9 = Button(root, text="Licence 1 Journal",command=self.licence1journal, font=("Arial", 14, 'bold'), cursor='hand2')
        self.bouton9.place(x=390, y=400)

        # les boutons droit
        self.bouton7 = Button(root, text="Licence 3 Droit",command=self.licence3droit, font=("Arial", 14, 'bold'), cursor='hand2')
        self.bouton7.place(x=800, y=450)

        # les boutons
        self.bouton8 = Button(root, text="Licence 2 Droit",command=self.licence2droit, font=("Arial", 14, 'bold'), cursor='hand2')
        self.bouton8.place(x=600, y=450)

        # les boutons
        self.bouton9 = Button(root, text="Licence 1 Droit"  ,command=self.licence1droit,font=("Arial", 14, 'bold'), cursor='hand2')
        self.bouton9.place(x=390, y=450)
        
    def open_gestion_presence(self):

        presence_window = Toplevel(self.root)
        GestionPresenceg1(presence_window)

    def licence2gestion(self):
        presence_window = Toplevel(self.root)
        GestionPresenceg2(presence_window)

    def licence3gestion(self):
        presence_window = Toplevel(self.root)
        GestionPresenceg3(presence_window)

    def licence1droit(self):
        presence_window = Toplevel(self.root)
        GestionPresenced1(presence_window)

    def licence2droit(self):
        presence_window = Toplevel(self.root)
        GestionPresenced2(presence_window)

    def licence3droit(self):
        presence_window = Toplevel(self.root)
        GestionPresenced3(presence_window)

    def licence1gmp(self):
        presence_window = Toplevel(self.root)
        GestionPresencegm1(presence_window)

    def licence2gmp(self):
        presence_window = Toplevel(self.root)
        GestionPresencegm2(presence_window)

    def licence3gmp(self):
        presence_window = Toplevel(self.root)
        GestionPresencegm3(presence_window)

    def licence1journal(self):
        presence_window = Toplevel(self.root)
        GestionPresencej1(presence_window)

    def licence2journal(self):
        presence_window = Toplevel(self.root)
        GestionPresencej2(presence_window)

    def licence3journal(self):
        presence_window = Toplevel(self.root)
        GestionPresencej3(presence_window)

    def licence1technique(self):
        presence_window = Toplevel(self.root)
        GestionPresencet1(presence_window)

    def licence2technique(self):
        presence_window = Toplevel(self.root)
        GestionPresencet2(presence_window)

    def licence3technique(self):
        presence_window = Toplevel(self.root)
        GestionPresencet3(presence_window)

    def Gestion(self):
        presence_window = Toplevel(self.root)
        GestionEtudiants(presence_window)

if __name__ == "__main__":

    root = Tk()
    A1 = Home(root)
    root.mainloop()