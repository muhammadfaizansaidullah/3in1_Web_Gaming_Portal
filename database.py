import sqlite3
from hangman_words import WORDS_BY_CATEGORY

DB_NAME = "games.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # 1. Hangman Words Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS hangman_words (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT,
            word TEXT
        )
    """)

    # 2. Hangman Scores Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS hangman_scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            player_name TEXT,
            category TEXT,
            word TEXT,
            lives_left INTEGER,
            result TEXT
        )
    """)

    # 3. Number Guessing Settings Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS guess_settings (
            difficulty TEXT PRIMARY KEY,
            min_number INTEGER,
            max_number INTEGER,
            turns INTEGER
        )
    """)

    # 4. Number Guessing Scores Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS guess_scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            player_name TEXT,
            difficulty TEXT,
            answer INTEGER,
            turns_left INTEGER,
            result TEXT
        )
    """)

    # 5. Rock Paper Scissors Scores Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS rps_scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            player_name TEXT,
            user_choice TEXT,
            computer_choice TEXT,
            result TEXT
        )
    """)

    # Load all 80 words from hangman_words.py into database (only once)
    cursor.execute("SELECT COUNT(*) FROM hangman_words")
    if cursor.fetchone()[0] == 0:
        word_rows = []
        for category, word_list in WORDS_BY_CATEGORY.items():
            for word in word_list:
                word_rows.append((category, word.lower()))
        cursor.executemany("INSERT INTO hangman_words (category, word) VALUES (?, ?)", word_rows)

    # Load Number Guessing levels into database (only once)
    cursor.execute("SELECT COUNT(*) FROM guess_settings")
    if cursor.fetchone()[0] == 0:
        settings = [
            ("easy", 1, 100, 10),
            ("hard", 1, 100, 5)
        ]
        cursor.executemany("INSERT INTO guess_settings VALUES (?, ?, ?, ?)", settings)

    conn.commit()
    conn.close()


# --- HANGMAN DATABASE FUNCTIONS ---
def get_hangman_categories():
    conn = get_connection()
    rows = conn.execute("SELECT DISTINCT category FROM hangman_words").fetchall()
    conn.close()
    return [row["category"] for row in rows]


def get_random_word(category):
    conn = get_connection()
    row = conn.execute(
        "SELECT category, word FROM hangman_words WHERE category = ? ORDER BY RANDOM() LIMIT 1",
        (category,)
    ).fetchone()
    conn.close()
    return dict(row)


def save_hangman_score(player_name, category, word, lives_left, result):
    conn = get_connection()
    conn.execute(
        "INSERT INTO hangman_scores (player_name, category, word, lives_left, result) VALUES (?, ?, ?, ?, ?)",
        (player_name, category, word, lives_left, result)
    )
    conn.commit()
    conn.close()


def get_hangman_scores():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM hangman_scores ORDER BY id DESC LIMIT 10").fetchall()
    conn.close()
    return [dict(row) for row in rows]


# --- NUMBER GUESSING DATABASE FUNCTIONS ---
def get_guess_setting(difficulty):
    conn = get_connection()
    row = conn.execute("SELECT * FROM guess_settings WHERE difficulty = ?", (difficulty.lower(),)).fetchone()
    conn.close()
    return dict(row)


def save_guess_score(player_name, difficulty, answer, turns_left, result):
    conn = get_connection()
    conn.execute(
        "INSERT INTO guess_scores (player_name, difficulty, answer, turns_left, result) VALUES (?, ?, ?, ?, ?)",
        (player_name, difficulty, answer, turns_left, result)
    )
    conn.commit()
    conn.close()


def get_guess_scores():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM guess_scores ORDER BY id DESC LIMIT 10").fetchall()
    conn.close()
    return [dict(row) for row in rows]


# --- ROCK PAPER SCISSORS DATABASE FUNCTIONS ---
def save_rps_score(player_name, user_choice, computer_choice, result):
    conn = get_connection()
    conn.execute(
        "INSERT INTO rps_scores (player_name, user_choice, computer_choice, result) VALUES (?, ?, ?, ?)",
        (player_name, user_choice, computer_choice, result)
    )
    conn.commit()
    conn.close()


def get_rps_scores():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM rps_scores ORDER BY id DESC LIMIT 10").fetchall()
    conn.close()
    return [dict(row) for row in rows]


if __name__ == "__main__":
    init_db()
    print("Categories:", get_hangman_categories())
    print("Random Fruit Word:", get_random_word("Fruits"))
    print("Easy Settings:", get_guess_setting("easy"))