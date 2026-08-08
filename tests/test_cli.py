from src.cli import CLI
from src.game import Game


def test_render_board_prints_board_state(capsys) -> None:
    game = Game()
    game.make_move(0)
    game.make_move(4)

    cli = CLI()
    cli.render_board(game.board)

    output = capsys.readouterr().out
    assert "X" in output
    assert "O" in output
    assert "|" in output
