import utils

from PySide6.QtCore import *
from PySide6.QtWidgets import *
from PySide6.QtGui import *

fileparentpackPath = utils.fmanage.parent(__file__)

basepackPath = f"{utils.fmanage.get()}\\AUChat"
assetspackPath = f"{fileparentpackPath}\\assets"
datapackPath = f"{fileparentpackPath}\\data"
envpackPath = f"{datapackPath}\\env"

databasePath = f"{basepackPath}\\database.db"
configPath = f"{basepackPath}\\config.cfg"

utils.env.loadEnviron(envpackPath)

utils.notfcreate.NotFCreate.dir(basepackPath)
utils.notfcreate.NotFCreate.file(databasePath)
utils.notfcreate.NotFCreate.file(configPath, {"token": utils.env.getEnvironValue("ai", "token"), "assistant": utils.env.getEnvironValue("ai", "assistant"), "language": "简体中文"})

data = utils.fmanage.readfile(databasePath)
cfg = utils.fmanage.readjson(configPath)

class AUChat(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.framelessWindowHint = Qt.FramelessWindowHint | Qt.Window
        self.windowStayOnTopHint = Qt.WindowStaysOnTopHint | Qt.WindowSystemMenuHint | Qt.WindowMinimizeButtonHint
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setWindowFlags(self.framelessWindowHint | self.windowStayOnTopHint)
        self.setFixedSize(
            QApplication.primaryScreen().size().width() * 0.275,
            QApplication.primaryScreen().size().height() * 0.85
        )
        self.move(
            QApplication.primaryScreen().size().width() * 0.725,
            0
        )

        self.animations = []
        self.up = False

        self.languages = utils.language.splitLanguageFile(datapackPath)

        self.timer = QTimer()
        self.timer.timeout.connect(self.catchUP)
        self.timer.start(1)

        self.initMinimizeButton()
        self.initCloseButton()
        self.initIcon2Title()
        self.initQuestionsAndAnswer()

    def catchUP(self) -> None:
        mousePosition = QCursor.pos()
        if mousePosition.y() == 0 and mousePosition.x() >= self.x() and self.up:
            self.up = False
            
            self.animations.append(utils.qtanimation.smoothMovement(self, self.x(), self.y() + self.height(), utils.qtanimation.Animation.SlowFastSlow, 600, utils.null.null))

    def initCloseButton(self) -> None:
        self.closeButton = QPushButton("✕", self)
        self.closeButton.setFont(QFont("Arial", 12))
        self.closeButton.setObjectName("closeButton")
        self.closeButton.setFixedSize(
            self.width() * 0.13,
            self.height() * 0.06
        )
        self.closeButton.move(
            self.width() * 0.87,
            1
        )
        self.closeButton.setStyleSheet("""
            #closeButton {
                background-color: rgb(22, 25, 29);
                border: none;
                border-top-right-radius: 10px;
                color: white;
            }
            
            #closeButton:hover {
                background-color: rgb(53, 56, 59);
            }
                                          
            #closeButton:pressed {
                background-color: rgb(82, 85, 87);
            }
        """)
        self.closeButton.clicked.connect(self.close)

    def initMinimizeButton(self) -> None:
        def minimized() -> None:
            def upSetTrue() -> None:
                self.up = True
            self.animations.append(utils.qtanimation.smoothMovement(self, self.x(), self.y() - self.height(), utils.qtanimation.Animation.SlowFastSlow, 600, upSetTrue))

        self.minimizeButton = QPushButton("─", self)
        self.minimizeButton.setFont(QFont("Arial", 12))
        self.minimizeButton.setObjectName("minimizeButton")
        self.minimizeButton.setFixedSize(
            self.width() * 0.13,
            self.height() * 0.06
        )
        self.minimizeButton.move(
            self.width() * 0.74,
            1
        )
        self.minimizeButton.setStyleSheet("""
            #minimizeButton {
                background-color: rgb(22, 25, 29);
                border: none;
                color: white;
            }
            
            #minimizeButton:hover {
                background-color: rgb(53, 56, 59);
            }
                                          
            #minimizeButton:pressed {
                background-color: rgb(82, 85, 87);
            }
        """)
        self.minimizeButton.clicked.connect(minimized)

    def initToolbar(self) -> None:
        class Toolbar(QWidget):
            def __init__(self, topButtonWidth, topButtonHeight, main) -> None:
                super().__init__()
                self.framelessWindowHint = Qt.FramelessWindowHint | Qt.Window
                self.windowStayOnTopHint = Qt.WindowStaysOnTopHint | Qt.WindowSystemMenuHint | Qt.WindowMinimizeButtonHint
                self.setAttribute(Qt.WA_TranslucentBackground)
                self.setWindowFlags(self.framelessWindowHint | self.windowStayOnTopHint)
                self.setFixedSize(
                    QApplication.primaryScreen().size().width() * 0.3,
                    QApplication.primaryScreen().size().height() * 0.4
                )

                self.animations = []
                self.topButtonWidth = topButtonWidth
                self.topButtonHeight = topButtonHeight
                self.mover = False
                self.main: QWidget = main

                self.move(self.main.x() - self.width() - 12, 0)

                self.initCloseButton()
                self.initMoveButton()
                self.initIcon2Title()
                self.initCleandatabaseButton()
                self.initDatabaseLabel()
                self.initLanguageMenu()
                self.initLanguageButton()
                self.initLanguageLabel()

            def initCloseButton(self) -> None:
                self.closeButton = QPushButton("✕", self)
                self.closeButton.setFont(QFont("Arial", 12))
                self.closeButton.setObjectName("closeButton")
                self.closeButton.setFixedSize(self.topButtonWidth, self.topButtonHeight)
                self.closeButton.move(
                    self.width() * 0.881,
                    1
                )
                self.closeButton.setStyleSheet("""
                    #closeButton {
                        background-color: rgb(22, 25, 29);
                        border: none;
                        border-top-right-radius: 10px;
                        color: white;
                    }
                    
                    #closeButton:hover {
                        background-color: rgb(53, 56, 59);
                    }
                                                
                    #closeButton:pressed {
                        background-color: rgb(82, 85, 87);
                    }
                """)
                self.closeButton.clicked.connect(self.hide)

            def initMoveButton(self) -> None:
                def move() -> None:
                    if self.x() != self.main.x() - self.width() - 12 or self.y() != 0:
                        self.animations.append(utils.qtanimation.smoothMovement(self, self.main.x() - self.width() - 12, 0, utils.qtanimation.Animation.SlowFastSlow, 600, utils.null.null))

                self.moveButton = QPushButton("─", self)
                self.moveButton.setFont(QFont("Arial", 12))
                self.moveButton.setObjectName("moveButton")
                self.moveButton.setFixedSize(self.topButtonWidth, self.topButtonHeight)
                self.moveButton.move(
                    self.width() * 0.761,
                    1
                )
                self.moveButton.setStyleSheet("""
                    #moveButton {
                        background-color: rgb(22, 25, 29);
                        border: none;
                        color: white;
                    }
                    
                    #moveButton:hover {
                        background-color: rgb(53, 56, 59);
                    }
                                                
                    #moveButton:pressed {
                        background-color: rgb(82, 85, 87);
                    }
                """)
                self.moveButton.clicked.connect(move)

            def initDatabaseLabel(self) -> None:
                self.databaseLabel = QLabel(self.getLanguage("toolbar.databaselabel"), self)
                self.databaseLabel.setFixedSize(
                    self.width() - self.cleanDatabase.width()*2.75,
                    self.cleanDatabase.height()
                )
                self.databaseLabel.move(
                    10,
                    self.icon.height() + 2
                )
                self.databaseLabel.setFont(QFont("Microsoft YaHei", 10))
                self.databaseLabel.setStyleSheet("color: white;")

            def initLanguageLabel(self) -> None:
                self.languageLabel = QLabel(self.getLanguage("toolbar.languagelabel"), self)
                self.languageLabel.setFixedSize(
                    self.width() - self.cleanDatabase.width()*2.75,
                    self.languageLabel.height()
                )
                self.languageLabel.move(
                    10,
                    self.icon.height()*2 + 2*2
                )
                self.languageLabel.setFont(QFont("Microsoft YaHei", 10))
                self.languageLabel.setStyleSheet("color: white;")

            def initLanguageMenu(self) -> None:
                def resetLanguage() -> None:
                    utils.fmanage.writejson(configPath, cfg)


                    self.main.setWindowTitle(self.getLanguage("main.title"))
                    self.setWindowTitle(self.getLanguage("main.title"))

                    self.title.setText(self.getLanguage("toolbar.title"))
                    self.main.title.setText(self.getLanguage("mainwindow.title"))

                    self.languageLabel.setText(self.getLanguage("toolbar.languagelabel"))
                    self.databaseLabel.setText(self.getLanguage("toolbar.databaselabel"))
                    self.cleanDatabase.setText(self.getLanguage("toolbar.cleandatabasebutton"))

                def toLanguage(button: QPushButton) -> None:
                    language = button.text()

                    self.languageButton.setText(language)
                    cfg["language"] = language
                    
                    resetLanguage()

                self.languageMenu = utils.qtmenu.Menu(self, 8, [
                    self.width()*0.325,
                    self.height()*0.1
                ])
                self.languageMenu.setObjectName("languageMenu")
                self.languageMenu.setStyleSheet("""
                    #languageMenu {
                        background-color: rgb(23, 25, 28);
                        border: 1px solid rgb(53, 56, 59);
                        border-radius: 8px;
                        color: white;
                    }
                    
                    QPushButton {
                        background-color: rgb(31, 33, 36);
                        border: 1px solid rgb(53, 56, 59);
                        border-radius: 8px;
                        color: white;
                    }
                    
                    QPushButton:hover {
                        background-color: rgb(50, 52, 57);
                        border: 1px solid rgb(63, 66, 69);
                    }
                                                 
                    QPushButton:pressed {
                        background-color: rgb(36, 38, 42);
                        border: 1px solid rgb(50, 53, 56);
                    }
                """)

                for name in reversed(self.main.languages.keys()):
                    self.languageButton = QPushButton(name, self.languageMenu)
                    self.languageButton.clicked.connect(lambda checked, buttonSelf = self.languageButton:toLanguage(buttonSelf))

                    self.languageMenu.addButton(self.languageButton)

            def initLanguageButton(self) -> None:
                self.languageButton = utils.qtmenu.MenuButton(self, cfg["language"])
                self.languageButton.setFixedSize(
                    self.width() * 0.3,
                    self.height() * 0.1
                )
                self.languageButton.move(
                    100,
                    self.icon.height()*2 + 4
                )
                self.languageButton.setObjectName("languageButton")
                self.languageButton.setStyleSheet("""
                    #languageButton {
                        background-color: rgb(31, 33, 36);
                        border: 1px solid rgb(53, 56, 59);
                        border-radius: 8px;
                        color: white;
                    }
                    
                    #languageButton:hover {
                        background-color: rgb(50, 52, 57);
                        border: 1px solid rgb(63, 66, 69);
                    }
                                                 
                    #languageButton:pressed {
                        background-color: rgb(36, 38, 42);
                        border: 1px solid rgb(50, 53, 56);
                    }
                """)
                self.languageButton.setMenu(self.languageMenu)


            def initCleandatabaseButton(self) -> None:
                def cleanDB() -> None:
                    with open(databasePath, "w", encoding="UTF-8") as db:
                        db.write("")
                        data = ""
                        self.main.ask.setPlainText("")
                        self.main.questionsAndAnswer.setMarkdown(data)

                self.cleanDatabase = QPushButton(self.getLanguage("toolbar.cleandatabasebutton"), self)
                self.cleanDatabase.setFixedSize(
                    self.width() * 0.3,
                    self.height() * 0.1
                )
                self.cleanDatabase.move(
                    100,
                    self.icon.height() + 2
                )
                self.cleanDatabase.setObjectName("cleanDatabase")
                self.cleanDatabase.setStyleSheet("""
                    #cleanDatabase {
                        background-color: rgb(31, 33, 36);
                        border: 1px solid rgb(53, 56, 59);
                        border-radius: 8px;
                        color: white;
                    }
                    
                    #cleanDatabase:hover {
                        background-color: rgb(50, 52, 57);
                        border: 1px solid rgb(63, 66, 69);
                    }
                                                 
                    #cleanDatabase:pressed {
                        background-color: rgb(36, 38, 42);
                        border: 1px solid rgb(50, 53, 56);
                    }
                """)
                self.cleanDatabase.clicked.connect(cleanDB)
                self.cleanDatabase.setFont(QFont("Microsoft YaHei", 10))

            def getLanguage(self, data) -> str:
                return self.main.languages[cfg["language"]][data]




            def initIcon2Title(self) -> None:
                self.iconPixmap = QPixmap(f"{assetspackPath}\\icons\\au.png")

                self.setWindowIcon(self.iconPixmap)
                self.setWindowTitle(self.getLanguage("main.title"))

                self.icon = QLabel(self)
                self.icon.setFixedSize(self.topButtonHeight, self.topButtonHeight)
                self.icon.move(3, 3)
                self.icon.setScaledContents(True)
                self.icon.setPixmap(self.iconPixmap)

                self.title = QLabel(self.getLanguage("toolbar.title"), self)
                self.title.setFixedSize(self.width() - self.closeButton.width()*2 - self.icon.width() - 3, self.icon.height())
                self.title.move(self.icon.width() + self.icon.x()*2, self.icon.y())
                self.title.setFont(QFont("Microsoft YaHei", 10))
                self.title.setStyleSheet("color: white;")


            def mousePressEvent(self, event) -> bool:
                if event.button() == Qt.LeftButton:
                    if event.position().toPoint().y() < self.topButtonHeight:
                        self.drag_start_position = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
                        self.mover = True
                        event.accept()
                    else:
                        super().mousePressEvent(event)

            def mouseReleaseEvent(self, event) -> bool:
                if event.button() == Qt.LeftButton:
                    if event.position().toPoint().y() < self.topButtonHeight:
                        self.drag_start_position = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
                        self.mover = False
                        event.accept()
                    else:
                        super().mousePressEvent(event)

            def mouseMoveEvent(self, event) -> bool:
                if hasattr(self, "drag_start_position") and event.buttons() == Qt.LeftButton:
                    if self.mover:
                        self.move(event.globalPosition().toPoint() - self.drag_start_position)
                        event.accept()
                else:
                    super().mouseMoveEvent(event)

            def paintEvent(self, event) -> bool:
                painter = QPainter(self)
                painter.setRenderHint(QPainter.Antialiasing)
                
                borderWidth = 1
                rect = QRectF(borderWidth / 2, borderWidth / 2, 
                    self.width() - borderWidth, 
                    self.height() - borderWidth
                )
                
                painter.setBrush(QColor(22, 25, 29))
                pen = QPen(QColor(59, 64, 72))
                pen.setWidth(borderWidth)
                painter.setPen(pen)
                
                painter.drawRoundedRect(rect, 10, 10)

                return super().paintEvent(event)

        self.toolbar = Toolbar(self.minimizeButton.width(), self.minimizeButton.height(), self)
        self.toolbar.hide()

    def initIcon2Title(self) -> None:
        self.initToolbar()

        self.iconPixmap = QPixmap(f"{assetspackPath}\\icons\\au.png")
        self.iconIcon = QIcon(f"{assetspackPath}\\icons\\au.png")

        self.setWindowIcon(self.iconPixmap)
        self.setWindowTitle(self.getLanguage("main.title"))

        def showToolbar() -> None:
            if self.toolbar.isHidden():
                self.toolbar.show()
            else:
                self.toolbar.hide()

        self.icon = QPushButton(self)
        self.icon.setFixedSize(self.minimizeButton.height(), self.minimizeButton.height())
        self.icon.move(3, 3)
        self.icon.setIcon(self.iconIcon)
        self.icon.setIconSize(QSize(self.minimizeButton.height(), self.minimizeButton.height()))
        self.icon.setObjectName("icon")
        self.icon.setStyleSheet("""
            #icon {
                background-color: rgb(22, 25, 29);
                border: none;
                border-radius: 10px;
            }
            
            #icon:hover {
                background-color: rgb(53, 56, 59);
            }
                                          
            #icon:pressed {
                background-color: rgb(82, 85, 87);
            }
        """)
        self.icon.clicked.connect(showToolbar)

        self.title = QLabel(self.getLanguage("mainwindow.title"), self)
        self.title.setFixedSize(self.width() - self.closeButton.width()*2 - self.icon.width() - 3, self.icon.height())
        self.title.move(self.icon.width() + self.icon.x()*2, self.icon.y())
        self.title.setFont(QFont("Microsoft YaHei", 10))
        self.title.setStyleSheet("color: white;")

    def getLanguage(self, data) -> str:
        return self.languages[cfg["language"]][data]

    def initQuestionsAndAnswer(self) -> None:
        self.AUChatRegularFont = self.loadFont(f"{assetspackPath}\\fonts\\AUChat-Regular.ttf")
        self.Q2AFont = QFont("Arial", 10)
        self.Q2AFont.setFamilies([self.AUChatRegularFont, "Microsoft YaHei", "monospace"])

        self.questionsAndAnswer = QTextEdit(self)
        self.questionsAndAnswer.move(self.icon.x()*4, self.icon.height() + self.icon.y())
        self.questionsAndAnswer.setFixedSize(self.width() - self.icon.x()*8, self.height() - self.minimizeButton.height() - self.icon.y()*2 - self.height()*0.20 - self.icon.y()*5)
        self.questionsAndAnswer.setObjectName("questionsAndAnswer")
        self.questionsAndAnswer.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.questionsAndAnswer.setStyleSheet("""
            #questionsAndAnswer {
                background-color: rgb(31, 33, 36);
                border: 1px solid rgb(53, 56, 59);
                border-radius: 8px;
                color: white;
            }
                                              
            QScrollBar:vertical {
                background-color: rgb(31, 33, 36);
                width: 12px;
                margin: 10px 0;
                padding-right: 2px;
            }
            QScrollBar::handle:vertical {
                background-color: #3E3E3E;
                min-height: 35px;
                width: 12px;
                border-radius: 3px;
            }
            QScrollBar::handle:vertical:hover {
                background-color: #4A4A4A;
            }
            QScrollBar::handle:vertical:pressed {
                background-color: #5A5A5A;
            }
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
                background: transparent;
            }
            QScrollBar::sub-line:vertical, QScrollBar::add-line:vertical {
                height: 0px;
                width: 0px;
            }
                           
            QScrollBar:horizontal {
                background-color: rgb(31, 33, 36);
                height: 12px; 
                margin: 0 10px;
                padding-bottom: 2px;
            }
            QScrollBar::handle:horizontal {
                background-color: #3E3E3E;
                min-width: 35px;
                height: 12px;
                border-radius: 3px;
            }
            QScrollBar::handle:horizontal:hover {
                background-color: #4A4A4A;
            }
            QScrollBar::handle:horizontal:pressed {
                background-color: #5A5A5A;
            }
            QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {
                background: transparent;
            }
            QScrollBar::sub-line:horizontal, QScrollBar::add-line:horizontal {
                width: 0px;
                height: 0px;
            } 
        """)
        self.questionsAndAnswer.setContextMenuPolicy(Qt.NoContextMenu)
        self.questionsAndAnswer.setReadOnly(True)
        self.questionsAndAnswer.setFont(self.Q2AFont)
        self.questionsAndAnswer.setMarkdown(
            data.replace("Me(User): ", "You(User): ")
                .replace("You(AI): ", "AU: ")
        )

        self.ask = QPlainTextEdit(self)
        self.ask.move(self.icon.x()*4, self.questionsAndAnswer.height() + self.minimizeButton.height() + self.icon.y()*5)
        self.ask.setFixedSize(self.width() - self.icon.x()*8, self.height()*0.2 - self.icon.x()*2)
        self.ask.setObjectName("ask")
        self.ask.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.ask.setStyleSheet("""
            #ask {
                background-color: rgb(31, 33, 36);
                border: 1px solid rgb(53, 56, 59);
                border-radius: 8px;
                color: white;
            }
                               
            QScrollBar:vertical {
                background-color: rgb(31, 33, 36);
                width: 12px;
                margin: 10px 0;
                padding-right: 2px;
            }
            QScrollBar::handle:vertical {
                background-color: #3E3E3E;
                min-height: 35px;
                width: 12px;
                border-radius: 3px;
            }
            QScrollBar::handle:vertical:hover {
                background-color: #4A4A4A;
            }
            QScrollBar::handle:vertical:pressed {
                background-color: #5A5A5A;
            }
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
                background: transparent;
            }
            QScrollBar::sub-line:vertical, QScrollBar::add-line:vertical {
                height: 0px;
                width: 0px;
            }
                           
            QScrollBar:horizontal {
                background-color: rgb(31, 33, 36);
                height: 12px; 
                margin: 0 10px;
                padding-bottom: 2px;
            }
            QScrollBar::handle:horizontal {
                background-color: #3E3E3E;
                min-width: 35px;
                height: 12px;
                border-radius: 3px;
            }
            QScrollBar::handle:horizontal:hover {
                background-color: #4A4A4A;
            }
            QScrollBar::handle:horizontal:pressed {
                background-color: #5A5A5A;
            }
            QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {
                background: transparent;
            }
            QScrollBar::sub-line:horizontal, QScrollBar::add-line:horizontal {
                width: 0px;
                height: 0px;
            } 
        """)
        self.ask.setContextMenuPolicy(Qt.NoContextMenu)
        self.ask.setFont(self.Q2AFont)
        self.ask.installEventFilter(self)

    def eventFilter(self, watched, event) -> bool:
        global data
        if watched == self.ask and event.type() == QEvent.Type.KeyPress:
            keyEvent = QKeyEvent(event)
            if keyEvent.key() == Qt.Key.Key_Return or keyEvent.key() == Qt.Key.Key_Enter:
                if event.modifiers() == Qt.KeyboardModifier.ShiftModifier:
                    return super().eventFilter(watched, event)
                else:
                    class AIWorker(QThread):
                        def __init__(self, parent, question):
                            super().__init__(parent)
                            self.question = question
                            self.response = None
                        
                        def run(self):
                            self.response = utils.aiapi.callYuanqiAI(
                                f"{data}\nMe(User) Question: {self.question}", 
                                cfg["token"],
                                cfg["assistant"]
                            )
                    
                    worker = AIWorker(self, self.ask.toPlainText())
                    worker.finished.connect(lambda: self.updateAUResponse(worker.question, worker.response))
                    worker.start()
                    
                    self.ask.setPlainText("")

                    return True
            
        return super().eventFilter(watched, event)


    def closeEvent(self, event) -> bool:
        self.toolbar.close()
        return super().closeEvent(event)

    def updateAUResponse(self, question, response) -> None:
        global data
        data += f"\nMe(User): {question}  "
        data += f"\nYou(AI): {response}  "
        
        with open(databasePath, "a", encoding="UTF-8") as db:
            db.write(f"\nMe(User): {question}  ")
            db.write(f"\nYou(AI): {response}  ")
        
        self.questionsAndAnswer.setMarkdown(
            data.replace("Me(User): ", "You(User): ")
                .replace("You(AI): ", "AU: ")
        )

    def loadFont(self, path) -> str:
        id = QFontDatabase.addApplicationFont(path)
        return QFontDatabase.applicationFontFamilies(id)[0]

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        borderWidth = 1
        rect = QRectF(borderWidth / 2, borderWidth / 2, 
            self.width() - borderWidth, 
            self.height() - borderWidth
        )
        
        painter.setBrush(QColor(22, 25, 29))
        pen = QPen(QColor(59, 64, 72))
        pen.setWidth(borderWidth)
        painter.setPen(pen)
        
        painter.drawRoundedRect(rect, 10, 10)

        return super().paintEvent(event)


if __name__ == "__main__":
    application = QApplication(utils.system.args)
    AUChatRun = AUChat()
    AUChatRun.show()
    application.exec()