from src.game import Game


def test_new_game_starts_with_x_and_in_progress() -> None:
    game = Game()

    assert game.current_player == "X"
    assert game.status == "in_progress"
    assert game.winner is None
    assert game.winning_cells is None


def test_make_move_updates_board_and_switches_player() -> None:
    game = Game()

    assert game.make_move(0) is True
    assert game.board.get_cell(0) == "X"
    assert game.current_player == "O"


def test_make_move_rejects_occupied_or_invalid_position() -> None:
    game = Game()

    assert game.make_move(0) is True
    assert game.make_move(0) is False
    assert game.make_move(9) is False
    assert game.make_move(-1) is False
    assert game.board.get_cell(0) == "X"


def test_make_move_is_rejected_after_game_is_over() -> None:
    game = Game()

    for move in [0, 3, 1, 4, 2]:
        assert game.make_move(move) is True

    assert game.make_move(6) is False
    assert game.status == "won"


def test_game_detects_winning_move() -> None:
    game = Game()

    for move in [0, 3, 1, 4, 2]:
        assert game.make_move(move) is True

    assert game.status == "won"
    assert game.winner == "X"
    assert game.winning_cells == [0, 1, 2]


def test_game_detects_winning_move_on_column() -> None:
    game = Game()

    for move in [0, 1, 3, 2, 6]:
        assert game.make_move(move) is True

    assert game.status == "won"
    assert game.winner == "X"
    assert game.winning_cells == [0, 3, 6]


def test_game_detects_winning_move_on_diagonal() -> None:
    game = Game()

    for move in [0, 1, 4, 2, 8]:
        assert game.make_move(move) is True

    assert game.status == "won"
    assert game.winner == "X"
    assert game.winning_cells == [0, 4, 8]


def test_game_detects_draw() -> None:
    game = Game()

    for move in [0, 1, 2, 4, 3, 5, 7, 6, 8]:
        assert game.make_move(move) is True

    assert game.status == "draw"
    assert game.winner is None
    assert game.winning_cells is None


def test_reset_restores_initial_state() -> None:
    game = Game()
    game.make_move(0)
    game.reset()

    assert game.current_player == "X"
    assert game.status == "in_progress"
    assert game.winner is None
    assert game.winning_cells is None
    assert game.board.get_cell(0) == ""
