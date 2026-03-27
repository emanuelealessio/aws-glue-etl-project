from pyspark.sql import SparkSession

# Configura la sessione Spark per utilizzare le credenziali AWS dal file di configurazione
spark = SparkSession.builder \
    .appName("EquineDataAnalysis") \
    .config("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem") \
    .config("spark.hadoop.fs.s3a.aws.credentials.provider", "com.amazonaws.auth.DefaultAWSCredentialsProviderChain") \
    .config('spark.jars.packages', 'org.apache.hadoop:hadoop-aws:3.2.2,com.amazonaws:aws-java-sdk-bundle:1.11.375') \
    .getOrCreate()

# Percorso del file CSV nel bucket S3
csv_file_path = "s3a://my-data-lake-bucket-cdc94efd-0728-48fe-a28b-7a3897cd0881/input/Equine_Death_and_Breakdown_20240721.csv"

# Leggi i dati dal CSV
df = spark.read.csv(csv_file_path, header=True, inferSchema=True)

# Mostra lo schema del dataframe
df.printSchema()

# Mostra i primi 20 record
df.show()

# Analisi dei dati

# 1. Incidenti per Anno
incidenti_per_anno = df.groupBy("Year").count()
incidenti_per_anno.show()

# 2. Tipi di Incidenti
tipi_di_incidenti = df.groupBy("Incident Type").count()
tipi_di_incidenti.show()

# 3. Incidenti per Ippodromo
incidenti_per_ippodromo = df.groupBy("Track").count()
incidenti_per_ippodromo.show()

# 4. Condizioni Meteorologiche
condizioni_meteo = df.groupBy("Weather Conditions").count()
condizioni_meteo.show()

# Salva i risultati nel Data Lake

incidenti_per_anno.write.csv("s3a://my-data-lake-bucket-cdc94efd-0728-48fe-a28b-7a3897cd0881/analysis-results/incidenti_per_anno", mode="overwrite")
tipi_di_incidenti.write.csv("s3a://my-data-lake-bucket-cdc94efd-0728-48fe-a28b-7a3897cd0881/analysis-results/tipi_di_incidenti", mode="overwrite")
incidenti_per_ippodromo.write.csv("s3a://my-data-lake-bucket-cdc94efd-0728-48fe-a28b-7a3897cd0881/analysis-results/incidenti_per_ippodromo", mode="overwrite")
condizioni_meteo.write.csv("s3a://my-data-lake-bucket-cdc94efd-0728-48fe-a28b-7a3897cd0881/analysis-results/condizioni_meteo", mode="overwrite")

# Ferma la sessione Spark
spark.stop()

