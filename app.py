# app.py
import streamlit as st
import random

# --- Helper Functions ---

def roll_dice():
    return random.randint(1, 6)

def move_player(player_pos, dice_value):
    player_pos += dice_value
    if player_pos > 100:
        player_pos = 100
    return player_pos

def display_board(player_positions, snakes, stairs):
    board = []
    for row in range(10, 0, -1):
        line = ""
        for col in range(1, 11):
            pos = (row - 1) * 10 + col
            cell = f"{pos:3}"
            
            if pos in stairs:
                cell = f"🟩{cell}"
            elif pos in snakes:
                cell = f"🟥{cell}"
            for p, p_pos in enumerate(player_positions):
                if p_pos == pos:
                    cell = f"🟨P{p+1}"
            line += cell + " "
        board.append(line)
    return board

def get_positions(label):
    positions = {}
    for i in range(3):
        start = st.number_input(f"Enter {label} {i+1} start (1-99):", min_value=1, max_value=99, key=f"{label}_start_{i}")
        end = st.number_input(f"Enter {label} {i+1} end (2-100):", min_value=2, max_value=100, key=f"{label}_end_{i}")
        positions[start] = end
    return positions

# --- Streamlit App ---
st.title("🎲 Snake & Ladder Game")
st.write("Two players take turns. Climb stairs 🟩, avoid snakes 🟥, first to reach 100 wins!")

# Step 1: Initialize Game
if 'game_started' not in st.session_state:
    st.session_state.game_started = False
    st.session_state.player_positions = [0, 0]
    st.session_state.turn = 0
    st.session_state.snakes = {}
    st.session_state.stairs = {}

# Step 2: User Inputs for Snakes & Stairs
if not st.session_state.game_started:
    st.subheader("Setup Snakes & Stairs")
    st.session_state.stairs = get_positions("stair")
    st.session_state.snakes = get_positions("snake")
    
    if st.button("Start Game"):
        st.session_state.game_started = True

# Step 3: Game Loop
if st.session_state.game_started:
    st.subheader(f"Player {st.session_state.turn + 1}'s Turn")
    
    if st.button("Roll Dice"):
        dice = roll_dice()
        st.write(f"Player {st.session_state.turn + 1} rolled: {dice}")
        
        # Move Player
        st.session_state.player_positions[st.session_state.turn] = move_player(
            st.session_state.player_positions[st.session_state.turn], dice)
        
        # Check for Snakes
        if st.session_state.player_positions[st.session_state.turn] in st.session_state.snakes:
            st.write(f"🟥 Oops! Player {st.session_state.turn + 1} got bitten by a snake!")
            st.session_state.player_positions[st.session_state.turn] = st.session_state.snakes[
                st.session_state.player_positions[st.session_state.turn]]
        
        # Check for Stairs
        elif st.session_state.player_positions[st.session_state.turn] in st.session_state.stairs:
            st.write(f"🟩 Yay! Player {st.session_state.turn + 1} climbed a stair!")
            st.session_state.player_positions[st.session_state.turn] = st.session_state.stairs[
                st.session_state.player_positions[st.session_state.turn]]
        
        # Check Win
        if st.session_state.player_positions[st.session_state.turn] == 100:
            st.success(f"🎉 Player {st.session_state.turn + 1} wins!")
            st.session_state.game_started = False
        
        # Switch Turn
        st.session_state.turn = (st.session_state.turn + 1) % 2

    # Display Board
    st.subheader("Board")
    board_display = display_board(st.session_state.player_positions, st.session_state.snakes, st.session_state.stairs)
    for line in board_display:
        st.text(line)
