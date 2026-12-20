from PyQt5.QtWidgets import (QMainWindow, QStackedWidget,QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QFrame, QLineEdit, QLabel, QListWidget, QListWidgetItem)

from PyQt5 import QtCore

class PushButton(QPushButton):
    diff_emitter = QtCore.pyqtSignal(str)

    def __init__(self, text, diff):
        super().__init__(text)

        self.diff = diff

        self.clicked.connect(self.emitDiff)

    def emitDiff(self):
        self.diff_emitter.emit(self.diff)

class MainView(QWidget):
    request_nav = QtCore.pyqtSignal()

    def __init__(self):
        super().__init__()

        self.drawWidget()

    def _set_ui(self):
        self.mainLayout = QVBoxLayout(self)

        self.mainFrame = QFrame()
        self.frameLayout = QVBoxLayout()

        self.titleLabel = QLabel("<h1>Guess The Number !<h1/>")
        self.launchButton = QPushButton("Start")

    def _setParents(self):
        self.mainLayout.addWidget(self.mainFrame)
        self.mainFrame.setLayout(self.frameLayout)

        self.frameLayout.addWidget(self.titleLabel)
        self.frameLayout.addWidget(self.launchButton)

    def drawWidget(self):
        self._set_ui()
        self._setParents()
        self._set_signal()

    def _set_signal(self):
        self.launchButton.clicked.connect(lambda: self.request_nav.emit())

class DifficultyView(QWidget):
    def __init__(self):
        super().__init__()

        self.drawWidget()

    def _set_ui(self):
        self.mainLayout = QVBoxLayout(self)
        self.mainFrame = QFrame()

        self.frameLayout = QVBoxLayout()
        self.firstLevelLayout = QHBoxLayout()
        self.secondLevelLayout = QHBoxLayout()

        self.easyButton = PushButton("Easy", "easy")
        self.mediumButton = PushButton("Medium", "medium")
        self.hardButton = PushButton("Hard", "hard")
        self.nimareButton = PushButton("Nightmare", "nightmare")

    def _setParents(self):
        self.mainLayout.addWidget(self.mainFrame)
        self.mainFrame.setLayout(self.frameLayout)

        self.frameLayout.addLayout(self.firstLevelLayout)
        self.frameLayout.addLayout(self.secondLevelLayout)

        self.firstLevelLayout.addWidget(self.easyButton)
        self.firstLevelLayout.addWidget(self.mediumButton)

        self.secondLevelLayout.addWidget(self.hardButton)
        self.secondLevelLayout.addWidget(self.nimareButton)

    def drawWidget(self):
        self._set_ui()
        self._setParents()

class InGameView(QWidget):
    request_update = QtCore.pyqtSignal()
    game_ended = QtCore.pyqtSignal(str)

    def __init__(self):
        super().__init__()

        self.drawWidget()

    def _set_ui(self):
        self.mainLayout = QVBoxLayout(self)
        self.mainFrame = QFrame()
        self.wrapper = QVBoxLayout()
        self.componentsLayout = QVBoxLayout()

        self.statsWrapper = QHBoxLayout()
        self.statsLayout = QVBoxLayout()

        self.validateLayout = QVBoxLayout()

        self.titleLabel = QLabel("<h1>Guess The Number</h1>")
        self.lifesLabel = QLabel("Lifes: <unknown>")
        self.triesLabel = QLabel("Tries: <unknown>")

        self.listWidget = QListWidget()

        self.callbackLabel = QLabel()
        self.entryLineEdit = QLineEdit()
        self.validateButton = QPushButton("Validate")

        self.listWidget.setFixedSize(90, 60)

    def _setParents(self):
        self.mainLayout.addWidget(self.mainFrame)

        self.mainFrame.setLayout(self.wrapper)

        self.wrapper.addWidget(self.titleLabel)
        self.wrapper.setContentsMargins(10, 10, 10, 10)

        self.wrapper.addLayout(self.componentsLayout)
        self.componentsLayout.addLayout(self.statsWrapper)
        self.componentsLayout.addLayout(self.validateLayout)

        self.statsWrapper.addLayout(self.statsLayout)
        self.statsWrapper.addWidget(self.listWidget)

        self.statsLayout.addWidget(self.lifesLabel)
        self.statsLayout.addWidget(self.triesLabel)

        self.validateLayout.addWidget(self.callbackLabel)
        self.validateLayout.addWidget(self.entryLineEdit)
        self.validateLayout.addWidget(self.validateButton)

    def drawWidget(self):
        self._set_ui()
        self._setParents()
        self._set_signal()

    def setData(self, lifes, tries):
        self.lifesLabel.setText(str(f"Lifes: <b>{lifes}<b/>"))
        self.triesLabel.setText(str(f"Tries: <b>{tries}<b/>"))

    def update_Data(self, lifes: int, tries: int):
        self.lifesLabel.setText(str(f"Lifes: <b>{lifes}<b/>"))
        self.triesLabel.setText(str(f"Tries: <b>{tries}<b/>"))

    def update_List(self, input: int):
        self.listWidget.addItem(QListWidgetItem(str(input)))

    def update_Callback(self, callback: str):
        self.callbackLabel.setText(f"Callback: {callback}")
        self.entryLineEdit.clear()

    def _set_signal(self):
        self.validateButton.clicked.connect(lambda: self.request_update.emit())

    def getInput(self): return self.entryLineEdit.text()        

