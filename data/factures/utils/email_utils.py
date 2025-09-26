import os
import smtplib
from email.message import EmailMessage
from tkinter import messagebox, simpledialog
from dotenv import load_dotenv

load_dotenv()  # Charge les variables depuis un fichier .env

def envoyer_facture(factures_dir="factures"):
    """
    Envoie la dernière facture générée par email.

    Paramètres :
        factures_dir (str): Le dossier où se trouvent les factures PDF.
    """
    fichiers = sorted([
        f for f in os.listdir(factures_dir)
        if f.startswith("facture_") and f.endswith(".pdf")
    ])
    if not fichiers:
        messagebox.showinfo("Aucune facture", "Aucune facture disponible à envoyer")
        return

    dernier_fichier = os.path.join(factures_dir, fichiers[-1])

    destinataire = simpledialog.askstring("Email", "Adresse email du destinataire :")
    if not destinataire:
        return

    msg = EmailMessage()
    msg["Subject"] = "Votre facture JEEKS"
    msg["From"] = os.getenv("EMAIL_USER")
    msg["To"] = destinataire
    msg.set_content(
        "Bonjour,\n\nVeuillez trouver ci-joint votre facture.\n\nCordialement,\nJEEKS"
    )

    with open(dernier_fichier, "rb") as f:
        msg.add_attachment(
            f.read(),
            maintype="application",
            subtype="pdf",
            filename=os.path.basename(dernier_fichier)
        )

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(os.getenv("EMAIL_USER"), os.getenv("EMAIL_PASS"))
            smtp.send_message(msg)
        messagebox.showinfo("Succès", f"Facture envoyée à {destinataire}")
    except Exception as e:
        messagebox.showerror("Erreur", f"Échec de l'envoi : {e}")
