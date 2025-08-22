# test to show the map by pyqt

from PyQt5 import QtWidgets
from PyQt5.QtGui import *
from PyQt5.QtCore import *
import sys
from Maze_make import Maze_make
#https://steam.oxxostudio.tw/category/python/pyqt5/display-image.html

app = QtWidgets.QApplication(sys.argv)
MainWindow = QtWidgets.QMainWindow()
MainWindow.setObjectName("MainWindow")
MainWindow.setWindowTitle("map show test")
MainWindow.resize(1500, 1000)

img_wall = QImage("./pic/牆壁.png")                 
img_player = QImage("./pic/player.png") 
img_table_chair = QImage("./pic/桌椅.png")   
img_table = QImage("./pic/桌子.png") 
img_chair = QImage("./pic/椅子.png") 
img_end = QImage("./pic/end.png") 
img_start = QImage("./pic/start.png") 
img_blackboard = QImage("./pic/黑板.png")  
img_blackboard_left = QImage("./pic/黑板左側.png") 
img_blackboard_right = QImage("./pic/黑板右側.png") 
img_teachertable = QImage("./pic/講桌.png")  
img_teachertable_left = QImage("./pic/講桌左側.png") 
img_teachertable_right = QImage("./pic/講桌右側.png")    
map_data = Maze_make(12,10,3).maze_type()

        # self.MainWindow.paintEvent = self.draw()


def draw(self):
    qpainter = QPainter()
    qpainter.begin(MainWindow)
    
    for i in range(len(map_data)):
        for j in range(len(map_data[i])):
            if(map_data[i][j]==100):
                qpainter.drawImage(QRect(j*50, i*50, 50, 50), img_wall)
            elif map_data[i][j] == 99 or map_data[i][j] == 96:
                qpainter.drawImage(QRect(j*50, i*50, 50, 50), img_table)
            elif map_data[i][j] == 98:
                qpainter.drawImage(QRect(j*50, i*50, 50, 50), img_table_chair)
            elif map_data[i][j] == 97 :
                qpainter.drawImage(QRect(j*50, i*50, 50, 50), img_chair)
            elif map_data[i][j] == 96:
                qpainter.drawImage(QRect(j*50, i*50, 50, 50), img_table_chair)#
            elif map_data[i][j] == 95:
                qpainter.drawImage(QRect(j*50, i*50, 50, 50), img_chair)#

            elif map_data[i][j] == 92:
                qpainter.drawImage(QRect(j*50, i*50, 50, 50), img_blackboard_left)
            elif map_data[i][j] == 91:
                qpainter.drawImage(QRect(j*50, i*50, 50, 50), img_blackboard_right)
            elif map_data[i][j] == 90:
                qpainter.drawImage(QRect(j*50, i*50, 50, 50), img_blackboard)
            elif map_data[i][j] == 89:
                qpainter.drawImage(QRect(j*50, i*50, 50, 50), img_teachertable)
            elif map_data[i][j] == 88:
                qpainter.drawImage(QRect(j*50, i*50, 50, 50), img_teachertable_left)
            elif map_data[i][j] == 87:
                qpainter.drawImage(QRect(j*50, i*50, 50, 50), img_teachertable_right)

            elif map_data[i][j] == 10:
                qpainter.drawImage(QRect(j*50, i*50, 50, 50), img_start)
            elif map_data[i][j] == -10:
                qpainter.drawImage(QRect(j*50, i*50, 50, 50), img_end)

    qpainter.end()


MainWindow.paintEvent = draw
MainWindow.show()
sys.exit(app.exec_())

