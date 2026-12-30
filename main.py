from nicegui import ui
from game_logic import NQueensGame

# Create game
game = NQueensGame(4)

# Heading
ui.label("N-Queens Challenge").classes(
    "text-3xl font-bold"
)

status = ui.label("Place your first queen")

info = ui.label("Queens placed: 0 / 4")

# Chessboard container
board_container = ui.column().classes(
    "items-center"
)

def update_board():

    board_container.clear()

    with board_container:

        n = game.n

        with ui.grid(columns=n).classes("gap-1"):

            for r in range(n):

                for c in range(n):

                    has_queen = game.board[r][c] == "Q"

                    color = (
                        "#E8D9BD"
                        if (r + c) % 2 == 0
                        else "#806348"
                    )

                    ui.button(
                        "♛" if has_queen else "",
                        on_click=lambda r=r, c=c: place_queen(r, c)
                    ).style(
                        f"""
                        background-color: {color};
                        color: #222;
                        width: 65px;
                        height: 65px;
                        font-size: 28px;
                        border-radius: 0;
                        """
                    ).props("flat").set_enabled(
                        not has_queen and r == len(game.place)
                    )

    info.set_text(
        f"Queens placed: {len(game.place)} / {game.n}"
    )

def place_queen(r, c):

    if game.queen_placement(r, c):

        if len(game.place) == game.n:

            status.set_text("YOU SOLVED IT! 🎉")

            ui.notify(
                "Congratulations! Puzzle completed!",
                type="positive"
            )

        else:

            status.set_text("Queen placed successfully!")

    else:

        status.set_text("Invalid move! Try another column.")

        ui.notify(
            "That position is not safe!",
            type="negative"
        )

    update_board()


def undo_move():

    if game.undo():

        status.set_text("Last move undone!")

    else:

        status.set_text("Nothing to undo!")

    update_board()


def restart_game():

    game.reset()

    status.set_text("Game restarted. Place your first queen.")

    update_board()


with ui.row():

    ui.button("Undo", on_click=undo_move)

    ui.button("Restart", on_click=restart_game)

update_board()

ui.run()