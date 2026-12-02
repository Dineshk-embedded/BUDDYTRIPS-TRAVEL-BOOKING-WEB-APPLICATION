import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "buddytrips"          # needed for flash messages
DATABASE = "buddytrips.db"


def get_connection():
    return sqlite3.connect(DATABASE)


def create_table():
    conn = get_connection()
    conn.execute(
        """CREATE TABLE IF NOT EXISTS bookings (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT,
               email TEXT,
               phone TEXT,
               package TEXT,
               travelers INTEGER,
               travel_date TEXT
           )"""
    )
    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("buddytrip.html")


@app.route("/book", methods=["POST"])
def book():
    name = request.form["name"].strip()
    email = request.form["email"].strip()
    phone = request.form["phone"].strip()
    package = request.form["package"]
    travelers = request.form["travelers"]
    travel_date = request.form["travel_date"]

    # simple validation
    if not name or "@" not in email or not phone.isdigit() or len(phone) != 10:
        flash("Please enter a valid name, email and 10-digit phone number.")
        return redirect(url_for("home") + "#book")

    conn = get_connection()
    conn.execute(
        "INSERT INTO bookings (name, email, phone, package, travelers, travel_date) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (name, email, phone, package, travelers, travel_date),
    )
    conn.commit()
    conn.close()

    flash("Thank you " + name + "! Your booking is saved.")
    return redirect(url_for("home") + "#book")


@app.route("/bookings")
def bookings():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM bookings").fetchall()
    conn.close()
    return render_template("bookings.html", rows=rows)


create_table()

if __name__ == "__main__":
    app.run(debug=True)
