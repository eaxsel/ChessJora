num_board = [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8
]


def gui_rw(board):
    print("==== CHESS v0.1 === \n")
    print(
        "▲  -   пешка\n"
        "2  -   конь\n"
        "П  -   ладья\n"
        "Ї  -   слон\n"
        "Q  -   королева\n"
        "Ḱ  -   король\n"
    )
    print("   A  B  C  D  E  F  G  H")
    for _ in range(len(board)):
        print(f"{num_board[_]} {"".join(board[_])}")
