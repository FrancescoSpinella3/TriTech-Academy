SET search_path TO dwh_cloudsub;

-- CREATE TABLE dim_customers (
--   customer_id integer,
--   customer_key SERIAL PRIMARY KEY,
--   country varchar,
--   email varchar,
--   valid_from date,
--   valid_to date,
--   is_valid bool
-- );


-- CREATE TABLE dim_plans (
--   plan_id integer,
--   plan_key SERIAL PRIMARY KEY,
--   plan_name varchar
-- );

-- CREATE TABLE dim_subscriptions (
--   subscription_id integer,
--   subscription_key SERIAL PRIMARY KEY,
--   status varchar,
--   start_date date,
--   end_date date
-- );

-- CREATE TABLE fact_invoices (
--   invoice_id integer,
--   invoice_key SERIAL PRIMARY KEY,
--   customer_key integer,
--   subscription_key integer,
--   plan_key integer,
--   date_key integer,
--   invoice_amount decimal,
--   paid_at TIMESTAMP,
--   days_overdue integer,
--   payment_rate decimal
-- );

-- CREATE TABLE dim_date (
--   date_key SERIAL PRIMARY KEY,
--   full_date date,
--   day integer,
--   month integer,
--   year integer
-- );

-- ALTER TABLE fact_invoices ADD FOREIGN KEY (customer_key) REFERENCES dim_customers (customer_key) DEFERRABLE INITIALLY IMMEDIATE;

-- ALTER TABLE fact_invoices ADD FOREIGN KEY (plan_key) REFERENCES dim_plans (plan_key) DEFERRABLE INITIALLY IMMEDIATE;

-- ALTER TABLE fact_invoices ADD FOREIGN KEY (subscription_key) REFERENCES dim_subscriptions (subscription_key) DEFERRABLE INITIALLY IMMEDIATE;

-- ALTER TABLE fact_invoices ADD FOREIGN KEY (date_key) REFERENCES dim_date (date_key) DEFERRABLE INITIALLY IMMEDIATE;


-- INSERT INTO dim_customers (customer_id, country, email)
-- SELECT
-- 	c.customer_id,
-- 	c.country,
-- 	c.email
-- FROM customers c

-- INSERT INTO dim_plans (plan_id, plan_name)
-- SELECT 
-- 	p.plan_id,
-- 	p.plan_name
-- FROM plans p

-- INSERT INTO dim_subscriptions (subscription_id, status, start_date, end_date)
-- SELECT 
-- 	s.subscription_id,
-- 	s.status,
-- 	s.start_date,
-- 	s.end_date
-- FROM subscriptions s

