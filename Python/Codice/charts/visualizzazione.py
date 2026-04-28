import matplotlib.pyplot as plt
import matplotlib.dates as mtdt
import seaborn as sns
import pandas as pd

df = pd.read_csv('superstore_enriched.csv', encoding='latin-1', parse_dates=['Order Date', 'Ship Date'])

# Usare il file superstore_enriched.csv prodotto ieri (con le colonne Shipping_Days, Profit_Margin_Pct, Is_Loss).
# Creare una cartella /charts nella directory di lavoro. Creare il file visualizzazione.py.

# Task 1 — Distribuzione del Profitto
# Crea un histplot con KDE della colonna Profit. Aggiungi linee verticali per media e mediana. Salva come charts/01_distribuzione_profitto.png.
# Domanda da rispondere nel commento: "Cosa noti tra media e mediana? Cosa suggerisce sulla distribuzione?"

# RISPOSTA: 
# Media (28.66), Mediana (8.67): la distribuzione è asimmetrica a destra.
# Pochi ordini con profitti elevati causano l'alzamento della media (oulier). La mediana rappresenta meglio
# il profitto più comune

# media = df['Profit'].mean() # calcolo della media
# mediana = df['Profit'].median() # calcolo della mediana

# sns.histplot(df['Profit'], kde=True, bins=1000, color='orange') # creo un histplot
# plt.axvline(media, color='red', linestyle='-', label=f'Media: {media:.2f}') # line della media
# plt.axvline(mediana, color='green', linestyle='--', label=f'Mediana: {mediana:.2f}') # line della media
# plt.xlim(-500, 500)

# plt.title("Distribuzione Profitto")

# plt.legend()

# plt.show()
# plt.savefig('charts/01_distribuzione_profitto.png')



# Task 2 — Boxplot giorni di spedizione
# Crea un boxplot di Shipping_Days separato per Ship Mode. Salva come charts/02_spedizione_per_modalita.png.
# Domanda: "Quale modalità ha la maggiore variabilità? Ci sono outlier?"
# RISPOSTA: 
# Le modalità Second Class e First class sono pressochè simili. 
# - Second class impiega dai 2-4 giorni per la consegna con una media di circa 3
# - Standard class dai 4-6 giorni con una media di circa 5
# - First class dai 2-3 giorni
# - Same Day nello stesso giorno, eccetto che per un outlier che ha impiegato 1 giorno di consegna
# Le modalità più volatili sono la Second e la Standard class, perchè impiegano quasi sempre 3 giorni

# sns.boxplot(y= df['Shipping_Days'], x= df['Ship Mode'])
# plt.title('Giorni di Spedizione')
# plt.show()
# plt.savefig('charts/02_spedizione_per_modalita.png')


# Task 3 — Heatmap di correlazione
# Calcola e visualizza la matrice di correlazione tra: Sales, Profit, Discount, Quantity, Shipping_Days, Profit_Margin_Pct. Salva come charts/03_heatmap_correlazione.png.
# Domanda: "Quale coppia di variabili ha la correlazione negativa più forte? Ha senso economicamente?"
# RISPOSTA: 
# Profit_Margin_Pct e Discount hanno la correlazione negativa più forte (-0.86 = Correlazione Negativa forte).
# Economicamente ha senso perche vengono applicati sconti ai prodotti che non generano alcun margine di guadagno sulla vendita.

# colonne = ['Sales', 'Profit', 'Discount', 'Quantity', 'Shipping_Days', 'Profit_Margin_Pct']
# correlazione = df[colonne].corr()

# sns.heatmap(correlazione, annot=True, fmt='.2f', cmap='coolwarm_r' )

# plt.title('Matrice di Correlazione')
# plt.tight_layout()
# plt.show()
# plt.savefig('charts/03_heatmap_correlazione.png')

# Task 4 — Top 10 prodotti per vendite
# Crea un barplot orizzontale (barh) dei top 10 prodotti per vendite totali. Salva come charts/04_top10_prodotti.png.
# Attenzione al layout: i nomi dei prodotti sono lunghi, gestire la leggibilità.

# top_10_products = df.groupby('Product Name').agg(total_sales = ('Sales', 'sum')).sort_values(by='total_sales', ascending=False).head(10)

# plt.figure(figsize=(10, 6))
# sns.barplot(y="Product Name", x="total_sales", data=top_10_products, palette='viridis')
# plt.xlabel('Vendite Totali')
# plt.title('Top 10 Prodotti per Vendite')
# plt.tight_layout()
# plt.show()
# plt.savefig('charts/04_top10_prodotti.png')

# Task 5 — Trend mensile delle vendite
# Crea un lineplot dell'andamento mensile delle vendite usando resample('M'). Salva come charts/05_trend_mensile.png.

