import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql.functions import col
from pyspark.sql.types import StructType, StructField, IntegerType, StringType
import boto3
import mysql.connector

# Creazione del contesto Glue
glueContext = GlueContext(SparkContext.getOrCreate())
spark = glueContext.spark_session
s3_client = boto3.client('s3')

# Configurazione della connessione al database
db_config = {
    'user': 'tuo_utente',
    'password': 'tua_password',
    'host': 'tuo_host',
    'database': 'tuo_database'
}

# Lettura del dataset dal Data Lake (S3)
dataset_path = "s3://my-data-lake-bucket-cdc94efd-0728-48fe-a28b-7a3897cd0881/input/Equine_Death_and_Breakdown_20240721.csv"
df = spark.read.format("csv").option("header", "true").load(dataset_path)

# Funzione per creare una tabella in MySQL
def create_table(cursor, table_name, schema):
    columns = ", ".join([f"{field.name} {field.dataType.simpleString().upper()}" for field in schema.fields])
    create_table_query = f"CREATE TABLE IF NOT EXISTS {table_name} ({columns});"
    cursor.execute(create_table_query)

# Funzione per caricare i dati in una tabella MySQL
def load_data_to_mysql(df, table_name, schema):
    connection = mysql.connector.connect(**db_config)
    cursor = connection.cursor()

    # Creazione della tabella nel database
    create_table(cursor, table_name, schema)

    # Preparazione dei dati da inserire
    data = [tuple(row) for row in df.collect()]

    # Inserimento dei dati
    placeholders = ", ".join(["%s"] * len(schema.fields))
    insert_query = f"INSERT INTO {table_name} VALUES ({placeholders})"
    cursor.executemany(insert_query, data)

    connection.commit()
    cursor.close()
    connection.close()

# Definizione degli schemi per ogni DataFrame
schema_incidenti_per_anno = StructType([
    StructField("Year", IntegerType(), True),
    StructField("Count", IntegerType(), True)
])

schema_cause_principali = StructType([
    StructField("Incident_Type", StringType(), True),
    StructField("Count", IntegerType(), True)
])

schema_incidenti_per_pista = StructType([
    StructField("Track", StringType(), True),
    StructField("Count", IntegerType(), True)
])

schema_incidenti_per_trainer = StructType([
    StructField("Trainer", StringType(), True),
    StructField("Count", IntegerType(), True)
])

schema_incidenti_per_jockey = StructType([
    StructField("Jockey_Driver", StringType(), True),
    StructField("Count", IntegerType(), True)
])

# Esecuzione delle analisi
incidenti_per_anno = df.groupBy("Year").count().withColumnRenamed("count", "Count")
incidenti_per_anno_cleaned = incidenti_per_anno.filter((col("Year").isNotNull()) & (col("Count").isNotNull()))

cause_principali = df.groupBy("Incident Type").count().withColumnRenamed("count", "Count")
cause_principali_cleaned = cause_principali.filter((col("Incident Type").isNotNull()) & (col("Count").isNotNull()))

incidenti_per_pista = df.groupBy("Track").count().withColumnRenamed("count", "Count")
incidenti_per_pista_cleaned = incidenti_per_pista.filter((col("Track").isNotNull()) & (col("Count").isNotNull()))

incidenti_per_trainer = df.groupBy("Trainer").count().withColumnRenamed("count", "Count")
incidenti_per_trainer_cleaned = incidenti_per_trainer.filter((col("Trainer").isNotNull()) & (col("Count").isNotNull()))

incidenti_per_jockey = df.groupBy("Jockey Driver").count().withColumnRenamed("count", "Count")
incidenti_per_jockey_cleaned = incidenti_per_jockey.filter((col("Jockey Driver").isNotNull()) & (col("Count").isNotNull()))

# Caricamento dei dati nel database
load_data_to_mysql(incidenti_per_anno_cleaned, "incidenti_per_anno", schema_incidenti_per_anno)
load_data_to_mysql(cause_principali_cleaned, "cause_principali", schema_cause_principali)
load_data_to_mysql(incidenti_per_pista_cleaned, "incidenti_per_pista", schema_incidenti_per_pista)
load_data_to_mysql(incidenti_per_trainer_cleaned, "incidenti_per_trainer", schema_incidenti_per_trainer)
load_data_to_mysql(incidenti_per_jockey_cleaned, "incidenti_per_jockey", schema_incidenti_per_jockey)
