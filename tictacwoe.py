import tkinter as tk
import random
player = None
mode = "ai"
difficulty="hard"

root = tk.Tk()
root.title("Tic Tac Toe")
root.geometry("1920x1080")
root.config(bg="#14141F")






choice = tk.Frame(root)
choice.config(bg="#14141F")
choice.grid(row=0, column=0, columnspan=2)
Xbtn = tk.Button(choice, text="Play as X", width=10, height=2,font=("Arial", 16, "bold"),bg="#FF5C7A",fg="#000000",activebackground="#9B82FF",activeforeground="#000000",disabledforeground="#000000",bd=0)
Obtn = tk.Button(choice, text="Play as O", width=10, height=2,font=("Arial", 16, "bold"),bg="#2EE6D6",fg="#000000",activebackground="#9B82FF",activeforeground="#000000",disabledforeground="#000000",bd=0)
Xbtn.grid(row=0, column=0, padx=40, pady=10)
Obtn.grid(row=0, column=1, padx=40, pady=10)
easy_btn = tk.Button(choice, text="Easy", width=10, height=2, font=("Arial",12,"bold"),disabledforeground="#000000",bd=0,command=lambda: set_difficulty("easy"))
hard_btn = tk.Button(choice, text="Hard", width= 10, height=2,font=("Arial",12,"bold"),disabledforeground="#000000",bd=0,command=lambda: set_difficulty("hard"))
easy_btn.grid(row=1,column=0,pady=5)
hard_btn.grid(row=1,column=1,pady=5)    
Hbtn = tk.Button(choice, text="2 Players", width=10, height=2, font=("Arial", 12, "bold"), bg= "#FFEA00", fg="#000000", activebackground="#FF00A8", activeforeground="#000000", disabledforeground="#000000", bd=0, command=lambda: start_human())
Hbtn.grid(row=2, column=0, columnspan=2, pady=5)

turn="X"
cells = [""] * 9
wins = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]






board = tk.Frame(root)
board.grid(row=1, column=0, columnspan=2)
buttons = [A1, A2, A3, B1, B2, B3, C1, C2, C3] = [tk.Button(board, text="", width=10, height=5,font=("Arial", 16, "bold"),bg="#1F2233",fg="black",activebackground="#2B2F47",activeforeground="black",disabledforeground="#000000",state="disabled") for _ in range(9)]
status = tk.Label(root, text= "", font=("Arial",18, "bold"),bg="#2A2A2A",fg="#E8E6F0")
status.grid(row=2, column=0, columnspan=2, pady=20)
status.config(text="Pick a side to start")



def status_check():
    if mode == "human":
        status.config(text=f"{turn}'s turn")
    elif turn == player:
        status.config(text="Your turn")
    else:
        status.config(text="AI is thinking..")




def set_player(side):
    global player, mode
    mode="ai"
    Hbtn.config(state="disabled")
    Xbtn.config(state="disabled")
    Obtn.config(state="disabled")
    easy_btn.config(state="disabled")
    hard_btn.config(state="disabled")
    player = side
    for b in buttons:
            b.config(state="normal")
    if side == "O":
       root.after(300,ai_move)
    status_check()




def start_human():
    global mode
    mode="human"
    Xbtn.config(state="disabled")
    easy_btn.config(state="disabled")
    hard_btn.config(state="disabled")
    Obtn.config(state="disabled")
    Hbtn.config(state="disabled")
    for b in buttons:
        b.config(state="normal")
    status_check()





def set_difficulty(level):
    global difficulty
    difficulty=level
    if level=="easy":
        easy_btn.config(bg="#E08BFF",fg="#000000")
        hard_btn.config(bg="#2B2F47",fg="#E8E6F0")
    else:
        easy_btn.config(bg="#2B2F47",fg="#E8E6F0")
        hard_btn.config(bg="#E08BFF",fg="#000000")
set_difficulty("hard")





def on_click(i):
    global turn
    if mode =="ai" and turn != player: return
    if cells[i] !="": return
    cells[i]=turn
    buttons[i].config(text=turn, state ="disabled")
    if turn == "X":
        turn = "O"
    else:
        turn = "X"
    if check_game_over():
        return
    if mode== "ai":
        root.after(300, ai_move)
    status_check()






def winner_of(b):
    for win in wins:
        if b[win[0]] == b[win[1]] == b[win[2]] != "":
            return b[win[0]]
    return None


