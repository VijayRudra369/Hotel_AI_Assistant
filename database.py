import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vijay@369",
    database="hotel"
)

print("Connected Successfully!")

conn.close()