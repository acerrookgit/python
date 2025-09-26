# db/dao.py
import mysql.connector
from data.factures import config
from data.factures.config import DB_CONFIG


def get_connection():
    return mysql.connector.connect(**DB_CONFIG)
def lister_factures():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT f.id, f.numero, f.date_facture, c.nom, f.total_ttc, f.pdf_path
        FROM factures f
        LEFT JOIN clients c ON f.client_id = c.id
        ORDER BY f.date_facture DESC
    """)
    factures = cursor.fetchall()
    cursor.close()
    conn.close()
    return factures

def lister_clients():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clients ORDER BY nom")
    clients = cursor.fetchall()
    cursor.close()
    conn.close()
    return clients



def ajouter_client(nom, adresse, siret, tva, email):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO clients (nom, adresse, siret, tva, email) VALUES (%s, %s, %s, %s, %s)",
        (nom, adresse, siret, tva, email)
    )
    conn.commit()
    client_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return client_id

def ajouter_facture(numero, date_facture, client_id, total_ht, total_tva, total_ttc, pdf_path):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO factures (numero, date_facture, client_id, total_ht, total_tva, total_ttc, pdf_path) VALUES (%s, %s, %s, %s, %s, %s, %s)",
        (numero, date_facture, client_id, total_ht, total_tva, total_ttc, pdf_path)
    )
    conn.commit()
    facture_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return facture_id

def ajouter_ligne_facture(facture_id, ref, designation, qte, pu, tva):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO lignes_facture (facture_id, ref, designation, qte, pu, tva) VALUES (%s, %s, %s, %s, %s, %s)",
        (facture_id, ref, designation, qte, pu, tva)
    )
    conn.commit()
    cursor.close()
    conn.close()
