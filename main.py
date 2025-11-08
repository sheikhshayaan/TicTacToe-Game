import tkinter as tk
from tkinter import messagebox

def check_winner():
    global game_over
    for combo in [[0,1,2], [3,4,5], [6,7,8], 
                   [0,3,6], [1,4,7], [2,5,8], 
                   [0,4,8], [2,4,6]]:
        if buttons[combo[0]]['text'] == buttons[combo[1]]['text'] == buttons[combo[2]]['text'] != "":
            buttons[combo[0]].config(bg='green')
            buttons[combo[1]].config(bg='green')
            buttons[combo[2]].config(bg='green')
            messagebox.showinfo("Tic Tac Toe", f"Player {buttons[combo[0]]['text']} wins!")
            game_over = True
            return
    if all(button['text'] != "" for button in buttons):
        messagebox.showinfo("Tic Tac Toe", "It's a draw!")
        game_over = True

def button_click(index):
    if buttons[index]['text'] == "" and not game_over:
        buttons[index]['text'] = current_player
        check_winner()
        if not game_over:
            switch_player() 

def switch_player():
    global current_player
    current_player = 'O' if current_player == 'X' else 'X'
    label.config(text=f"Player {current_player}'s turn")

def reset_game():
    global current_player, game_over
    for btn in buttons:
        btn.config(text="", bg="SystemButtonFace")
    current_player = 'X'
    game_over = False
    label.config(text=f"Player {current_player}'s turn")


root = tk.Tk()
root.title("Tic Tac Toe")

buttons = [tk.Button(root, text="", font=('Arial', 24), width=5, height=2, command=lambda i=i: button_click(i)) for i in range(9)]

for i, btn in enumerate(buttons):
    btn.grid(row=i//3, column=i%3)

current_player = 'X'
game_over = False
label = tk.Label(root, text=f"Player {current_player}'s turn", font=('Arial', 16))
label.grid(row=3, column=0, columnspan=3)

root.mainloop()