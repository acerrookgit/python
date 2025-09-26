import tkinter as tk
from tkinter import ttk, messagebox




class HistoriqueFactures(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.ouvrir_facture = None
        self.title("Historique des factures")
        self.geometry("800x400")

        self.tree = ttk.Treeview(self, columns=("Numéro", "Date", "Client", "Total TTC", "PDF"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        btn_ouvrir = tk.Button(self, text="Ouvrir facture", command=self.ouvrir_facture)
        btn_ouvrir.pack(pady=5)

        self.charger_factures()

    def charger_factures(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        factures = dao.lister_factures()
