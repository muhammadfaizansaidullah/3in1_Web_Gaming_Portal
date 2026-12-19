from random import randint
from database import get_guess_setting, save_guess_score

EASY_LEVEL_TURNS = 10
HARD_LEVEL_TURNS = 5


def start_guess_game(player_name, level="easy"):
    setting = get_guess_setting(level)
    turns = setting["turns"]
    answer = randint(setting["min_number"], setting["max_number"])

    return {
        "player_name": player_name,
        "difficulty": level,
        "answer": answer,
        "turns": turns,
        "game_over": False,
        "result": None,
        "message": f"I'm thinking of a number between {setting['min_number']} and {setting['max_number']}."
    }


def check_answer(state, user_guess):
    if state["game_over"]:
        return state

    actual_answer = state["answer"]
    turns = state["turns"]

    if user_guess > actual_answer:
        turns -= 1
        state["turns"] = turns
        state["message"] = "Too high."
    elif user_guess < actual_answer:
        turns -= 1
        state["turns"] = turns
        state["message"] = "Too low."
    else:
        state["game_over"] = True
        state["result"] = "Win"
        state["message"] = f"You got it! The answer was {actual_answer}."
        save_guess_score(state["player_name"], state["difficulty"], actual_answer, turns, "Win")
        return state

    # Check if turns ran out
    if turns == 0:
        state["game_over"] = True
        state["result"] = "Lose"
        state["message"] = f"You've run out of guesses, you lose. The answer is {actual_answer}."
        save_guess_score(state["player_name"], state["difficulty"], actual_answer, 0, "Lose")

    return state