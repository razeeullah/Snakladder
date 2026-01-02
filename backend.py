# Snake & Ladder Game with 2 players
import random
from colorama import Fore, Back, Style, init
init(autoreset=True)  # to reset colors after each print

# Function to display the 10x10 board
def display_board(player_positions, snakes, stairs):
    for row in range(10, 0, -1):
        line = ""
        for col in range(1, 11):
            pos = (row - 1) * 10 + col
            cell = f"{pos:3}"
            
            # Check for stairs
            if pos in stairs:
                cell = Back.GREEN + cell + Style.RESET_ALL
            # Check for snakes
            elif pos in snakes:
                cell = Back.RED + cell + Style.RESET_ALL
            # Check for players
            for p, p_pos in enumerate(player_positions):
                if p_pos == pos:
                    cell = Back.YELLOW + f"P{p+1}" + Style.RESET_ALL
            line += cell + " "
        print(line)
    print("\n")

# Function to roll dice
def roll_dice():
    return random.randint(1, 6)

# Function to move player
def move_player(player_pos, dice_value):
    player_pos += dice_value
    if player_pos > 100:
        player_pos = 100  # can't go beyond 100
    return player_pos

# Get snakes and stairs input
def get_positions(name):
    positions = {}
    for i in range(3):
        start = int(input(f"Enter {name} {i+1} start position (1-99): "))
        end = int(input(f"Enter {name} {i+1} end position (1-100): "))
        positions[start] = end
    return positions

# Main Game
def snake_ladder_game():
    print("Welcome to Snake & Ladder Game!")
    
    # Players positions
    player_positions = [0, 0]
    
    # Get snakes and stairs positions
    print("Enter positions for 3 stairs:")
    stairs = get_positions("stair")
    
    print("Enter positions for 3 snakes:")
    snakes = get_positions("snake")
    
    # Turn indicator
    turn = 0
    
    # Game loop
    while True:
        display_board(player_positions, snakes, stairs)
        input(f"Player {turn+1}'s turn. Press Enter to roll the dice...")
        dice = roll_dice()
        print(f"Player {turn+1} rolled: {dice}")
        
        # Move the player
        player_positions[turn] = move_player(player_positions[turn], dice)
        
        # Check for snakes
        if player_positions[turn] in snakes:
            print(Fore.RED + f"Oops! Player {turn+1} got bitten by a snake!")
            player_positions[turn] = snakes[player_positions[turn]]
        
        # Check for stairs
        elif player_positions[turn] in stairs:
            print(Fore.GREEN + f"Yay! Player {turn+1} climbed a stair!")
            player_positions[turn] = stairs[player_positions[turn]]
        
        # Check win condition
        if player_positions[turn] == 100:
            print(Fore.CYAN + f"🎉 Player {turn+1} wins the game!")
            break
        
        # Next player's turn
        turn = (turn + 1) % 2

# Start the game
snake_ladder_game()
