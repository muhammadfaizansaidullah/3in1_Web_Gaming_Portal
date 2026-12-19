from database import get_random_word, save_hangman_score


def start_hangman_game(player_name, category="Animals"):
    word_data = get_random_word(category)
    chosen_word = word_data["word"].lower()

    placeholder = ""
    for position in range(len(chosen_word)):
        placeholder += "_"

    return {
        "player_name": player_name,
        "category": word_data["category"],
        "chosen_word": chosen_word,
        "display": placeholder,
        "correct_letters": [],
        "guessed_letters": [],
        "lives": 6,
        "game_over": False,
        "result": None,
        "message": f"Category: {word_data['category']}. Guess a letter!"
    }


def guess_letter(state, guess):
    if state["game_over"]:
        return state

    guess = guess.strip().lower()
    chosen_word = state["chosen_word"]

    if len(guess) != 1 or not guess.isalpha():
        state["message"] = "Please enter a single valid letter."
        return state

    if guess in state["guessed_letters"]:
        state["message"] = f"You've already guessed '{guess}'."
        return state

    state["guessed_letters"].append(guess)

    display = ""
    for letter in chosen_word:
        if letter == guess:
            display += letter
            if guess not in state["correct_letters"]:
                state["correct_letters"].append(guess)
        elif letter in state["correct_letters"]:
            display += letter
        else:
            display += "_"

    state["display"] = display

    if guess not in chosen_word:
        state["lives"] -= 1
        if state["lives"] == 0:
            state["game_over"] = True
            state["result"] = "Lose"
            state["message"] = f"It was '{chosen_word}'! You lose."
            save_hangman_score(state["player_name"], state["category"], chosen_word, 0, "Lose")
        else:
            state["message"] = f"You guessed '{guess}', that's not in the word. You lose a life."
    else:
        state["message"] = f"Good guess! '{guess}' is in the word."

    if "_" not in display and not state["game_over"]:
        state["game_over"] = True
        state["result"] = "Win"
        state["message"] = f"You win! The word was '{chosen_word}'."
        save_hangman_score(state["player_name"], state["category"], chosen_word, state["lives"], "Win")

    return state