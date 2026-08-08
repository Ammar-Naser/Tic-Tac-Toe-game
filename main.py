"""Entry point for the Tic-Tac-Toe CLI application."""

from src.cli import CLI


def main() -> None:
    """Start the interactive CLI game."""
    cli = CLI()
    cli.play()


if __name__ == "__main__":
    main()
