import boto3

BUCKET_NAME = "city-environment-riffa"

s3 = boto3.client("s3")

response = s3.head_bucket(Bucket=BUCKET_NAME)

print("Successfully connected to S3!")
print("Bucket is accessible.")