# services/preview_service.py

from tkinter import messagebox
from fpdf import FPDF
import os

def previsualiser_facture(lignes_facture):
    if not lignes_facture:
        messagebox.showwarning("Aucune ligne", "Ajoutez au moins une ligne de facture")
        return

    preview_pdf = FPDF()
    preview_pdf.add_page()
    preview_pdf.set_font("Helvetica", size=12)
    preview_pdf.cell(200, 10, text="Prévisualisation de la facture")
    preview_pdf.ln(10)

    for ref, designation, pu, qte, tva, total in lignes_facture:
        preview_pdf.cell(200, 10, text=f"{designation} - {qte} x {pu} = {total} EUR")

    preview_path = "factures/previsualisation_temp.pdf"
    preview_pdf.output(preview_path)

    try:
        if os.name == 'nt':
            os.startfile(preview_path)
        elif os.name == 'posix':
            import subprocess
            subprocess.run(['open' if os.uname().sysname == 'Darwin' else 'xdg-open', preview_path])
    except Exception as e:
        messagebox.showwarning("Erreur", f"Impossible d'ouvrir l'aperçu : {e}")
