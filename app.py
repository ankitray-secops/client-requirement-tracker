from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/submit", methods=["GET", "POST"])
def submit():
    if request.method == "POST":
        title = request.form["title"]
        return f"Received: {title}"
    return render_template("submit.html")

if __name__ == "__main__":
    app.run(debug=True)