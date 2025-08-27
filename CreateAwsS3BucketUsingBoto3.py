# Login Aws console
# Create User in IAM, Username->tick Programmatic Access->Policy Administrative User Created
# Got Access Key and secret Access key
# C:\Users\Shiva\AppData\Roaming\Python\Python38\Scripts
# on this directory run command aws configure
# aws configure
# Enter access key secret access key and region name

import boto3
# it will s3 bucket object
aws_resource=boto3.resource("s3")
bucket=aws_resource.Bucket("shivansh245")
# response=bucket.create(ACL='private' | 'public-read'| 'public_read_write' |'authenticated-read',
response=bucket.create(
    ACL='public-read',
    CreateBucketConfiguration={
        'LocationConstraint':'us-east-2'

    },

)
