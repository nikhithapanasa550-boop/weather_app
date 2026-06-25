import mysql.connector

conn = mysql.connector.connect(
    host="localhost", user="root", password="Nikhitha@550", database="weather_db"
)
print("connected successfully")
conn.close()
