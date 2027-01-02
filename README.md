# Tic Tac Woe
A tic-tac-toe bot using minimax algorithms that cannot lose! :P


## Glimpses of the Game
<img width="1878" height="1130" alt="image" src="https://github.com/user-attachments/assets/d52b21e6-c3ba-4c6f-b872-7649bbb50c55" />


## How to play
Simply find the executable (.exe) file in the dist folder, download it and play! :)

- Select Easy or Hard difficulty.
- Choose whether you want to play as X or O.
- If you want to play over the board with a friend, select 2 Player Mode.
- You can toggle the Evaluation Bar on or off using the button.
- Select the replay button to reset the board and start a new game.

## Technologies Used
- Python
- Tkinter (GUI)
- PyInstaller (executable packaging)


## How it works
- The playing board is made up of 9 cells, each storing either an X, an O, or an empty value.
- All 8 possible winning conditions in a standard tic-tac-toe board are predefined in the code itself.
- The AI chooses randomly between the four corners and the center when it starts. These are all optimal opening moves for X. (This is done to avoid the bot from playing the same opening move every time.)
- Each outcome is given a score by the minimax algorithm. (+10 for AI win, -10 for human win, 0 for draw)
- Positive scores favor X. Negative scores favor O.
- The scoring system also accounts for search depth which allows the bot to choose the fastest wins and delay inevitable draws.
- The AI evaluates every move and selects the one with the highest score in its favor (note that the AI also expects perfect moves from the player)
- An evaluation bar is also present in the program which can be toggled on or off
- In easy mode the AI simply selects a move at random 50% of the time and plays the best move the other 50% of the time.
- The 2 Player mode allows both players to select their moves, with the game automatically checking for wins and draws.


The AI is designed to not to lose in hard move as tic-tac-toe is a solved game with a limited number of possible configurations. Minimax can determine the best move at every turn

## What if I win in hard mode?
Stop lying Chuck, you obviously cheated. 😡 




## Future Improvements
- Add macOS support
- Add more tic-tac-toe variants
- Improve GUI


  
## AI USAGE
I used AI to understand each and every step of building the bot. The code wasn't simply copy-pasted and I utilized AI to better understand the minimax algorithm and its implementation. One section of the code, specifically the mathematical evaluation algorithm, was entirely created by AI. Although the bot can be made without adding this feature, adding an evaluation metric allows it to choose the fastest win and the slowest draws.


