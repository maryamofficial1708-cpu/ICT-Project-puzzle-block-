import tkinter as tk  # tkinter makes the window and draws the game
import random  # random picks pieces, colors and stone spots

# ---------- settings you can change ----------
SIZE = 8  # the board is 8 cells wide and 8 cells tall
CELL = 50  # one board cell is 50 pixels wide
TOP = 60  # height of the top bar in pixels
WIDTH = SIZE * CELL  # window width in pixels
TRAY_Y = TOP + WIDTH  # y position where the piece tray starts
HEIGHT = TRAY_Y + 130  # total window height in pixels
SMALL = 25  # cell size for the small pieces in the tray
BUTTON_LEFT = 100  # left edge of the menu buttons
BUTTON_RIGHT = 300  # right edge of the menu buttons
EMPTY_COLOR = "#26338a"  # color of an empty cell
STONE_COLOR = "#7f8c8d"  # color of grey stones
COLORS = ["#e74c3c", "#3498db", "#2ecc71", "#f1c40f", "#9b59b6", "#e67e22", "#1abc9c"]  # piece colors
GOALS = [0, 150, 300, 500, 750, 1000]  # score needed to win each level (position = level number)
STONES = [0, 0, 6, 10, 14, 18]  # grey stones placed at the start of each level

# every piece is a list of blocks, and every block is [row, column]
SHAPES = [
    [[0, 0]],  # one block
    [[0, 0], [0, 1]],  # 2 blocks side by side
    [[0, 0], [1, 0]],  # 2 blocks one above the other
    [[0, 0], [0, 1], [0, 2]],  # 3 in a row
    [[0, 0], [1, 0], [2, 0]],  # 3 in a column
    [[0, 0], [0, 1], [0, 2], [0, 3]],  # 4 in a row
    [[0, 0], [1, 0], [2, 0], [3, 0]],  # 4 in a column
    [[0, 0], [0, 1], [1, 0], [1, 1]],  # 2 x 2 square
    [[0, 0], [0, 1], [0, 2], [1, 0], [1, 1], [1, 2], [2, 0], [2, 1], [2, 2]],  # 3 x 3 square
    [[0, 0], [1, 0], [1, 1]],  # small corner
    [[0, 0], [0, 1], [1, 0]],  # small corner, flipped
    [[0, 0], [1, 0], [2, 0], [2, 1]],  # big L
    [[0, 1], [1, 1], [2, 1], [2, 0]],  # big J
    [[0, 0], [0, 1], [1, 1], [1, 2]],  # Z shape
    [[0, 1], [0, 2], [1, 0], [1, 1]],  # S shape
    [[0, 0], [0, 1], [0, 2], [1, 1]],  # T shape
]

# ---------- game memory (variables that change while you play) ----------
screen = "menu"  # which screen is showing: "menu", "play" or "over"
board = []  # the grid: None = empty cell, a color = full cell
tray_shapes = [None, None, None]  # the 3 pieces waiting in the tray
tray_colors = ["", "", ""]  # the colors of those 3 pieces
score = 0  # current score
best = 0  # best score since the program started
level = 0  # 0 = classic mode, 1 to 5 = level number
won = False  # becomes True when a level is completed
dragging = False  # True while a piece is being dragged
drag_slot = 0  # which tray slot (0, 1 or 2) is being dragged
mouse_x = 0  # latest mouse x position while dragging
mouse_y = 0  # latest mouse y position while dragging


# ---------- small helper functions ----------
# def a keyword used to define (create) a function
def shape_rows(shape):  # how many rows tall a piece is
    biggest = 0  # biggest row number seen so far
    for block in shape:  # look at every block of the piece
        if block[0] > biggest:  # this block is lower than the others
            biggest = block[0]  # remember it
    return biggest + 1  # counting starts at 0, so add 1


def shape_cols(shape):  # how many columns wide a piece is
    biggest = 0  # biggest column number seen so far
    for block in shape:  # look at every block of the piece
        if block[1] > biggest:  # this block is further right
            biggest = block[1]  # remember it
    return biggest + 1  # counting starts at 0, so add 1


def button_top(n):  # top edge of menu button number n
    return 180 + n * 60  # each button is 60 pixels lower than the last


def make_board():  # builds an empty board
    global board  # we are changing the shared board variable
    board = []  # start with an empty list
    for r in range(SIZE):  # make one row for each row number
        row = []  # a new empty row
        for c in range(SIZE):  # put one cell in the row for each column
            row.append(None)  # None means the cell is empty
        board.append(row)  # add the finished row to the board


