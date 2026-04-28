-- Query 1: Quanti clienti attivi ha CloudSub oggi?
SELECT COUNT(c.customer_id)
FROM cloudsub.subscriptions s
JOIN cloudsub.customers c
	ON c.customer_id = s.customer_id
WHERE s.status = 'active'

-- Query 2: Qual è il fatturato totale (invoices pagate) per piano nell'ultimo anno?
SELECT 
	p.plan_name,
	SUM(i.amount) AS fatturato
FROM cloudsub.plans p
JOIN cloudsub.subscriptions s
	ON p.plan_id = s.plan_id
JOIN cloudsub.invoices i
	ON s.subscription_id = i.subscription_id
WHERE i.invoice_date BETWEEN '2025-01-01' AND '2025-12-31'
GROUP BY p.plan_name
ORDER BY fatturato

-- Query 3: Quanti clienti hanno cancellato la subscription negli ultimi 30 giorni?
SELECT
	COUNT(s.customer_id)
FROM cloudsub.subscriptions s
JOIN cloudsub.customers c
	ON s.customer_id = c.customer_id
WHERE s.status = 'cancelled' AND 
	s.end_date BETWEEN '2025-03-10' AND '2025-04-10'

-- Query 4: Qual è il valore medio di un invoice per piano?
WITH somma_invoice AS (
	SELECT 
		p.plan_name,
		i.amount
	FROM cloudsub.subscriptions s
	JOIN cloudsub.invoices i
		ON s.subscription_id = i.subscription_id
	JOIN cloudsub.plans p
		ON s.plan_id = p.plan_id
)
SELECT 
	plan_name,
	ROUND(AVG(amount), 0) AS media_invoice
FROM somma_invoice
GROUP BY plan_name

-- Query 5: Trova i clienti che hanno avuto più di una subscription.
-- (cioè si sono re-iscritti dopo aver cancellato)
SELECT
	s.customer_id,
	COUNT(s.customer_id) AS conteggio_iscrizioni
FROM cloudsub.subscriptions s
GROUP BY s.customer_id
HAVING COUNT(s.customer_id) > 1
ORDER BY s.customer_id

-- Query 6: Churn rate mensile per piano (ultimi 12 mesi)
-- Per ogni combinazione (mese, piano) mostra:
--   - numero di subscription terminate (cancelled + expired)
--   - il mese nel formato YYYY-MM
SELECT 
	TO_CHAR(s.end_date, 'YYYY-MM'),
	p.plan_name,
	COUNT(s.subscription_id) AS numero_iscrizioni
FROM cloudsub.subscriptions s
JOIN cloudsub.plans p
	ON s.plan_id = p.plan_id
WHERE s.status IN('cancelled', 'expired') 
	AND s.end_date BETWEEN '2025-01-01' AND '2025-12-31'
GROUP BY TO_CHAR(s.end_date, 'YYYY-MM'), p.plan_name

-- Query 7 (avanzata): LTV per cliente vs media del piano
-- Output atteso:
--   customer_id | company_name | plan_name | ltv_cliente | media_piano | delta_pct
-- Mostra solo i clienti con ltv_cliente > media_piano * 1.20

-- Suggerimento: usa una CTE per calcolare prima la media per piano,
-- poi fai il JOIN con i totali per cliente.

-- Lifetime value (LTV) e confronto con media di piano
-- Per ogni cliente calcola il totale fatturato (invoices pagate), poi confrontalo con la media del suo piano. 
-- Evidenzia i clienti che spendono più del 20% sopra la media del loro piano. Richiede CTE (WITH), window function 
-- o subquery correlata, e filtraggio sul risultato aggregato.
WITH ltv_cliente AS (
	SELECT 
		s.customer_id,
		s.plan_id,
		SUM(i.amount) AS ltv_cliente
	FROM cloudsub.subscriptions s
	JOIN cloudsub.invoices i
		ON s.subscription_id = i.subscription_id
	WHERE i.paid_at IS NOT NULL
	GROUP BY s.customer_id, s.plan_id
),
media_piani AS (
	SELECT 
		plan_id,
		ROUND(AVG(ltv_cliente), 0) AS media_piano
	FROM ltv_cliente
	GROUP BY plan_id
)
SELECT
	c.customer_id,
	c.company_name,
	p.plan_name,
	lc.ltv_cliente,
	mp.media_piano,
	ROUND(((lc.ltv_cliente - mp.media_piano) / mp.media_piano) * 100, 2) AS delta_pct
FROM ltv_cliente lc
JOIN media_piani mp ON lc.plan_id = mp.plan_id
JOIN cloudsub.customers c
	ON lc.customer_id = c.customer_id
JOIN cloudsub.plans p
	ON lc.plan_id = p.plan_id
WHERE ltv_cliente > (media_piano * 1.20)
ORDER BY c.customer_id


-- Trova i clienti con subscription active che hanno almeno una invoice non pagata (paid_at IS NULL), 
-- e per ciascuno mostra da quanti giorni è scaduta la più vecchia. Ordina dal più critico al meno critico.

-- Richiede: CTE, LEFT JOIN con filtro posticipato nel WHERE, MIN() + CURRENT_DATE, e ragionamento su quali righe 
-- includere/escludere a ogni passaggio. 

WITH subscription_attive AS (
	SELECT 
		c.customer_id,
		c.company_name,
		s.subscription_id,
		s.status
	FROM cloudsub.customers c
	JOIN cloudsub.subscriptions s
		ON c.customer_id = s.customer_id
	WHERE s.status = 'active'
),
invoice_non_pagate AS (
	SELECT
		subscription_id,
		MIN(i.invoice_date) AS data_piu_vecchia
	FROM cloudsub.invoices i
	WHERE i.paid_at IS NULL
	GROUP BY subscription_id
)
SELECT 
	sa.customer_id,
	sa.company_name,
	inp.data_piu_vecchia,
	(CURRENT_DATE - inp.data_piu_vecchia) AS giorni_scadenza
FROM subscription_attive sa
JOIN invoice_non_pagate inp
	ON sa.subscription_id = inp.subscription_id
ORDER BY giorni_scadenza DESC