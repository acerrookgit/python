import os
from fpdf import FPDF
from datetime import datetime

def generer_pdf_facture(client_nom, client_adresse, lignes_facture, numero_facture, date_facture, output_dir="factures"):
    """
    Génère un fichier PDF de facture.

    :param client_nom: Nom du client
    :param client_adresse: Adresse du client
    :param lignes_facture: Liste de tuples (ref, designation, pu, qte, tva, total)
    :param numero_facture: Numéro de la facture (ex: "2025-0001")
    :param date_facture: Date de la facture (objet datetime.date)
    :param output_dir: Dossier de sauvegarde
    :return: Chemin du fichier généré
    """

    os.makedirs(output_dir, exist_ok=True)

    total_ht = sum(l[5] for l in lignes_facture)
    total_tva = sum(l[5] * l[4] / 100 for l in lignes_facture)
    total_ttc = total_ht + total_tva

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    pdf.cell(200, 10, txt="JEEKS", ln=True)
    pdf.cell(200, 10, txt="1 bis rue des poiriers, 95360 Montmagny", ln=True)
    pdf.cell(200, 10, txt="SIRET : 89415664500018 - TVA : FR34894156645", ln=True)
    pdf.cell(200, 10, txt="CAPITAL : 1000 euros - jeeksit@gmail.com", ln=True)
    pdf.ln(5)
    pdf.cell(200, 10, txt=f"FACTURE n° {numero_facture} - Date : {date_facture.strftime('%d/%m/%Y')}", ln=True)
    pdf.ln(5)
    pdf.cell(200, 10, txt=f"Client : {client_nom}", ln=True)
    pdf.multi_cell(200, 10, txt=f"Adresse : {client_adresse}")
    pdf.ln(5)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(30, 10, "Ref", 1)
    pdf.cell(60, 10, "Désignation", 1)
    pdf.cell(20, 10, "PU", 1)
    pdf.cell(20, 10, "Qté", 1)
    pdf.cell(20, 10, "TVA", 1)
    pdf.cell(40, 10, "Total", 1, ln=True)
    pdf.set_font("Helvetica", size=12)

    for ref, designation, pu, qte, tva, total in lignes_facture:
        pdf.cell(30, 10, ref, 1)
        pdf.cell(60, 10, designation, 1)
        pdf.cell(20, 10, f"{pu:.2f}", 1)
        pdf.cell(20, 10, str(qte), 1)
        pdf.cell(20, 10, f"{tva:.0f}%", 1)
        pdf.cell(40, 10, f"{total:.2f}", 1, ln=True)

    pdf.ln(5)
    pdf.cell(200, 10, txt=f"SOUS-TOTAL : {total_ht:.2f} EUR", ln=True)
    pdf.cell(200, 10, txt=f"TAXE DE VENTE : {total_tva:.2f} EUR", ln=True)
    pdf.cell(200, 10, txt=f"TOTAL DÛ : {total_ttc:.2f} EUR", ln=True)
    pdf.ln(10)
    pdf.multi_cell(200, 10, txt="Conditions de paiement : Paiement sous 45 jours\n\nInformations bancaires :\nTitulaire : JEEKS\nIBAN : FR7630066109060002045330280\nBIC : CMCIFRPP")

    filename = os.path.join(output_dir, f"facture_{numero_facture}.pdf")
    pdf.output(filename)

    return filename, total_ht, total_tva, total_ttc
