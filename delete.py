import boto3 #Brings in the actual boto3 module to be called upon
import sys # Allows for CL arguments, so you can paste the bucket name in directly
import botocore #Standard AWS error handling module

def delete_s3_bucket(bucket_name):
    s3 = boto3.resource('s3') # Creates an S3 resource object to interact with S3 services
    bucket = s3.Bucket(bucket_name) # References the specific bucket to be deleted
   
    try:              # First, delete all objects in the bucket
        
        print(f"Emptying bucket: {bucket_name} ...") #f makes the expression in {} literal, it needs to be evaluated
        bucket.objects.all().delete()
        bucket.objects_versons.all().delete() #Deletes all versions of objects in the bucket, if versioning is enabled

        print(f"deleting bucket: {bucket_name}...")
        bucket.delete() #Deletes the bucket after emptying it, it goes empty the delete
        print(f"bucket: {bucket_name} deleted successfully.")

    except botocore.exceptions.ClientError as e: # Catches specific AWS client errors
        print(f"Error deleting bucket {bucket_name}: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2: #The number of arguments: (len). Checks if there's fewer than 2 argumnets
        #If the name of resource isn't in the argument list the script exit with a message
        print("Usage: python delete.py <bucket_name>") #Message sent to the CLI
        sys.exit(1)# Checks if the script received the bucket name as a command-line argument

    for bucket in sys.argv[1:]: #The scrpt iterates through the argv list once
    delete_s3_bucket(bucket) #Untli all buckets jhave been deleted 
    





        


