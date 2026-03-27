resource "aws_glue_job" "db_loader_job" {
  name        = "db-loader-job"
  role_arn    = "arn:aws:iam::654654533738:role/AWSGlueS3RDSRole"  # Usa lo stesso ruolo IAM
  command {
    name            = "glueetl"
    script_location = "s3://my-data-lake-bucket-cdc94efd-0728-48fe-a28b-7a3897cd0881/glue-scripts/db-loader.py"  # Path dello script Python
    python_version  = "3"
  }
  max_capacity   = 2
  glue_version   = "3.0"
  timeout        = 2880

  default_arguments = {
    "--job-bookmark-option" = "job-bookmark-enable"
    "--TempDir"             = "s3://my-data-lake-bucket-cdc94efd-0728-48fe-a28b-7a3897cd0881/tmp/"  # Directory temporanea in S3
  }

  execution_property {
    max_concurrent_runs = 1
  }

  connections = ["Jdbc connection"]  # Nome della connessione JDBC
}

output "glue_job_db_loader" {
  value = aws_glue_job.db_loader_job.name
}