def can_place(shape, row, col):  # True if the piece fits with its corner at row, col
    for block in shape:  # check every block of the piece
        r = row + block[0]  # board row of this block
        c = col + block[1]  # board column of this block
        if r < 0 or r >= SIZE or c < 0 or c >= SIZE:  # block is outside the board
            return False  # so the piece cannot go here
        if board[r][c] != None:  # the cell is already used
            return False  # so the piece cannot go here
    return True  # every block fits


def fits_anywhere(shape):  # True if the piece fits somewhere on the board
    for r in range(SIZE):  # try every row
        for c in range(SIZE):  # try every column
            if can_place(shape, r, c):  # found a spot
                return True  # so it fits
    return False  # no spot found


def something_fits():  # True if at least one tray piece can be placed
    for slot in range(3):  # look at the 3 tray slots
        if tray_shapes[slot] != None:  # the slot still has a piece
            if fits_anywhere(tray_shapes[slot]):  # and it fits somewhere
                return True  # so the game can go on
    return False  # nothing fits


def tray_is_empty():  # True when all 3 pieces have been used
    for slot in range(3):  # look at the 3 tray slots
        if tray_shapes[slot] != None:  # a piece is still waiting
            return False  # so the tray is not empty
    return True  # all slots are empty


def new_pieces():  # fills the tray with 3 random pieces
    global tray_shapes, tray_colors  # we are replacing these two lists
    for attempt in range(100):  # try up to 100 times
        tray_shapes = []  # start with no shapes
        tray_colors = []  # start with no colors
        for slot in range(3):  # make 3 pieces
            tray_shapes.append(random.choice(SHAPES))  # pick a random shape
            tray_colors.append(random.choice(COLORS))  # pick a random color
        if something_fits():  # at least one piece can be placed
            return  # good tray, stop here


def row_is_full(r):  # True if every cell in row r is used
    for c in range(SIZE):  # check each cell in the row
        if board[r][c] == None:  # found an empty cell
            return False  # so the row is not full
    return True  # no empty cells


def col_is_full(c):  # True if every cell in column c is used
    for r in range(SIZE):  # check each cell in the column
        if board[r][c] == None:  # found an empty cell
            return False  # so the column is not full
    return True  # no empty cells


def start_game(chosen_level):  # starts classic (0) or a level (1 to 5)
    global level, score, won, screen, dragging  # we are changing these variables
    level = chosen_level  # remember which level we play
    score = 0  # reset the score
    won = False  # not won yet
    dragging = False  # nothing is being dragged
    make_board()  # make a fresh empty board
    for i in range(STONES[level]):  # place the stones for this level
        board[random.randint(0, SIZE - 1)][random.randint(0, SIZE - 1)] = STONE_COLOR  # one stone at a random cell
    new_pieces()  # give the first 3 pieces
    screen = "play"  # show the game screen
    draw_all()  # redraw the window


def place_piece(slot, row, col):  # puts a tray piece on the board, clears lines, adds score
    global score, best, screen, won  # we are changing these variables
    shape = tray_shapes[slot]  # the piece's blocks
    color = tray_colors[slot]  # the piece's color
    for block in shape:  # for every block of the piece
        board[row + block[0]][col + block[1]] = color  # fill that board cell
    score = score + len(shape)  # 1 point for each block
    full_rows = []  # numbers of the full rows
    full_cols = []  # numbers of the full columns
    for r in range(SIZE):  # check every row
        if row_is_full(r):  # this row is full
            full_rows.append(r)  # remember it
    for c in range(SIZE):  # check every column
        if col_is_full(c):  # this column is full
            full_cols.append(c)  # remember it
    for r in full_rows:  # clear each full row
        for c in range(SIZE):  # every cell in that row
            board[r][c] = None  # empty the cell
    for c in full_cols:  # clear each full column
        for r in range(SIZE):  # every cell in that column
            board[r][c] = None  # empty the cell
    lines = len(full_rows) + len(full_cols)  # how many lines were cleared
    score = score + lines * lines * 10  # bonus points: more lines = much more bonus
    if score > best:  # new best score
        best = score  # save it
    tray_shapes[slot] = None  # this piece is used up
    if tray_is_empty():  # all 3 pieces used
        new_pieces()  # give 3 new ones
    if level > 0 and score >= GOALS[level]:  # a level goal is reached
        won = True  # remember the win
        screen = "over"  # show the end screen
    elif not something_fits():  # no piece can be placed anymore
        screen = "over"  # game over


