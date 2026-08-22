import mysql.connector
import csv

db = mysql.connector.connect(
    host="localhost",
    user="root",
    database="arduino_sensores"
)

cursor = db.cursor()
cursor.execute("SELECT * FROM leituras")

rows = cursor.fetchall()

with open("leituras.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([i[0] for i in cursor.description])  # cabeçalho
    writer.writerows(rows)

print("Exportado para leituras.csv")
