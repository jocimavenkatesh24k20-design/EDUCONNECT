from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        )

        user = cursor.fetchone()

        conn.close()

        if user is None:
            return render_template(
                "login.html",
                error="Invalid email ID"
            )

        elif user[3] != password:
            return render_template(
                "login.html",
                error="Wrong password"
            )

        else:
            return redirect(url_for("dashboard"))

    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users(name, email, password) VALUES (?, ?, ?)",
            (name, email, password)
        )

        conn.commit()
        conn.close()

        return redirect(url_for("login"))

    return render_template("register.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/progress")
def progress():
    return render_template("progress.html")

@app.route("/materials")
def materials():
    return render_template("materials.html")

@app.route("/skills")
def skills():
    return render_template("skills.html")

@app.route("/quiz")
def quiz():
    return render_template("quiz.html")

@app.route("/generate_quiz", methods=["POST"])
def generate_quiz():

    subject = request.form["subject"]
    difficulty = request.form["difficulty"]
    number = request.form["number"]

    questions = [
        f"What is a basic concept in {subject}?",
        f"Explain an important topic in {subject}.",
        f"Which statement is correct about {subject}?"
    ]

    return render_template(
        "generated_quiz.html",
        questions=questions
    )

if __name__ == "__main__":
    app.run(debug=True)