def grid_row():  # board row under the dragged piece
    shape = tray_shapes[drag_slot]  # the dragged piece
    top = mouse_y - shape_rows(shape) * CELL / 2  # top edge of the piece (centered on the mouse)
    return round((top - TOP) / CELL)  # turn pixels into a row number


def grid_col():  # board column under the dragged piece
    shape = tray_shapes[drag_slot]  # the dragged piece
    left = mouse_x - shape_cols(shape) * CELL / 2  # left edge of the piece (centered on the mouse)
    return round(left / CELL)  # turn pixels into a column number


# ---------- mouse handling ----------
def on_click(event):  # runs when the left mouse button goes down
    global screen, dragging, drag_slot, mouse_x, mouse_y  # we are changing these variables
    if screen == "menu":  # on the menu screen
        for n in range(6):  # check all 6 buttons
            top = button_top(n)  # top edge of this button
            if event.x >= BUTTON_LEFT and event.x <= BUTTON_RIGHT and event.y >= top and event.y <= top + 48:  # click is inside
                start_game(n)  # start classic (0) or level n
    elif screen == "over":  # on the end screen
        if won and level < 5:  # level won and another level exists
            start_game(level + 1)  # go to the next level
        else:  # lost, or finished everything
            screen = "menu"  # go back to the menu
            draw_all()  # redraw the window
    elif event.x > WIDTH - 70 and event.y < TOP:  # clicked the Menu button
        screen = "menu"  # go back to the menu
        draw_all()  # redraw the window
    elif event.y >= TRAY_Y:  # clicked in the tray
        slot = int(event.x / (WIDTH / 3))  # which of the 3 slots was clicked
        if slot > 2:  # far right edge
            slot = 2  # keep it a valid slot
        if tray_shapes[slot] != None:  # the slot still has a piece
            dragging = True  # start dragging
            drag_slot = slot  # remember which piece
            mouse_x = event.x  # remember mouse position
            mouse_y = event.y  # remember mouse position
            draw_all()  # redraw the window


def on_drag(event):  # runs while the mouse moves with the button held
    global mouse_x, mouse_y  # we are changing these variables
    if dragging:  # only if a piece is being dragged
        mouse_x = event.x  # follow the mouse
        mouse_y = event.y  # follow the mouse
        draw_all()  # redraw the window


def on_release(event):  # runs when the left mouse button goes up
    global dragging  # we are changing this variable
    if dragging:  # only if a piece was being dragged
        row = grid_row()  # board row under the piece
        col = grid_col()  # board column under the piece
        if can_place(tray_shapes[drag_slot], row, col):  # the spot is allowed
            place_piece(drag_slot, row, col)  # drop the piece
        dragging = False  # stop dragging
        draw_all()  # redraw the window


# ---------- drawing ----------
def draw_square(x, y, size, color):  # draws one colored square
    canvas.create_rectangle(x + 1, y + 1, x + size - 1, y + size - 1, fill=color, outline="#1b2559")  # square with a thin gap


def draw_all():  # erases the window and draws the right screen
    canvas.delete("all")  # erase everything
    if screen == "menu":  # menu screen
        draw_menu()  # draw the menu
    else:  # game or end screen
        draw_game()  # draw the board
        if screen == "over":  # the game has ended
            draw_end()  # draw the message box on top


def draw_menu():  # draws the title and 6 buttons
    canvas.create_text(WIDTH / 2, 100, text="PUZZLE BLOCK", fill="#f1c40f", font=("Arial", 32, "bold"))  # title
    for n in range(6):  # one button for each mode
        top = button_top(n)  # top edge of this button
        if n == 0:  # the first button is classic mode
            color = "#2ecc71"  # green
            label = "Classic Mode"  # button text
        else:  # the other buttons are levels
            color = "#3498db"  # blue
            label = "Level " + str(n) + "  (goal " + str(GOALS[n]) + ")"  # button text
        canvas.create_rectangle(BUTTON_LEFT, top, BUTTON_RIGHT, top + 48, fill=color, outline="white", width=2)  # button box
        canvas.create_text(WIDTH / 2, top + 24, text=label, fill="white", font=("Arial", 14, "bold"))  # button text


