from PyQt5 import QtCore, QtGui, QtWidgets
from WidgetComponents import TextLabelComponent, ScrollAreaComponent, LevelButtonComponent


class MainWindowUI(object):
    def __init__(self, MainWindow):
        MainWindow.setObjectName("Main_widget")
        MainWindow.setWindowTitle("逃出教室")
        MainWindow.setFixedSize(800, 600)
        MainWindow.setStyleSheet("background-color:#E3D5CA;")

        label_word = TextLabelComponent(MainWindow, 12, "#C48888")
        label_word.setGeometry(20, 250, 450, 200)
        label_word.setText("睽違五年的薩‘耳’達王國之淚終於發售了，\n學校旁的電玩商店進貨量一直很少，\n為了搶到首發，\n我不惜翹課也要逃出教室手刀購買，\n於是乎……")  # 待設定

        label_word2 = TextLabelComponent(MainWindow, 10, "#916566")
        label_word2.setGeometry(20, 450, 450, 100)
        label_word2.setText("將遊戲與程式撰寫結合，\n利用程式撰寫操控角色移動抵達終點")  # 待設定

        logo_label = QtWidgets.QLabel(MainWindow)
        logo_label.setGeometry(15, 50, 450, 225)
        logo_label.setStyleSheet("border-image: url(\"{}\");".format("./pic/logo.png"))

        self.mazeinfo = QtWidgets.QTextBrowser(MainWindow)
        self.mazeinfo.setGeometry(475, 300, 250, 100)
        self.mazeinfo.setText("Please select a level")
        self.mazeinfo.setFont(QtGui.QFont("新細明體", 16))
        self.mazeinfo.setStyleSheet("border:none;color:#C48888;background-color:#EDEDE9;")

        self.startButton = QtWidgets.QPushButton(MainWindow)
        self.startButton.setGeometry(600, 425, 125, 50)
        self.startButton.setText("start")
        self.startButton.setFont(QtGui.QFont("新細明體", 10))
        self.startButton.setStyleSheet("background-color:#D5BDAF;color:black;")

        self.level_button_dict = {"level 1": None, "level 2": None, "level 3": None, "level 4": None}
        levelscrollArea = ScrollAreaComponent(MainWindow, self.level_button_dict, LevelButtonComponent, self.mazeinfo)
        levelscrollArea.setGeometry(475, 75, 250, 200)
        levelscrollArea.setStyleSheet("background-color:#d6ccc2;color:black;")
