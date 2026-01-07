from app.logic.game_rules import is_valid_move

# ---------- TOOL 1 ----------
def validate_move(move: str, state: dict):
    """
    TOOL: validate_move
    Validates user input and enforces bomb rule.
    """
    move = move.lower()

    if not is_valid_move(move):
        return {"valid": False, "reason": "Invalid move."}

    if move == "bomb" and state["user_used_bomb"]:
        return {"valid": False, "reason": "You already used bomb."}

    return {"valid": True, "move": move}


# ---------- TOOL 2 ----------
def update_game_state(state: dict, user_move: str, bot_move: str, winner: str):
    """
    TOOL: update_game_state
    Mutates game state after each round.
    """
    state["round_number"] += 1

    if user_move == "bomb":
        state["user_used_bomb"] = True
    if bot_move == "bomb":
        state["bot_used_bomb"] = True

    if winner == "user":
        state["user_score"] += 1
    elif winner == "bot":
        state["bot_score"] += 1

    return state
