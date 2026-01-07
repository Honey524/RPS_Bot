# Rock · Paper · Scissors · Plus

A sophisticated, AI-powered Rock-Paper-Scissors game with a sleek black and white UI, real-time win probability calculations, and an intelligent AI referee bot.

![Game Status](https://img.shields.io/badge/status-active-success.svg)
![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)

## ✨ Features

### Core Gameplay
- **Classic Moves**: Rock, Paper, Scissors
- **Special Move**: Bomb (one-time use power move)
- **Best of 3**: Competitive 3-round match format
- **AI Opponent**: Intelligent referee bot with dynamic decision-making

### Advanced Features
- **Real-time Win Probability**: Live probability calculations showing your chances of winning, losing, or drawing
- **Dynamic Scoreboard**: Track scores for both players with elegant animations
- **Game Log**: Comprehensive move-by-move history with beautiful tile display
- **Bomb Tracker**: Visual indicator showing bomb availability status

### Design Highlights
- **Monochrome Elegance**: Sophisticated black and white theme
- **Smooth Animations**: Fade-in, slide-in, pulse, and hover effects
- **Responsive Layout**: Works seamlessly on desktop and mobile devices
- **Glassmorphic Cards**: Modern UI with backdrop blur effects
- **Interactive Elements**: Dynamic button states and visual feedback

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Virtual environment (recommended)

### Quick Start

From the terminal (as shown in your project):
```bash
# Navigate to project
cd RPS_Plus

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate     # Windows

# Run the application
streamlit run ui_app.py

```

### Setup Instructions

1. **Navigate to project directory**
   ```bash
   cd RPS_Plus
   ```

2. **Create and activate virtual environment** (recommended)
   ```bash
   # Create virtual environment
   python -m venv venv
   
   # Activate on Windows
   venv\Scripts\activate
   
   # Activate on macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install streamlit
   # Or if requirements.txt exists:
   pip install -r requirements.txt
   ```

4. **Verify project structure**
   ```
   Ensure you have:
   - app/agent/game_agent.py
   - app/logic/game_rules.py
   - app/models/state.py
   - ui_app.py 
   ```

5. **Run the enhanced application**

   ## Run the original UI
   streamlit run ui_app.py
   ```

6. **Open in browser**
   - The app will automatically open at `http://localhost:8501`
   - Or manually navigate to the URL shown in terminal

## Project Structure

```
RPS_Plus/
│
├── app/
│   ├── agent/
│   │   ├── __init__.py
│   │   └── game_agent.py         # Game logic and AI referee
│   │
│   ├── logic/
│   │   ├── __init__.py
│   │   └── game_rules.py         # Game rules implementation
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── state.py              # Game state management
│   │
│   └── tools/
│       ├── __init__.py
│       ├── game_tools.py         # Utility functions
│       └── main.py               # Entry point
│
├── logic/
│   ├── __init__.py
│   └── game_rules.py             # Alternative game rules
│
├── models/
│   ├── __init__.py
│   └── state.py                  # State models
│
├── tools/
│   ├── __init__.py
│   ├── game_tools.py             # Game utilities
│   └── main.py                   # Main entry
│
├── venv/                         # Virtual environment
├── ui_app.py                     # Original Streamlit UI
├── app_enhanced_bw.py            # Enhanced Black & White UI
├── README.md                     # This file
└── requirements.txt              # Python dependencies
```

## How to Play

### Starting the Game
1. Launch the application
2. Click the **"Start Game"** button on the welcome screen
3. The game board will initialize with round 1

### Making Moves
1. **Choose your move** from four options:
   - 🪨 **Rock**: Beats Scissors
   - 📄 **Paper**: Beats Rock
   - ✂️ **Scissors**: Beats Paper
   - 💣 **Bomb**: Special move (one-time use)

2. **Click the move button** to select
3. **Press "⚡ Play This Move"** to execute
4. Watch the AI referee make its decision
5. View results in the game log

### Winning the Game
- **Win Condition**: Score more points than the bot in 3 rounds
- **Draw**: Both players have equal scores after all rounds
- **Strategy**: Save your bomb for a crucial moment!

### Win Probability
The probability section shows:
- **Your Win Chance**: Based on current score and rounds remaining
- **Bot Win Chance**: AI's likelihood of victory
- **Draw Chance**: Probability of a tie game

Probabilities update after each round to reflect the current game state.

## Game Logic

### Move Outcomes
```
Rock > Scissors
Paper > Rock
Scissors > Paper
Bomb > All (one-time use)
```

### Probability Calculation
The win probability is calculated based on:
- Current scores (You vs Bot)
- Rounds remaining
- Wins needed to secure victory
- Score differential advantage

**Formula Logic:**
- If leading by 1: ~65% win probability
- If leading by 2: ~80% win probability
- If tied: ~45% each (10% draw chance)
- If trailing: Inverse probabilities apply

## UI Components

### Available UI Versions

**1. Original UI (`ui_app.py`)**
- Classic interface with blue theme
- Standard functionality
- Lightweight and fast

**2. Enhanced Black & White UI (`app_enhanced_bw.py`)**
- Sophisticated monochrome design
- Win probability display
- Advanced animations and effects
- Modern glassmorphic cards
- This is the recommended version

### Scoreboard
- **Player Score**: Your current wins
- **Bot Score**: AI referee's wins
- **Bomb Status**: Available or Used indicator

### Move Selection Panel
- Four interactive buttons with hover effects
- Visual feedback on selected move
- Disabled state for used bomb

### Game Log
- Grid layout with responsive tiles
- Move history with round numbers
- Winner announcements
- Special styling for game-over messages

### Win Probability Display
- Three horizontal progress bars
- Real-time percentage updates
- Smooth animated transitions

## Architecture

### Module Organization

**`app/agent/game_agent.py`**
- Core game logic
- AI decision making
- State management
- Round execution

**`app/logic/game_rules.py`**
- Move validation
- Winner determination
- Rule enforcement

**`app/models/state.py`**
- Game state data structures
- Score tracking
- Round management

**`app/tools/`**
- Utility functions
- Helper methods
- Main entry point

## ⚙️ Configuration

### Customizing the Game

**Modify rounds** (in `game_agent.py`):
```python
"max_rounds": 5  # Change from 3 to 5 rounds
```

**Adjust colors** (in `app_enhanced_bw.py`):
```css
/* Change gradient colors in the <style> section */
background: linear-gradient(135deg, #000000 0%, #1a1a1a 100%);
```

**Probability algorithm** (in `app_enhanced_bw.py`):
```python
# Modify the probability calculation logic
user_prob = min(95, 50 + (score_diff * 15))  # Adjust multiplier
```

## Technical Details

### Built With
- **Streamlit**: Web application framework
- **Python**: Core programming language
- **HTML/CSS**: Custom styling and animations
- **JavaScript**: (via Streamlit) for interactivity

### Key Technologies
- Streamlit session state for game persistence
- Custom CSS with gradient effects
- Responsive grid layouts
- Animation keyframes for smooth transitions

### Browser Compatibility
- Chrome (recommended)
- Firefox
- Safari
- Edge

## Troubleshooting

### Common Issues

**Game won't start:**
- Ensure all files are in correct paths:
  - `app/agent/game_agent.py`
  - `app/logic/game_rules.py`
  - `app/models/state.py`
- Check Python version (3.8+)
- Verify Streamlit installation: `streamlit --version`
- Activate virtual environment: `source venv/bin/activate`

**Import errors:**
```bash
# If you see "ModuleNotFoundError"
# Make sure you're in the RPS_Plus directory
cd RPS_Plus

# Verify __init__.py files exist in:
# - app/
# - app/agent/
# - app/logic/
# - app/models/
# - app/tools/
```

**Styling not loading:**
- Clear browser cache
- Refresh the page (Ctrl+R or Cmd+R)
- Check console for CSS errors
- Try incognito/private browsing mode

**Probability not updating:**
- Verify game state is being tracked
- Check round number increments
- Review calculation logic in `ui_app.py`
- Ensure `agent.state` is accessible

**Port already in use:**
```bash
# If port 8501 is busy, specify another port
streamlit run ui_app.py --server.port 8502
```

### Getting Help
If you encounter issues:
1. Check the error messages in terminal
2. Review the console logs in browser DevTools
3. Ensure all dependencies are installed
4. Verify file paths are correct

## 🔮 Future Enhancements

Potential features for future versions:
- [ ] Multiplayer mode (PvP)
- [ ] Additional special moves
- [ ] Tournament brackets
- [ ] Player statistics and history
- [ ] Sound effects and music
- [ ] Difficulty levels for AI
- [ ] Customizable themes
- [ ] Leaderboard system
- [ ] Move prediction hints
- [ ] Replay functionality
- [ ] Automated tests and logic validation
- [ ] Structured JSON responses
- [ ] Multi-game sessions
- [ ] Natural language input understanding

## 💻 Development

### Development Environment

The project is set up for VS Code with the following structure visible in the explorer:
- Python virtual environment (`venv/`)
- Multiple module directories
- README with documentation
- Requirements file for dependencies

### Running in Development Mode

**Using VS Code Terminal:**
```bash
# Activate virtual environment
source venv/bin/activate

# Run with auto-reload
streamlit run ui_app.py --server.runOnSave true

# Run on specific port
streamlit run ui_app.py --server.port 8511
```

**Viewing Logs:**
```bash
# Check Streamlit logs
streamlit run ui_app.py --logger.level debug
```

### Code Organization

**Best Practices:**
- Keep game logic in `app/agent/`
- Store rules in `app/logic/`
- Manage state in `app/models/`
- UI code in root `.py` files
- Use virtual environment for isolation

### Testing Your Changes

After modifying code:
1. Save the file (Ctrl+S / Cmd+S)
2. Streamlit auto-reloads if `runOnSave` is enabled
3. Check terminal for errors
4. Test in browser at `localhost:8501`

## 📜 Game Rules

### Standard Rules
1. Each player selects a move simultaneously
2. Moves are revealed and compared
3. Winner is determined by move hierarchy
4. First to win majority of rounds wins the match

### Special Rules
1. **Bomb Move**: Can be used once per game
   - Beats all standard moves
   - If both players use bomb, it's a draw
   - Cannot be used again once used

2. **Round System**: Best of 3 format
   - 3 total rounds per game
   - Most wins determines overall winner
   - Ties are possible if scores are equal

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

Created by Honey J

**Enjoy the game! May the odds be ever in your favor! 🎲**