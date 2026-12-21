Puzzle Block

A block puzzle game made with Python and tkinter. Drag shapes onto an 8 x 8 board and clear full rows and columns to score points. It has a Classic Mode and five levels.

Made as a first-semester ICT (Application of Information, Communication and Technology) course project.

<!-- Add a screenshot or GIF here, for example: ![Gameplay](screenshots/gameplay.png) -->
Features
6 game modes: Classic Mode and Levels 1 to 5
Drag and drop: hold a piece with the mouse and drop it on the board
Landing preview: a light-blue shadow shows where the piece will land
Line clearing: full rows and columns disappear
Scoring with bonus: more lines cleared at once give more points
Goal scores and stones: each level has a goal score, and higher levels start with grey stones that block cells
Fair pieces: every new set of 3 pieces always has at least one piece that can be placed
Win and game over screens
How to play
Choose Classic Mode or a level from the menu.
Press and hold a piece in the tray at the bottom.
Drag it over the board and let go to place it. If the spot is not free, the piece goes back to the tray.
Fill a whole row or column to clear it.
In a level, reach the goal score to win. In every mode, the game ends when none of the 3 pieces can be placed.
Scoring
1 point for every block you place
Bonus for cleared lines: lines x lines x 10
Lines cleared at once	Bonus points
1	10
2	40
3	90
Level	Goal score	Grey stones at start
1	150	0
2	300	6
3	500	10
4	750	14
5	1000	18
Requirements
Python 3
tkinter (included with most Python installs)

No other packages are needed. The game uses only tkinter and random, which are part of Python.

How to run
bash
python block_blast.py

On some Linux systems you may need to install tkinter first, for example sudo apt install python3-tk.

Project structure
block_blast.py                  the whole game in one file
Block_Blast_Code_Guide.pdf      line-by-line guide to the code
Block_Blast_ICT_Report.docx     project report
Block_Blast_ICT_Project.pptx    project presentation
How the code is organised

The code is written in a beginner-friendly style: plain functions, global variables, loops and if-statements, with a short comment on the code lines.

Job	Main functions
Build the board	make_board()
Place pieces	can_place(), place_piece()
Clear lines	row_is_full(), col_is_full()
Make a fair tray	new_pieces(), something_fits()
Mouse	on_click(), on_drag(), on_release()
Drawing	draw_all() and the other draw_ functions
Testing

The game was tested with simulated clicks and drags and with about 18,000 random moves across all six modes, with no crashes. An early bug where a random tray could have no playable piece was found and fixed.

Limitations and future ideas
No piece rotation
The best score is not saved when the game closes
No sound or animations
Fixed window size, mouse only

Ideas for the future: rotate pieces with a right click, save the best score to a file, add sound and animations, and add more levels and shapes.

Credits
Idea inspired by the mobile game Block Blast.
The code was written with help from an AI tool (Claude) and then read, tested and explained by the team.
Built with Python's tkinter and random libraries.
Team
Name	CMS ID
Memoona Khan Nasir	585644
Maryam	619475

Instructor: Muhammad Ayan Baig | Fall 2026