-- INSERT INTO fact_invoices (
--     invoice_id,        -- ID naturale dall'OLTP
--     customer_key,      -- FK verso dim_customers
--     subscription_key,  -- FK verso dim_subscriptions (se l'hai creata)
--     plan_key,          -- FK verso dim_plans
--     -- date_key,          -- FK verso dim_date
--     invoice_amount,    -- Misura
--     paid_at           -- Timestamp
-- )
-- SELECT 
--     i.invoice_id,
--     dc.customer_key,
--     ds.subscription_key, -- Assumendo che tu abbia una dim_subscriptions
--     dp.plan_key,
--     -- Trasformiamo la data in un intero YYYYMMDD per la date_key
--     -- CAST(TO_CHAR(i.invoice_date, 'YYYYMMDD') AS INTEGER),
--     i.amount,
--     i.paid_at
-- FROM invoices i
-- -- Colleghiamo le tabelle OLTP tra loro
-- JOIN subscriptions s ON i.subscription_id = s.subscription_id
-- JOIN plans p ON s.plan_id = p.plan_id
-- JOIN customers c ON s.customer_id = c.customer_id
-- -- Colleghiamo le tabelle OLTP alle tabelle DIM per le chiavi surrogate
-- -- Usiamo is_valid = true per prendere il record corrente (SCD2)
-- JOIN dim_customers dc ON c.customer_id = dc.customer_id AND dc.is_valid = true
-- JOIN dim_plans dp ON p.plan_id = dp.plan_id
-- LEFT JOIN dim_subscriptions ds ON s.subscription_id = ds.subscription_id;




-- Esercizio 3: Laboratorio di SQL Analitico (90 minuti)
-- Obiettivo: Scrivere query che "viaggiano nel tempo" usando la struttura del Data Warehouse.
-- Supponiamo che la DIM_CUSTOMERS sia una SCD Tipo 2 con le colonne Customer_ID, Plan_Key, Valid_From, Valid_To.
-- Scrivi le query per rispondere a queste domande di business:

-- 1. Point-in-time Reporting: "Quanti clienti avevano il piano 'Enterprise' il 15 Ottobre 2025?". 
-- 	(Suggerimento: devi filtrare per una data che stia tra Valid_From e Valid_To).
SELECT 
	COUNT(DISTINCT customer_id) AS total_enterprise_customers
FROM dim_customers
WHERE customer_type = 'enterprise' AND ('2025-10-15' BETWEEN valid_from AND valid_to)


-- 2. Analisi del Churn: Identifica i clienti che sono passati da un piano a pagamento a uno 'Cancelled' 
-- negli ultimi 30 giorni, mostrando sia il vecchio che il nuovo stato.
-- ============================================================
--  Analisi Churn: clienti passati a 'cancelled' negli ultimi 30 gg
--  Logica: per ogni subscription cancelled recente, cerca se lo
--  stesso cliente aveva una subscription attiva in precedenza,
--  mostrando vecchio piano e nuovo stato.
-- ============================================================
SELECT 
	dc.customer_id,
	
FROM dim_customers dc
JOIN subscriptions s
	ON dc.customer_id = s.customer_id
WHERE s.status = 'cancelled'


-- ============================================================
--  Analisi Churn: clienti passati a 'cancelled' negli ultimi 30 gg
--  Logica: per ogni subscription cancelled recente, cerca se lo
--  stesso cliente aveva una subscription attiva in precedenza,
--  mostrando vecchio piano e nuovo stato.
-- ============================================================


-- 3. Calcolo della Durata: Calcola la permanenza media (in giorni) dei clienti su ogni piano prima di effettuare 
-- un upgrade o downgrade.
SELECT
	dp.plan_name,
	ROUND(AVG(ds.end_date - ds.start_date), 0) AS media_permanenza
FROM dim_subscriptions ds
JOIN fact_invoices fi
	ON ds.subscription_key = fi.subscription_key
JOIN dim_plans dp
	ON fi.plan_key = dp.plan_key
WHERE ds.end_date > ds.start_date
GROUP BY dp.plan_name

	
-- WITH subscription_history AS (
--     SELECT
--         s.customer_id,
--         s.subscription_id,
--         s.plan_id,
--         s.start_date,
--         s.end_date,
--         s.status,
--         p.plan_name,
--         p.monthly_price,

--         -- Piano e prezzo della subscription SUCCESSIVA dello stesso cliente
--         LEAD(s.plan_id)        OVER w AS next_plan_id,
--         LEAD(p.plan_name)      OVER w AS next_plan_name,
--         LEAD(p.monthly_price)  OVER w AS next_plan_price,
--         LEAD(s.start_date)     OVER w AS next_start_date

--     FROM cloudsub.subscriptions s
--     JOIN cloudsub.plans p
--         ON p.plan_id = s.plan_id

--     WINDOW w AS (
--         PARTITION BY s.customer_id
--         ORDER BY s.start_date
--     )
-- ),

-- transitions AS (
--     SELECT
--         customer_id,
--         subscription_id,
--         plan_name AS from_plan,
--         next_plan_name AS to_plan,
--         monthly_price AS from_price,
--         next_plan_price AS to_price,

--         -- Durata sul piano corrente:
--         -- se end_date è valorizzata la usa, altrimenti usa lo start
--         -- della subscription successiva come proxy
--         COALESCE(end_date, next_start_date) - start_date AS days_on_plan,

--         -- Classificazione del cambio
--         CASE
--             WHEN next_plan_price > monthly_price  THEN 'UPGRADE'
--             WHEN next_plan_price < monthly_price  THEN 'DOWNGRADE'
--             ELSE                                       'LATERAL'
--         END  AS change_type

--     FROM subscription_history
--     -- Considera solo le righe che hanno una subscription successiva
--     WHERE next_plan_id IS NOT NULL
--       -- Esclude i passaggi allo stesso piano (re-iscrizioni identiche)
--       AND next_plan_id <> plan_id
-- )

-- SELECT
--     from_plan,
--     to_plan,
--     change_type,
--     COUNT(*) AS num_transizioni,
--     ROUND(AVG(days_on_plan), 1) AS permanenza_media_giorni,
--     MIN(days_on_plan) AS permanenza_min_giorni,
--     MAX(days_on_plan) AS permanenza_max_giorni
-- FROM transitions
-- GROUP BY from_plan, to_plan, change_type
-- ORDER BY change_type, from_plan, to_plan;

-- 4. Tracking delle Revisioni (Upgrade/Downgrade Count): Identifica i "Power Users" che hanno cambiato piano 
-- più di 3 volte nella loro storia.

-- 5. Ricostruzione MRR (Monthly Recurring Revenue) Storico: Calcola il fatturato potenziale totale per ogni mese dell'ultimo anno, 
-- basandoti sui piani attivi dei clienti in quel periodo.
	
