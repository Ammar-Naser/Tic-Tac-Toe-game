"""Board state and move validation for the Tic-Tac-Toe game."""

from __future__ import annotations

from typing import List, Optional, Sequence


class Board:
    """Represents the current state of a Tic-Tac-Toe board."""

    WINNING_LINES: Sequence[Sequence[int]] = (
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    )

    def __init__(self) -> None:
        """Initialize an empty 3x3 board."""
        self._cells: List[str] = [""] * 9

    def get_cell(self, index: int) -> str:
        """Return the mark at the supplied index."""
        return self._cells[index]

    def set_cell(self, index: int, mark: str) -> bool:
        """Place a mark on the board when the cell is empty."""
        if not 0 <= index < len(self._cells):
            return False
        if self._cells[index] != "":
            return False

        self._cells[index] = mark
        return True

    def is_full(self) -> bool:
        """Return True when every cell is occupied."""
        return all(cell != "" for cell in self._cells)

    def available_moves(self) -> List[int]:
        """Return a list of currently empty positions."""
        return [index for index, cell in enumerate(self._cells) if cell == ""]

    def get_winning_cells(self, mark: str) -> Optional[List[int]]:
        """Return the winning line for the mark, if one exists."""
        for line in self.WINNING_LINES:
            if all(self._cells[index] == mark for index in line):
                return list(line)
        return None

    def reset(self) -> None:
        """Clear the board for a new game."""
        self._cells = [""] * 9

    def display_rows(self) -> List[List[str]]:
        """Return the board as a list of rows for display."""
        return [
            [self._cells[0], self._cells[1], self._cells[2]],
            [self._cells[3], self._cells[4], self._cells[5]],
            [self._cells[6], self._cells[7], self._cells[8]],
        ]
