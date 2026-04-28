import pandas as pd

df = pd.read_csv('finalgolddata.csv', encoding='latin-1', parse_dates=['Date'], date_format='%d-%m-%y')
# print(df)

# print("\nTYPES\n", df.dtypes)
# print("\nSHAPE",df.shape)

# -- 1. Calcolo del Daily Range
# daily_range = df['High'] - df['Low']
# df = df.assign(Daily_Range = (df['High'] - df['Low']).round(2))
# print(df.head())

# -- 2. Filtrare le righe con Volume == 0 (ci sono molte giornate senza scambi registrati)
df_zero_volume = df[df['Volume'] == 0]
print(df_zero_volume.shape)
print(df_zero_volume)

# -- 3. Raggruppare per anno (resample('Y')) e calcolare media, massimo e minimo 
#       del Close — per vedere come è cresciuto il prezzo nel tempo
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)
df['Year'] = df['Date'].dt.year 

df_annuale = df.groupby('Year')['Close'].agg(['mean', 'max', 'min', 'std']).round(2)
volatilita = df.groupby('Year')['Close'].std()

anno_max = volatilita.idxmax()
valore_max = volatilita.max()
print(f"Anno pù volatile: {anno_max} (dev. standard = {valore_max:.2f})")
print("Tutti gli anni ordinati per volatilità")
print(volatilita.sort_values(ascending=False))

# -- 4. Calcolare i rendimenti giornalieri (Close.pct_change()) e la loro distribuzione
rendimenti_giornalieri = df['Close'].pct_change().dropna()
print("TOP 10 Rialzi")
print((rendimenti_giornalieri * 100).round(2).sort_values(ascending=False).head(10))
print("TOP 10 Ribassi")
print((rendimenti_giornalieri * 100).round(2).sort_values(ascending=True).head(10))


# -- 5 .Analizzare se certi mesi dell'anno tendono ad avere rendimenti più alti
# Calcola rendimenti giornalieri
df['Rendimento'] = df['Close'].pct_change()
# Estrai il mese
df['Mese'] = df['Date'].dt.month
# Media dei rendimenti per mese
rendimenti_mensili = df.groupby('Mese')['Rendimento'].mean()

# Rinomina i mesi per leggibilità
mesi = {1:'Gen', 2:'Feb', 3:'Mar', 4:'Apr', 5:'Mag', 6:'Giu',
        7:'Lug', 8:'Ago', 9:'Set', 10:'Ott', 11:'Nov', 12:'Dic'}
rendimenti_mensili.index = rendimenti_mensili.index.map(mesi)
print("RENDIMENTI MENSILI")
print((rendimenti_mensili * 100).round(3))  # in %
