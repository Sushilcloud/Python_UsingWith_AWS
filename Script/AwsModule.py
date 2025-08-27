import boto3
# creating ec2 instance
# create a object lauch to ec2 instance
ec2=boto3.resource('ec2')
'''instance=ec2.create_instances(
    ImageId='ami-077e31c4939f6a2f3',
    MinCount=1,
    MaxCount=1,
    InstanceType='t2.micro')
print(instance[0].id)
'''
# to delete instance
instance_id='i-0551f6606d537ca1f'
instance=ec2.Instance(instance_id)
response=instance.terminate()
print(response)
