import pandas as pd
from load_data import load_amazon_sale
import matplotlib.pyplot as plt
import seaborn as sns

# 4. *Esiste una correlazione tra lo sconto applicato e il profitto?* Come la interpreti?

# Carica il CSV grezzo (clean_amazon_sale droppa promotion-ids, quindi non va usato qui)
df = load_amazon_sale()
df.columns = df.columns.str.strip()  # rimuove spazi residui dai nomi colonna

# Manteniamo solo ordini effettivamente spediti e con quantità > 0
# per escludere cancellazioni e righe anomale
df = df[(df['Status'] == 'Shipped') & (df['Qty'] > 0)].copy()

# True se la cella promotion-ids contiene un codice promozione, False se è vuota (NaN)
df['has_promotion'] = df['promotion-ids'].notna()
# Proxy del profitto: ricavo per singola unità venduta
df['revenue_per_unit'] = df['Amount'] / df['Qty']

# --- Correlazione numerica ---
# .corr() richiede valori numerici: convertiamo il booleano in 0/1
df['has_promotion_int'] = df['has_promotion'].astype(int)
# Pearson tra has_promotion (0/1) e revenue_per_unit: equivale alla correlazione punto-biseriale
corr = df[['has_promotion_int', 'revenue_per_unit']].corr().loc['has_promotion_int', 'revenue_per_unit']
print(f'Correlazione promozione - ricavo per unità: {corr:.2f}')


# Tabella pivot: righe = categorie, colonne = con/senza promozione, valori = media revenue_per_unit
heatmap_data = (
    df.groupby(['Category', 'has_promotion'])['revenue_per_unit']
    .mean()
    .unstack()                                              # has_promotion diventa colonne (False/True)
    .rename(columns={False: 'Senza promozione', True: 'Con promozione'})
)

fig, ax = plt.subplots(figsize=(8, 6))
# annot=True scrive il valore numerico dentro ogni cella
# center=heatmap_data.values.mean() ancora il bianco alla media complessiva
sns.heatmap(heatmap_data, annot=True, fmt='.0f', cmap='YlOrRd',
            linewidths=0.5, ax=ax, cbar_kws={'label': 'Ricavo medio per unità (INR)'})
ax.set_title(f'Ricavo medio per unità: categoria × promozione (r = {corr:.2f})')
ax.set_xlabel('')
ax.set_ylabel('Categoria')
plt.tight_layout()
plt.show()



# "La categoria Dupatta appare priva di dati nella colonna 'Senza promozione' perché tutti e 3 
# gli ordini registrati nel periodo sono stati effettuati con una promozione attiva. Il campione 
# è troppo piccolo per trarre conclusioni affidabili.


# "Amazon PLCC Free-Financing Universal Merchant AAT-WNKTBO3K27EJC..."
# Sono promozioni di finanziamento (carte di credito Amazon, rateizzazioni) — non sconti sul prezzo. Il cliente paga lo stesso, 
# ma con condizioni di pagamento agevolate. L'Amount quindi non si abbassa.

# Cosa implica questo per la domanda 4?

# La correlazione che stai calcolando non è tra sconto e profitto, ma tra promozione finanziaria e ricavo. Questo vale da 
# scrivere nel markdown:

# "I codici promozione nel dataset Amazon rappresentano prevalentemente promozioni di finanziamento (es. carte di credito Amazon), 
# non sconti diretti sul prezzo. Di conseguenza il coefficiente r non misura l'impatto di un ribasso di prezzo, ma l'associazione tra offerte finanziarie e valore dell'ordine. I risultati mostrano che gli ordini con promozione tendono ad avere ricavi per unità leggermente superiori, coerentemente con il profilo di chi utilizza opzioni di finanziamento per acquisti di valore più alto."