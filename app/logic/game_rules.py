import random

VALID_MOVES = ["rock", "paper", "scissors", "bomb"]

def is_valid_move(move: str) -> bool:
    return move in VALID_MOVES


def bot_choose_move(state):
    choices = ["rock", "paper", "scissors"]

    # Bot can use bomb once
    if not state["bot_used_bomb"]:
        choices.append("bomb")

    return random.choice(choices)


def resolve_round(user_move, bot_move):
    # Draw case
    if user_move == bot_move:
        return "draw"

    # Bomb logic
    if user_move == "bomb" and bot_move != "bomb":
        return "user"
    if bot_move == "bomb" and user_move != "bomb":
        return "bot"

    # Normal RPS logic
    rules = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    if rules[user_move] == bot_move:
        return "user"
    else:
        return "bot"
