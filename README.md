# ❌⭕ Tic-Tac-Toe Game

A simple and modular **Tic-Tac-Toe command-line game** built with **Python**.

The project implements the classic 3×3 Tic-Tac-Toe game for two players, with a clean separation between the **board logic**, **game logic**, and **CLI interface**. It also includes automated tests for core functionality.

---

##  Features

*  Two-player Tic-Tac-Toe
*  Interactive Command-Line Interface
*  Modular project structure
*  Automatic win detection
*  Draw detection
*  Game reset functionality
*  Move validation
*  Prevents moves on occupied cells
*  Displays the board in a clean 3×3 format
*  Automated tests for game functionality
*  Separate architecture documentation

---

##  Technologies

| Technology            | Purpose                                   |
| --------------------- | ----------------------------------------- |
| **Python**            | Programming language                      |
| **Python Type Hints** | Improved code clarity and maintainability |
| **Pytest**            | Automated testing                         |
| **CLI**               | User interaction through the terminal     |

---

##  Project Structure

```text
Tic-Tac-Toe-game/
│
├── .github/
│
├── docs/
│   └── architecture.md
│
├── src/
│   ├── __init__.py
│   ├── board.py
│   ├── game.py
│   └── cli.py
│
├── tests/
│   ├── __init__.py
│   ├── test_cli.py
│   └── test_game.py
│
├── main.py
└── README.md
```

---

##  Architecture

The project follows a simple modular architecture where each component has a specific responsibility.

```text
                ┌──────────────┐
                │   main.py    │
                └──────┬───────┘
                       │
                       ▼
                ┌──────────────┐
                │    CLI       │
                │   cli.py     │
                └──────┬───────┘
                       │
                       ▼
                ┌──────────────┐
                │    Game      │
                │   game.py    │
                └──────┬───────┘
                       │
                       ▼
                ┌──────────────┐
                │    Board     │
                │  board.py    │
                └──────────────┘
```

### `Board`

Responsible for managing the state of the 3×3 game board.

It handles:

* Storing board cells
* Placing marks
* Validating positions
* Finding available moves
* Checking whether the board is full
* Detecting winning combinations
* Resetting the board

The winning combinations include all horizontal, vertical, and diagonal lines.

### `Game`

Responsible for the core game rules and state.

It manages:

* Current player
* Making moves
* Switching players
* Detecting a winner
* Detecting a draw
* Tracking the winning cells
* Resetting the game

The game starts with player **X** and alternates between **X** and **O** after every valid move.

### `CLI`

Responsible for interaction with the user through the terminal.

It handles:

* Rendering the board
* Asking the player for a position
* Validating user input
* Displaying game messages
* Running the main game loop

Players enter positions from **0 to 8**.

---

##  How the Game Works

The board contains 9 positions:

```text
  0 | 1 | 2
 ---+---+---
  3 | 4 | 5
 ---+---+---
  6 | 7 | 8
```

Players take turns choosing an empty position.

For example:

```text
 X | O | X
---+---+---
   | X | O
---+---+---
   |   | X
```

In this example, **X wins** through the diagonal:

```text
0 → 4 → 8
```

The game checks all possible winning lines after every valid move.

---

# 🚀 Getting Started

## Prerequisites

Make sure you have **Python 3** installed on your machine.

Check your Python version:

```bash
python --version
```

or:

```bash
python3 --version
```

---

## 📥 Installation

### 1. Clone the repository

```bash
git clone https://github.com/Ammar-Naser/Tic-Tac-Toe-game.git
```

### 2. Navigate to the project

```bash
cd Tic-Tac-Toe-game
```

---

##  Running the Game

Run the application using:

```bash
python main.py
```

The game will start in your terminal:

```text
Welcome to Tic-Tac-Toe!

   |   |
---+---+---
   |   |
---+---+---
   |   |

Current player: X
Enter a position from 0 to 8:
```

Enter a number from **0 to 8** to place your mark.

---

##  Game Rules

The game follows the standard Tic-Tac-Toe rules:

1. The game starts with player **X**.
2. Players take turns placing their marks.
3. A player can only select an empty cell.
4. A player wins by placing three marks in:

   * A horizontal line
   * A vertical line
   * A diagonal line
5. If all 9 cells are occupied without a winner, the game ends in a **draw**.

---

##  Running Tests

The project includes tests for the game and CLI components.

If `pytest` is not installed:

```bash
pip install pytest
```

Then run:

```bash
pytest
```

For more detailed output:

```bash
pytest -v
```

---

##  Example Gameplay

```text
Welcome to Tic-Tac-Toe!

   |   |
---+---+---
   |   |
---+---+---
   |   |

Current player: X
Enter a position from 0 to 8: 0

 X |   |
---+---+---
   |   |
---+---+---
   |   |

Current player: O
Enter a position from 0 to 8: 4

 X |   |
---+---+---
   | O |
---+---+---
   |   |

Current player: X
Enter a position from 0 to 8: 1
```

The game continues until one player wins or the board becomes full.

---

##  Input Validation

The CLI validates player input.

If the user enters something that is not a number:

```text
Please enter a valid number.
```

If the position is outside the valid range:

```text
Position must be between 0 and 8.
```

If the selected cell is already occupied:

```text
That position is already taken.
```

These checks help prevent invalid moves from affecting the game state.

---

##  Documentation

Additional architecture documentation is available in:

```text
docs/architecture.md
```

This document provides further information about the project's internal structure and design.

---

##  Project Objectives

This project was designed to demonstrate fundamental software development concepts through a small but structured application.

### Main concepts

* Object-Oriented Programming
* Separation of concerns
* Modular design
* Input validation
* State management
* Unit testing
* Python type hints
* Clean code organization
* CLI application development
