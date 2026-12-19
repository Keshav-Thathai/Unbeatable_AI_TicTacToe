import tkinter as tk
from tkinter import messagebox
import math

root = tk.Tk()
root.title("Unbeatable AI Tic-Tac-Toe by Keshav Thathai")
root.state("zoomed")
root.configure(bg="#0b0d1a")

frame = tk.Frame(root, bg="#0b0d1a")
frame.pack(expand=True)


board = [" " for _ in range(9)]
buttons = []

def check_winner(b, player):
    wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    return any(b[x] == b[y] == b[z] == player for x, y, z in wins)

def minimax(b, is_ai):
    if check_winner(b, "O"): return 1
    if check_winner(b, "X"): return -1
    if " " not in b: return 0

    best = -math.inf if is_ai else math.inf
    for i in range(9):
        if b[i] == " ":
            b[i] = "O" if is_ai else "X"
            score = minimax(b, not is_ai)
            b[i] = " "
            best = max(best, score) if is_ai else min(best, score)
    return best

def ai_move():
    best_score, move = -math.inf, 0
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = " "
            if score > best_score:
                best_score, move = score, i

    board[move] = "O"
    buttons[move].config(text="O", fg="#ff0055", state="disabled")

    if check_winner(board, "O"):
        messagebox.showinfo("Game Over", "AI Won! 🤖")
        reset_game()
    elif " " not in board:
        messagebox.showinfo("Game Over", "Match Draw! 🤝")
        reset_game()

def on_click(i):
    if board[i] == " ":
        board[i] = "X"
        buttons[i].config(text="X", fg="#00a8cc", state="disabled")

        if check_winner(board, "X"):
            messagebox.showinfo("Game Over", "You won! 🎉")
            reset_game()
        elif " " not in board:
            messagebox.showinfo("Game Over", "Match Draw! 🤝")
            reset_game()
        else:
            ai_move()

def reset_game():
    global board
    board = [" " for _ in range(9)]
    for btn in buttons:
        btn.config(text=" ", state="normal")

for i in range(9):
    btn = tk.Button(frame, text=" ", font=("Arial", 36, "bold"), width=5, height=2,
                    bg="#16182c", activebackground="#232645",
                    command=lambda idx=i: on_click(idx))
    btn.grid(row=i // 3, column=i % 3, padx=6, pady=6)
    buttons.append(btn)


root.mainloop()
