import sys 
import position
import gui
import logic

board = [['[ ]' for _ in range(8)] for _ in range(8)]

def main():
    position.position_figure(board)
    while True:
        gui.gui_rw(board)
        print("фигура:")
        figure = input()
        logic.chess_figure(figure)
        print("позиция:")
        posix = input()
        logic.chess_posix(posix)
        logic.next_hod()
    


if __name__ == "__main__":
    sys.exit(main())