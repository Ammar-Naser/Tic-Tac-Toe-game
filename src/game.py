"""Core gameplay flow for the Tic-Tac-Toe CLI game."""

from __future__ import annotations

from typing import List, Optional

from src.board import Board


class Game:
    """Manage turns, moves, and game-ending conditions."""

    def __init__(self) -> None:
        """Initialize a new game with an empty board and starting player."""
        self.board = Board()
        self.current_player: str = "X"
        self.status: str = "in_progress"
        self.winner: Optional[str] = None
        self.winning_cells: Optional[List[int]] = None

    def make_move(self, position: int) -> bool:
        """Apply a move if it is legal and update the game state."""
        if self.status != "in_progress":
            return False
        if not isinstance(position, int):
            return False
        if not 0 <= position < 9:
            return False

        if not self.board.set_cell(position, self.current_player):
            return False

        winning_cells = self.board.get_winning_cells(self.current_player)
        if winning_cells:
            self.status = "won"
            self.winner = self.current_player
            self.winning_cells = winning_cells
            return True

        if self.board.is_full():
            self.status = "draw"
            self.winner = None
            self.winning_cells = None
            return True

        self._switch_player()
        return True

    def reset(self) -> None:
        """Restart the game from the initial state."""
        self.board.reset()
        self.current_player = "X"
        self.status = "in_progress"
        self.winner = None
        self.winning_cells = None

    def _switch_player(self) -> None:
        """Switch to the other player."""
        self.current_player = "O" if self.current_player == "X" else "X"
