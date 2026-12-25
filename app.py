from pathlib import Path
import csv
import io
import sqlite3
import subprocess
import sys

from flask import Flask, render_template, redirect, url_for, flash, send_file

APP_DIR = Path(__file__).resolve().parent
DB_PATH = APP_DIR / "attendance.db"
RECOGNITION_SCRIPT = APP_DIR / "attendance_system.py"

app = Flask(__name__)
app.secret_key = "change-this-local-demo-key"
recognition_process = None


def get_records():
    if not DB_PATH.exists():
        return []
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        try:
            return conn.execute(
                "SELECT id, name, date, time FROM attendance ORDER BY date DESC, time DESC"
            ).fetchall()
        except sqlite3.Error:
            return []


@app.route("/")
def index():
    records = get_records()
    students = sorted({row["name"] for row in records})
    today = __import__("datetime").date.today().isoformat()
    today_count = sum(1 for row in records if row["date"] == today)
    return render_template(
        "index.html",
        total_records=len(records),
        total_students=len(students),
        today_count=today_count,
        recent_records=records[:8],
    )


@app.route("/attendance")
def attendance():
    return render_template("attendance.html", records=get_records())


@app.post("/start-recognition")
def start_recognition():
    global recognition_process
    if not RECOGNITION_SCRIPT.exists():
        flash("attendance_system.py was not found in this project folder.", "error")
    elif recognition_process is not None and recognition_process.poll() is None:
        flash("The face-recognition program is already running.", "info")
    else:
        try:
            recognition_process = subprocess.Popen(
                [sys.executable, str(RECOGNITION_SCRIPT)],
                cwd=str(APP_DIR)
            )
            flash("Face recognition started. Check the webcam window.", "success")
        except Exception as exc:
            flash(f"Could not start face recognition: {exc}", "error")
    return redirect(url_for("index"))


@app.route("/export")
def export_csv():
    records = get_records()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["ID", "Student Name", "Date", "Time"])
    for row in records:
        writer.writerow([row["id"], row["name"], row["date"], row["time"]])
    data = io.BytesIO(output.getvalue().encode("utf-8-sig"))
    data.seek(0)
    return send_file(
        data,
        mimetype="text/csv",
        as_attachment=True,
        download_name="attendance_report.csv",
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
