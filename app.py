"""Number Guessing Game and Word Counter: a small Flask learning project."""

import os
import random
import re
from collections import Counter

from flask import Flask, flash, redirect, render_template, request, session, url_for
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "change-this-secret-key-for-deployment")
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024  # Limit uploads to 2 MB.
ALLOWED_EXTENSIONS = {"txt"}
MAX_ATTEMPTS = 7


def start_new_game():
    """Set up a fresh game in the visitor's signed Flask session."""
    session["target_number"] = random.randint(1, 100)
    session["attempts"] = 0
    session["game_over"] = False
    session.pop("last_guess", None)
    session.pop("game_result", None)


def allowed_file(filename):
    """Return True only for filenames ending in the supported .txt extension."""
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.get("/")
def index():
    if "target_number" not in session:
        start_new_game()
    return render_template(
        "index.html",
        attempts=session.get("attempts", 0),
        max_attempts=MAX_ATTEMPTS,
        game_over=session.get("game_over", False),
        last_guess=session.get("last_guess"),
        game_result=session.get("game_result"),
    )


@app.post("/guess")
def guess():
    """Validate a guess, count valid attempts, and give the player a useful hint."""
    if "target_number" not in session or session.get("game_over"):
        flash("Start a new game to make a guess.", "error")
        return redirect(url_for("index"))

    raw_guess = request.form.get("guess", "").strip()
    try:
        value = int(raw_guess)
    except (TypeError, ValueError):
        flash("Enter a whole number between 1 and 100.", "error")
        return redirect(url_for("index"))
    if not 1 <= value <= 100:
        flash("Your guess must be between 1 and 100.", "error")
        return redirect(url_for("index"))

    session["attempts"] = session.get("attempts", 0) + 1
    session["last_guess"] = value
    target = session["target_number"]
    if value == target:
        score = max(20, 100 - (session["attempts"] - 1) * 12)
        session["game_over"] = True
        session["game_result"] = {"won": True, "score": score, "number": target}
        flash(f"You got it in {session['attempts']} { 'guess' if session['attempts'] == 1 else 'guesses' }! You earned {score} points.", "success")
    elif session["attempts"] >= MAX_ATTEMPTS:
        session["game_over"] = True
        session["game_result"] = {"won": False, "number": target}
        flash(f"That was your seventh valid guess. The number was {target}.", "error")
    else:
        hint = "Too low" if value < target else "Too high"
        flash(f"{hint}! Try again. {MAX_ATTEMPTS - session['attempts']} guesses left.", "info")
    return redirect(url_for("index"))


@app.post("/new-game")
def new_game():
    start_new_game()
    flash("A fresh number is ready. Good luck!", "success")
    return redirect(url_for("index"))


@app.route("/word-counter", methods=["GET", "POST"])
def word_counter():
    """Read a text upload and count case-insensitive words without punctuation."""
    results = None
    filename = None
    if request.method == "POST":
        uploaded = request.files.get("file")
        if uploaded is None or not uploaded.filename:
            flash("Choose a .txt file to count.", "error")
        elif not allowed_file(uploaded.filename):
            flash("That file type is not supported. Please upload a .txt file.", "error")
        else:
            filename = secure_filename(uploaded.filename)
            try:
                content = uploaded.read().decode("utf-8-sig")
            except UnicodeDecodeError:
                flash("This file could not be read as UTF-8 text. Save it as UTF-8 and try again.", "error")
            else:
                # Unicode letters and numbers remain part of words; punctuation is a separator.
                words = re.findall(r"[^\W_]+", content.casefold(), flags=re.UNICODE)
                if not words:
                    flash("The file is empty or contains no words. Add some text and try again.", "error")
                else:
                    frequencies = Counter(words)
                    results = {
                        "total": len(words),
                        "unique": len(frequencies),
                        "frequencies": sorted(frequencies.items(), key=lambda item: (-item[1], item[0])),
                    }
                    flash("Your text has been counted successfully.", "success")
    return render_template("word_counter.html", results=results, filename=filename)


@app.errorhandler(413)
def upload_too_large(_error):
    flash("That file is too large. The maximum upload size is 2 MB.", "error")
    return redirect(url_for("word_counter"))


if __name__ == "__main__":
    app.run(debug=True)
