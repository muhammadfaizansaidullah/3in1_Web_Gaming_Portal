from flask import Flask, render_template, request, session
from database import (
    init_db,
    get_hangman_categories,
    get_hangman_scores,
    get_guess_scores,
    get_rps_scores,
)
from rps_backend import play_rps
from guess_backend import start_guess_game, check_answer
from hangman_backend import start_hangman_game, guess_letter

app = Flask(__name__)
app.secret_key = "gaming_portal_secret_key"

init_db()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/rps", methods=["GET", "POST"])
def rps():
    result_data = None
    player_name = session.get("player_name", "Player 1")

    if request.method == "POST":
        player_name = request.form.get("player_name", "Player 1").strip() or "Player 1"
        session["player_name"] = player_name
        user_choice = int(request.form.get("choice"))
        result_data = play_rps(player_name, user_choice)

    scores = get_rps_scores()
    return render_template("rps.html", result=result_data, scores=scores, player_name=player_name)


@app.route("/guess", methods=["GET", "POST"])
def guess():
    if request.method == "POST":
        action = request.form.get("action")

        if action == "start":
            player_name = request.form.get("player_name", "Player 1").strip() or "Player 1"
            level = request.form.get("difficulty", "easy")
            session["guess_game"] = start_guess_game(player_name, level)

        elif action == "guess" and "guess_game" in session:
            user_guess = int(request.form.get("user_guess"))
            session["guess_game"] = check_answer(session["guess_game"], user_guess)
            session.modified = True

    game_state = session.get("guess_game")
    scores = get_guess_scores()
    return render_template("guess.html", game=game_state, scores=scores)


@app.route("/hangman", methods=["GET", "POST"])
def hangman():
    if request.method == "POST":
        action = request.form.get("action")

        if action == "start":
            player_name = request.form.get("player_name", "Player 1").strip() or "Player 1"
            category = request.form.get("category", "Animals")
            session["hangman_game"] = start_hangman_game(player_name, category)

        elif action == "guess" and "hangman_game" in session:
            letter = request.form.get("letter", "")
            session["hangman_game"] = guess_letter(session["hangman_game"], letter)
            session.modified = True

    game_state = session.get("hangman_game")
    categories = get_hangman_categories()
    scores = get_hangman_scores()
    return render_template("hangman.html", game=game_state, categories=categories, scores=scores)


if __name__ == "__main__":
    app.run(debug=True)