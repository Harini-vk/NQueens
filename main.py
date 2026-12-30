import os
from nicegui import ui
from game_logic import NQueensGame

# -----------------------------
# APPLICATION CONFIGURATION
# -----------------------------

ui.dark_mode().enable()

ui.add_head_html("""
<style>
    body {
        background: #101322 !important;
        color: #F0EDFF !important;
        font-family: Inter, Arial, sans-serif;
    }

    .game-card {
        background: #1B2035 !important;
        border: 1px solid #303752;
        border-radius: 18px;
        box-shadow: 0 12px 35px rgba(0,0,0,0.2);
    }

    .purple-text {
        color: #A78BFA !important;
    }

    .purple-button {
        background: #8B5CF6 !important;
        color: white !important;
        font-weight: 700;
    }

    .board-cell {
        margin: 0 !important;
        border-radius: 3px !important;
        padding: 0 !important;
        min-width: 0 !important;
        box-shadow: none !important;
    }

    .board-cell:disabled {
        opacity: 1 !important;
    }

    .board-cell:disabled .q-btn__content {
        opacity: 1 !important;
    }

    .board-cell:hover {
        filter: brightness(1.18);
    }

    .board-grid {
        display: grid;
        justify-content: center;
        gap: 4px;
    }

    .stat-box {
        background: #252B43;
        border: 1px solid #353D5B;
        border-radius: 12px;
        padding: 12px;
    }

    .q-dialog__inner > .q-card {
        background: #1B2035 !important;
        color: #F0EDFF !important;
    }
</style>
""")

# -----------------------------
# GAME STATE
# -----------------------------

game = None

screen = "home"

actions = 0
undo_count = 0
invalid_attempts = 0

board_size = 4

page = ui.column().classes(
    "w-full items-center"
)


# -----------------------------
# GAME FUNCTIONS
# -----------------------------

def start_game(n):

    global game, screen
    global actions, undo_count, invalid_attempts
    global board_size

    board_size = n

    game = NQueensGame(n)

    actions = 0
    undo_count = 0
    invalid_attempts = 0

    screen = "game"

    render()


def place_queen(r, c):

    global actions, invalid_attempts
    global screen

    if game is None:
        return

    # Only allow the current row
    if r != len(game.place):
        return

    if not game.queen_placement(r, c):

        invalid_attempts += 1

        ui.notify(
            "Invalid position! Choose another square.",
            type="negative"
        )

        render()
        return

    actions += 1

    if len(game.place) == game.n:

        screen = "victory"

    render()


def undo_move():

    global actions, undo_count

    if game is None:
        return

    if game.undo():

        actions += 1
        undo_count += 1

        ui.notify("Last move undone.")

    else:

        ui.notify("Nothing to undo!")

    render()


def restart_game():

    start_game(board_size)


def go_home():

    global screen

    screen = "home"

    render()


def calculate_score():

    if game is None:
        return 0

    extra_actions = max(0, actions - game.n)

    score = (
        100
        - (extra_actions * 10)
        - (invalid_attempts * 2)
    )

    return max(0, score)


# -----------------------------
# COMMON HEADER
# -----------------------------

def header():

    with ui.row().classes(
        "w-full max-w-6xl items-center justify-between py-5"
    ):

        with ui.row().classes("items-center gap-2"):

            ui.label("♛").classes(
                "text-3xl gold-text"
            )

            ui.label("N-QUEENS").classes(
                "text-xl font-bold tracking-widest"
            )

        if screen != "home":

            ui.button(
                "⌂ HOME",
                on_click=go_home
            ).props("flat").classes(
                "text-grey-4"
            )

        else:

            ui.label("STRATEGY PUZZLE").classes(
                "text-xs tracking-widest text-grey-5"
            )


# -----------------------------
# RULES DIALOG
# -----------------------------

def show_rules():

    with ui.dialog() as dialog, ui.card().classes(
        "game-card w-96 max-w-full p-5"
    ):

        ui.label("HOW TO PLAY").classes(
            "text-xl font-bold gold-text"
        )

        rules = [
            "Place exactly one queen in each row.",
            "Two queens cannot share a column.",
            "Two queens cannot share a diagonal.",
            "Use Undo to reverse your last move.",
            "Place all queens to complete the puzzle."
        ]

        for i, rule in enumerate(rules, 1):

            with ui.row().classes("items-start gap-3"):

                ui.label(str(i)).classes(
                    "gold-text font-bold"
                )

                ui.label(rule).classes(
                    "text-grey-3"
                )

        ui.button(
            "GOT IT",
            on_click=dialog.close
        ).classes("gold-button w-full mt-3")

    dialog.open()


# -----------------------------
# LANDING PAGE
# -----------------------------

