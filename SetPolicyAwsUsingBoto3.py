import boto3
import json

s3_resource=boto3.client("s3")
bucket_policy={
  "Id": "Policy1623169060130",
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "Stmt1623169051927",
      "Action": ["s3:GetObject"],
      "Effect": "Allow",
      "Resource": "arn:aws:s3:::sus2413/*",
      "Principal": "*"
    }
  ]
}
bucket_policy=json.dumps(bucket_policy)
s3_resource.get_bucket_policy(Bucket="sus2413",Policy=bucket_policy)