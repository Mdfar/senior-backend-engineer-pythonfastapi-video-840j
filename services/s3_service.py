import boto3 from botocore.config import Config

s3_client = boto3.client( 's3', region_name='eu-central-1', config=Config(signature_version='s3v4') )

def generate_presigned_url(filename): url = s3_client.generate_presigned_url( 'put_object', Params={'Bucket': 'base44-videos-eu', 'Key': filename}, ExpiresIn=3600 ) return {"url": url, "key": filename}