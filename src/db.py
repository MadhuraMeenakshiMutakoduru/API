#HANDLES MYSQL INSERT DATA OPERATIONS(BUSINESS DATA MANAGEMENT)

import mysql.connector
from mysql.connector import Error
import json
from config import DB_HOST,DB_USER,DB_NAME,DB_PASSWORD

#DEFINE DATABASE CONNECTIVITY
def get_connection():
    try:
        conn=mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            database=DB_NAME,
            password=DB_PASSWORD

        )
        return conn
    except Error as e:
        print("ERROR WHILE CONNECTING TO MYSQL!")
        return None
    
#SAVE WORKFLOW INTO DATABASE

def save_request(payload_dict,response_dict,status):
     conn = None
     try:
        conn = get_connection()
        if conn is None:
            print("❌ Connection failed. Cannot save request.")
            return False
        cursor = conn.cursor()

         # Convert Python dict → JSON string for DB insertion
        payload_json = json.dumps(payload_dict)
        response_json = json.dumps(response_dict)

        query = """
            INSERT INTO requests (payload, response, status)
            VALUES (%s, %s, %s)
        """
        cursor.execute(query, (payload_json, response_json, status))
        conn.commit()

        print("✅ Data saved into MySQL successfully.")
        return True
     except Error as e:
        print("❌ Error while inserting data:", e)
        return False
     
     finally:
        if conn:
            cursor.close()
            conn.close()





