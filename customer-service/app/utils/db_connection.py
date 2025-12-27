import mysql.connector
from mysql.connector import Error
import os

def get_db_connection():
  
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASS", ""),
            database=os.getenv("DB_NAME", "ecommerce_system")
        )
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

