import pandas as pd
from load_data import (
    load_amazon_sale,
    load_sale_report,
    load_international_sale,
    load_expense,
    load_may_2022,
    load_pl_march,
    load_cloud_warehouse,
)


def clean_amazon_sale():
    df = load_amazon_sale()
    
    # Rimuove colonne inutili o quasi completamente vuote
    df = df.drop(columns=["Unnamed: 22", "promotion-ids", "fulfilled-by", "index"], errors='ignore')

    # Conversione Date in formato datetime (giorno/mese/anno)
    # errors="coerce" trasforma date non valide in NaT
    df["Date"] = pd.to_datetime(df["Date"], dayfirst=True, errors="coerce")

    # Elimina righe critiche senza importo o valuta
    df = df.dropna(subset=["Amount", "currency"])

    # Converte Qty in intero, gestendo valori non numerici
    df["Qty"] = pd.to_numeric(df["Qty"], errors="coerce").fillna(0).astype(int)

    # Pulizia nomi colonne da eventuali spazi bianchi extra
    df.columns = df.columns.str.strip()

    # Sostituisce NaN in Courier Status con "Undelivered"
    df["Courier Status"] = df["Courier Status"].fillna("Undelivered")

    # Sostituisce NaN nelle colonne di spedizione con "Not selected"
    for col in ["ship-city", "ship-state", "ship-postal-code", "ship-country"]:
        df[col] = df[col].fillna("Not selected")

    return df


def clean_sale_report():
    df = load_sale_report()
    # Rimuove colonna indice e righe con valori nulli
    if "index" in df.columns: df = df.drop(columns=["index"])
    return df.dropna()


def clean_international_sale():
    df = load_international_sale()
    if "index" in df.columns: df = df.drop(columns=["index"])
    
    # Rimuove righe senza identificativo cliente
    df = df.dropna(subset=["CUSTOMER"])
    df["DATE"] = pd.to_datetime(df["DATE"], dayfirst=True, errors="coerce")
    return df


def clean_expense():
    df = load_expense()
    if "index" in df.columns: df = df.drop(columns=["index"])
    
    # Ridenominazione colonne per maggiore chiarezza tecnica
    df = df.rename(columns={
        "Recived Amount": "received_amount",
        "Unnamed: 1":     "received_note",
        "Expance":         "expense", # Correzione typo "Expense"
        "Unnamed: 3":     "expense_note",
    })
    return df.dropna(how="all")


def clean_may_2022():
    df = load_may_2022()  # carica il CSV grezzo

    df = df.drop(columns=["index"])  # rimuove la colonna indice ridondante

    # nessuna pulizia necessaria: nessun nullo né duplicato
    return df


def clean_pl_march():
    df = load_pl_march()  # carica il CSV grezzo

    df = df.drop(columns=["index"])  # rimuove la colonna indice ridondante

    # nessuna pulizia necessaria: nessun nullo né duplicato
    return df


def clean_cloud_warehouse():
    df = load_cloud_warehouse()
    if "index" in df.columns: df = df.drop(columns=["index"])
    
    # Mapping nomi colonne per facilitare l'analisi
    df = df.rename(columns={
        "Unnamed: 1": "shiprocket_note",
        "INCREFF":    "increff",
    })
    return df.dropna(how="all")

