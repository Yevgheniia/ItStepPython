# print("Хрестики-нолики")
#
# board = [" "] * 9
#
# def show_board():
#     print()
#     print(" " + board[0] + " | " + board[1] + " | " + board[2])
#     print("---+---+---")
#     print(" " + board[3] + " | " + board[4] + " | " + board[5])
#     print("---+---+---")
#     print(" " + board[6] + " | " + board[7] + " | " + board[8])
#     print()
#
# def check_winner(player):
#     if board[0] == player and board[1] == player and board[2] == player:
#         return True
#
#     if board[3] == player and board[4] == player and board[5] == player:
#         return True
#
#     if board[6] == player and board[7] == player and board[8] == player:
#         return True
#
#     if board[0] == player and board[3] == player and board[6] == player:
#         return True
#
#     if board[1] == player and board[4] == player and board[7] == player:
#         return True
#
#     if board[2] == player and board[5] == player and board[8] == player:
#         return True
#
#     if board[0] == player and board[4] == player and board[8] == player:
#         return True
#
#     if board[2] == player and board[4] == player and board[6] == player:
#         return True
#
#     return False
#
# player = "X"
#
# while True:
#     show_board()
#
#     move = int(input("Гравець " + player + ", оберіть клітинку (1-9): "))
#
#     if move < 1 or move > 9:
#         print("Неправильний номер клітинки!")
#         continue
#
#     if board[move - 1] != " ":
#         print("Ця клітинка вже зайнята!")
#         continue
#
#     board[move - 1] = player
#
#     if check_winner(player):
#         show_board()
#         print("Гравець " + player + " переміг!")
#         break
#
#     if " " not in board:
#         show_board()
#         print("Нічия!")
#         break
#
#     if player == "X":
#         player = "O"
#     else:
#         player = "X"

print("Гра п'ятнашки")

import random

board = random.sample(range(16), 16)

for i in range(len(board)):
    if board[i] == 0:
        board[i] = " "

def show_board():
    print()
    print(f" {board[0]:2} | {board[1]:2} | {board[2]:2} | {board[3]:2}")
    print("----+----+----+----")
    print(f" {board[4]:2} | {board[5]:2} | {board[6]:2} | {board[7]:2}")
    print("----+----+----+----")
    print(f" {board[8]:2} | {board[9]:2} | {board[10]:2} | {board[11]:2}")
    print("----+----+----+----")
    print(f" {board[12]:2} | {board[13]:2} | {board[14]:2} | {board[15]:2}")
    print()

def check_winner():
    count = 0
    for i in range(len(board)):
        if board[i] == i + 1:
            count += 1
    if count == 15:
        print("Ви виграли")
check_winner()
show_board()

