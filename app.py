
from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

announcements = [
    {
        "title": "Welcome to Smart Campus",
        "message": "Your digital campus platform is now active!",
        "date": "Today"
    },
    {
        "title": "Library Update",
        "message": "The library will remain open until 8 PM.",
        "date": "Today"
    }
]

complaints = []


@app.route("/")
def home():
    return render_template(
        "index.html",
        announcements=announcements,
        complaints=complaints
    )


@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name", "").strip()
    block = request.form.get("block", "").strip()
    issue = request.form.get("issue", "").strip()

    if name and block and issue:
        complaints.append({
            "name": name,
            "block": block,
            "issue": issue,
            "status": "Pending",
            "date": datetime.now().strftime("%d-%m-%Y %H:%M")
        })

    return redirect(url_for("home"))


@app.route("/health")
def health():
    return {"status": "healthy", "application": "Smart Campus"}


@app.route("/admin")
def admin():
    return render_template("admin.html", complaints=complaints)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
