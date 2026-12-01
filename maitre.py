import pygame  # pour que PyInstaller l'emballe
import os
import sys
import tkinter as tk
import runpy
import traceback
import tkinter.messagebox as messagebox
# 1. D'ABORD la fonction, tout en haut
def chemin_ressource(nom_fichier):
    if getattr(sys, 'frozen', False):
        base = sys._MEIPASS
    else:
        base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, nom_fichier)

def lancer_jeu():
    fenetre.withdraw()
    try:
        runpy.run_path(chemin_ressource("jeu2.py"), run_name="__main__")
    except SystemExit:
        pass
    except Exception as e:
        # Ça, ça va te montrer pourquoi ça ne marche pas
        messagebox.showerror("Erreur jeu", f"{e}\n\n{traceback.format_exc()}")
    fenetre.deiconify()

def lancer_scores():
    fenetre.withdraw()
    try:
        runpy.run_path(chemin_ressource("voir_scores.py"), run_name="__main__")
    except SystemExit:
        pass
    except Exception as e:
        messagebox.showerror("Erreur scores", f"{e}\n\n{traceback.format_exc()}")
    fenetre.deiconify()

# 2. ENSUITE on crée la fenêtre
fenetre = tk.Tk()
fenetre.title("Attrape les étoiles")
fenetre.geometry("400x500")
fenetre.configure(bg="#FF8C32")

# 3. ET ENFIN on met l'icône, après la fenêtre
try:
    fenetre.iconbitmap(chemin_ressource("icone.ico"))
except:
    try:
        from PIL import Image, ImageTk
        img_icone = Image.open(chemin_ressource("joueur.png"))
        photo_icone = ImageTk.PhotoImage(img_icone)
        fenetre.iconphoto(True, photo_icone)
        fenetre._icone = photo_icone
    except:
        pass

tk.Label(fenetre, text="ATTRAPE LES ÉTOILES", font=("Arial", 22, "bold"), bg="#FF8C32", fg="white").pack(pady=30)

try:
    from PIL import Image, ImageTk
    img = Image.open(chemin_ressource("joueur.png"))
    img = img.resize((120, 120))
    photo = ImageTk.PhotoImage(img)
    label_img = tk.Label(fenetre, image=photo, bg="#FF8C32")
    label_img.image = photo
    label_img.pack(pady=10)
except:
    pass

tk.Button(fenetre, text="🎮  JOUER", font=("Arial", 20, "bold"), bg="#00C853", fg="white", width=20, height=2, command=lancer_jeu).pack(pady=15)
tk.Button(fenetre, text="🏆  MEILLEURS SCORES", font=("Arial", 14, "bold"), bg="#FFD600", fg="black", width=22, height=2, command=lancer_scores).pack(pady=15)

fenetre.mainloop()