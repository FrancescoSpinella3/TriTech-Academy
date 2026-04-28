# 1. In Python, cosa succede se assegni un numero a una variabile che prima conteneva una stringa?
## il valore della variabile viene sovrascritto

# 2. Quale parola chiave Python corrisponde al NULL di SQL per indicare l'assenza di un dato?
## None


# 3. Quale struttura dati useresti per rappresentare una singola riga di un cliente con ID, Nome e MRR?
## Dizionario 
## customer = {"ID": 10,"Nome": "Mario", "MRR": 1200.0}


# 4. A cosa serve l'istruzione continue in un ciclo for?
## Salta all'iterazione successiva


# 5. Se un attributo di un cliente (es. il piano) cambia e vogliamo mantenere la storia completa aggiungendo una nuova riga e "chiudendo" quella vecchia, quale strategia stiamo usando?
## 

# 6. Perché un analista usa il blocco try-except durante un processo ETL?
## Si utilizza  il blocco try-except per gestire errori durante l'esecuzione del programma e che esso si arresti


# 7. Quale tra questi nomi di variabile è valido in Python? A) 2_mrr_cliente  B) total-mrr C) total_mrr
## C


# Esercizio 1: La Calcolatrice Statistica (30 min)
# Invece di una calcolatrice standard, creiamone una utile per un analista.
# Obiettivo: Creare una funzione chiamata calcolatrice_kpi che accetti tre parametri: valore1, valore2 e operazione.
# 1. Operazioni ammesse:
# - "somma": restituisce la somma dei due valori.
# * "delta": restituisce la differenza percentuale tra valore1 (nuovo) e valore2 (vecchio). Formula: $\frac{(v1 - v2)}{v2}$.
# * "rapporto": restituisce valore1 / valore
# 2. Gestione Errori: Usa un blocco try-except per gestire la divisione per zero se valore2 è 0.

def calcolatrice_kpi(valore1, valore2, operazione):
    try:
        if (operazione == "somma"):
            return valore1 + valore2
        elif (operazione == "delta"):
            return (valore1 - valore2) / valore2
        elif (operazione == "rapporto"):
            return valore1 / valore2
        else:
            return "Operazione non valida"
    except ZeroDivisionError:
        return "Impossibile dividere per zero"

def main():

    operazione = input("Inserisci operazione: ").strip().lower()
    val1 = float(input("Inserisci primo valore: "))
    val2 = float(input("Inserisci secondo valore: "))

    result = calcolatrice_kpi(val1, val2, operazione)
    print(f"{result:.2f}")


if __name__  == "__main__":
    main()
