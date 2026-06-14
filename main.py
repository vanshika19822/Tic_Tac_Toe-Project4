import tkinter as tk
from tkinter import messagebox

# Create the main window
root = tk.Tk()
root.title("Tic Tac Toe")
root.configure(bg="lightblue")

# Store current player's turn
current_player = "X"

# List to store all buttons
buttons = []


# Function to check if a player has won
def check_winner():

    # All possible winning combinations
    winning_combinations = [
        [0, 1, 2],  # Top row
        [3, 4, 5],  # Middle row
        [6, 7, 8],  # Bottom row
        [0, 3, 6],  # Left column
        [1, 4, 7],  # Middle column
        [2, 5, 8],  # Right column
        [0, 4, 8],  # Main diagonal
        [2, 4, 6]   # Other diagonal
    ]

    # Check every winning combination
    for combo in winning_combinations:

        a, b, c = combo

        # Check if all three positions have same symbol
        if (
            buttons[a]["text"] != "" and
            buttons[a]["text"] == buttons[b]["text"] == buttons[c]["text"]
        ):
            return True

    return False


# Function to check for draw
def check_draw():

    # If any button is empty, game is not a draw yet
    for button in buttons:
        if button["text"] == "":
            return False

    return True


# Function to restart game
def restart_game():

    global current_player

    # Start again with player X
    current_player = "X"

    # Update status text
    status_label.config(text="Player X's Turn")

    # Clear all buttons
    for button in buttons:
        button.config(text="", state="normal")


# Function called when a button is clicked
def button_click(index):

    global current_player

    # Only allow click if box is empty
    if buttons[index]["text"] == "":

        # Put current player's symbol
        buttons[index]["text"] = current_player

        # Check winner
        if check_winner():

            status_label.config(
                text=f"Player {current_player} Wins!"
            )

            messagebox.showinfo(
                title="Game Over",
                message=(f"Player {current_player} Wins!")
            )

            # Disable all buttons after win
            for button in buttons:
                button.config(state="disabled")

            return

        # Check draw
        if check_draw():

            status_label.config(text="It's a Draw!")

            messagebox.showinfo(
                "Game Over",
                "It's a Draw!"
            )

            return

        # Switch player
        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"

        # Update status label
        status_label.config(
            text=f"Player {current_player}'s Turn"
        )


# Create 9 buttons for the board
for i in range(9):

    button = tk.Button(
        root,
        text="",
        font=("Arial", 24),
        width=5,
        height=2,
        bg="white",
        fg="black",
        command=lambda i=i: button_click(i)
    )

    # Arrange buttons in 3x3 grid
    button.grid(
        row=i // 3,
        column=i % 3
    )

    buttons.append(button)


# Label showing whose turn it is
status_label = tk.Label(
    root,
    text="Player X's Turn",
    font=("Arial", 14),
    bg="lightblue",
    fg="darkblue",
    
)


status_label.grid(
    row=3,
    column=0,
    columnspan=3,
    pady=10
)


# Restart button
restart_button = tk.Button(
    root,
    text="Restart Game",
    font=("Arial", 12),
    bg="green",
    fg="white",
    command=restart_game
)

restart_button.grid(
    row=4,
    column=0,
    columnspan=3,
    pady=10
)


# Keep window running
root.mainloop()