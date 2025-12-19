import boto3 # boto3 will use the credentials from aws configure
import botocore.exceptions
import uuid

def create_bucket():
    s3 = boto3.client('s3') # Creates a client to interact with S3
    bucket_name = f"huzair-bucket-1-{uuid.uuid4()}"
    region = 'eu-west-2' # Specify the region

    try: #The typical configs for the bucket that establishes the variables


        s3.create_bucket( # the variables to call upon
            Bucket=bucket_name,
            CreateBucketConfiguration={
                'LocationConstraint': region}
        )
        print("Bucket created successfully:", bucket_name)

        #Add default tags

        s3.put_bucket_tagging(
            Bucket=bucket_name,
            Tagging = {
                'TagSet': [
                    {'Key':'Environment', 'Value': 'Dev'},
                    {'Key': 'Owner', 'Value': 'Huzair'}
                ]
            }
        )
        print("Tags applied: Environment= Dev, Owner= Huzair",)

        response = s3.list_buckets()
        for bucket in response['Buckets']:
            print("Existing bucket:", bucket['Name'])
    

    except botocore.exceptions as e: # e, the variable represents the error object
    
        error_code = e.response['Error']['Code'] #Prints the aws error code
        error_message = e.response['Error']['Message']
        print(f"AWS Error {error_code}: {error_message}")

    except Exception as e:
    
        print("An unexpected error occurred:", str(e))

if __name__ == "__main__":
    create_bucket()











