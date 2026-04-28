# Modulo 5: Challenge Finale: Mini-ETL (1 Ora)
# Scenario: Hai ricevuto una lista di MRR "sporca" dal sistema sorgente: dirty_mrr = [120, "80", 0, "N/A", 50, None].
# Obiettivo: Calcolare la media MRR evitando che lo script vada in crash.
# - Inizializza total_mrr = 0 e count = 0.
# - Usa un ciclo for con un blocco try-except all'interno.
# - Tenta di convertire ogni elemento in float().
# - Se la conversione riesce, sommalo a total_mrr e incrementa count.
# - Se incontri un errore (es. ValueError per "N/A"), usa continue per saltare il record e stampare un avviso.
# - Gestisci il caso in cui count sia zero (per evitare ZeroDivisionError) usando un if finale per stampare la media.

dirty_mrr = [120, "80", 0, "N/A", 50, None]

total_mrr = 0 # somma gli mrr
count = 0 # count mrr

# effettua la conversione dei dati
for mrr in dirty_mrr:
    try:
        total_mrr += float(mrr)
        count += 1
    except (ValueError, TypeError):
        print("Impossibile convertire il valore")
        continue

# controlla che oil count non sia 0 prima di fare la media
if count == 0:
    print("Impossibile dividere per 0")
else:
    avg_mrr = total_mrr / count

print(avg_mrr) # stampa la media









