import pymysql
import os
from dotenv import load_dotenv

load_dotenv() 

dataBase = pymysql.connect(
	host=os.getenv('DB_HOST'),
    user=os.getenv('DB_USER'),
    passwd=os.getenv('DB_PASSWORD')
)

cursorObject = dataBase.cursor()

cursorObject.execute(f"CREATE DATABASE {os.getenv('DB_NAME')}")

print("All Done!")