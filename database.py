import sqlite3
from datetime import datetime

def mark_attendance(name):

    conn = sqlite3.connect("attendance.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            date TEXT,
            time TEXT,
            UNIQUE(name, date)
        )
    """)

    now = datetime.now()

    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    cursor.execute("""
        INSERT OR IGNORE INTO attendance
        (name, date, time)
        VALUES (?, ?, ?)
    """, (name, date, time))

    inserted = cursor.rowcount == 1

    conn.commit()
    conn.close()

    if inserted:
        print(name, "Attendance Marked Successfully!")
    else:
        print(name, "Attendance Already Marked Today!")
def view_attendance():
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM attendance")
    records = cursor.fetchall()

    print("\n--- Attendance Records ---")

    for record in records:
        print(record)

    conn.close()


view_attendance()
import csv
import sqlite3

def export_attendance():
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM attendance")
    records = cursor.fetchall()

    with open("attendance_report.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["ID", "Name", "Date", "Time"])
        writer.writerows(records)

    conn.close()

    print("Attendance Report Exported Successfully!")

export_attendance()
def attendance_summary():
    conn = sqlite3.connect("attendance.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name, COUNT(*) 
        FROM attendance
        GROUP BY name
    """)

    records = cursor.fetchall()

    print("\n--- Student Attendance Summary ---")

    for record in records:
        print("Name:", record[0])
        print("Total Attendance:", record[1])
        print("----------------------")

    conn.close()

attendance_summary()