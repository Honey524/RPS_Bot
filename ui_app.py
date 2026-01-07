import streamlit as st
import time
from app.agent.game_agent import GameAgent

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="RPS Plus Referee Bot",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------------------------------------
# ENHANCED STYLES + ANIMATIONS (BLACK & WHITE THEME)
# -------------------------------------------------
st.markdown("""
<style>
/* -------- GLOBAL -------- */
.stApp {
    background: linear-gradient(135deg, #000000 0%, #1a1a1a 100%);
}

/* -------- HEADERS -------- */
.main-header {
    text-align: center;
    font-size: 3.5rem;
    font-weight: 800;
    background: linear-gradient(135deg, #ffffff 0%, #d4d4d4 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.5rem;
    animation: fadeInDown 0.8s ease-out;
    letter-spacing: -1px;
}

.sub-header {
    text-align: center;
    color: #a3a3a3;
    font-size: 1.2rem;
    margin-bottom: 2rem;
    animation: fadeInDown 0.8s ease-out 0.2s both;
}

/* -------- CARDS -------- */
.game-card {
    background: rgba(26, 26, 26, 0.8);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 20px;
    padding: 2rem;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.5);
    margin-bottom: 1.5rem;
    animation: fadeInUp 0.8s ease-out;
    transition: all 0.3s ease;
}

.game-card:hover {
    border-color: rgba(255, 255, 255, 0.3);
    box-shadow: 0 12px 40px rgba(255, 255, 255, 0.15);
}

.welcome-card {
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.05) 0%, rgba(255, 255, 255, 0.1) 100%);
    border: 2px solid rgba(255, 255, 255, 0.3);
    border-radius: 24px;
    padding: 3rem;
    text-align: center;
    box-shadow: 0 20px 60px rgba(255, 255, 255, 0.1);
    animation: pulse 2s ease-in-out infinite;
}

/* -------- SCOREBOARD -------- */
.score-container {
    background: linear-gradient(135deg, #000000 0%, #0a0a0a 100%);
    border-radius: 16px;
    padding: 1.5rem;
    text-align: center;
    color: white;
    border: 2px solid rgba(255, 255, 255, 0.2);
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}

.score-container::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
    background: linear-gradient(90deg, #ffffff, #a3a3a3);
}

.score-container:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 30px rgba(255, 255, 255, 0.2);
}

.score-label {
    font-size: 0.9rem;
    color: #a3a3a3;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 0.5rem;
}

.score-value {
    font-size: 2.5rem;
    font-weight: 800;
    background: linear-gradient(135deg, #ffffff 0%, #d4d4d4 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.bomb-available {
    color: #ffffff;
    font-weight: 700;
}

.bomb-used {
    color: #737373;
    font-weight: 700;
}

/* -------- MOVE BUTTONS -------- */
.move-button-container {
    display: flex;
    gap: 1rem;
    margin: 1.5rem 0;
}

.stButton > button {
    border-radius: 16px !important;
    padding: 1.5rem 0.5rem !important;
    font-size: 1.1rem !important;
    font-weight: 700 !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    border: 2px solid transparent !important;
    background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%) !important;
    color: white !important;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.4) !important;
}

.stButton > button:hover {
    transform: translateY(-4px) scale(1.03) !important;
    box-shadow: 0 12px 30px rgba(255, 255, 255, 0.3) !important;
    border-color: #ffffff !important;
    background: linear-gradient(135deg, #404040 0%, #525252 100%) !important;
}

.stButton > button:active {
    transform: translateY(-2px) scale(1.01) !important;
}

/* -------- PRIMARY ACTION BUTTON -------- */
button[kind="primary"] {
    background: linear-gradient(135deg, #ffffff 0%, #d4d4d4 100%) !important;
    border: none !important;
    font-size: 1.2rem !important;
    padding: 1.2rem !important;
    font-weight: 800 !important;
    letter-spacing: 0.5px !important;
    color: #000000 !important;
}

button[kind="primary"]:hover {
    background: linear-gradient(135deg, #e5e5e5 0%, #a3a3a3 100%) !important;
    box-shadow: 0 15px 40px rgba(255, 255, 255, 0.4) !important;
}

/* -------- LOG TILES -------- */
.log-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
    gap: 1rem;
    margin-top: 1rem;
}

.log-tile {
    background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%);
    color: #e5e5e5;
    padding: 1.2rem;
    border-radius: 14px;
    font-size: 0.95rem;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.5);
    border-left: 4px solid #ffffff;
    animation: slideFadeIn 0.5s ease forwards;
    transition: all 0.3s ease;
    line-height: 1.6;
}

.log-tile:hover {
    transform: translateX(5px);
    box-shadow: 0 6px 20px rgba(255, 255, 255, 0.2);
}

.log-game-over {
    background: linear-gradient(135deg, #404040 0%, #525252 100%);
    border-left-color: #ffffff;
    font-weight: 800;
    font-size: 1.1rem;
}

.log-result {
    background: linear-gradient(135deg, #2d2d2d 0%, #404040 100%);
    border-left-color: #d4d4d4;
}

/* -------- PROGRESS BAR -------- */
.stProgress > div > div > div {
    background: linear-gradient(90deg, #ffffff, #a3a3a3) !important;
    height: 8px !important;
    border-radius: 10px !important;
}

/* -------- SECTION HEADERS -------- */
.section-header {
    font-size: 1.8rem;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 1.5rem;
    padding-bottom: 0.5rem;
    border-bottom: 2px solid rgba(255, 255, 255, 0.3);
}

/* -------- MOVE SELECTION INDICATOR -------- */
.selected-move {
    background: linear-gradient(135deg, #ffffff 0%, #d4d4d4 100%);
    color: #000000;
    padding: 1rem;
    border-radius: 12px;
    text-align: center;
    font-size: 1.1rem;
    font-weight: 700;
    margin: 1rem 0;
    animation: pulse 1.5s ease-in-out infinite;
    box-shadow: 0 4px 20px rgba(255, 255, 255, 0.3);
}

/* -------- WIN PROBABILITY -------- */
.probability-container {
    background: linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 100%);
    border: 2px solid rgba(255, 255, 255, 0.2);
    border-radius: 16px;
    padding: 1.5rem;
    margin: 1rem 0;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4);
}

.probability-header {
    text-align: center;
    font-size: 1.1rem;
    font-weight: 600;
    color: #d4d4d4;
    margin-bottom: 1rem;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.probability-bars {
    display: flex;
    gap: 1rem;
    margin-bottom: 0.5rem;
}

.probability-item {
    flex: 1;
    text-align: center;
}

.probability-label {
    font-size: 0.85rem;
    color: #a3a3a3;
    margin-bottom: 0.5rem;
    font-weight: 500;
}

.probability-bar-container {
    background: #000000;
    border-radius: 8px;
    height: 24px;
    overflow: hidden;
    border: 1px solid rgba(255, 255, 255, 0.1);
    position: relative;
}

.probability-bar {
    height: 100%;
    background: linear-gradient(90deg, #ffffff 0%, #d4d4d4 100%);
    transition: width 0.6s ease;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.75rem;
    font-weight: 700;
    color: #000000;
}

.probability-percentage {
    font-size: 1.2rem;
    font-weight: 800;
    color: #ffffff;
    margin-top: 0.5rem;
}

/* -------- ANIMATIONS -------- */
@keyframes fadeInUp {
    from { 
        opacity: 0; 
        transform: translateY(30px); 
    }
    to { 
        opacity: 1; 
        transform: translateY(0); 
    }
}

@keyframes fadeInDown {
    from { 
        opacity: 0; 
        transform: translateY(-30px); 
    }
    to { 
        opacity: 1; 
        transform: translateY(0); 
    }
}

@keyframes slideFadeIn {
    from { 
        opacity: 0; 
        transform: translateX(-20px); 
    }
    to { 
        opacity: 1; 
        transform: translateX(0); 
    }
}

@keyframes pulse {
    0%, 100% { 
        transform: scale(1); 
        opacity: 1; 
    }
    50% { 
        transform: scale(1.02); 
        opacity: 0.95; 
    }
}

/* -------- RESPONSIVE -------- */
@media (max-width: 768px) {
    .main-header {
        font-size: 2.5rem;
    }
    
    .log-grid {
        grid-template-columns: 1fr;
    }
}

/* -------- ALERT CUSTOMIZATION -------- */
.stAlert {
    border-radius: 12px !important;
    animation: slideDown 0.4s ease-out;
}

@keyframes slideDown {
    from {
        opacity: 0;
        transform: translateY(-10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# SESSION STATE INITIALIZATION
# -------------------------------------------------
if "agent" not in st.session_state:
    st.session_state.agent = GameAgent()
    st.session_state.started = False
    st.session_state.logs = []
    st.session_state.selected_move = None

agent = st.session_state.agent

# -------------------------------------------------
# HEADER SECTION
# -------------------------------------------------
st.markdown('<div class="main-header">⚔️ Rock · Paper · Scissors · Plus</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Challenge the AI Referee in an Epic 3-Round Battle</div>', unsafe_allow_html=True)

# -------------------------------------------------
# START SCREEN
# -------------------------------------------------
if not st.session_state.started:
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown('<div class="welcome-card">', unsafe_allow_html=True)
        st.markdown("###  Ready to Begin?")
        st.markdown("")
        st.markdown("Face off against an intelligent AI referee in a thrilling best-of-three match.")
        st.markdown("")
        st.markdown("**Game Features:**")
        st.markdown("- Classic moves: Rock, Paper, Scissors")
        st.markdown("- Special move: Bomb (use once per game)")
        st.markdown("- Real-time AI decision making")
        st.markdown("- Beautiful game tracking")
        st.markdown("")
        
        if st.button(" Start Game", use_container_width=True, type="primary"):
            st.session_state.started = True
            st.rerun()
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    st.stop()

# -------------------------------------------------
# MAIN GAME LAYOUT
# -------------------------------------------------
left_panel, right_panel = st.columns([1.2, 1], gap="large")

# =================================================
# LEFT PANEL — GAME CONTROLS
# =================================================
with left_panel:
    
    # ---------- SCOREBOARD ----------
    st.markdown('<div class="game-card">', unsafe_allow_html=True)
    
    score_col1, score_col2, score_col3 = st.columns(3)
    
    with score_col1:
        st.markdown(f"""
        <div class='score-container'>
            <div class='score-label'>You</div>
            <div class='score-value'>{agent.state['user_score']}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with score_col2:
        st.markdown(f"""
        <div class='score-container'>
            <div class='score-label'>AI Bot</div>
            <div class='score-value'>{agent.state['bot_score']}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with score_col3:
        bomb_status = "Available" if not agent.state["user_used_bomb"] else "Used"
        bomb_class = "bomb-available" if not agent.state["user_used_bomb"] else "bomb-used"
        st.markdown(f"""
        <div class='score-container'>
            <div class='score-label'> Bomb</div>
            <div class='score-value {bomb_class}'>{bomb_status}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Progress indicator
    st.markdown("<br>", unsafe_allow_html=True)
    progress_value = agent.state["round_number"] / agent.state["max_rounds"]
    st.progress(
        progress_value,
        text=f" Round {agent.state['round_number'] + 1} of {agent.state['max_rounds']}"
    )
    
    # ---------- WIN PROBABILITY ----------
    st.markdown('<div class="probability-container">', unsafe_allow_html=True)
    st.markdown('<div class="probability-header"> Win Probability</div>', unsafe_allow_html=True)
    
    # Calculate win probabilities
    total_rounds = agent.state["max_rounds"]
    rounds_played = agent.state["round_number"]
    rounds_remaining = total_rounds - rounds_played
    user_score = agent.state["user_score"]
    bot_score = agent.state["bot_score"]
    
    # Calculate probabilities
    if rounds_remaining == 0:
        # Game is over
        if user_score > bot_score:
            user_prob = 100
            bot_prob = 0
            draw_prob = 0
        elif bot_score > user_score:
            user_prob = 0
            bot_prob = 100
            draw_prob = 0
        else:
            user_prob = 0
            bot_prob = 0
            draw_prob = 100
    else:
        # Game in progress - simple probability calculation
        user_needs = max(0, (total_rounds // 2 + 1) - user_score)
        bot_needs = max(0, (total_rounds // 2 + 1) - bot_score)
        
        if user_needs == 0:
            user_prob = 100
            bot_prob = 0
            draw_prob = 0
        elif bot_needs == 0:
            user_prob = 0
            bot_prob = 100
            draw_prob = 0
        elif user_needs > rounds_remaining and bot_needs > rounds_remaining:
            # Draw is guaranteed
            user_prob = 0
            bot_prob = 0
            draw_prob = 100
        else:
            # Calculate based on wins needed and rounds remaining
            score_diff = user_score - bot_score
            if score_diff > 0:
                user_prob = min(95, 50 + (score_diff * 15))
                bot_prob = max(5, 50 - (score_diff * 15))
            elif score_diff < 0:
                bot_prob = min(95, 50 + (abs(score_diff) * 15))
                user_prob = max(5, 50 - (abs(score_diff) * 15))
            else:
                user_prob = 45
                bot_prob = 45
            draw_prob = 100 - user_prob - bot_prob
    
    # Display probability bars
    st.markdown('<div class="probability-bars">', unsafe_allow_html=True)
    
    # You
    st.markdown(f'''
    <div class="probability-item">
        <div class="probability-label">You</div>
        <div class="probability-bar-container">
            <div class="probability-bar" style="width: {user_prob}%;">
                {user_prob if user_prob >= 15 else ''}%
            </div>
        </div>
        <div class="probability-percentage">{user_prob}%</div>
    </div>
    ''', unsafe_allow_html=True)
    
    # Bot
    st.markdown(f'''
    <div class="probability-item">
        <div class="probability-label">Bot</div>
        <div class="probability-bar-container">
            <div class="probability-bar" style="width: {bot_prob}%;">
                {bot_prob if bot_prob >= 15 else ''}%
            </div>
        </div>
        <div class="probability-percentage">{bot_prob}%</div>
    </div>
    ''', unsafe_allow_html=True)
    
    # Draw
    st.markdown(f'''
    <div class="probability-item">
        <div class="probability-label">Draw</div>
        <div class="probability-bar-container">
            <div class="probability-bar" style="width: {draw_prob}%;">
                {draw_prob if draw_prob >= 15 else ''}%
            </div>
        </div>
        <div class="probability-percentage">{draw_prob}%</div>
    </div>
    ''', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # ---------- MOVE SELECTION ----------
    st.markdown('<div class="game-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-header">Choose Your Move</div>', unsafe_allow_html=True)
    
    move_col1, move_col2, move_col3, move_col4 = st.columns(4)
    
    moves = {
        " Rock": "rock",
        " Paper": "paper",
        " Scissors": "scissors",
        " Bomb": "bomb"
    }
    
    for col, (label, value) in zip([move_col1, move_col2, move_col3, move_col4], moves.items()):
        with col:
            button_disabled = value == "bomb" and agent.state["user_used_bomb"]
            if st.button(
                label, 
                use_container_width=True,
                disabled=button_disabled,
                key=f"move_{value}"
            ):
                st.session_state.selected_move = value
    
    # Display selected move
    if st.session_state.selected_move:
        move_display = st.session_state.selected_move.upper()
        st.markdown(
            f'<div class="selected-move"> Selected: {move_display}</div>',
            unsafe_allow_html=True
        )
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # ---------- PLAY BUTTON ----------
    if st.button("⚡ Play This Move", type="primary", use_container_width=True):
        
        if not st.session_state.selected_move:
            st.error("Please select a move first.")
            st.stop()
        
        # Show loading animation
        with st.spinner(" AI Referee is analyzing..."):
            time.sleep(0.8)
        
        # Execute the move
        result = agent.play_round(st.session_state.selected_move)
        
        # Process messages
        for msg in result.get("messages", []):
            st.session_state.logs.append(msg)
        
        # Add structured summary
        if "summary" in result:
            summary = result['summary']
            summary_text = (
                f"⚔️ Round {summary['round']} → "
                f"You: {summary['user_move'].upper()} | "
                f"Bot: {summary['bot_move'].upper()} | "
                f"Winner: {summary['winner'].upper()}"
            )
            st.session_state.logs.append(summary_text)
        
        # Reset selected move
        st.session_state.selected_move = None
        
        # Handle game over
        if result.get("game_over"):
            st.session_state.logs.append("🏁 GAME OVER")
            st.session_state.logs.append(agent.final_result())
            
            # Show final result
            if agent.state["user_score"] > agent.state["bot_score"]:
                st.balloons()
                time.sleep(0.5)
            
            st.rerun()
        else:
            st.rerun()

# =================================================
# RIGHT PANEL — GAME LOG
# =================================================
with right_panel:
    
    st.markdown('<div class="game-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-header">Game Log</div>', unsafe_allow_html=True)
    
    if st.session_state.logs:
        st.markdown('<div class="log-grid">', unsafe_allow_html=True)
        
        for log_entry in st.session_state.logs:
            # Apply special styling for game over and final result
            tile_class = "log-tile"
            if "GAME OVER" in log_entry:
                tile_class += " log-game-over"
            elif "won" in log_entry.lower() or "draw" in log_entry.lower():
                tile_class += " log-result"
            
            st.markdown(
                f'<div class="{tile_class}">{log_entry}</div>',
                unsafe_allow_html=True
            )
        
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info(" Your game actions and results will appear here.")
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # ---------- GAME OVER ACTIONS ----------
    if agent.is_game_over():
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Display final message
        if agent.state["user_score"] > agent.state["bot_score"]:
            st.success("🎉 Congratulations! You won the match!")
        elif agent.state["user_score"] < agent.state["bot_score"]:
            st.error("The AI Bot won this time. Better luck next time!")
        else:
            st.info(" It's a draw! Well played!")
        
        # Restart button
        if st.button("Play Again", use_container_width=True, type="primary"):
            st.session_state.agent = GameAgent()
            st.session_state.started = False
            st.session_state.logs = []
            st.session_state.selected_move = None
            st.rerun()