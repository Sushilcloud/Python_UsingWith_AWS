import boto3

# First Create Table on AWS, Login in AWS, DynamoDB
# Table Name Employee and primary key emp_id
# Push data to dynamodb
db=boto3.resource('dynamodb')
table=db.Table("employee")  # table name employee

table.put_item(
    Item={
        'emp_id':"2",
        'name':"Nitin",
        'Age':"24"
    }

)

