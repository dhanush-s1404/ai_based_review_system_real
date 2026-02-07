from flask import Flask, render_template, request, redirect, session
from modules.auth import register_user, login_user, create_users_table
from modules.submission import get_submitted_code
from modules.analysis import analyze_code
from modules.issues import detect_issues
from modules.recommendations import generate_recommendations
from modules.report import generate_report

app = Flask(__name__)
app.secret_key = "secretkey"

# Create DB tables safely
create_users_table()

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = login_user(request.form["username"], request.form["password"])
        if user:
            session["user"] = user[1]  # username
            return redirect("/submit")
    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        register_user(request.form["username"], request.form["password"])
        return redirect("/")
    return render_template("register.html")


@app.route("/submit", methods=["GET", "POST"])
def submit():
    if "user" not in session:
        return redirect("/")

    if request.method == "POST":
        code, error = get_submitted_code(request)
        if error:
            return error

        language = request.form.get("language", "python")

        analysis = analyze_code(code, language)
        issues = detect_issues(analysis)
        recommendations = generate_recommendations(issues)
        report = generate_report(analysis, issues, code, language)

        return render_template("report.html", report=report)

    return render_template("submit.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
