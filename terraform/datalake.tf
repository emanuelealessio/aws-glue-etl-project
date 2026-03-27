provider "aws" {
  alias = "datalake"
  region = "us-east-1"
}

resource "aws_s3_bucket" "data_lake" {
  bucket = "my-data-lake-bucket-cdc94efd-0728-48fe-a28b-7a3897cd0881"
}

resource "aws_s3_bucket_versioning" "data_lake_versioning" {
  bucket = aws_s3_bucket.data_lake.bucket

  versioning_configuration {
    status = "Enabled"
  }
}

