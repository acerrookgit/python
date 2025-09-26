# app.py
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from fpdf import FPDF
import os
from fpdf import XPos, YPos
from datetime import datetime
import ui.client_form
import ui.historique
from database import dao
from utils.email_utils import envoyer_facture
from service.facture_service import generer_facture
from service.preview_service import previsualiser_facture

# Dossier de sauvegarde
os.makedirs("factures", exist_ok=True)

# Stockage temporaire
lignes_facture = []

def ouvrir_historique():
    ui.historique.HistoriqueFactures(root)

def ouvrir_gestion_clients():
    ui.client_form.ClientForm(root)

# Fonction pour ajouter une ligne
def ajouter_ligne():
    try:
        ref = entry_ref.get()
        designation = entry_designation.get()
        qte = int(entry_qte.get())
        pu = float(entry_pu.get())
        tva = float(entry_tva.get())
    except ValueError:
        messagebox.showerror("Erreur", "Veuillez entrer des valeurs valides")
        return
    total = round(qte * pu, 2)
    lignes_facture.append((ref, designation, pu, qte, tva, total))
    listbox.insert(tk.END, f"{designation} - {qte} x {pu} = {total} EUR")
    entry_ref.delete(0, tk.END)
    entry_designation.delete(0, tk.END)
    entry_qte.delete(0, tk.END)
    entry_pu.delete(0, tk.END)
    entry_tva.delete(0, tk.END)




# Interface graphique
root = tk.Tk()
root.title("Facturook - Générateur de factures")
root.geometry("700x700")

frame_client = ttk.LabelFrame(root, text="Client")
frame_client.pack(fill="x", padx=10, pady=5)

clients = dao.lister_clients()
client_dict = {f"{c[1]} ({c[0]})": c for c in clients}

combo_client = ttk.Combobox(frame_client, values=list(client_dict.keys()), state="readonly", width=48)
combo_client.set("Sélectionnez un client ou laissez vide")
combo_client.pack(padx=10, pady=2)

def remplir_infos_client(event):
    selection = combo_client.get()
    if selection in client_dict:
        _, nom, adresse, *_ = client_dict[selection]
        entry_client.delete(0, tk.END)
        entry_client.insert(0, nom)
        entry_adresse.delete(0, tk.END)
        entry_adresse.insert(0, adresse)

combo_client.bind("<<ComboboxSelected>>", remplir_infos_client)

entry_client = ttk.Entry(frame_client, width=50)  # pour les ajouts manuels
entry_client.pack(padx=10, pady=2)

entry_adresse = ttk.Entry(frame_client, width=50)
entry_adresse.pack(padx=10, pady=2)

frame_ligne = ttk.LabelFrame(root, text="Ajouter une ligne")
frame_ligne.pack(fill="x", padx=10, pady=5)

entry_ref = ttk.Entry(frame_ligne, width=10)
entry_ref.insert(0, "REF")
entry_ref.pack(side="left", padx=5)

entry_designation = ttk.Entry(frame_ligne, width=30)
entry_designation.insert(0, "Désignation")
entry_designation.pack(side="left", padx=5)

entry_qte = ttk.Entry(frame_ligne, width=5)
entry_qte.insert(0, "Qté")
entry_qte.pack(side="left", padx=5)

entry_pu = ttk.Entry(frame_ligne, width=10)
entry_pu.insert(0, "PU")
entry_pu.pack(side="left", padx=5)

entry_tva = ttk.Entry(frame_ligne, width=5)
entry_tva.insert(0, "TVA")
entry_tva.pack(side="left", padx=5)

tk.Button(frame_ligne, text="Ajouter", command=ajouter_ligne).pack(side="left", padx=10)

listbox = tk.Listbox(root, width=100)
listbox.pack(padx=10, pady=5)

tk.Button(root, text="Générer la facture PDF", command=lambda: generer_facture(
    entry_client.get(),
    entry_adresse.get(),
    lignes_facture,
    listbox
)).pack(pady=10)

btn_clients = tk.Button(root, text="Gestion des clients", command=ouvrir_gestion_clients)
btn_clients.pack(pady=5)

btn_historique = tk.Button(root, text="Historique des factures", command=ouvrir_historique)
btn_historique.pack(pady=5)

btn_envoyer_email = tk.Button(root, text="Envoyer la dernière facture par email", command=envoyer_facture)

btn_envoyer_email.pack(pady=5)


# Ajout du bouton dans l'interface Tkinter
tk.Button(root, text="Prévisualiser sans enregistrer",
          command=lambda: previsualiser_facture(lignes_facture)).pack(pady=5)

root.mainloop()
