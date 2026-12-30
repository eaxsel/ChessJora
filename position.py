PS = "[▲]"
KN = "[2]"
LN = "[П]"
SL = "[Ї]"
QN = "[Q]"
KR = "[Ḱ]"

def position_figure(board):
    for _ in range(len(board)):
        board[1][_] = PS
        board[6][_] = PS

    for _ in range(2, 6, 3):
        board[0][_] = KN
        board[7][_] = KN

    for _ in range(0,8,7):
        board[0][_] = LN
        board[7][_] = LN    

    for _ in range(1,7,5):
        board[0][_] = SL
        board[7][_] = SL

    board[0][4] = QN
    board[7][4] = QN

    board[0][3] = KR
    board[7][3] = KR