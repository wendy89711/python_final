from PyQt5 import QtWidgets, QtCore, QtGui
import json

class TextLabelComponent(QtWidgets.QLabel):
    def __init__(self, parent, font_size, color):
        super().__init__(parent)
        self.setAlignment(QtCore.Qt.AlignCenter)
        self.setWordWrap(True)
        self.setFont(QtGui.QFont("新細明體", font_size, QtGui.QFont.Bold))
        self.setStyleSheet("color:{};".format(color))


class ScrollAreaComponent(QtWidgets.QScrollArea):
    def __init__(self, parent, button_dict, button_component, component_param):
        super().__init__(parent)
        vbox = QtWidgets.QVBoxLayout()
        self.list_widget = QtWidgets.QWidget()
        self.list_widget.setLayout(vbox)
        self.setWidgetResizable(True)
        self.setVerticalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOn)
        self.setWidget(self.list_widget)

        for text in button_dict.keys():
            button = button_component(component_param, text)
            button_dict[text] = button
            vbox.addWidget(button)


class LevelButtonComponent(QtWidgets.QPushButton):
    def __init__(self, info_label, text=""):
        super().__init__()
        self.info_label = info_label
        self.setText(text)
        self.setAutoExclusive(True)
        self.setCheckable(True)
        self.setStyleSheet('''
        QPushButton {
            background-color: #EDEDE9;
            border: 1px solid #D5BDAF;
            padding: 10px;
            border-radius: 5px;
        }
        QPushButton:pressed, QPushButton:checked {
            background-color: #D5BDAF;
            border: 1px solid #F5EBE0;
        }
        ''')
        self.clicked.connect(self.levelButtonClick)

    def levelButtonClick(self):
        print("{} clicked".format(self.text()))
        try:
            if(int(self.text().split(" ")[1]) <= 3):
                self.info_label.setText("{} info".format(self.text()))
            else:
                self.info_label.setText("level not exit")
        except:
            pass


class HintButtonComponent(QtWidgets.QPushButton):
    def __init__(self, widget, text=""):
        super().__init__()
        self.hint_label = HintLabelComponent(widget, "hint{}".format(text))
        self.setText(text)
        self.setMouseTracking(True)
        self.mouseMoveEvent = self.mouse_move
        self.leaveEvent = self.mouse_leave

    def mouse_move(self, event):
        self.hint_label.show()

    def mouse_leave(self, event):
        self.hint_label.hide()


class HintLabelComponent(QtWidgets.QLabel):
    def __init__(self, parent, filename=""):
        super().__init__(parent)
        self.setGeometry(300, 50, 360, 420)
        self.hide()
        self.setFont(QtGui.QFont("新細明體", 20))
        self.setStyleSheet("border: 1px solid #b07d62;background-image:url(./pic/hint-background.png);")

        gif_widget = QtWidgets.QLabel()
        gif_widget.setAlignment(QtCore.Qt.AlignCenter)
        gif_widget.setStyleSheet("border:none;")
        text_widget = QtWidgets.QLabel()
        text_widget.setAlignment(QtCore.Qt.AlignCenter)
        text_widget.setFont(QtGui.QFont("新細明體", 16))
        text_widget.setStyleSheet("border:none;")
        try:
            jsonFile = open('./hint file/{}.json'.format(filename))
            JSON = json.loads(jsonFile.read())
            gif = QtGui.QMovie(JSON['gif_path'])
            # gif.setScaledSize(QtCore.QSize(200, 200))
            gif.setScaledSize(QtCore.QSize(300, 225))
            gif.start()
            text_widget.setText(JSON['hint_text'])
            text_widget.setStyleSheet("background:transparent;border:none")
            jsonFile.close()
        except:
            gif = None

        gif_widget.setMovie(gif)
        gif_widget.setStyleSheet("background:transparent;border:none")
        layout = QtWidgets.QVBoxLayout()
        layout.addWidget(gif_widget,1)
        layout.addWidget(text_widget,5)
        self.setLayout(layout)


class MessageBoxComponent(QtWidgets.QMessageBox):
    def __init__(self, parent,text):
        super().__init__(parent)
        grid_layout = self.layout()
        qt_msgbox_label = self.findChild(QtWidgets.QLabel, "qt_msgbox_label")
        qt_msgbox_label.setAlignment(QtCore.Qt.AlignCenter)

        qt_msgbox_buttonbox = self.findChild(QtWidgets.QDialogButtonBox, "qt_msgbox_buttonbox")
        grid_layout.removeWidget(qt_msgbox_buttonbox)

        grid_layout.addWidget(qt_msgbox_label, 0, 0, alignment=QtCore.Qt.AlignCenter)
        grid_layout.addWidget(qt_msgbox_buttonbox, 1, 0, alignment=QtCore.Qt.AlignCenter)
        self.setText(text)
        self.setStyleSheet('''
            QMessageBox {min-width: 300px;background-color:#E3D5CA} 
            QMessageBox QLabel{font-size:20px;background-color:#E3D5CA;color:#916566;font-weight:bold} 
            QMessageBox QPushButton{ width:250px; font-size: 18px; background-color:#D5BDAF;color:#ffffff}
            ''')  