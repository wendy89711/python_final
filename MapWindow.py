# connect map UI and functions of map

from PyQt5 import QtWidgets, QtGui, QtCore
from MapWindowUI import MapWindowUI
import sys
from Maze_make import Maze_make
from PyQt5.QtGui import *
from PyQt5.QtWidgets import * #QPixmap
from PyQt5.QtCore import *#QPainter
from ScriptParser.ScriptParser import ScriptParser
import time
import json
import re
import WidgetComponents


class MapWindow(QtWidgets.QMainWindow):
    def __init__(self, type):
        super().__init__()
        self.type = type
        self.map_data = Maze_make(12, 10, self.type).maze_type()
        self.map_pic = QPixmap()
        self.ui = MapWindowUI(self)
        self.setup_UI()
        self.setFocus()
        self.score = 0
        self.collision_count = 0
        self.goal_arrive = False
        self.regex = ""
        self.ui.edit_wedget.textChanged.connect(self.reset_blackboard_stylesheet)

    def reset_blackboard_stylesheet(self):
        self.ui.edit_wedget.setFontUnderline(False)


    def setup_UI(self):
        self.img_wall = QtGui.QImage("./pic/牆壁.png")
        self.img_player = QtGui.QImage("./pic/player.png")
        self.img_table_chair = QtGui.QImage("./pic/無書桌椅.png")
        self.img_table = QtGui.QImage("./pic/桌子.png")
        self.img_chair = QtGui.QImage("./pic/椅子.png")
        self.img_table_chair_bookopen = QtGui.QImage("./pic/桌椅.png")
        self.img_table_chair_bookclose = QtGui.QImage("./pic/書桌.png")
        self.img_end = QtGui.QImage("./pic/end.png")
        self.img_start = QtGui.QImage("./pic/start.png")
        self.img_blackboard = QtGui.QImage("./pic/黑板.png")
        self.img_blackboard_left = QtGui.QImage("./pic/黑板左側.png")
        self.img_blackboard_right = QtGui.QImage("./pic/黑板右側.png")
        self.img_teachertable = QtGui.QImage("./pic/講桌.png")
        self.img_teachertable_left = QtGui.QImage("./pic/講桌左側.png")
        self.img_teachertable_right = QtGui.QImage("./pic/講桌右側.png")
        self.img_dict = {
            -10: self.img_end,
            10: self.img_start,
            87: self.img_teachertable_right,
            88: self.img_teachertable_left,
            89: self.img_teachertable,
            90: self.img_blackboard,
            91: self.img_blackboard_right,
            92: self.img_blackboard_left,
            95: self.img_table_chair_bookopen,
            96: self.img_table_chair_bookclose,
            97: self.img_chair,
            98: self.img_table_chair,
            99: self.img_table,
            100: self.img_wall,
        }

        
        self.map_pic = QPixmap(1000,625)

        self.player_x = 0
        self.player_y = 0
        self.player_step = 50

        self.goal_x = 0
        self.goal_y = 0

        self.ui.testbutton.clicked.connect(self.moveprogram_analyze)
        self.start_end_set()

    def start_end_set(self):
        for i in range(len(self.map_data)):
            for j in range(len(self.map_data[i])):
                if(self.map_data[i][j] == 10):
                    self.player_x = j*50
                    self.player_y = i*50
                if(self.map_data[i][j] == -10):
                    self.goal_x = j*50
                    self.goal_y = i*50
        self.p_x = self.player_x/50
        self.p_y = self.player_y/50
        print("start point=({},{})".format(self.player_x, self.player_y))
        print("goal point=({},{})".format(self.goal_x, self.goal_y))

    # def paintEvent(self, event):
    #     qpainter = QtGui.QPainter()
    #     qpainter.begin(self)
    #     for i in range(len(self.map_data)):
    #         for j in range(len(self.map_data[i])):
    #             try:
    #                 qpainter.drawImage(QtCore.QRect(j*50, i*50, 50, 50), self.img_dict[self.map_data[i][j]])
    #             except:
    #                 pass

    #     qpainter.drawImage(QtCore.QRect(self.player_x, self.player_y, 50, 50), self.img_player)
    #     qpainter.end()




    def paintEvent(self, event):
        self.map_pic.fill(QColor(227,213,202,255))
        q = QtGui.QPainter(self.map_pic)
        for i in range(len(self.map_data)):
            for j in range(len(self.map_data[i])):
                try:
                    q.drawImage(QtCore.QRect(j*50, i*50, 50, 50), self.img_dict[self.map_data[i][j]])
                except:
                    pass
        
        q.drawImage(QtCore.QRect(self.player_x, self.player_y, 50, 50), self.img_player)
        qpainter = QPainter(self)
        qpainter.drawPixmap(0,0,self.map_pic)

    def score_count(self):#這個算法會導致延遲太嚴重
        print("{},{},{},{}".format((self.player_x/50),self.p_x,(self.player_y/50),self.p_y))
        if(((self.player_x/50)!=self.p_x) or ((self.player_y/50)!=self.p_y)):
            print("score:",self.map_data[self.player_x/50][self.player_y/50])
            self.score = self.score + self.map_data[self.player_x/50][self.player_y/50]

    # def judge_key(self, key):
    #     if (key == 16777236 or key == 68 or key == 12558):
    #         key = "Right"
    #     elif (key == 16777235 or key == 87 or key == 12554):
    #         key = "Up"
    #     elif (key == 16777237 or key == 83 or key == 12555):
    #         key = "Down"
    #     elif (key == 16777234 or key == 65 or key == 12551):
    #         key = "Left"
    #     return key

    # def keyPressEvent(self, event):
    #     try:
    #         key = event.key()
    #         key = self.judge_key(key)
    #         self.statusBar().showMessage('"%s" pressed' % key, 500)
    #         self.player_move(key)
    #     except:
    #         pass

    def collision_check(self, posx, posy):
        x = int(posx/50)
        y = int(posy/50)
        try:
            if(x < 0):
                print("out of map's range")
                return 2
            
            if(self.map_data[y][x] == 1):
                print("road")
                return 0
            
            elif(self.map_data[y][x] == -10):
                print("goal")

                # mbox =  WidgetComponents.MessageBoxComponent(self,'''成功到達出口!!\n步數 = {}\n碰撞次數 = {}'''.format(self.score,self.collision_count))
                # mbox.setWindowTitle('結果')
                # mbox.exec()
                # self.close()  # 抵達出口後關閉視窗
                return 4
            
            elif(self.map_data[y][x] == 10):
                print("start")
                return 3
            else:
                print("collision happend at ({},{})".format(x, y))
                return 1
        except:
            print("out of map's range")
            return 2
        #return list:0=road,1=collision,2=out of range,3=start,4=goal
        
    def moveprogram_analyze(self,event):
        '''
            正確： {'status': 'OK', 'results': [2, 2, 2, 2, 2], 'raw_results': [2, 2, 2, 2, 2]}
            錯誤：{'status': 'Error', 'reason': 'line 1  "go" cannot be parsed.'}
            錯誤： {'status': 'Error', 'reason': 'line 2 expect indent'}
        '''
        self.regex = ""
        print(self.ui.edit_wedget.toPlainText())
        self.action_data = ScriptParser(self.map_data).execute(self.ui.edit_wedget.toPlainText())
        print("action data = ",self.action_data)
        if(self.action_data['status']=='OK'):
            print("action = ",self.action_data['raw_results'])
            self.exec = self.ExecuteCommand(len(self.action_data['raw_results']),self.goal_arrive)
            self.exec.start()
            self.exec.return_sig.connect(self.move_process)
            self.ui.edit_wedget.verticalScrollBar().setValue(0)
        else:
            print('error reason:',self.action_data.get('reason'))
            line_index = re.findall('line ([0-9]) *',self.action_data.get('reason'))
            print("line_index=",line_index)
            a = self.action_data.get('reason').split()
            if(re.findall('expect',self.action_data.get('reason'))):
                error_msg_box = WidgetComponents.MessageBoxComponent(self,"錯誤發生在第{}行：語法錯誤\n請修正".format(line_index[0]))
            else:
                cursor = self.ui.edit_wedget.textCursor()
                format_ = QtGui.QTextCharFormat()
                format_.setUnderlineColor(QtCore.Qt.red)
                format_.setUnderlineStyle(QtGui.QTextCharFormat.WaveUnderline)#標示紅色底線
                self.regex = QRegExp(a[2].split('"')[1])
                index = self.regex.indexIn(self.ui.edit_wedget.toPlainText(), 0)
                cursor.setPosition(index)
                cursor.movePosition(QtGui.QTextCursor.EndOfWord, 1)
                cursor.mergeCharFormat(format_)
                error_msg_box = WidgetComponents.MessageBoxComponent(self,"錯誤發生在第{}行：{}\n請修正".format(line_index[0],a[2].split('"')[1]))
            error_msg_box.setWindowTitle('錯誤訊息')              
            error_msg_box.exec()
            # self.ui.edit_wedget.verticalScrollBar().setValue(int(a[0])*50)


    def move_process(self,result):
        result = json.loads(result)
        if(self.goal_arrive == False):
            print(result,type(result))
            self.player_move(self.action_data['raw_results'][result])
            if(result+1 == len(self.action_data['raw_results'])):
                print(f"{self.player_x},{self.goal_x},{self.player_y},{self.goal_y}")
                if(self.player_x == self.goal_x and self.player_y==self.goal_y):
                    print("ttttt")
                else:
                    print("not goal")
                    not_goal_box = WidgetComponents.MessageBoxComponent(self,"未到達終點,請再試一次")
                    not_goal_box.setWindowTitle('測試結果')      
                    not_goal_box.exec()
                    self.player_x = int(self.p_x*50)
                    self.player_y = int(self.p_y*50)


    class ExecuteCommand(QtCore.QThread):
        return_sig = pyqtSignal(str)
        def __init__(self,length,goal_arrive):
            super().__init__()
            self.length = length
            self.goal_arrive = goal_arrive
        def run(self):    
            for i in range(self.length):
                self.return_sig.emit(json.dumps(i))
                time.sleep(0.5)

    # def player_move(self, key):
    #     ori_x = self.player_x
    #     ori_y = self.player_y
    #     if(key == "Right"):
    #         self.player_x = self.player_x+self.player_step
    #         self.player_y = self.player_y
    #     elif(key == "Up"):
    #         self.player_x = self.player_x
    #         self.player_y = self.player_y-self.player_step
    #     elif(key == "Down"):
    #         self.player_x = self.player_x
    #         self.player_y = self.player_y+self.player_step
    #     elif(key == "Left"):
    #         self.player_x = self.player_x-self.player_step
    #         self.player_y = self.player_y
    #     else:
    #         pass

    #     if(self.collision_check(self.player_x, self.player_y) == True):
    #         self.player_x = ori_x
    #         self.player_y = ori_y
    #     else:
    #         self.score = self.score+1#self.map_data[self.player_x/50][self.player_y/50]

    #     # self.score_count()
    #     self.update()

    def player_move(self, key):
        ori_x = self.player_x
        ori_y = self.player_y
        if(key == 2):#right
            self.player_x = self.player_x+self.player_step
            self.player_y = self.player_y
        elif(key == 1):#up
            self.player_x = self.player_x
            self.player_y = self.player_y-self.player_step
        elif(key == 3):#down
            self.player_x = self.player_x
            self.player_y = self.player_y+self.player_step
        elif(key == 0):#left
            self.player_x = self.player_x-self.player_step
            self.player_y = self.player_y
        else:
            pass
        
        c_check = self.collision_check(self.player_x, self.player_y)
        if(c_check == 1):#撞牆
            self.player_x = ori_x
            self.player_y = ori_y
            self.collision_count = self.collision_count+1
        elif(c_check == 0):#路
            self.score = self.score+1
            self.collision_count = self.collision_count
        elif(c_check == 2):#超出地圖範圍
            self.player_x = ori_x
            self.player_y = ori_y
            self.collision_count = self.collision_count
        elif(c_check == 4):#goal
            self.score = self.score+1
            self.goal_arrive = True
            mbox =  WidgetComponents.MessageBoxComponent(self,'''成功到達出口!!\n步數 = {}\n碰撞次數 = {}'''.format(self.score,self.collision_count))
            mbox.setWindowTitle('結果')
            mbox.exec()
            self.close()  # 抵達出口後關閉視窗
        else:
            pass

        # print("score = ",self.score)
        # print("collision_count = ",self.collision_count)
        # self.score_count()
        self.update()


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MapWindow(1)
    window.show()
    sys.exit(app.exec_())
