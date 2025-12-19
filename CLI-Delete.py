import boto3
import sys
import botocore
import argparse

def make_s3_resource(region=None, profile=None): #Defining parameters to be received
    #We're defining the function and adding variables for region and profile
    #This explicit setup allows for custom configurations rather than relying on defaults
    if profile:
        session = boto3.Session(profile_name=profile, region_name=region)
        #Creates a session with specified aws specifications
    else:
        session = boto3.session(region_name=region) #The session is created with an explicit region
    return session.resource('s3') #Returns the S3 resource object from the created session

def delete_bucket(s3, bucket_name, dry_run=False):
    bucket = s3.Bucket(bucket_name)

    try:
        print: (f"Emptying bucket: {bucket_name} ...")































#“I kept the original script to show the basic approach, 
# then built a more robust CLI version using argparse with safety flags. 
# It shows how I move from a quick automation to something closer to production
# quality.”