def minimax(b, to_move, ai, depth):
    opp = "O" if ai == "X" else "X"
    winner = winner_of(b)
    if winner == ai:
        return 10-depth
    elif winner == opp:
        return depth-10
    empty = [i for i, cell in enumerate(b) if cell == ""]
    
    if not empty:
        return 0

    other = "O" if to_move == "X" else "X"
    if to_move == ai:
        score=-float("inf")
        for i in empty:
            b[i] = to_move
            score = max(score, minimax(b, other, ai, depth + 1))
            b[i]=""
        return score
        
    else:
        score=float("inf")
        for i in empty:
            b[i] = to_move
            score = min(score, minimax(b, other, ai, depth + 1))
            b[i]=""
        return score




def best_move():
    b=cells[:]
    scores = []
    opp = "O" if turn=="X" else "X"
    empty = [i for i, cell in enumerate(cells) if cell== ""]
    for i in empty:
        b[i] = turn
        scores.append(minimax(b, opp, turn, 1))
        b[i]=""
    move= scores.index(max(scores))
    return empty[move]
    
    




def ai_move():
    global turn
    if player is None: return
    if turn == player: return
    empty = [i for i, cell in enumerate(cells) if cell == ""]
    if not empty:
        return
    if len(empty)==9:
        i = random.choice([0,2,4,6,8])
    else:
        if difficulty =="easy" and random.random()<0.5:
            i = random.choice(empty)
        else:
            i = best_move()
    cells[i] = turn
    buttons[i].config(text=turn, state="disabled")
    if turn == "X":
        turn = "O"
    else:
        turn = "X"
    if not check_game_over():
        status_check()





def check_winner():
    for win in wins:
        if cells[win[0]] == cells[win[1]] == cells[win[2]] != "":
            return win
    return None


def check_draw():
    if all(cell != "" for cell in cells) and not check_winner():
        return True
    

def check_game_over():
    update_bar()
    line = check_winner()

    if line:
        for j in line:
            buttons[j].config(bg="green")
        winner = cells[line[0]]
        if mode == "human":
            status.config(text=f"{winner} wins!")
        elif winner == player:
            status.config(text="You win!")
        else:
            status.config(text="You Lose!")
    elif check_draw():
        for b in buttons:
            b.config(bg="yellow")
        status.config(text="Draw!")
    else:
        return False
    for b in buttons:
        b.config(state="disabled")
    return True


def reset():
    global turn, player, mode
    mode = "ai"
    turn = "X"
    player = None
    Hbtn.config(state="normal")
    for i in range(9):
        cells[i] = ""
    for b in buttons:
        b.config(text="", state="disabled", bg="#1F2233")
    Xbtn.config(state="normal")
    Obtn.config(state="normal")
    easy_btn.config(state="normal")
    hard_btn.config(state="normal")
    Hbtn.config(state="normal")
    status.config(text="Pick a side to start")
    update_bar()







bar = tk.Canvas(root, width=400, height=24, bg="#14141F")
bar.grid(row=4,column=0,columnspan=2, pady=10)




eval_on = True
def toggle_eval():
    global eval_on
    eval_on = not eval_on
    if eval_on:
        eval_btn.config(text="Eval:ON")
        bar.grid()
        update_bar()
    else:
        eval_btn.config(text="Eval:OFF")
        bar.grid_remove()

eval_btn=tk.Button(root,text="Eval:ON", width=10, font=("Arial",12,"bold"), bg="#2A2A2A", fg="#E8E6F0", activebackground="#9B82FF", relief= "flat", bd=0, command=toggle_eval)
eval_btn.grid(row=5,column=0,columnspan=2,pady=10)




def update_bar():
    if not eval_on:
        return
    
    if all(c==""for c in cells):
        score=0
    else:
        score=minimax(cells[:],turn,"X",0)
    frac=(score+10)/20
    bar.delete("all")
    bar.create_rectangle(0, 0, 400*frac, 24, fill="#FF5C7A", width=0)
    bar.create_rectangle(400*frac, 0, 400, 24, fill="#2EE6D6", width=0)
    text = f"{score:+d}" if score else "0"
    bar.create_text(200,12,text=text,fill="#14141F",font=("Arial",12,"bold"))

replay=tk.Button(root, text= "Replay",width=10,height=2,font=("Arial",12, "bold"),bg="#9B82FF",fg="#000000",bd=0,command=reset)
replay.grid(row=3,column=0,columnspan=2,pady=10)


for i, button in enumerate(buttons):
    button.grid(row=(i // 3) + 1, column=i % 3)
    button.config(command=lambda i=i: on_click(i))





Xbtn.config(command=lambda: set_player("X"))
Obtn.config(command=lambda: set_player("O"))


root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)
root.rowconfigure(1, weight=1)





update_bar()
root.mainloop()