class FinalView(QWidget):
    mode: str = ""

    def __init__(self):
        super().__init__()

        self.drawWidget()
        self.setMode("w")

    def _set_ui(self):
        self.mainLayout = QVBoxLayout(self)
        self.mainFrame = QFrame()
        self.frameLayout = QVBoxLayout()

        self.timeLayout, self.lifesLayout, self.triesLayout, self.f_resultLayout = QHBoxLayout(), QHBoxLayout(), QHBoxLayout(), QHBoxLayout()

        self.statueLabel = QLabel("<h1>Winner<h1/>")   #Winner\Looser

        self.staticTimeLabel = QLabel("Time: ")
        self.timeLabel = QLabel("1:20")

        self.staticTriesLabel = QLabel("Total of tries: ")
        self.triesLabel = QLabel("5") 

        self.staticLifesLabel = QLabel("Lifes left: ")      # If mode Looser: self.staticLifesLabel.hide()
        self.lifesLabel = QLabel("2")    # If mode Looser: self.lifesLabel.hide()

        self.staticCommentLabel = QLabel("Final Results:")
        self.commentLabel = QLabel("In global, good.")

    def _setParents(self):
        self.mainLayout.addWidget(self.mainFrame)
        self.mainFrame.setLayout(self.frameLayout)

        self.frameLayout.addWidget(self.statueLabel, alignment= QtCore.Qt.AlignCenter)
        
        for layout, widgetlist in {self.timeLayout: (self.staticTimeLabel, self.timeLabel), self.lifesLayout: (self.staticLifesLabel, self.lifesLabel), self.triesLayout: (self.staticTriesLabel, self.triesLabel), self.f_resultLayout: (self.staticCommentLabel, self.commentLabel) }.items():
            self.frameLayout.addLayout(layout)
            frame=  QFrame()
            frame.setFrameShape(QFrame.HLine)
            frame.setFrameShadow(QFrame.Sunken)

            self.frameLayout.addWidget(frame)
            for widget in widgetlist:
                layout.addWidget(widget)

    
    def drawWidget(self):
        self._set_ui()
        self._setParents()

    #----------------- Controller Functions -------------------#

    def _performModeChanges(self):
        if self.mode == "l":
            self.statueLabel.setText("<h1>Loser</h1>")
            self.commentLabel.setText("You can do better than this")
        elif self.mode == "w":
            self.statueLabel.setText("<h1>Winner</h1>")
            self.commentLabel.setText("Well done new man")    

    def setMode(self, mode: str):
        self.mode = mode.lower()
        return self._performModeChanges()

    def reset_UI(self):
        if self.staticLifesLabel.isHidden():
            self.staticLifesLabel.show()
            self.lifesLabel.show()

    def setData(self, time: int, lifes: str, tries: str):
        self.timeLabel.setText(f"{time}")
        self.lifesLabel.setText(f"{lifes}")
        self.triesLabel.setText(f"{tries}")


class WidgetSwapper(QStackedWidget):
    def __init__(self, parent= None):
        super().__init__(parent)

        self.createWidgets()
        self.addWidgets()
        self.set_signals()
    
    def createWidgets(self):
        self.mainView = MainView()
        self.diffView = DifficultyView()
        self.inGameView = InGameView()
        self.finalView = FinalView()

    def addWidgets(self):
        for widget in (self.mainView, self.diffView, self.inGameView, self.finalView):
            self.addWidget(widget)


    def set_signals(self):
        self.mainView.launchButton.clicked.connect(lambda: self.moveTo())
        for button in [self.diffView.easyButton, self.diffView.mediumButton, self.diffView.hardButton, self.diffView.nimareButton]:
            button.clicked.connect(lambda: self.moveTo())

        self.inGameView.game_ended.connect(lambda: self.moveTo())


    def moveTo(self, attr: int = 1):
        self.setCurrentIndex(self.currentIndex() + attr)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.widgetSwapper = WidgetSwapper()
        self.setCentralWidget(self.widgetSwapper)