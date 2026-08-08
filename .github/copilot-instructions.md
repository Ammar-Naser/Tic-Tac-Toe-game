# Global Project Conventions for Tic-Tac-Toe CLI

## General Principles
- Language: Python 3.10+
- Type Hinting: Mandatory for all function arguments and return types.
- Docstrings: Google-style docstrings for all modules, classes, and public functions.
- Style Guide: Adhere strictly to PEP 8 standards.

## Architecture Guidelines
- Always refer to `docs/architecture.md` before generating core logic or making refactoring suggestions.
- Keep CLI presentation logic (`src/cli.py`) decoupled from core game domain rules (`src/game.py`, `src/board.py`).

## Testing & Quality
- Write tests using `pytest` inside the `tests/` directory.
- Avoid introducing external runtime dependencies unless explicitly approved. Standard library preferred.