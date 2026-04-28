import pandas as pd

# Task 1 — Caricamento e ispezione
# Carica il CSV con pd.read_csv, usando parse_dates per le colonne data e gestendo correttamente l'encoding
# Esegui un'analisi esplorativa completa: shape, dtypes, null per colonna, duplicati
# Scrivi un commento nel codice che descrive in 3 righe "lo stato di salute" del dataset
df = pd.read_csv('Superstore.csv', encoding='latin-1', parse_dates=['Order Date', 'Ship Date'])
print(df.head())
print("- Shape: ", df.shape)
print("- dtypes: ", df.dtypes)
print("- null per colonna:", df.isnull().sum())
print("- duplicati:", df.duplicated().sum())

# Il dataset presenta 9994 righe e 21 colonne. Sono presenti valori stringa, interi, float ed datetime.
# Non sono presenti valori nulli per tutte le colonne e nessun duplicato.



# Task 2 — Colonne derivate
# Crea una colonna Shipping_Days: numero di giorni tra Order Date e Ship Date
# Crea una colonna Profit_Margin_Pct: (Profit / Sales) * 100, arrotondata a 2 decimali
# Crea una colonna Is_Loss: booleana, True se Profit < 0
print("\nTASK 2")
df = df.assign(Shipping_Days = (df['Ship Date'] - df['Order Date']).dt.days, 
               Profit_Margin_Pct = round((df['Profit'] / df['Sales']) * 100, 2), 
               Is_Loss = df['Sales'].apply(lambda x: True if x < 0 else False))
print(df)


# Task 3 — Top e Bottom performer
# Trova le top 10 città per fatturato totale (Sales)
# Trova le bottom 5 sotto-categorie per margine medio (Profit_Margin_Pct)
# Per entrambe, il risultato deve essere un DataFrame ordinato e leggibile
print("\nTASK 3")
sales = df.groupby('City').agg(total_sales = ('Sales', 'sum'))
sorted_top_10 = sales.sort_values(by='total_sales', ascending=False).head(10)
print(sorted_top_10)

average_margin = df.groupby('Sub-Category').agg(avg_margin = ('Profit_Margin_Pct', 'mean'))
bottom_5 = round(average_margin.sort_values(by='avg_margin', ascending=True).head(), 2)
print(bottom_5)


# Task 4 — Tabella pivot
# Crea una pivot table con:
# Righe: Region
# Colonne: Segment
# Valori: somma di Sales
# Valori NaN sostituiti con 0
# Aggiungi una colonna Totale che somma le tre colonne Segment
print("\nTASK 4")
pivot = round(df.pivot_table(values = 'Sales', index='Region', columns='Segment', aggfunc='sum', fill_value=0), 2)
pivot["Totale"] = pivot.sum(axis=1)
print('\n', pivot)

# Task 5 — Merge
# Costruisci a mano un DataFrame budget_regioni con colonne Region e Budget_Annuale (inventalo tu, con valori plausibili)
# Fai un LEFT JOIN tra il DataFrame originale e budget_regioni
# Crea una colonna % Budget Usato: Sales / Budget_Annuale * 100
# Raggruppa per Region e calcola la percentuale media di budget utilizzato
print("\nTASK 5")
budget_regioni = pd.DataFrame({'Region': ['East', 'West', 'South', 'Central'],
                               'Budget_Annuale': [45500, 63000, 35250, 95100]})
df_merged = pd.merge(df, budget_regioni, on='Region', how='left')
df_merged = df_merged.assign(Perc_Budget_Usato = (df_merged['Sales'] / df_merged['Budget_Annuale'] * 100)).round(2)

used_budget = round(df_merged.groupby('Region').agg(avg_used_budget = ('Perc_Budget_Usato', 'mean')), 2)
print(used_budget)


# Task 6 — Export
# Salva il DataFrame finale (con tutte le colonne derivate) in un file superstore_enriched.csv.
df_merged.to_csv('superstore_enriched.csv', index=False, encoding='latin-1')
