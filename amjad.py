from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)

def get_db():
    return sqlite3.connect("students.db")

# FORM PAGE
@app.route("/", methods=["GET", "POST"])
def form():
    if request.method == "POST":
        fname = request.form["fname"]
        lname = request.form["lname"]
        email = request.form["email"]
        age = request.form["age"]

        conn = get_db()
        cur = conn.cursor()

        cur.execute("""
        CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            firstname TEXT,
            lastname TEXT,
            email TEXT,
            age INTEGER
        )
        """)

        cur.execute(
            "INSERT INTO students(firstname, lastname, email, age) VALUES (?,?,?,?)",
            (fname, lname, email, age)
        )

        conn.commit()
        conn.close()

        return redirect("/data")

    return render_template("form.html")

# DATA STORAGE PAGE
@app.route("/data")
def data():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    students = cur.fetchall()
    conn.close()

    return render_template("data.html", students=students)

if __name__ == "__main__":
    # Ensure the instance folder exists
    if not os.path.exists('instance'):
        os.makedirs('instance')
    app.run(debug=True)
