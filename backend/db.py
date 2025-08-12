# backend/db.py
import mysql.connector

def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",  # Change if needed
        password="your_mysql_password",  # Change to your MySQL root password
        database="itsupportsystem"
    )
    return connection
