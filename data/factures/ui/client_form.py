import tkinter as tk
from tkinter import ttk, messagebox


class ClientForm(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Gestion des clients")
        self.geometry("700x500")

        self.tree = ttk.Treeview(self, columns=("Nom", "Adresse", "Code Postal", "Ville", "Pays", "SIRET", "TVA", "Email"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        frame_form = ttk.Frame(self)
        frame_form.pack(fill="x", padx=5, pady=5)

        ttk.Label(frame_form, text="Nom").grid(row=0, column=0, sticky="w")
        self.entry_nom = ttk.Entry(frame_form)
        self.entry_nom.grid(row=0, column=1, sticky="ew")

        ttk.Label(frame_form, text="Adresse").grid(row=1, column=0, sticky="w")
        self.entry_adresse = ttk.Entry(frame_form)
        self.entry_adresse.grid(row=1, column=1, sticky="ew")

        ttk.Label(frame_form, text="Code Postal").grid(row=2, column=0, sticky="w")
        self.entry_code_postal = ttk.Entry(frame_form)
        self.entry_code_postal.grid(row=2, column=1, sticky="ew")

        ttk.Label(frame_form, text="Ville").grid(row=3, column=0, sticky="w")
        self.entry_ville = ttk.Entry(frame_form)
        self.entry_ville.grid(row=3, column=1, sticky="ew")

        ttk.Label(frame_form, text="Pays").grid(row=4, column=0, sticky="w")
        self.entry_pays = ttk.Entry(frame_form)
        self.entry_pays.grid(row=4, column=1, sticky="ew")

        ttk.Label(frame_form, text="SIRET").grid(row=5, column=0, sticky="w")
        self.entry_siret = ttk.Entry(frame_form)
        self.entry_siret.grid(row=5, column=1, sticky="ew")

        ttk.Labe
