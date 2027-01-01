# Tic Tac Woe
A tic-tac-toe bot that will try it's best to beat you!


## Glimpses of the Game
<img width="1878" height="1130" alt="image" src="https://github.com/user-attachments/assets/d52b21e6-c3ba-4c6f-b872-7649bbb50c55" />


## How to play
Simply find the exe file in the dist folder and download it and launch:)
Select Easy or Hard and then select whether to play as "X" or "O"
If you want to play over board with a friend, select "2 Player Mode"
An Evaluation bar can be toggled on or off with a button for the same
Select "Replay" to reset the board and play a new game

## Technologies
- Python
- Tkinter (GUI)
- PyInstaller (executable packaging)


## How it works
9 Cells are used to create the playing board
Each cell can store either an "X" or "O"
All the 8 possible winning conditions in a standard tic-tac-toe board are predefined in the code itself
The AI uses a random function to play the first move if it starts the game (This is done to avoid the game from playing the same move every time. Also all of these moves are optimal moves to play as "X")
Each outcome is given a score by the algorithm (+10 for AI win, -10 for human win, 0 for draw)
The AI evaluates every move and selects the one with the highest score in its favor (Note that the AI also expects perfect moves from the player)
An evaluation bar is also present in the program which can be toggled on or off
In easy mode the AI simply selects a move at random 50% of the time and plays the best move the other 50% of the time
A 2 Player mode simply lets the moves from both sides be selected and it simply checks who won




## Future Improvements
- The application isn't supported on mac
- More tic-tac-toe variants can be added


  
## AI USAGE
I used AI to understand each and every step of building the bot. The code wasn't simply copy pasted and I utilized AI to better understand the minimax algorithm and its implementation. One section of the code that is the evaluation algorithm was entirely created by AI. The bot can be made without adding this function but adding an evaluation metric allows it to chase the fastest win and the slowest loss.


