import subprocess

allow_figure = {
    "пешка",
    "конь",
    "ладья",
    "слон",
    "королнва",
    "король"
}

def chess_figure(figure):
    '''
    Надо сделать, чтобы при неверном выборе предлагалось снова сделать выбор фигуры
    '''
    if figure.lower() not in allow_figure:
        print("такой фигуры нет")


def chess_posix(posix):
    '''
    Можно реализовать прворку хода как:
    позиция: E4
    по сути это [4][3]
    A - 0
    B - 1
    C - 2
    D - 3
    E - 4
    F - 5
    G - 6
    H - 7
    '''
    return 0

def next_hod():
    proc = subprocess.run(
        ["powershell","cls"],
        text = True,
        shell = True
    )