def home_page():

    header()

    with ui.column().classes(
        "w-full max-w-5xl items-center gap-5 py-12 px-4"
    ):

        ui.label("THE CLASSIC STRATEGY PUZZLE").classes(
            "text-xs tracking-widest gold-text"
        )

        ui.label("Think. Place. Conquer.").classes(
            "text-4xl md:text-6xl font-bold text-center"
        )

        ui.label(
            "Position every queen on the board without "
            "letting them attack each other."
        ).classes(
            "text-grey-4 text-center text-base max-w-xl"
        )

        with ui.card().classes(
            "game-card w-full max-w-2xl p-6 mt-5"
        ):

            ui.label("CHOOSE YOUR CHALLENGE").classes(
                "text-sm gold-text font-bold tracking-widest"
            )

            with ui.grid(columns=2).classes("w-full gap-4"):

                with ui.card().classes(
                    "bg-[#303030] p-4"
                ):

                    ui.label("04 × 04").classes(
                        "text-3xl font-bold gold-text"
                    )

                    ui.label("BEGINNER").classes(
                        "text-xs text-grey-4"
                    )

                    ui.label("4 Queens").classes(
                        "text-sm"
                    )

                    ui.button(
                        "START GAME",
                        on_click=lambda: start_game(4)
                    ).classes(
                        "gold-button w-full mt-3"
                    )

                with ui.card().classes(
                    "bg-[#303030] p-4"
                ):

                    ui.label("08 × 08").classes(
                        "text-3xl font-bold gold-text"
                    )

                    ui.label("ADVANCED").classes(
                        "text-xs text-grey-4"
                    )

                    ui.label("8 Queens").classes(
                        "text-sm"
                    )

                    ui.button(
                        "START GAME",
                        on_click=lambda: start_game(8)
                    ).classes(
                        "gold-button w-full mt-3"
                    )

        with ui.card().classes(
            "game-card w-full max-w-2xl p-5"
        ):

            ui.label("ABOUT THE GAME").classes(
                "gold-text font-bold"
            )

            ui.label(
                "The N-Queens puzzle is a classic "
                "computer science problem. Your goal is "
                "to position N queens on an N × N board "
                "so that no two queens attack each other."
            ).classes("text-grey-4")

            ui.button(
                "READ GAME RULES",
                on_click=show_rules
            ).props("outline").classes(
                "w-full mt-2"
            )


# -----------------------------
# GAME SCREEN
# -----------------------------

def game_page():

    header()

    current_row = len(game.place)

    with ui.column().classes(
        "w-full max-w-6xl mx-auto px-4 pt-6 gap-2"
    ):

        with ui.row().classes(
            "w-full justify-between items-center"
        ):

            with ui.column().classes("gap-1"):

                ui.label("CURRENT CHALLENGE").classes(
                    "text-xs purple-text tracking-widest"
                )

                ui.label(
                    f"{board_size} × {board_size} BOARD"
                ).classes(
                    "text-2xl font-bold"
                )

            ui.button(
                "ⓘ GAME RULES",
                on_click=show_rules
            ).props("outline").classes(
                "text-purple-3"
            )

        with ui.row().classes(
            "w-full justify-center items-start gap-6 "
            "flex-wrap py-5"
        ):

            # ------------------
            # MAIN CHESSBOARD
            # ------------------

            with ui.card().classes(
                "game-card p-5 items-center"
            ):

                ui.label(
                    "PLACE YOUR QUEENS"
                ).classes(
                    "purple-text text-xs tracking-widest font-bold"
                )

                cell_size = 104 if board_size == 4 else 68
                board_gap = 4
                board_width = (cell_size * board_size) + (board_gap * (board_size - 1))

                with ui.element("div").style(
                    f"""
                    display: grid;
                    grid-template-columns: repeat({board_size}, {cell_size}px);
                    grid-template-rows: repeat({board_size}, {cell_size}px);
                    gap: {board_gap}px;
                    width: {board_width}px;
                    height: {board_width}px;
                    flex-shrink: 0;
                    """
                ):

                    for r in range(board_size):

                        for c in range(board_size):

                            has_queen = (
                                game.board[r][c] == "Q"
                            )

                            available = (
                                r == current_row
                                and not has_queen
                            )

                            # Board square colours

                            if has_queen:

                                color = "#A78BFA"

                            elif available:

                                color = (
                                    "#D8CEED"
                                    if (r + c) % 2 == 0
                                    else "#8876A8"
                                )

                            else:

                                color = (
                                    "#343951"
                                    if (r + c) % 2 == 0
                                    else "#252B40"
                                )

                            cell = ui.button(
                                "♛" if has_queen else "",
                                on_click=lambda r=r, c=c:
                                    place_queen(r, c)
                            ).props(
                                "unelevated no-caps"
                            ).classes(
                                "board-cell"
                            ).style(
                                            f"""
                                            width: {cell_size}px !important;
                                            height: {cell_size}px !important;
                                            min-width: {cell_size}px !important;
                                            min-height: {cell_size}px !important;
                                            max-width: {cell_size}px !important;
                                            max-height: {cell_size}px !important;
                                            aspect-ratio: 1 / 1;
                                            padding: 0 !important;
                                            margin: 0 !important;
                                            background: {color} !important;
                                            color: #17132B !important;
                                            font-size: {cell_size * 0.62}px;
                                            border: 2px solid {
                                                "#C4B5FD" if available
                                                else "transparent"
                                            };
                                             """
                            )

                            if not available:
                                cell.disable()

                ui.label(
                    f"Row {min(current_row + 1, board_size)} "
                    f"of {board_size}"
                    if current_row < board_size
                    else "ALL QUEENS PLACED"
                ).classes(
                    "text-sm text-grey-5 mt-3"
                )

                with ui.row().classes(
                    "items-center gap-2 mt-1"
                ):

                    ui.icon(
                        "circle",
                        color="purple-4",
                        size="xs"
                    )

                    ui.label(
                        "Highlighted squares are available"
                    ).classes(
                        "text-xs text-grey-5"
                    )

            # ------------------
            # RIGHT SIDEBAR
            # ------------------

            with ui.card().classes(
                "game-card w-72 max-w-full p-5 gap-4"
            ):

                ui.label(
                    "GAME STATISTICS"
                ).classes(
                    "text-sm purple-text font-bold tracking-widest"
                )

                # Queen progress

                with ui.column().classes("w-full gap-2"):

                    with ui.row().classes(
                        "w-full justify-between"
                    ):

                        ui.label("Queens placed")

                        ui.label(
                            f"{len(game.place)} / {game.n}"
                        ).classes(
                            "font-bold purple-text"
                        )

                    ui.linear_progress(
                        len(game.place) / game.n
                    ).props(
                        "rounded"
                    ).classes(
                        "text-purple-4"
                    )

                ui.separator().classes("bg-grey-8")

                # Statistics

                stats = [
                    ("Total actions", actions),
                    ("Successful placements", len(game.place)),
                    ("Undo operations", undo_count),
                    ("Invalid attempts", invalid_attempts)
                ]

                for label, value in stats:

                    with ui.row().classes(
                        "w-full justify-between"
                    ):

                        ui.label(label).classes(
                            "text-grey-4 text-sm"
                        )

                        ui.label(str(value)).classes(
                            "font-bold"
                        )

                ui.separator().classes("bg-grey-8")

                # Controls

                ui.label(
                    "GAME CONTROLS"
                ).classes(
                    "text-sm purple-text font-bold tracking-widest"
                )

                ui.button(
                    "↶  UNDO MOVE",
                    on_click=undo_move
                ).props(
                    "outline"
                ).classes("w-full")

                ui.button(
                    "⟳  RESTART",
                    on_click=restart_game
                ).classes(
                    "purple-button w-full"
                )

                ui.button(
                    "⌂  EXIT GAME",
                    on_click=go_home
                ).props(
                    "flat"
                ).classes(
                    "w-full text-grey-4"
                )


