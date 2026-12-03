import os
import pymysql
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

#connect to mariaDB

connection = pymysql.connect(
       host=os.getenv("DB_HOST"),
       user=os.getenv("DB_USER"),
         password=os.getenv("DB_PASSWORD"),
         database=os.getenv("DB_NAME")
)

print("Connected to the database successfully!")

# close the connection
connection.close()