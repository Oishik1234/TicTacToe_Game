from tkinter import *
import random


def minimax(isMaximising):
    result = check_winner_silent()
    if result == "Tie":
        return 0
    if result is True:
        if not isMaximising:
            return 1
        else:
            return -1

    if isMaximising:
        best_score = -float('infinity')
        for row in range(3):
            for column in range(3):
                if buttons[row][column]['text'] == "":
                    buttons[row][column]['text'] = players[0]  # Computer's symbol
                    score = minimax(False)
                    buttons[row][column]['text'] = ""
                    best_score = max(best_score, score)
        return best_score
    else:
        best_score = float('infinity')
        for row in range(3):
            for column in range(3):
                if buttons[row][column]['text'] == "":
                    buttons[row][column]['text'] = players[1]  # Human's symbol
                    score = minimax(True)
                    buttons[row][column]['text'] = ""
                    best_score = min(best_score, score)
        return best_score


def best_Move():
    global player
    if check_winner_silent() is not False:
        return

    best_score = -float('inf')
    move = None

    for row in range(3):
        for column in range(3):
            if buttons[row][column]['text'] == "":
                buttons[row][column]['text'] = players[0]
                score = minimax(False)
                buttons[row][column]['text'] = ""
                if score > best_score:
                    best_score = score
                    move = (row, column)

    if move:
        buttons[move[0]][move[1]]['text'] = players[0]
        if check_winner() is False:
            player = players[1]
            label.config(text="Your turn")
        elif check_winner() is True:
            label.config(text="Computer wins!")
        elif check_winner() == "Tie":
            label.config(text="Tie!")


def next_turn(row, column):
    global player
    if player == players[1] and buttons[row][column]['text'] == "" and check_winner() is False:
        buttons[row][column]['text'] = player

        if check_winner() is False:
            player = players[0]
            label.config(text="Computer's turn")
            window.after(500, best_Move)
        elif check_winner() is True:
            label.config(text="You win!")
        elif check_winner() == "Tie":
            label.config(text="Tie!")


def check_winner():
    res = check_winner_silent()
    if res is True:
        return True
    return res


def check_winner_silent():
    for i in range(3):
        if buttons[i][0]['text'] == buttons[i][1]['text'] == buttons[i][2]['text'] != "":
            return True
        if buttons[0][i]['text'] == buttons[1][i]['text'] == buttons[2][i]['text'] != "":
            return True
    if buttons[0][0]['text'] == buttons[1][1]['text'] == buttons[2][2]['text'] != "":
        return True
    if buttons[0][2]['text'] == buttons[1][1]['text'] == buttons[2][0]['text'] != "":
        return True
    if not empty_spaces():
        return "Tie"
    return False


def empty_spaces():
    for row in range(3):
        for column in range(3):
            if buttons[row][column]['text'] == "":
                return True
    return False


def new_game():
    global player
    random.shuffle(players)
    player = random.choice(players)

    for row in range(3):
        for column in range(3):
            buttons[row][column].config(text="", bg="#F0F0F0", highlightthickness=1)

    if player == players[0]:
        label.config(text="Computer starts")
        window.after(500, best_Move)
    else:
        label.config(text="Your turn")


# Main Setup
window = Tk()
window.title("Tic Tac Toe")
players = ["X", "O"]  # players[0] is Computer, players[1] is Human
player = players[1]

label = Label(text="Your turn", font=("consolas", 20))
label.pack(side="top")

reset_button = Button(text="restart", font=("consolas", 20), command=new_game)
reset_button.pack(side="top")

frame = Frame(window)
frame.pack()

buttons = [[0, 0, 0] for _ in range(3)]
for row in range(3):
    for column in range(3):
        buttons[row][column] = Button(frame, text="", font=("consolas", 40), width=5, height=2,
                                      command=lambda r=row, c=column: next_turn(r, c))
        buttons[row][column].grid(row=row, column=column)

window.mainloop()