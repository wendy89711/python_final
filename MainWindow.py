# connect main function and main UI
# 關於連結程式與UI的部分

from PyQt5 import QtWidgets, QtGui, QtCore
from MainWindowUI import MainWindowUI
import sys
from MapWindow import MapWindow


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = MainWindowUI(self)
        self.ui.startButton.clicked.connect(self.map_window_open)

    def check_if_select(self):
        for text, button in self.ui.level_button_dict.items():
            if button.isChecked():
                return text.split(" ")[1]

    def map_window_open(self):
        stage = self.check_if_select()
        try:
            if(int(stage) <= 3):
                self.ui.mazeinfo.setText("playing level {}".format(stage))
                self.mapwindow = MapWindow(int(stage))
                self.mapwindow.show()
            else:
                self.ui.mazeinfo.setText("level not exit")
        except:
            pass


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
