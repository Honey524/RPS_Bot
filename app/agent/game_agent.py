from app.models.state import initial_state
from app.logic.game_rules import bot_choose_move, resolve_round
from app.tools.game_tools import validate_move, update_game_state

class GameAgent:
    def __init__(self):
        self.state = initial_state()

    def rules_text(self):
        return (
            "Rules:\n"
            "1. Best of 3 rounds\n"
            "2. Moves: rock, paper, scissors, bomb\n"
            "3. Bomb beats all but can be used once\n"
            "4. Bomb vs bomb is draw\n"
            "5. Invalid input wastes the round"
        )

    def is_game_over(self):
        return self.state["round_number"] >= self.state["max_rounds"]

    # ---------- CORE GAME STEP ----------
    def play_round(self, user_input: str):
        messages = []

        if self.is_game_over():
            return {"game_over": True, "messages": ["Game already ended."]}

        # TOOL: validate_move
        result = validate_move(user_input, self.state)

        if not result["valid"]:
            self.state["round_number"] += 1
            messages.append(f"❌ {result['reason']} Round wasted.")
            return {"messages": messages, "state": self.state}

        user_move = result["move"]
        bot_move = bot_choose_move(self.state)

        winner = resolve_round(user_move, bot_move)

        # TOOL: update_game_state
        self.state = update_game_state(
            self.state, user_move, bot_move, winner
        )

        messages.append(f"You played: {user_move}")
        messages.append(f"Bot played: {bot_move}")

        if winner == "draw":
            messages.append("🤝 Round result: Draw")
        elif winner == "user":
            messages.append("🎉 Round winner: You")
        else:
            messages.append("🤖 Round winner: Bot")

        return {
            "messages": messages,
            "state": self.state,
            "game_over": self.is_game_over(),
            "user_move": user_move,
            "bot_move": bot_move,
            "winner": winner
        }

    def final_result(self):
        if self.state["user_score"] > self.state["bot_score"]:
            return "🏆 Final result: You win!"
        elif self.state["user_score"] < self.state["bot_score"]:
            return "🤖 Final result: Bot wins!"
        else:
            return "⚖️ Final result: Draw!"
        
    def reset_game(self):
        self.state = initial_state()
