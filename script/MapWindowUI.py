from PyQt5 import QtCore, QtGui, QtWidgets
from WidgetComponents import ScrollAreaComponent, HintButtonComponent
import sys
from ScriptParser.ScriptParser import ScriptParser


class MapWindowUI(object):
    def __init__(self, MapWindow):
        self.command_dict = {
            'goleft': "Left",
            'goup': "Up",
            'goright': "Right",
            'godown': "Down"
        }
        QtGui.QFontDatabase.addApplicationFont("./font/crayon_font.ttf")

        MapWindow.setObjectName("MAP_widget")
        MapWindow.setWindowTitle("MAP")
        MapWindow.setFixedSize(1000, 625)
        
        # print("data=",MapWindow.map_data)

        sidewidget = QtWidgets.QWidget(MapWindow)
        sidewidget.setGeometry(550, 0, 450, 625)
        sidewidget.setStyleSheet("background-color:#E3D5CA")

        self.edit_wedget = QtWidgets.QTextEdit(sidewidget)
        self.edit_wedget.setGeometry(75, 40, 300, 400)
        self.edit_wedget.setFont(QtGui.QFont("Nagurigaki Crayon", 20))
        self.edit_wedget.setWordWrapMode(False)
        self.edit_wedget.setStyleSheet('''
                    QTextEdit {
                        border:10px solid #736f72;
                        border-radius:7px;
                        background-color:#a4c3b2;
                    }
                    QTextEdit:focus {
                        text-decoration: none;
                        color:#ffffff;
                        border:10px solid #604D53;
                        border-radius:7px;
                        background-color:#458B74;
                    }''')


        hintwidget = QtWidgets.QWidget(sidewidget)
        hintwidget.setGeometry(30, 475, 200, 110)
        hintwidget.setStyleSheet("border:5px solid #604D53;border-radius:5px;background-color:#458B74;")

        hint_label = QtWidgets.QLabel(hintwidget)
        hint_label.setGeometry(25, 0, 150, 25)
        hint_label.setText("Hint:")
        hint_label.setAlignment(QtCore.Qt.AlignCenter)
        hint_label.setFont(QtGui.QFont("Nagurigaki Crayon", 12))
        hint_label.setStyleSheet("border:none;color:#ffffff;background-color:#458B74;")

        self.hint_button_dict = {'goleft': None, 'goup': None, 'goright': None, 'godown': None}
        scrollArea = ScrollAreaComponent(hintwidget, self.hint_button_dict, HintButtonComponent, MapWindow)
        scrollArea.setGeometry(5, 25, 190, 80)
        scrollArea.setStyleSheet("border:1px solid #ffffff;border-radius:3px;color:#ffffff;background-color:#458B74;")
        scrollArea.list_widget.setStyleSheet("border:1px solid #ffffff;border-radius:3px;color:#ffffff;background-color:#458B74;")

        self.testbutton = QtWidgets.QPushButton(sidewidget)
        self.testbutton.setGeometry(255, 480, 100, 50)
        self.testbutton.setText("start\ntesting")
        self.testbutton.setFont(QtGui.QFont("Nagurigaki Crayon", 14))
        self.testbutton.setStyleSheet("color:#ffffff;background-color:#D5BDAF;")
        # self.testbutton.clicked.connect(self.testpush)

    def testpush(self):
        print(self.edit_wedget.toPlainText())

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    MapWindow = QtWidgets.QMainWindow()
    ui = MapWindowUI(MapWindow)
    MapWindow.show()
    sys.exit(app.exec_())
