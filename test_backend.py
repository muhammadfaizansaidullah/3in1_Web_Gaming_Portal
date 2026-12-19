from database import init_db, get_rps_scores, get_guess_scores, get_hangman_scores
from rps_backend import play_rps
from guess_backend import start_guess_game, check_guess
from hangman_backend import start_hangman_game, guess_letter

# 1. Database check
init_db()
print("1. Database OK")

# 2. RPS check
rps = play_rps("TestUser", "Rock")
print("2. RPS OK ->", rps["player_choice"], "vs", rps["computer_choice"], "=", rps["result"])

# 3. Number Guessing check
g = start_guess_game("TestUser", "Easy")
g = check_guess(g, g["secret_number"])
print("3. Number Guessing OK ->", g["result"], "in", g["attempts_used"], "tries")

# 4. Hangman check
h = start_hangman_game("TestUser", "Tech")
for ch in set(h["secret_word"]):
    h = guess_letter(h, ch)
print("4. Hangman OK -> Word:", h["secret_word"], "| Result:", h["result"])

# 5. Saved records check
print("\n--- Saved in Database ---")
print("RPS rows:", len(get_rps_scores()))
print("Guess rows:", len(get_guess_scores()))
print("Hangman rows:", len(get_hangman_scores()))