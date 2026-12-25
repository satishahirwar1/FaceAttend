import tkinter as tk
from tkinter import messagebox
import subprocess
import sys

root = tk.Tk()
root.title("Face Recognition Attendance System")
root.geometry("600x450")
root.configure(bg="#202A44")

title = tk.Label(
    root,
    text="FACE RECOGNITION ATTENDANCE SYSTEM",
    font=("Arial", 16, "bold"),
    bg="#202A44",
    fg="white"
)
title.pack(pady=30)

def start_attendance():
    subprocess.Popen([sys.executable, "attendance_system.py"])

def view_report():
    subprocess.Popen(["attendance_report.csv"], shell=True)

def exit_app():
    root.destroy()

tk.Button(
    root,
    text="Start Face Recognition",
    command=start_attendance,
    width=30,
    height=2
).pack(pady=15)

tk.Button(
    root,
    text="View Attendance Report",
    command=view_report,
    width=30,
    height=2
).pack(pady=15)

tk.Button(
    root,
    text="Exit",
    command=exit_app,
    width=30,
    height=2
).pack(pady=15)

root.mainloop()