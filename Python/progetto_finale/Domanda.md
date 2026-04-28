*File da produrre:* project_day_settimana4.ipynb

*Struttura richiesta del notebook:*


# 📊 Analisi E-Commerce — Report per il Team Commerciale
## 0. Setup e Caricamento
## 1. Esplorazione e Pulizia
## 2. Analisi delle Vendite
## 3. Analisi della Profittabilità
## 4. Analisi dei Resi
## 5. Analisi con PySpark (replica di almeno un'analisi)
## 6. Conclusioni


Ogni sezione deve contenere:

- Celle markdown che spiegano cosa si sta facendo e perché (come se il manager lo leggesse)
- Codice pulito con funzioni dove appropriato
- Almeno un grafico per le sezioni 2, 3 e 4
- Una frase di interpretazione sotto ogni grafico

---

## ❓ Domande di Business da Rispondere

### Sezione 2 — Analisi delle Vendite

1. *Qual è il trend mensile del fatturato?* Sta crescendo, è stabile o in calo?
2. *Quali sono le top 5 categorie per fatturato totale?* E come si distribuiscono nel tempo?

### Sezione 3 — Analisi della Profittabilità

3. *Quali sono i top 5 prodotti per margine netto?* E i bottom 5?
4. *Esiste una correlazione tra lo sconto applicato e il profitto?* Come la interpreti?

### Sezione 4 — Analisi dei Resi

5. *Qual è il tasso di reso per categoria?* (resi / ordini_totali)
6. *C'è correlazione tra valore dell'ordine e probabilità di reso?* (analisi visuale con scatterplot)

### Sezione 5 — PySpark

7. Replica *almeno l'analisi del trend mensile* (domanda 1) usando PySpark invece di Pandas. Il risultato deve essere identico.



### Dataset
*E-Commerce Sales Dataset* — "https://www.kaggle.com/datasets/thedevastator/unlock-profits-with-e-commerce-sales-data"

Contiene dati di ordini con: data, prodotto, categoria, quantità, prezzo, costi, resi, regione.