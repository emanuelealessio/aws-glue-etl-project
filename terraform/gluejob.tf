resource "aws_glue_job" "data_analysis_job" {
  name        = "data-analysis-glue-job"
  role_arn    = "arn:aws:iam::654654533738:role/AWSGlueS3RDSRole"  # ARN del tuo ruolo IAM esistente
  command {
    name            = "glueetl"
    script_location = "s3://my-data-lake-bucket-cdc94efd-0728-48fe-a28b-7a3897cd0881/glue-scripts/data-analysis-glue.py"  # Path del tuo script Python nel bucket S3
    python_version  = "3"
  }
  max_capacity   = 2  # Capacità massima del job, regola in base alle tue esigenze
  glue_version   = "3.0"  # Usa la versione 3.0 di Glue per supporto a Python 3
  timeout        = 2880  # Timeout del job in minuti

  default_arguments = {
    "--job-bookmark-option" = "job-bookmark-enable"
    "--TempDir"             = "s3://my-data-lake-bucket-cdc94efd-0728-48fe-a28b-7a3897cd0881/tmp/"  # Directory temporanea in S3
  }

  execution_property {
    max_concurrent_runs = 1
  }

  connections = ["Jdbc connection"]  # Nome della tua connessione JDBC esistente
}

output "glue_job_name" {
  value = aws_glue_job.data_analysis_job.name
}
