import logging
import boto3
from botocore.exceptions import ClientError

def create_bucket(bucket_name, region="ap-south-1"):
    try:
        bucket_config = {}
        s3_client = boto3.client("s3", region_name=region)
        if region != "us-east-1":
            bucket_config["CreateBucketConfiguration"] = {"LocationConstraint": region}

        s3_client.create_bucket(Bucket=bucket_name, **bucket_config)
    except ClientError as e:
        logging.error(e)
        return False
    return True

if __name__ == "__main__":
    create_bucket("my-boto3-bucket-1-ab", "ap-south-1")