"""Terminal input and rendering for the Tic-Tac-Toe CLI game."""

from __future__ import annotations

from typing import Optional

from src.board import Board
from src.game import Game


class CLI:
    """Handle terminal rendering and user interaction."""

    def __init__(self) -> None:
        """Initialize the CLI interface."""
        self.game: Optional[Game] = None

    def render_board(self, board: Board) -> None:
        """Print the board to the terminal in a simple 3x3 layout."""
        rows = board.display_rows()
        for row in rows:
            cells = [cell if cell else " " for cell in row]
            print(f" {cells[0]} | {cells[1]} | {cells[2]} ")
            if row is not rows[-1]:
                print("---+---+---")

    def show_message(self, message: str) -> None:
        """Print a message to the user."""
        print(message)

    def prompt_move(self) -> int:
        """Ask the user for a move and return a valid integer position."""
        while True:
            try:
                raw_value = input("Enter a position from 0 to 8: ").strip()
                position = int(raw_value)
            except ValueError:
                self.show_message("Please enter a valid number.")
                continue

            if 0 <= position <= 8:
                return position

            self.show_message("Position must be between 0 and 8.")

    def play(self) -> None:
        """Run the main game loop until the game is over."""
        self.game = Game()
        self.show_message("Welcome to Tic-Tac-Toe!")

        while self.game.status == "in_progress":
            self.render_board(self.game.board)
            self.show_message(f"Current player: {self.game.current_player}")
            position = self.prompt_move()

            if not self.game.make_move(position):
                self.show_message("That position is already taken.")
                continue

        self.render_board(self.game.board)
        if self.game.status == "won":
            self.show_message(f"Player {self.game.winner} wins!")
        else:
            self.show_message("It's a draw!")
