import sqlite3
from flask import Flask, render_template, request, redirect
exp = Flask(__name__)
def init_db():

    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expense (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            title TEXT, category TEXT,
                   
            amount REAL, date TEXT

        )
    """)

    conn.commit()

    conn.close()
init_db()
@exp.route("/", methods=["GET","POST"])
def home():
    if request.method == "POST":
        title = request.form["title"]
        category = request.form["category"]
        amount = request.form["amount"]
        date = request.form["date"]


        conn = sqlite3.connect("database.db")

        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO expense (title, category, amount, date) VALUES (?, ?, ?, ?)",
            (title, category, amount, date)
        )

        conn.commit()

        conn.close()
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expense")

    expense = cursor.fetchall()

    conn.close()
    total = 0
    for expe in expense:
        total += expe[3]
    return render_template("index.html", expense=expense, total=total)

@exp.route("/delete/<int:id>")
def delete(id):

    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expense WHERE id=?",
        (id,)
    )

    conn.commit()

    conn.close()

    return redirect("/")
@exp.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):

    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()

    if request.method == "POST":

        title = request.form["title"]
        category = request.form["category"]

        amount = request.form["amount"]

        date = request.form["date"]

        cursor.execute(
            "UPDATE expense SET title=?, category=?, amount=?,date=? WHERE id=?",
            (title, category, amount, date, id)
        )

        conn.commit()

        conn.close()

        return redirect("/")

    cursor.execute(
        "SELECT * FROM expense WHERE id=?",
        (id,)
    )

    expense = cursor.fetchone()

    conn.close()

    return render_template(
        "edit.html",
        expense = expense
    )

if __name__ == "__main__":
    exp.run(debug=True)