def draw_game():  # draws the top bar, board, tray and dragged piece
    canvas.create_text(10, 30, text="Score: " + str(score), fill="white", font=("Arial", 16, "bold"), anchor="w")  # score
    if level == 0:  # classic mode
        info = "Classic  Best: " + str(best)  # show the best score
    else:  # a level
        info = "Level " + str(level) + "  Goal: " + str(GOALS[level])  # show level and goal
    canvas.create_text(WIDTH / 2 + 15, 30, text=info, fill="#f1c40f", font=("Arial", 11, "bold"))  # middle text
    canvas.create_rectangle(WIDTH - 70, 15, WIDTH - 10, 45, fill="#3498db", outline="white")  # Menu button box
    canvas.create_text(WIDTH - 40, 30, text="Menu", fill="white", font=("Arial", 11, "bold"))  # Menu button text
    for r in range(SIZE):  # every board row
        for c in range(SIZE):  # every board column
            color = board[r][c]  # color of this cell
            if color == None:  # the cell is empty
                color = EMPTY_COLOR  # use the empty color
            draw_square(c * CELL, TOP + r * CELL, CELL, color)  # draw the cell
    if dragging and screen == "play":  # a piece is being dragged
        shape = tray_shapes[drag_slot]  # the dragged piece
        row = grid_row()  # board row under it
        col = grid_col()  # board column under it
        if can_place(shape, row, col):  # dropping here would work
            for block in shape:  # for every block of the piece
                draw_square((col + block[1]) * CELL, TOP + (row + block[0]) * CELL, CELL, "#8fa0ff")  # draw a light preview
    for slot in range(3):  # the 3 tray slots
        shape = tray_shapes[slot]  # the piece in this slot
        if shape != None:  # the slot has a piece
            if dragging == False or drag_slot != slot:  # and it is not the one being dragged
                left = (slot + 0.5) * WIDTH / 3 - shape_cols(shape) * SMALL / 2  # left edge, centered in the slot
                top = TRAY_Y + 65 - shape_rows(shape) * SMALL / 2  # top edge, centered in the tray
                for block in shape:  # for every block of the piece
                    draw_square(left + block[1] * SMALL, top + block[0] * SMALL, SMALL, tray_colors[slot])  # draw a small block
    if dragging:  # draw the dragged piece last so it is on top
        shape = tray_shapes[drag_slot]  # the dragged piece
        left = mouse_x - shape_cols(shape) * CELL / 2  # left edge, centered on the mouse
        top = mouse_y - shape_rows(shape) * CELL / 2  # top edge, centered on the mouse
        for block in shape:  # for every block of the piece
            draw_square(left + block[1] * CELL, top + block[0] * CELL, CELL, tray_colors[drag_slot])  # draw a full-size block


def draw_end():  # draws the win or game over box
    canvas.create_rectangle(40, 200, WIDTH - 40, 400, fill="#1b2559", outline="white", width=3)  # message box
    if won:  # the level was completed
        if level == 5:  # it was the last level
            title = "ALL LEVELS DONE!"  # final win text
        else:  # more levels left
            title = "LEVEL COMPLETE!"  # normal win text
    else:  # no moves left
        title = "GAME OVER"  # lose text
    canvas.create_text(WIDTH / 2, 250, text=title, fill="#f1c40f", font=("Arial", 24, "bold"))  # title
    canvas.create_text(WIDTH / 2, 310, text="Score: " + str(score), fill="white", font=("Arial", 18))  # final score
    if won and level < 5:  # another level is waiting
        hint = "Click for next level"  # hint text
    else:  # nothing more to play
        hint = "Click to go to menu"  # hint text
    canvas.create_text(WIDTH / 2, 360, text=hint, fill="#2ecc71", font=("Arial", 12))  # hint


# ---------- start the program ----------
window = tk.Tk()  # create the window
window.title("PUZZLE BLOCK")  # text in the title bar
window.resizable(False, False)  # the window size cannot be changed
canvas = tk.Canvas(window, width=WIDTH, height=HEIGHT, bg="#1b2559", highlightthickness=0)  # the drawing area
canvas.pack()  # put the drawing area in the window
canvas.bind("<Button-1>", on_click)  # left mouse button pressed -> on_click
canvas.bind("<B1-Motion>", on_drag)  # mouse moved with button held -> on_drag
canvas.bind("<ButtonRelease-1>", on_release)  # left mouse button released -> on_release
draw_all()  # draw the menu
window.mainloop()  # keep the window open and listen for the mouse
