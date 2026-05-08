import tkinter as tk

def ajouter_texte(caractere):
    # Ajoute le caractère dans l'affichage
    affichage.insert(tk.END, caractere)

def calculer():
    try:
        expression = affichage.get("1.0", tk.END).strip()
        resultat = eval(expression)  # ⚠ eval pour simplifier, à éviter en production
        affichage.delete("1.0", tk.END)
        affichage.insert(tk.END, str(resultat))
    except Exception:
        affichage.delete("1.0", tk.END)
        affichage.insert(tk.END, "Erreur")

def effacer():
    affichage.delete("1.0", tk.END)
def decimal_vers_binaire():
    try:
        valeur = int(affichage.get("1.0", tk.END).strip())
        affichage.delete("1.0", tk.END)
        affichage.insert(tk.END, bin(valeur)[2:])
    except:
        affichage.delete("1.0", tk.END)
        affichage.insert(tk.END, "Erreur")

def decimal_vers_hexadecimal():
    try:
        valeur = int(affichage.get("1.0", tk.END).strip())
        affichage.delete("1.0", tk.END)
        affichage.insert(tk.END, hex(valeur)[2:])
    except:
        affichage.delete("1.0", tk.END)
        affichage.insert(tk.END, "Erreur")

def decimal_vers_octal():
    try:
        valeur = int(affichage.get("1.0", tk.END).strip())
        affichage.delete("1.0", tk.END)
        affichage.insert(tk.END, oct(valeur)[2:])
    except:
        affichage.delete("1.0", tk.END)
        affichage.insert(tk.END, "Erreur")

def binaire_vers_decimal():
    try:
        valeur = affichage.get("1.0", tk.END).strip()
        affichage.delete("1.0", tk.END)
        affichage.insert(tk.END, str(int(valeur, 2)))
    except:
        affichage.insert(tk.END, "Erreur")

def hexadecimal_vers_decimal():
    try:
        valeur = affichage.get("1.0", tk.END).strip()
        affichage.delete("1.0", tk.END)
        affichage.insert(tk.END, str(int(valeur, 16)))
    except:
        affichage.insert(tk.END, "Erreur")

def octal_vers_decimal():
    try:
        valeur = affichage.get("1.0", tk.END).strip()
        affichage.delete("1.0", tk.END)
        affichage.insert(tk.END, str(int(valeur, 8)))
    except:
        affichage.insert(tk.END, "Erreur")
# Fenêtre principale
fenetre = tk.Tk()
fenetre.title("Calculatrice Tkinter")
fenetre.configure(bg="#2C3E50")
# Zone d'affichage
affichage = tk.Text(fenetre, height=2, width=20, font=("Arial", 16), bg="#ECF0F1",fg="#2C3E50",bd=5,
    relief="ridge")
affichage.grid(row=0, column=0, columnspan=4)

# Boutons chiffres et opérations
boutons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("+", 4, 2), ("=", 4, 3),
]

for (texte, ligne, colonne) in boutons:
    if texte == "=":
        btn = tk.Button(fenetre, text=texte, width=5, height=2, bg="#27AE60",fg="white",
            font=("Arial", 12, "bold"), command=calculer)
    elif texte in ["+", "-", "*", "/"]:
        btn = tk.Button(
            fenetre,
            text=texte,
            width=5,
            height=2,
            bg="#E67E22",  
            fg="white",
            font=("Arial", 12, "bold"),
            command=lambda t=texte: ajouter_texte(t)
        )
    else:
        btn = tk.Button(fenetre, text=texte, width=5, height=2, bg="#34495E",fg="white",font=("Arial", 12),command=lambda t=texte: ajouter_texte(t))
    btn.grid(row=ligne, column=colonne, padx=5, pady=5)

# Bouton effacer
btn_clear = tk.Button(fenetre, text="C", width=5, height=2,bg="#E74C3C",fg="white",font=("Arial", 12, "bold"), command=effacer)
btn_clear.grid(row=8, column=0, columnspan=4, sticky="we", padx=5, pady=5)

btn_bin =tk.Button(fenetre, text="Dec → Bin",width=8, height=2, bg="#E67E22", fg="white",font=("Arial", 9), command=decimal_vers_binaire)
btn_bin.grid(row=5, column=0)

btn_hex = tk.Button(fenetre, text="Dec → Hex",width=8, height=2, bg="#E67E22", fg="white",font=("Arial", 9), command=decimal_vers_hexadecimal)
btn_hex.grid(row=5, column=1)

btn_oct = tk.Button(fenetre, text="Dec → Oct",width=8, height=2, bg="#E67E22", fg="white",font=("Arial", 9), command=decimal_vers_octal)
btn_oct.grid(row=5, column=2)

btn_bin_dec = tk.Button(fenetre, text="Bin → Dec",width=8, height=2,bg="#27AE60", fg="white",font=("Arial", 9),  command=binaire_vers_decimal)
btn_bin_dec.grid(row=6, column=0)

btn_hex_dec = tk.Button(fenetre, text="Hex → Dec",width=8, height=2,bg="#27AE60", fg="white",font=("Arial", 9),  command=hexadecimal_vers_decimal)
btn_hex_dec.grid(row=6, column=1)

btn_oct_dec = tk.Button(fenetre, text="Oct → Dec",width=8, height=2,bg="#27AE60", fg="white",font=("Arial", 9), command=octal_vers_decimal)
btn_oct_dec.grid(row=6, column=2)
fenetre.mainloop()
