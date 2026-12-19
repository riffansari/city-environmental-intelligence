import boto3
from ingestion.logger import logger

BUCKET_NAME = "city-environment-riffa"

s3 = boto3.client("s3")


def upload_to_s3(file_path, s3_key):

    try:
        s3.upload_file(
            file_path,
            BUCKET_NAME,
            s3_key
        )

        logger.info(f"Uploaded {file_path} to s3://{BUCKET_NAME}/{s3_key}")

    except Exception:
        logger.exception("S3 upload failed.")
        raise