import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="password", #password retracted for security reasons
        database="bank_db"
    )
    return connection