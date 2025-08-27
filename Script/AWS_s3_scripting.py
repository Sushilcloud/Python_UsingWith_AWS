import boto3
# create s3 storage
s3=boto3.resource('s3')
# create bucket
bucket_name="sus2413"
try:
    response=s3.create_bucket(Bucket=bucket_name,CreateBucketConfiguration={'LocationConstraint':'us-east-2'})
    print(response)
except Exception as error:
    print(error)