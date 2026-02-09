from tkinter import *
from tkinter import messagebox, simpledialog, Menu
from PIL import Image, ImageTk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from tkinter import ttk
import sys,os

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
class Page:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestion des Etudiants")
        self.resource_path=resource_path
        try:
            self.root.iconbitmap(resource_path("images/geek.ico"))
        except Exception as e:
            print(f"Erreur lors du chargement de l'icône : {e}")
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        self.root.geometry('%dx%d' % (screen_width, screen_height))
        self.root.configure(bg='#1F4E79')

        # Frame haut
        hautframe = Frame(self.root, bg="#1E1F4B", relief='groove')
        hautframe.place(relx=0, rely=0, relwidth=1, relheight=0.1)
        hautext = Label(self.root, text="Systeme des Gestions de Etudiants", fg='white', bg='#1E1F4B', font=("ubuntu", 25, 'bold'))
        hautext.pack(padx=5, pady=20)

        menu_icon_img = Image.open("Images/bg.png").resize((70, 70), Image.Resampling.LANCZOS)
        self.menu_icon = ImageTk.PhotoImage(menu_icon_img)

        # Frame gauche
        lefframe = Frame(self.root, relief='groove', bg='#2A2F66')
        lefframe.place(relx=0, rely=0.1, relwidth=0.2, relheight=0.9)

        # Frame droite
        rightFrame = Frame(self.root, relief='groove', bg='#FFFFFF')
        rightFrame.place(relx=0.2, rely=0.1, relwidth=0.8, relheight=0.9)

        # Create main menu
        main_menu = Menu(self.root)
        submenu = Menu(main_menu, tearoff=0, font=('ubuntu', 15,))
        submenu.add_command(label='Inscription', command=self.inscription)
        submenu.add_command(label='Desinscription', command=self.inscription)
        submenu.add_command(label='Formation', command=self.inscription)
        main_menu.add_cascade(label="Menu", menu=submenu)

        self.root.config(menu=main_menu)

        # Matplotlib figure
        fig, ax = plt.subplots(figsize=(8, 5))
        ax.plot([1, 2, 3, 4], [10, 20, 15, 25], marker='o')
        ax.set_title("Exemple de graphique")
        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        canvas = FigureCanvasTkAgg(fig, master=rightFrame)
        canvas.draw()
        canvas.get_tk_widget().pack(expand=True, fill='both')

        texbut = Label(lefframe, text="Dashboard", bg="#1AC8ED", fg="white", font=("Arial", 20, 'bold'), width=21, height=2)
        texbut.pack(padx=5, pady=20)

        # Charger les icônes pour les boutons
        self.home_icon = ImageTk.PhotoImage(Image.open("Images/home.jpeg").resize((24, 24), Image.Resampling.LANCZOS))
        self.cours_icon = ImageTk.PhotoImage(Image.open("Images/cours.jpeg").resize((24, 24), Image.Resampling.LANCZOS))
        self.echelle_icon = ImageTk.PhotoImage(Image.open("Images/echelle.png").resize((24, 24), Image.Resampling.LANCZOS))
        self.suivi_icon = ImageTk.PhotoImage(Image.open("Images/suivi.png").resize((24, 24), Image.Resampling.LANCZOS))

        button_style = {
            "font": ('Arial', 15, 'bold'),
            "bg": "#1E09AA",
            "fg": "white",
            "cursor": 'hand2',
            "anchor": "w",
            "compound": 'left',
            "padx": 10
        }

        homebut = Button(lefframe, text=' Home', image=self.home_icon, command=self.GestionHome, **button_style,bd=0)
        homebut.pack(fill='x', padx=10, pady=(40, 40), ipady=5)
        coursbut = Button(lefframe, text=' Cours', image=self.cours_icon, command=self.GestionCours, **button_style,bd=0)
        coursbut.pack(fill='x', padx=10, pady=40, ipady=5)
        echbutt = Button(lefframe, text=' Echelle', image=self.echelle_icon, command=self.GestionEchelle, **button_style,bd=0)
        echbutt.pack(fill='x', padx=10, pady=40, ipady=5)
        suivibut = Button(lefframe, text=' Suivi', image=self.suivi_icon, command=self.GestionSuivi, **button_style,bd=0)
        suivibut.pack(fill='x', padx=10, pady=40, ipady=5)
        
        
        
        
""" 
    def inscription(self):
        e1= compile(open("inscription.py").read(), "inscription.py", "exec")
        exec(e1)

    def GestionHome(self):
        e2 = compile(open("Home.py").read(), "Home.py", "exec")
        exec(e2)

    def GestionCours(self):
        e3 = compile(open("Cours.py").read(), "Cours.py", "exec")
        exec(e3)

    def GestionEchelle(self):
        e = compile(open("Echelle.py").read(), "Echelle.py", "exec")
        exec(e)

    def GestionSuivi(self):
        e4 = compile(open("Suivi.py").read(), "Suivi.py", "exec")
        exec(e4)
        """
if __name__=="main":
    root = Tk()
    A1 = Page(root)
    root.mainloop()
