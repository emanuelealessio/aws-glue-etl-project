import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
import pandas as pd

# Creazione del contesto Glue
glueContext = GlueContext(SparkContext.getOrCreate())
spark = glueContext.spark_session

# Lettura del dataset dal Data Lake (S3)
dataset_path = "s3://my-data-lake-bucket-cdc94efd-0728-48fe-a28b-7a3897cd0881/input/Equine_Death_and_Breakdown_20240721.csv"
df = spark.read.format("csv").option("header", "true").load(dataset_path)

# Conversione del DataFrame Spark in Pandas per facilitare le operazioni di aggregazione
df_pd = df.toPandas()

# 1. Conteggio degli Incidenti per Anno
incidenti_per_anno = df_pd.groupby('Year').size()
incidenti_per_anno.to_csv('/tmp/incidenti_per_anno.csv', header=['Count'])

# 2. Analisi delle Cause Principali degli Incidenti
cause_principali = df_pd['Incident Type'].value_counts()
cause_principali.to_csv('/tmp/cause_principali.csv', header=['Count'])

# 5. Identificazione delle Piste con il Maggior Numero di Incidenti
incidenti_per_pista = df_pd.groupby('Track').size()
incidenti_per_pista.to_csv('/tmp/incidenti_per_pista.csv', header=['Count'])

# 6. Analisi degli Incidenti basata sui Trainer e Jockey
incidenti_per_trainer = df_pd.groupby('Trainer').size()
incidenti_per_trainer.to_csv('/tmp/incidenti_per_trainer.csv', header=['Count'])

incidenti_per_jockey = df_pd.groupby('Jockey Driver').size()
incidenti_per_jockey.to_csv('/tmp/incidenti_per_jockey.csv', header=['Count'])

# Scrittura dei risultati nel Data Lake (S3)
results_path = "s3://my-data-lake-bucket-cdc94efd-0728-48fe-a28b-7a3897cd0881/tmp"

incidenti_per_anno_spark = spark.read.csv('/tmp/incidenti_per_anno.csv', header=True)
incidenti_per_anno_spark.write.mode('overwrite').csv(results_path + 'incidenti_per_anno/')

cause_principali_spark = spark.read.csv('/tmp/cause_principali.csv', header=True)
cause_principali_spark.write.mode('overwrite').csv(results_path + 'cause_principali/')

incidenti_per_pista_spark = spark.read.csv('/tmp/incidenti_per_pista.csv', header=True)
incidenti_per_pista_spark.write.mode('overwrite').csv(results_path + 'incidenti_per_pista/')

incidenti_per_trainer_spark = spark.read.csv('/tmp/incidenti_per_trainer.csv', header=True)
incidenti_per_trainer_spark.write.mode('overwrite').csv(results_path + 'incidenti_per_trainer/')

incidenti_per_jockey_spark = spark.read.csv('/tmp/incidenti_per_jockey.csv', header=True)
incidenti_per_jockey_spark.write.mode('overwrite').csv(results_path + 'incidenti_per_jockey/')