# df['Order Date'] = pd.to_datetime(df['Order Date'])
# df_time = df.set_index('Order Date')

# vendite_mensili = df_time['Sales'].resample('ME').sum()

# lp = sns.lineplot(data= vendite_mensili,  marker='o')
# lp.xaxis.set_major_locator(mtdt.MonthLocator())
# lp.xaxis.set_major_formatter(mtdt.DateFormatter('%b %Y'))

# plt.xticks(rotation=45)
# plt.title("Andamento Mensile delle Vendite")
# plt.xlabel('Mese')
# plt.ylabel('Vendite')
# plt.tight_layout()
# plt.show()
# plt.savefig('charts/05_trend_mensile.png')

# Task 6 — Scatterplot Sales vs Profit
# Crea uno scatterplot Sales vs Profit con hue=Category. Aggiungi una linea orizzontale a Profit=0. Salva come charts/06_scatter_sales_profit.png.
# Domanda: "Ci sono categorie che generano molte vendite ma scarso profitto? Quali?"
# RISPOSTA: 
# La categoria che genera molte vendite ma poco profitto è la categoria Furniture.
# Il numero di vendite sull'asse delle X (Sales) rimane tra 0 e 5000, 
# mentre sull'asse delle Y (Profit) si rimane in negativo o vicini allo 0

sns.scatterplot(data = df, x='Sales', y='Profit', hue='Category')
plt.axhline(y=0, color='red', linestyle='-', linewidth=1)
plt.title("Sales vs Profit")
plt.show()
# plt.savefig('charts/06_scatter_sales_profit.png')

# Task Bonus — Full Report
# Combina tutti e 6 i grafici in un'unica figura plt.subplots(3, 2) con un titolo generale.
# Salva come charts/00_full_report.png.

plt.rcParams.update({
    'font.size': 8,
    'axes.titlesize': 9,
    'axes.labelsize': 8,
    'xtick.labelsize': 7,
    'ytick.labelsize': 7,
    'legend.fontsize': 7,
})

fig, axes = plt.subplots(3, 2, figsize=(26, 18)) # creo il grafico: 3 righe, 2 colonne
fig.suptitle('Superstore - Report Completo', fontsize=18, fontweight='bold', y=0.98) # Titolo

# --- 1. Distribuzione del Profitto ---
sns.histplot(df['Profit'], kde=True, bins=500, color='steelblue', ax=axes[0, 0])
axes[0, 0].axvline(media, color='red', linestyle='-', label=f'Media: {media:.2f}')
axes[0, 0].axvline(mediana, color='green', linestyle='--', label=f'Mediana: {mediana:.2f}')
axes[0, 0].set_xlim(-500, 500)
axes[0, 0].set_title('Distribuzione Profitto')
axes[0, 0].legend()

# --- 2. Boxplot giorni di spedizione ---
sns.boxplot(y=df['Shipping_Days'], x=df['Ship Mode'], ax=axes[0, 1])
axes[0, 1].set_title('Giorni di Spedizione per Modalità')

# --- 3. Heatmap di correlazione ---S
sns.heatmap(correlazione, annot=True, fmt='.2f', cmap='coolwarm_r', ax=axes[1, 0])
axes[1, 0].set_title('Matrice di Correlazione')

# --- 4. Top 10 prodotti per vendite ---
trunckate = [name[:30] + '...' if len(name) > 30 else name for name in top_10_products.index]
sns.barplot(y=trunckate, x='total_sales', data=top_10_products, palette='viridis', hue='Product Name', legend=False, ax=axes[1, 1])
axes[1, 1].set_xlabel('Vendite Totali')
axes[1, 1].set_title('Top 10 Prodotti per Vendite')
axes[1,1].tick_params(axis='y', labelsize=6)

# --- 5. Trend mensile delle vendite ---
sns.lineplot(data=vendite_mensili, marker='o', ax=axes[2, 0])
axes[2, 0].tick_params(axis='x', rotation=45, labelsize=6)
axes[2, 0].set_title('Andamento Mensile delle Vendite')
axes[2, 0].set_xlabel('Mese')
axes[2, 0].set_ylabel('Vendite')

# --- 6. Scatterplot Sales vs Profit ---
sns.scatterplot(data=df, x='Sales', y='Profit', hue='Category', ax=axes[2, 1])
axes[2, 1].axhline(y=0, color='red', linestyle='-', linewidth=1)
axes[2, 1].set_title('Sales vs Profit')
plt.tight_layout(pad=5.0, h_pad=5.0, w_pad=5.0)
plt.show()
# plt.savefig('charts/00_full_report.png', dpi=150, bbox_inches='tight')





