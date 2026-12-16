import boto3
import configparser
import psycopg2
import csv

# Create a variable called "parser" of type ConfigParser that starts with the initial value of an empty config reader
parser = configparser.ConfigParser()

# Read the settings from "pipeline.conf" into "parser"
parser.read("pipeline.conf")

# Create variables of type string for the PostgreSQL connection settings from "parser"
dbname = parser.get("postgres_credentials", "dbname")
user = parser.get("postgres_credentials", "user")
password = parser.get("postgres_credentials", "password")
host = parser.get("postgres_credentials", "host")
port = parser.get("postgres_credentials", "port")

# Create variables of type string for the AWS S3 credentials from "parser"
access_key = parser.get("aws_boto_credentials", "access_key")
secret_key = parser.get("aws_boto_credentials", "secret_key")
bucket_name = parser.get("aws_boto_credentials", "bucket_name")

# Create a variable called "s3" of type S3 Client that starts with the initial value of a connection to AWS S3
s3 = boto3.client(
    "s3",
    aws_access_key_id=access_key,
    aws_secret_access_key=secret_key
)

# Create a variable called "s3_file" of type string that starts with the initial value "raw/edh/export_file.csv"
s3_file = "raw/edh/export_file.csv"

# Create a variable called "local_file" of type string that starts with the initial value "export_file.csv"
local_file = "export_file.csv"

# Download "s3_file" from the S3 bucket "bucket_name" to this computer as "local_file"
s3.download_file(bucket_name, s3_file, local_file)

# Open "local_file" in read mode to get the column names from the first row
with open(local_file, "r", encoding="utf-8") as fp:
    # Create a variable called "reader" of type csv.reader that reads "fp" using "|" as the separator
    reader = csv.reader(fp, delimiter="|")

    # Create a variable called "columns" of type list that starts with the initial value of the first row in "reader"
    columns = next(reader)

# Create a variable called "column_defs" of type string that formats every column name as a PostgreSQL TEXT column
column_defs = ", ".join(f'"{col}" TEXT' for col in columns)

# Create a variable called "pg_conn" of type connection that connects to the local PostgreSQL database
pg_conn = psycopg2.connect(
    "dbname=" + dbname
    + " user=" + user
    + " password=" + password
    + " host=" + host
    + " port=" + port)

# Create a variable called "cur" of type cursor that lets Python run SQL commands on "pg_conn"
cur = pg_conn.cursor()

# Create the "public.raw_edh" table if it does not already exist
cur.execute(f"CREATE TABLE IF NOT EXISTS public.raw_edh ({column_defs});")

# Remove any existing rows from "public.raw_edh" so this full load does not create duplicates
cur.execute("TRUNCATE TABLE public.raw_edh;")

# Create a variable called "copy_sql" of type string that holds the PostgreSQL COPY command
copy_sql = "COPY public.raw_edh FROM STDIN WITH (FORMAT csv, HEADER true, DELIMITER '|')"

# Open "local_file" in read mode and stream its contents into "public.raw_edh" using "copy_sql"
with open(local_file, "r", encoding="utf-8") as fp:
    cur.copy_expert(copy_sql, fp)

# Save all changes to the PostgreSQL database
pg_conn.commit()

# Close the cursor and database connection
cur.close()
pg_conn.close()