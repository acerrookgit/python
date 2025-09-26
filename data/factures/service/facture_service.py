# services/facture_service.py

from tkinter import messagebox
from datetime import datetime
import os
from data.factures.database import dao
from data.factures.utils.pdf_utils import generer_pdf_facture

def generer_facture(client_nom, client_adresse, lignes_facture, listbox):
    if not lignes_facture:
        messagebox.showwarning("Aucune ligne", "Ajoutez au moins une ligne de facture")
        return

    client_nom = client_nom.strip()
    client_adresse = client_adresse.strip()
    if not client_nom:
        messagebox.showerror("Erreur", "Le nom du client est obligatoire")
        return

    # Vérifier si le client existe déjà
    clients = dao.lister_clients()
    client = next((c for c in clients if c[1].lower() == client_nom.lower()), None)
    if client is None:
        client_id = dao.ajouter_client(client_nom, client_adresse, "", "", "")
    else:
        client_id = client[0]

    date_facture = datetime.now().date()
    numero = f"2025-{len(os.listdir('factures')) + 1:04d}"

    # Génération du PDF
    filename, total_ht, total_tva, total_ttc = generer_pdf_facture(
        client_nom=client_nom,
        client_adresse=client_adresse,
        lignes_facture=lignes_facture,
        numero_facture=numero,
        date_facture=date_facture
    )

    # Enregistrement en base
    facture_id = dao.ajouter_facture(numero, date_facture, client_id, total_ht, total_tva, total_ttc, filename)
    for ref, designation, pu, qte, tva, total in lignes_facture:
        dao.ajouter_ligne_facture(facture_id, ref, designation, qte, pu, tva)

    messagebox.showinfo("Succès", f"Facture générée : {filename}")
    lignes_facture.clear()
    listbox.delete(0, "end")
