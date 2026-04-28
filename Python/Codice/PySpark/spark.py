# Task 1 — Setup e Ispezione
# Inizializza una SparkSession con appName="AcademyBI_Taxi" e master="local[*]"
# Leggi il file CSV con inferSchema=True e header=True
# Stampa schema, numero di righe, e prime 5 righe

import os
os.environ['HADOOP_HOME'] = r'C:\hadoop'

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, unix_timestamp, count, avg, hour

# Inizializzazione sessione
spark = SparkSession.builder \
    .appName('AcademyBI_Taxi') \
    .master('local[*]') \
    .getOrCreate()

df = spark.read.csv(r'c:\Users\salvatore\Desktop\Francesco\TriTech Academy\Python\Codice\PySpark\yellow_tripdata_2016-01.csv', 
                    header=True, 
                    inferSchema=True
)

df.printSchema()

# Stampa numero di righe
print("Numero di righe: ", df.count())

df.show(5)

# Task 2 — Pulizia
# Filtra le righe con trip_distance <= 0 o total_amount <= 0 (dati corrotti)
# Crea una colonna trip_duration_min: durata in minuti tra pickup e dropoff
# Filtra anche le corse con durata <= 0 o > 180 minuti
# Crea una colonna cost_per_mile: total_amount / trip_distance

# filtro per dati corrotti
dati_corrotti = df.filter((col('trip_distance') <= 0) | (col('total_amount') <= 0)).count()
print("Numero di dati corrotti: ", dati_corrotti)

df = df.filter((col('trip_distance') > 0) & (col('total_amount') > 0))



# Creo colonna trip_duration_min (tpep_pickup_datetime - tpep_dropoff_datetime)
df = df.withColumn('trip_duration_min',
                   (unix_timestamp(col('tpep_dropoff_datetime')) - unix_timestamp(col('tpep_pickup_datetime')))

)

# filtro per durata della corsa <= 0 o > 180 minuti
df = df.filter((col('trip_duration_min') > 0) & (col('trip_duration_min') <= 180))

# Creo cost_per_mile (total_amount / trip_distance)
df = df.withColumn('cost_per_mile', col('total_amount') / col('trip_distance'))

print("Numero di righe: ", df.count())
# Task 3 — Analisi con DataFrame API
# Replica queste 3 analisi usando la DataFrame API (non Spark SQL):
# Totale corse e tariffa media per payment_type
# Top 5 ore del giorno per numero di corse
# Media di cost_per_mile per passenger_count (filtrando passenger_count tra 1 e 6)

# Totale corse e tariffa media per payment_type
print("\nANALISI 1. Totale corse e tariffa media per payment_type")
totale_corse = df.groupBy('payment_type') \
    .agg(
        count('*').alias("totale_corse"),
        avg('fare_amount').alias("tariffa_media")
    ).show()


# Top 5 ore del giorno per numero di corse
print("\nANALISI 2. Top 5 ore del giorno per numero di corse")
top_5_ore = df.withColumn("ora", hour(col('tpep_pickup_datetime'))) \
    .groupBy("ora") \
    .agg(count('*').alias("totale_corse")) \
    .orderBy(col("totale_corse")) \
    .show(5)


# Media di cost_per_mile per passenger_count (filtrando passenger_count tra 1 e 6)
print("\nANALISI 3. Media di cost_per_mile per passenger_count (filtrando passenger_count tra 1 e 6)")
media_cost_per_mile = df.filter((col('passenger_count') >= 1) & (col('passenger_count') <= 6)) \
    .groupBy('passenger_count') \
    .agg(avg('cost_per_mile').alias('media_cost_per_mile')) \
    .orderBy('passenger_count') \
    .show()


# Task 4 — Le stesse analisi in Spark SQL
# Registra il DataFrame come view temporanea taxi e riscrivi le stesse 3 analisi del Task 3 usando spark.sql(...).

# creo la view temporanea
df.createTempView("taxi")
print("\n-------- QUERY CON SPARKSQL --------")
print("\nSQL 1. Totale corse e tariffa media per payment_type")
spark.sql("""
    SELECT 
        payment_type,
        COUNT(*) AS totale_corse,
        AVG(fare_amount) AS tariffa_media
    FROM taxi
    GROUP BY payment_type
""").show()

print("\nSQL 2. Top 5 ore del giorno per numero di corse")
spark.sql("""
    SELECT 
        HOUR(tpep_pickup_datetime) AS ora,
        COUNT(*) AS totale_corse
    FROM taxi
    GROUP BY ora
    ORDER BY totale_corse 
    LIMIT 5                                                                                             
""").show()

print("\nSQL 3. Media di cost_per_mile per passenger_count (tra 1 e 6)")
spark.sql("""
    SELECT
        passenger_count,
        AVG(cost_per_mile) AS media_cost_per_mile
    FROM taxi
    WHERE passenger_count BETWEEN 1 AND 6
    GROUP BY passenger_count
""").show()



# Task 5 — Scrittura Parquet
# Scrivi il DataFrame pulito (dopo Task 2) in formato Parquet nella cartella output/taxi_clean. Poi leggi il file Parquet 
# appena creato e verifica che il conteggio righe coincida.
df.coalesce(1).write.parquet('output/taxi_clean')
