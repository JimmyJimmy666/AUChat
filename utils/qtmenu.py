from PySide6.QtCore import *
from PySide6.QtWidgets import *
from PySide6.QtGui import *

class Menu(QWidget):
    def __init__(self, parent=None, padding=7, size=[60, 20]):
        super().__init__(parent)

        self.setWindowFlags(Qt.Popup | Qt.NoDropShadowWindowHint)
        self.setAttribute(Qt.WA_StyledBackground)

        self.buttons: list[QPushButton] = []
        self.size = size
        self.padding = padding

        self.resize(self.size[0] + padding * 2, self.size[1] * len(self.buttons) + padding * (2 + len(self.buttons) - 1))

        y = padding
        for i in range(len(self.buttons)):
            self.buttons[i].setGeometry(padding, y, self.size[0], self.size[1])
            y += self.size[1] + padding

    def addButton(self, button):
        self.buttons.append(button)

        self.resize(self.size[0] + self.padding * 2, self.size[1] * len(self.buttons) + self.padding * (2 + len(self.buttons) - 1))

        y = self.padding
        for i in range(len(self.buttons)):
            self.buttons[i].setGeometry(self.padding, y, self.size[0], self.size[1])
            y += self.size[1] + self.padding

    def move(self, x, y):
        if self.parent() and hasattr(self.parent(), "mapToGlobal"):
            globalPos = self.parent().mapToGlobal(QPoint(x, y))
        else:
            globalPos = QPoint(x, y)
        
        super().move(globalPos)

class MenuButton(QPushButton):
    def __init__(self, parent=None, text="", event=None, padding=4):
        super().__init__(parent)
        self.setText(text)
        if event is not None: self.clicked.connect(event)
        self.padding = padding

    def setMenu(self, menu):
        def selfMenu():
            menu.move(self.x(), self.y() + self.height() + self.padding)
            if not menu.isVisible(): menu.show()

        self.clicked.connect(selfMenu)
