import pandas as pd
from load_data import load_amazon_sale
from clean_data import clean_amazon_sale
import matplotlib.pyplot as plt

### Sezione 3 — Analisi della Profittabilità

# 3. *Quali sono i top 5 prodotti per margine netto?* E i bottom 5?

# Caricamento e piulizia del dataset
df_amazon = load_amazon_sale()
df_amazon = clean_amazon_sale()

# Solo ordini non annullati/cancellati con quantità > 0
df_vendite = df_amazon[(df_amazon['Status'] != 'Cancelled') & (df_amazon['Qty'] > 0)].copy()

# Proxy del margine netto: ricavo per unità venduta.
# Il file P&L usa un formato SKU incompatibile con Amazon (join impossibile),
# quindi usiamo Amount/Qty come stima del margine — più alto = prodotto più redditizio.
df_vendite['Ricavo_Unitario'] = df_vendite['Amount'] / df_vendite['Qty']

# Raggruppiamo per SKU e calcoliamo le metriche di performance per ogni prodotto
perf = (
    df_vendite.groupby('SKU').agg(
        Categoria=('Category', 'first'),          # tipo di capo (es. kurta, Set)
        Style=('Style', 'first'),                 # codice linea prodotto (es. JNE3798)
        Size=('Size', 'first'),                   # taglia prevalente per quel SKU
        Pezzi_Venduti=('Qty', 'sum'),             # totale unità vendute
        Margine_Medio_Unitario=('Ricavo_Unitario', 'mean'),  # ricavo medio per singola unità
        Ricavo_Totale=('Amount', 'sum'),          # ricavo complessivo generato dallo SKU
    )
    .query('Pezzi_Venduti >= 5')   # escludiamo SKU con poche vendite: troppo poco affidabili statisticamente
    .reset_index()                 # riporta SKU da indice a colonna normale
)

# Costruiamo un'etichetta leggibile in formato "Categoria – Style (Taglia)"
# perché il dataset non ha un campo "nome prodotto" esplicito
perf['Nome'] = perf['Categoria'] + ' – ' + perf['Style'] + ' (' + perf['Size'] + ')'

top5 = perf.nlargest(5,  'Ricavo_Totale')   # i 5 SKU con ricavo totale più alto
bot5 = perf.nsmallest(5, 'Ricavo_Totale')   # i 5 SKU con ricavo totale più basso

print("TOP 5 prodotti per ricavo netto totale:")
print(top5[['Nome', 'Pezzi_Venduti', 'Margine_Medio_Unitario', 'Ricavo_Totale']].to_string(index=False))
print("\nBOTTOM 5 prodotti per ricavo netto totale:")
print(bot5[['Nome', 'Pezzi_Venduti', 'Margine_Medio_Unitario', 'Ricavo_Totale']].to_string(index=False))

# Uniamo top5 e bot5 in un unico DataFrame per disegnarli nello stesso grafico
combined = pd.concat([top5.assign(Gruppo='Top 5'), bot5.assign(Gruppo='Bottom 5')])
colors = ['#2ecc71'] * 5 + ['#e74c3c'] * 5   # verde per i top, rosso per i bottom

fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.barh(combined['Nome'], combined['Ricavo_Totale'], color=colors)  # barre orizzontali
ax.bar_label(bars, fmt='%.0f', padding=4, fontsize=8)   # valore numerico a fine barra
ax.set_xlabel('Ricavo Totale — proxy margine netto (INR)')
ax.set_title('Top 5 e Bottom 5 prodotti per ricavo totale (ordini spediti, Qty ≥ 5)')
plt.tight_layout()   # evita che le etichette Y vengano tagliate
plt.show()


# Osservazioni

# Analizzando il grafico possiamo notare un dominio delle categorie Set e Western Dress.
# I prodotti che generano il valore maggiore non sono singoli pezzi economici, ma articoli di fascia più alta:
# - Il Set - J0230 (M) performa più di tutti assoluto con 483.611 INR.
# - Si nota una forte consistenza nei Western Dress (JNE3797), che occupano tre posizioni su cinque (taglie L, M, S).
#     Questo ci dice che il modello JNE3797 è il modello più venduto indipendentemente della taglia.

# La categoria Kurta è quella che vende molto meno rispetto.
# Molti di questi prodotti hanno taglia XL e XS.

# Taglie Centrali (M, L, S): Sono quelle che spingono il fatturato.

# Taglie XL: Compaiono due volte nel Bottom 5. Questo è un segnale d'allarme: 
# se questi prodotti occupano spazio in magazzino (Cloud Warehouse) ma generano meno di 1.400 INR totali, 
# i costi di stoccaggio potrebbero star mangiando tutto il profitto.

# Suggerimenti strategici:
# Focus sul Design JNE3797: Data la popolarità del "Western Dress", varrebbe la pena testare nuove varianti di colore o 
# tessuti per questo specifico modello.

# Liquidazione Bottom 5: I prodotti in rosso hanno un ricavo quasi nullo. Potrebbe essere opportuno applicare sconti 
# aggressivi (flash sales) per liberare spazio in magazzino 
# per i "Set" e i "Western Dress".

# Ottimizzazione Inventario: Prima di riordinare i Kurta JNE3427 o JNE2009, 
# bisogna analizzare se il basso ricavo dipenda da mancanza di domanda o da 
# problemi di visibilità sulla piattaforma.