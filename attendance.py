import mysql.connector

from datetime import datetime

def mark_attendance(name):
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",
        database="attendance_db"
    )

    cursor = conn.cursor()

    today = datetime.now().date()
    now = datetime.now().time()

    cursor.execute("SELECT * FROM attendance WHERE name=%s AND date=%s", (name, today))
    result = cursor.fetchone()

    if not result:
        cursor.execute("INSERT INTO attendance (name, date, time) VALUES (%s,%s,%s)",
                       (name, today, now))
        conn.commit()
        print(f"Attendance marked for {name}")

    conn.close()
