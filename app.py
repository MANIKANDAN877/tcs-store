from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create table automatically
def init_db():
    conn = sqlite3.connect("students.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS responses(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            regno TEXT,
            contact TEXT,
            email TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET", "POST"])
def form():
    if request.method == "POST":
        name = request.form["name"]
        regno = request.form["regno"]
        contact = request.form["contact"]
        email = request.form["email"]

        conn = sqlite3.connect("students.db")
        c = conn.cursor()
        c.execute("INSERT INTO responses (name, regno, contact, email) VALUES (?, ?, ?, ?)",
                  (name, regno, contact, email))
        conn.commit()
        conn.close()

        return render_template("success.html")

    return render_template("form.html")


@app.route("/success")
def success():
    return render_template("success.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
