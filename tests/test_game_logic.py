
from game_logic import NQueensGame


def test_create_4x4_game():
    game = NQueensGame(4)

    assert game.n == 4
    assert len(game.board) == 4
    assert len(game.place) == 0


def test_valid_queen_placement():
    game = NQueensGame(4)

    assert game.queen_placement(0, 1) is True
    assert len(game.place) == 1


def test_invalid_column():
    game = NQueensGame(4)

    game.queen_placement(0, 1)

    assert game.is_safe(1, 1) is False


def test_invalid_diagonal():
    game = NQueensGame(4)

    game.queen_placement(0, 1)

    assert game.is_safe(1, 2) is False


def test_invalid_move_does_not_change_board():
    game = NQueensGame(4)

    game.queen_placement(0, 1)

    assert game.queen_placement(1, 2) is False
    assert len(game.place) == 1


def test_undo():
    game = NQueensGame(4)

    game.queen_placement(0, 1)
    assert game.undo() is True

    assert len(game.place) == 0
    assert game.board[0][1] == "."


def test_undo_empty_game():
    game = NQueensGame(4)

    assert game.undo() is False


def test_reset():
    game = NQueensGame(4)

    game.queen_placement(0, 1)
    game.reset()

    assert len(game.place) == 0
    assert game.board[0][1] == "."
    assert len(game.cols) == 0


def test_solve_4_queens():
    game = NQueensGame(4)

    solution = [1, 3, 0, 2]

    for row, col in enumerate(solution):
        assert game.queen_placement(row, col) is True

    assert len(game.place) == 4
