# Tic-Tac-Toe CLI Architecture

## 1. Purpose

This project is a terminal-based Tic-Tac-Toe game that separates user interaction, game rules, and board state into independent modules. The architecture is designed to be simple, testable, and easy to extend.

## 2. Goals

- Provide a playable Tic-Tac-Toe experience from the command line.
- Keep game logic independent from terminal input/output.
- Make the behavior easy to test with unit tests.
- Allow future enhancements such as AI opponents, replay support, or a graphical version.

## 3. High-Level Structure

```text
main.py
└── src/
    ├── cli.py        # Terminal interaction and user input
    ├── game.py       # Core game flow and rules
    └── board.py      # Board state and move validation

tests/
└── test_game.py     # Unit tests for game logic
```

## 4. Component Responsibilities

### 4.1 Entry Point

- File: main.py
- Role: Launches the application and starts the game loop.
- Responsibility:
  - Initialize the game.
  - Connect the CLI layer to the game engine.

### 4.2 CLI Layer

- File: src/cli.py
- Role: Handles all terminal-based interaction.
- Responsibilities:
  - Display the board.
  - Prompt the user for moves.
  - Show messages such as invalid input, winner, or draw.
  - Translate user input into game actions.

### 4.3 Game Engine

- File: src/game.py
- Role: Implements the gameplay rules and flow.
- Responsibilities:
  - Manage turn order.
  - Validate moves.
  - Detect win/draw conditions.
  - Decide when the game ends.
  - Coordinate interactions between the board and the CLI.

### 4.4 Board Model

- File: src/board.py
- Role: Represents the board state and supports low-level board operations.
- Responsibilities:
  - Store the board cells.
  - Place marks.
  - Check whether a cell is available.
  - Evaluate winning combinations.
  - Provide a string representation for the CLI.

### 4.5 Tests

- File: tests/test_game.py
- Role: Ensures game logic is correct.
- Responsibilities:
  - Validate win detection.
  - Ensure invalid moves are rejected.
  - Confirm draw detection.
  - Protect future changes from regressions.

## 5. Core Data Model

The game state can be represented as:

- A board array with 9 positions.
- A current player marker such as `X` or `O`.
- A game status such as `in_progress`, `won`, or `draw`.
- Optional metadata such as the winning combination and the final player.

A simple representation is:

```python
board = ["", "", "", "", "", "", "", "", ""]
current_player = "X"
status = "in_progress"
```

## 6. Runtime Flow

1. The application starts from main.py.
2. The CLI layer displays the initial board.
3. The user selects a position.
4. The game engine validates the move.
5. The board updates with the new mark.
6. The game engine checks for a win or a draw.
7. If the game is not over, control passes to the next player.
8. If the game is over, the CLI prints the result and exits.

## 7. Design Principles

- Separation of concerns: UI, game logic, and state storage are kept in separate modules.
- Testability: core game logic should be callable without needing terminal input.
- Simplicity: the architecture remains lightweight for a small CLI project.
- Extensibility: future features can be added without rewriting the whole system.

## 8. Extension Points

This structure makes it easy to add:

- An AI opponent.
- A score tracker for multiple rounds.
- Replay or save/load support.
- A web or graphical version using the same game engine.

## 9. Recommended Implementation Pattern

The most maintainable approach is:

- Keep board operations in src/board.py.
- Keep game rules and state transitions in src/game.py.
- Keep all terminal rendering and input handling in src/cli.py.
- Let main.py orchestrate the startup flow.

This pattern keeps the project easy to understand while supporting future growth.
