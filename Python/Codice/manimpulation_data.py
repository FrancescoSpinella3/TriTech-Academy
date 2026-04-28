# Modulo 3: Manipolazione Dati e Strutture (45 min)
# Esercizio A: Il simulatore OLTP
# Crea una lista chiamata raw_data contenente 5 dizionari. Ogni dizionario deve rappresentare un cliente con: id, company, 
# plan (Starter, Pro, Enterprise), mrr e country.
# - Aggiungi un sesto cliente usando .append().
# - Usa lo slicing per creare una nuova lista top_3 con i primi tre clienti della lista
# - Crea un Set chiamato unique_countries partendo dalla lista per ottenere l'elenco dei paesi senza duplicati 
#  (simile a SELECT DISTINCT).
# Esercizio B: Accesso e Trasformazione
# - Stampa il nome della company del secondo cliente nella lista.
# - Modifica il plan del terzo cliente da "Starter" a "Pro" (Simulazione SCD Tipo 1 ).

# Customer list
customers = [
    {"id": 1, "company": "Google", "plan": "Enterprise", "MRR": 12, "country": "US"},
    {"id": 2, "company": "Amazon", "plan": "Enterprise", "MRR": 65, "country": "IT"},
    {"id": 3, "company": "Netflix", "plan": "Starter", "MRR": 145, "country": "EN"},
    {"id": 4, "company": "Microsoft", "plan": "Pro", "MRR": 30, "country": "US"},
    {"id": 5, "company": "Apple", "plan": "Starter", "MRR": 51, "country": "FR"},
]

# for customer in customers:
#     print(customer)

# - Aggiungi un sesto cliente usando .append().
customers.append({"id": 6, "company": "Spotify", "plan": "Pro", "MRR": 11200.45, "country": "IT"})
# for customer in customers:
#     print(customer)


# - Usa lo slicing per creare una nuova lista top_3 con i primi tre clienti della lista
# top_3 = customers[0:3]
# for c in top_3:
#     print(c)


# - Crea un Set chiamato unique_countries partendo dalla lista per ottenere l'elenco dei paesi senza duplicati 
# unique_countries = set()

# for customer in customers:
#     unique_countries.add(customer["country"])

# print(unique_countries)


# - Stampa il nome della company del secondo cliente nella lista.
# print(customers[1]["company"])


# - Modifica il plan del terzo cliente da "Starter" a "Pro" (Simulazione SCD Tipo 1 ).
# customers[2]["plan"] = "Pro"

# for customer in customers:
#     print(customer)


# Modulo 4: Controllo del Flusso e KPI (1 Ora)
# Esercizio C: Logica di Segmentazione
# Scrivi un ciclo for che iteri su raw_data e:
# - Calcoli il MRR Totale della compagnia.
# - Applichi una logica if-elif-else per stampare:
# 1. "High Value" se l'MRR è > 100.
# 2. "Mid Value" se l'MRR è tra 50 e 100.
# 3. "Low Value" se l'MRR è < 50.
# Esercizio D: Simulazione SCD Tipo 2
# Crea una variabile new_plan = "Enterprise". Scrivi una logica che confronti il piano attuale di un cliente con new_plan:
# - Se sono diversi, stampa "Azione: Chiudi record vecchio e inserisci nuovo".
# - Se sono uguali, usa pass o stampa "Nessun cambiamento".


# - Applichi una logica if-elif-else per stampare:
# 1. "High Value" se l'MRR è > 100.
# 2. "Mid Value" se l'MRR è tra 50 e 100.
# 3. "Low Value" se l'MRR è < 50.

# for customer in customers:
#     if customer["MRR"] >= 100:
#         print(f"{customer["company"]} MRR: High Value")
#     elif customer["MRR"] >= 100 and customer["MRR"] <= 100:
#         print(f"{customer["company"]} MRR: Mid Value")
#     else:
#         print(f"{customer["company"]} MRR: Low Value")


# Esercizio D: Simulazione SCD Tipo 2
# Crea una variabile new_plan = "Enterprise". Scrivi una logica che confronti il piano attuale di un cliente con new_plan:
# - Se sono diversi, stampa "Azione: Chiudi record vecchio e inserisci nuovo".
# - Se sono uguali, usa pass o stampa "Nessun cambiamento".
new_plan = "Enterprise"

for customer in customers:
    if customer["plan"] == new_plan:
        print("Nessun cambiamento")
    else:
        customers.append(
            {"plan": new_plan, "flag": "isActive"}
        )

for customer in customers:
    print(customer)
