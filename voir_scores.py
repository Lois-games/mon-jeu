import os
import sys
import tkinter as tk

# 1. D'ABORD la fonction
def chemin_ressource(nom_fichier):
    if getattr(sys, 'frozen', False):
        base = sys._MEIPASS
    else:
        base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, nom_fichier)

def charger_scores():
    try:
        with open(chemin_ressource("meilleurs_scores.py"), "r", encoding="utf-8") as f:
            for ligne in f:
                if ligne.strip().startswith("scores ="):
                    local = {}
                    exec(ligne, {}, local)
                    return sorted(local.get("scores", []), reverse=True)
    except:
        pass
    return []

# 2. ENSUITE la fenêtre
fenetre = tk.Tk()
fenetre.title("Meilleurs scores")
fenetre.geometry("350x400")
fenetre.configure(bg="#FF8C32")

# 3. ET ENFIN l'icône
try:
    fenetre.iconbitmap(chemin_ressource("icone.ico"))
except:
    pass

tk.Label(fenetre, text="🏆 SCORES", font=("Arial", 18, "bold"), bg="#FF8C32", fg="white").pack(pady=20)

scores = charger_scores()
if len(scores) == 0:
    tk.Label(fenetre, text="Aucun score pour l'instant", font=("Arial", 14), bg="#FF8C32", fg="white").pack(pady=20)
else:
    for i, s in enumerate(scores[:10]):
        medal = "🥇" if i == 0 else "🥈" if i == 1 else "🥉" if i == 2 else f"{i+1}."
        tk.Label(fenetre, text=f"{medal}  {s}", font=("Arial", 16), bg="#FF8C32", fg="white").pack(pady=5)

tk.Button(fenetre, text="Fermer", font=("Arial", 14), command=fenetre.destroy).pack(pady=30)
fenetre.mainloop()