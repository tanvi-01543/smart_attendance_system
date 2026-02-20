import mysql.connector
import pandas as pd

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vedant@2005",
    database="attendance_db"
)

query = "SELECT * FROM attendance"
df = pd.read_sql(query, conn)

df.to_csv("attendance_report.csv", index=False)

print("Report Generated Successfully!")