import boto3 # boto3 will use the credentials from aws configure

s3 = boto3.client('s3') # Create a new S3 bucket

bucket_name = "huzair-bucket-1" # Name of the bucket to create

region = 'eu-west-2' # Specify the region

s3.create_bucket( # Create the bucket with the specified name and region
    Bucket = bucket_name,
    CreateBucketConfiguration = {
        'LocationConstraint': region
    }
)
print("Bucket created successfully:", bucket_name)
