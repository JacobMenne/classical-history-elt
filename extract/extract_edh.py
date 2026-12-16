# Import the libraries needed for HTTP requests, JSON parsing, configuration, CSV writing, and AWS S3
import requests
import json
import configparser
import csv
import boto3

# Create a string variable called "url" that starts with the initial value of the EDH API web address
url = "https://edh.ub.uni-heidelberg.de/data/api/inschrift/suche"

# Create a dictionary variable called "edh_params" to limit the request to 100 records starting at index 0
edh_params = {
    "limit": 100,
    "offset": 0
}

# Send an HTTP GET request to "url" using "edh_params" and store the server response in varible named "api_response"
api_response = requests.get(url, params=edh_params)

# Create a variable called "response_json" of type dictionary that starts with the initial value of "api_response" converted from JSON text
response_json = json.loads(api_response.content)

# Extract the list of inscription dictionaries from "response_json" and store it in a varible called "items"
items = response_json["items"]

# Collect every unique key across all dictionaries in "items", sort them alphabetically, and store the list in a varible called "all_keys"
all_keys = sorted({key for item in items for key in item.keys()})

# Create a string variable called "export_file" initialized to the output CSV filename
export_file = "export_file.csv"

# Open "export_file" in write mode with UTF-8 encoding and no extra blank lines, aliased as "fp"
with open(export_file, 'w', newline="", encoding="utf-8") as fp:
# Create a variable called "writer" of type DictWriter that starts with the initial value of a CSV writer using "all_keys" as headers and "|" as the separator
    writer = csv.DictWriter(fp, fieldnames=all_keys, delimiter="|")
# Write the header row (column names) to the top of the CSV file
    writer.writeheader()
# Write every dictionary in "items" as a new row in the file
    writer.writerows(items)

# Create a ConfigParser object called "parser" to read configuration files
parser = configparser.ConfigParser()
# Read the credentials file into "parser"
parser.read("pipeline.conf")
# Retrieve the AWS access key, secret key, and S3 bucket name from the "aws_boto_credentials" section
access_key = parser.get("aws_boto_credentials", "access_key")
secret_key = parser.get("aws_boto_credentials", "secret_key")
bucket_name = parser.get("aws_boto_credentials", "bucket_name")

# Initialize a boto3 S3 client called "s3" authenticated with the loaded AWS credentials
s3 = boto3.client(
    's3',
    aws_access_key_id=access_key,
    aws_secret_access_key=secret_key
)

# Define the destination file path (object key) inside the S3 bucket
s3_file = "raw/edh/" + export_file

# Upload the local CSV file ("export_file") to the target S3 bucket ("bucket_name") at path "s3_file"
s3.upload_file(
    export_file,
    bucket_name,
    s3_file
)