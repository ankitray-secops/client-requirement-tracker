from flask import Flask, render_template, request, redirect, url_for
from database import get_db, init_db

app = Flask(__name__)
init_db()

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/submit", methods=["GET", "POST"])
def submit():
    if request.method == "POST":
        title = request.form["title"].strip()
        if not title:
            return "Title cannot be empty", 400
        conn = get_db()
        conn.execute(
            "INSERT INTO requests (client_id, title) VALUES (?, ?)",
            (1, title),
        )
        conn.commit()
        conn.close()
        return redirect(url_for("requests_list"))
    return render_template("submit.html")

@app.route("/requests")
def requests_list():
    conn = get_db()
    rows = conn.execute(
        "SELECT id, title, status, created_at FROM requests ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return render_template("requests.html", requests=rows)

if __name__ == "__main__":
    app.run(debug=True)