
from flask import (
    Flask, render_template, request,
    jsonify, redirect, url_for, session
)

from database import (
    init_db,
    save_game,
    get_game_results,
    has_parent_password,
    set_parent_password,
    check_parent_password
)

from functools import wraps

app = Flask(__name__)

# Development secret key
SECRET_FILE = Path(__file__).with_name(".zehnak_secret")

if not SECRET_FILE.exists():
    SECRET_FILE.write_text(
        secrets.token_hex(32),
        encoding="utf-8"
    )
import secrets
from pathlib import Path
app.secret_key = SECRET_FILE.read_text(
    encoding="utf-8"
).strip()

init_db()


# Check parent login
def parent_required(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        if not session.get("parent_logged_in"):
            return redirect(url_for("parent_login"))

        return function(*args, **kwargs)

    return wrapper


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/find-objects")
def find_objects():
    return render_template("find_objects.html")


@app.route("/save-result", methods=["POST"])
def save_result():

    data = request.get_json()

    if not data:
        return jsonify({"message": "No data received"}), 400

    try:
        score = int(data["score"])
        attempts = int(data["attempts"])
        mistakes = int(data["mistakes"])
        completed_levels = int(data["completed_levels"])
        duration_seconds = int(data["duration_seconds"])

        if min(score, attempts, mistakes,
               completed_levels, duration_seconds) < 0:
            return jsonify({"message": "Invalid values"}), 400

        save_game(
            "Find the Objects",
            score,
            attempts,
            mistakes,
            completed_levels,
            duration_seconds
        )

        return jsonify({"message": "Result saved successfully"})

    except (KeyError, TypeError, ValueError):
        return jsonify({"message": "Invalid data"}), 400


# Parent login and password setup
@app.route("/parent-login", methods=["GET", "POST"])
def parent_login():

    setup_mode = not has_parent_password()

    if request.method == "POST":

        password = request.form.get("password", "")

        if setup_mode:

            confirm_password = request.form.get(
                "confirm_password", ""
            )

            if len(password) < 8:
                return render_template(
                    "parent_login.html",
                    setup_mode=True,
                    error="Password must have at least 8 characters."
                )

            if password != confirm_password:
                return render_template(
                    "parent_login.html",
                    setup_mode=True,
                    error="Passwords do not match."
                )

            set_parent_password(password)

            session["parent_logged_in"] = True

            return redirect(url_for("parent_dashboard"))

        else:

            if check_parent_password(password):

                session["parent_logged_in"] = True

                return redirect(url_for("parent_dashboard"))

            return render_template(
                "parent_login.html",
                setup_mode=False,
                error="Incorrect password. Please try again."
            )

    return render_template(
        "parent_login.html",
        setup_mode=setup_mode,
        error=None
    )


@app.route("/parent-dashboard")
@parent_required
def parent_dashboard():

    results = get_game_results()

    total_score = sum(row["score"] for row in results)
    total_attempts = sum(row["attempts"] for row in results)
    total_mistakes = sum(row["mistakes"] for row in results)
    total_levels = sum(row["completed_levels"] for row in results)

    max_score = max(
        (row["score"] for row in results),
        default=0
    )

    chart_results = results[:10]

    return render_template(
        "parent_dashboard.html",
        results=results,
        total_score=total_score,
        total_attempts=total_attempts,
        total_mistakes=total_mistakes,
        total_levels=total_levels,
        max_score=max_score,
        chart_results=chart_results
    )
if __name__ == "__main__":
    app.run(debug=True)

