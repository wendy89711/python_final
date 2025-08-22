#一維的地圖資料(原始的方式
#目前改用2D資料 此檔案為備份用

import random
class Maze_make:
    def __init__(self,M,N):
        self.data = ""
        self.M = M
        self.N = N

    def print_and_make_map(self,wall_total,type):
        wall_data = []
        p1,p2 = self.find_start_and_goal(wall_total,type)
        choose = random.randrange(0,2)
        
        if (choose == 0):
            start = p1
            goal = p2
        else:
            start = p2
            goal = p1
        print("choose:{},start:{},goal:{}".format(choose,start,goal))

        # for i in range(1,self.N+1,1):
        #     print(wall_total.get(i))

        for i in range(0,self.N):
            for j in range(len(wall_total.get(i+1))):
                if((i == start[0] ) and (j== start[1])): 
                    wall_total.get(i+1)[j] = -5
                if((i == start[2]) and (j== start[3])): 
                    wall_total.get(i+1)[j] = -5
                if((i == goal[0]) and (j== goal[1] )):
                    wall_total.get(i+1)[j] =-50  
                if((i == goal[2]) and (j== goal[3])): 
                    wall_total.get(i+1)[j] = -50 
            
        for i in range(1,self.N+1,1):
            for j in range(len(wall_total.get(i))):
                wall_data.append(wall_total.get(i)[j])
            print(wall_total.get(i))
        return wall_data
    
    def find_position(self,wall):
        zero_position = []
        for i in range (0,len(wall)):
            if wall[i]==1:
                zero_position.append(i)
        if(len(zero_position)==0):
            return[0]
        else:
            return(zero_position)

    def wall_initial(self):
        wall = []
        for i in range(self.M):
            wall.append(100)
        return wall

    def make_maze(self,type = random.randrange(3)):
        #print('type =',type)
        wall_data = []
        wall_total = {}
        if (type == 1):#直線
            # wall_data.clear()
            # wall_total.clear()
            wall = self.wall_initial()
            position = random.randrange(3,self.M-1)
            for i in range(1,self.N+1,1):   
                if(position==0):
                    position=1    
                if(i == position or i == position-1):
                    wall = []
                    for j in range(self.M):
                        wall.append(1)
                    wall_total[i]=wall
                else:
                    wall = self.wall_initial()
                    wall_total[i]=wall

            wall_data = self.print_and_make_map(wall_total,1)


        elif (type == 2):#直角
            # wall_data.clear()
            # wall_total.clear()
            wall = self.wall_initial()
            position_x = random.randrange(2,self.M-4)
            position_y = random.randrange(2,self.N-4)
            way_select = random.randrange(2)
            if(way_select == 1):
                way = 'up'
            else:
                way = 'down'
            # print(way)
            for i in range(1,self.N+1,1):
                wall = self.wall_initial()
                if(way == 'up'):
                    if(i>position_y+1):
                        wall[position_x]=1
                        wall[position_x+1]=1
                    else:
                        if(i == position_y or i == position_y+1):
                            for j in range(position_x,len(wall),1):
                                wall[j]=1
                else:#( way = 'down')
                    if(i==position_y+1 or i == position_y):
                        for j in range(position_x,len(wall),1):
                            wall[j]=1
                    else:
                        if(i<position_y):
                            wall[position_x]=1
                            wall[position_x+1]=1   
                wall_total[i]=wall

            wall_data = self.print_and_make_map(wall_total,2)

        else: 
            wall_data.clear()
            wall_total.clear()
            wall = self.wall_initial()
            position = random.randrange(1,self.M-1)
            wall[position]=1
            wall[position+1]=1
            wall_total[self.N/2]=wall

            for i in range(int(self.N/2-1),0,-1):
                wall = self.wall_initial()
                zero_pos_list = self.find_position(wall_total.get(i+1))
                position = random.randrange(9)
                if(zero_pos_list[0]>1):
                    wall[zero_pos_list[0]]=1
                    wall[zero_pos_list[0]-1]=1
                else:
                    wall[zero_pos_list[0]]=1
                    wall[zero_pos_list[1]]=1

                wall_total[i]=wall

            for i in range(int(self.N/2-1),self.N+1,1):
                wall = self.wall_initial()

                zero_pos_list = self.find_position(wall_total.get(i-1))
                if(zero_pos_list[1]<self.M-2):
                    wall[zero_pos_list[1]]=1
                    wall[zero_pos_list[1]+1]=1
                else:
                    wall[zero_pos_list[0]]=1
                    wall[zero_pos_list[1]]=1
                wall_total[i]=wall
          
            wall_data = self.print_and_make_map(wall_total,3)

        return wall_data

    def find_start_and_goal(self,maze_dict,type):
        # maze_dict = {}
        point1=[]
        point2=[]
        
        flag = False
        count = 0
        data_col1 = []
        data_col2 = []
        exit_side = []

        for w in maze_dict.items():
            #把縱向的設成兩個ARRAY再用同樣方式找
            data_col1.append(w[1][0])
            data_col2.append(w[1][len(w[1])-1])

        #要判斷上下左右四個邊，一個放在P1一個放P2
        if(self.counter(maze_dict.get(1),1)==2):
            exit_side.append([maze_dict.get(1),'row',0])
        if(self.counter(maze_dict.get(len(maze_dict)),1)==2):
            exit_side.append([maze_dict.get(len(maze_dict)),'row',len(maze_dict)-1])
        if(self.counter(data_col1,1)==2):
            exit_side.append([data_col1,'col',0])
        if(self.counter(data_col2,1)==2):
            exit_side.append([data_col2,'col',len(data_col2)-1])

        for i in range(0,len(exit_side)):
            # print("exit side = :",exit_side[i])
            one_pos = self.find_one(exit_side[i][0])
            if(len(point1)==0):
                if(exit_side[i][1]=='row'):
                    point1.append(exit_side[i][2])
                    point1.append(one_pos[0])
                    point1.append(exit_side[i][2])
                    point1.append(one_pos[1])

                else:
                    point1.append(one_pos[0])
                    point1.append(exit_side[i][2])
                    point1.append(one_pos[1])  
                    point1.append(exit_side[i][2])
            else:
                if(exit_side[i][1]=='row'):
                    point2.append(exit_side[i][2])
                    point2.append(one_pos[0])
                    point2.append(exit_side[i][2])
                    point2.append(one_pos[1])

                else:
                    point2.append(one_pos[0])
                    point2.append(exit_side[i][2])
                    point2.append(one_pos[1])
                    point2.append(exit_side[i][2])

        # print("point1=",point1)
        # print("point2=",point2)
        return point1,point2

    def counter(self,data_array,count_num):
        #數count_num在data_array中出現幾次
        count = 0
        # print(len(data_array))
        for i in range(0,len(data_array)-1):
            if data_array[i] == count_num:
                count = count +1

        return count
    
    def find_one(self,data_array):
        pos = []
        for i in range(0,len(data_array)-1):
            if data_array[i]==1:
                pos.append(i)
        return pos

        

if __name__ == '__main__':
    M = Maze_make(10,10)
    maze_data = M.make_maze(1)
    #M.find_start_and_goal(maze_data,2)