# -----------------------------
# VICTORY SCREEN
# -----------------------------

def victory_page():

    header()

    score = calculate_score()

    with ui.column().classes(
        "w-full max-w-xl items-center py-16 px-4 gap-5"
    ):

        ui.label("♛").classes(
            "text-6xl gold-text"
        )

        ui.label("PUZZLE SOLVED!").classes(
            "text-4xl font-bold gold-text text-center"
        )

        ui.label(
            f"You successfully placed all {board_size} queens!"
        ).classes("text-grey-4 text-center")

        with ui.card().classes(
            "game-card w-full p-6 gap-4"
        ):

            ui.label("YOUR FINAL SCORE").classes(
                "text-sm text-grey-4 text-center tracking-widest"
            )

            ui.label(f"{score} / 100").classes(
                "text-5xl font-bold gold-text text-center"
            )

            ui.separator()

            for label, value in [
                ("Queens placed", f"{board_size}/{board_size}"),
                ("Total actions", actions),
                ("Undo operations", undo_count),
                ("Invalid attempts", invalid_attempts),
            ]:

                with ui.row().classes(
                    "w-full justify-between"
                ):

                    ui.label(label).classes("text-grey-4")

                    ui.label(str(value)).classes(
                        "font-bold"
                    )

        if board_size == 4:

            ui.label(
                "Ready for a bigger challenge?"
            ).classes("text-xl font-bold")

            ui.button(
                "TAKE THE 8 × 8 CHALLENGE",
                on_click=lambda: start_game(8)
            ).classes("gold-button w-full")

        ui.button(
            "PLAY AGAIN",
            on_click=lambda: start_game(board_size)
        ).props("outline").classes("w-full")

        ui.button(
            "BACK TO HOME",
            on_click=go_home
        ).props("flat").classes("text-grey-4")


# -----------------------------
# MAIN RENDER FUNCTION
# -----------------------------

def render():

    page.clear()

    with page:

        if screen == "home":
            home_page()

        elif screen == "game":
            game_page()

        elif screen == "victory":
            victory_page()


# -----------------------------
# START APPLICATION
# -----------------------------

render()

ui.run(
    title="N-Queens Challenge",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", 8080)),
    reload=False
)