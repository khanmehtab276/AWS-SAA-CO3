terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "6.75.0"
    }
  }
}

provider "aws" {
    region = "ap-south-1"
}

resource "aws_s3_bucket" "my-bucket" {
  bucket = "my-etag-bucket"
}

resource "aws_s3_object" "my-object" {
  bucket = aws_s3_bucket.my-bucket.bucket
  key    = "my-object.txt"
  source = "my-object.txt"
  etag   = filemd5("my-object.txt")
}