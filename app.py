from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)

DB_NAME = "database.db"

# ---------- وظيفة إنشاء الجداول تلقائيًا ----------
def create_tables():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        phone TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS doctors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        specialty TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS appointments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_name TEXT,
        doctor_name TEXT,
        date TEXT,
        time TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS records (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_name TEXT,
        diagnosis TEXT,
        treatment TEXT
    )
    """)

    conn.commit()
    conn.close()

# إنشاء الجداول عند بداية التطبيق
create_tables()

# ---------- الصفحة الرئيسية ----------
@app.route("/")
def index():
    return render_template("index.html")

# ---------- المرضى ----------
@app.route("/patients", methods=["GET", "POST"])
def patients():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    if request.method == "POST":
        cur.execute(
            "INSERT INTO patients (name, age, phone) VALUES (?, ?, ?)",
            (request.form["name"], request.form["age"], request.form["phone"])
        )
        conn.commit()

    cur.execute("SELECT * FROM patients")
    data = cur.fetchall()
    conn.close()
    return render_template("patients.html", patients=data)

# ---------- الأطباء ----------
@app.route("/doctors", methods=["GET", "POST"])
def doctors():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    if request.method == "POST":
        cur.execute(
            "INSERT INTO doctors (name, specialty) VALUES (?, ?)",
            (request.form["name"], request.form["specialty"])
        )
        conn.commit()

    cur.execute("SELECT * FROM doctors")
    data = cur.fetchall()
    conn.close()
    return render_template("doctors.html", doctors=data)

# ---------- المواعيد ----------
@app.route("/appointments", methods=["GET", "POST"])
def appointments():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    if request.method == "POST":
        cur.execute("""
        INSERT INTO appointments (patient_name, doctor_name, date, time)
        VALUES (?, ?, ?, ?)
        """, (
            request.form["patient"],
            request.form["doctor"],
            request.form["date"],
            request.form["time"]
        ))
        conn.commit()

    cur.execute("SELECT * FROM appointments")
    data = cur.fetchall()
    conn.close()
    return render_template("appointments.html", appointments=data)

# ---------- السجلات ----------
@app.route("/records", methods=["GET", "POST"])
def records():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    if request.method == "POST":
        cur.execute("""
        INSERT INTO records (patient_name, diagnosis, treatment)
        VALUES (?, ?, ?)
        """, (
            request.form["patient"],
            request.form["diagnosis"],
            request.form["treatment"]
        ))
        conn.commit()

    cur.execute("SELECT * FROM records")
    data = cur.fetchall()
    conn.close()
    return render_template("records.html", records=data)

if __name__ == "__main__":
    app.run(debug=True)
