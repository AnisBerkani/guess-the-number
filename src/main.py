import sys
from PyQt5.QtWidgets import QApplication

from game_controller import GameController
from game_model import GameObject
from game_view import MainView

def main():
    app = QApplication(sys.argv)
    view = MainView()
    controller = GameController(view)
    view.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()