import random
from database import save_rps_score, get_rps_scores

CHOICE_NAMES = ["Rock", "Paper", "Scissors"]


def play_rps(player_name, user_choice):
    # user_choice is 0 for Rock, 1 for Paper, 2 for Scissors
    user_choice = int(user_choice)
    computer_choice = random.randint(0, 2)

    if user_choice >= 3 or user_choice < 0:
        result = "You typed an invalid number. You lose!"
        user_label = "Invalid"
    elif user_choice == 0 and computer_choice == 2:
        result = "You win!"
        user_label = CHOICE_NAMES[user_choice]
    elif computer_choice == 0 and user_choice == 2:
        result = "You lose!"
        user_label = CHOICE_NAMES[user_choice]
    elif computer_choice > user_choice:
        result = "You lose!"
        user_label = CHOICE_NAMES[user_choice]
    elif user_choice > computer_choice:
        result = "You win!"
        user_label = CHOICE_NAMES[user_choice]
    else:
        result = "It's a draw!"
        user_label = CHOICE_NAMES[user_choice]

    computer_label = CHOICE_NAMES[computer_choice]

    # Save match result to database
    save_rps_score(player_name, user_label, computer_label, result)

    return {
        "player_name": player_name,
        "user_choice": user_label,
        "computer_choice": computer_label,
        "result": result,
        "history": get_rps_scores()
    }