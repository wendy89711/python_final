#make map data

import numpy as np
import random

class Maze_make:
    def __init__(self,M,N,type):
        self.data = ""
        self.M = M
        self.N = N
        self.type = type

    def wall_initial(self):
        #
        wall = np.ones((self.M,self.N))
        #wall = [[0 for _ in range (self.M)]0 for _ in range (self.N)]
        for i in range(len(wall)):
            for j in range(len(wall[i])):
                if (i == 0 or i == len(wall)-1):
                    wall[i][j]=100
                elif( j == 0 or j == len(wall[i])-1):
                    wall[i][j]=100
                elif(i ==1):
                    if(j >1 and j<len(wall[i])-2):
                        if(j==2):
                            wall[i][j]=91#黑板邊
                        elif(j == len(wall[i])-3):
                            wall[i][j]=92
                        else:
                            wall[i][j]=90#黑板
                    else:
                        wall[i][j]=70
                elif(i ==2):
                    if(j >2 and j<len(wall[i])-3):
                        if(j == 3):
                            wall[i][j]=88#講桌邊
                        elif(j ==len(wall[i])-4):
                            wall[i][j]=87#講桌邊)
                        else:
                            wall[i][j]=89#講桌
                    else:
                        wall[i][j]=70
                # elif(i ==3):
                #         wall[i][j]=70#單純的分隔走道
                else:
                    wall[i][j] = random.randrange(95,100)
        return(wall)
    def maze_type(self):
        wall = self.wall_initial()
        if(self.type == 1):
            road = random.randrange(4, self.M-2)
            print('type 1, road =',road)
            for i in range(len(wall[road])):
                if(i == 0):
                    wall[road][i]=10
                elif(i == len(wall[road])-1):
                    wall[road][i]=-10
                else:
                    wall[road][i]=1

        elif(self.type == 2):
            start = random.randrange(4, self.M-2)
            end = random.randrange(4, self.M-2)
            while (end == start):
                end = random.randrange(4, self.M-1)
            bound = random.randrange(1, self.N-1)
            print(f"type 2, (start:{start}, end:{end}, bound:{bound})")
            for i in range(len(wall[start])):
                if(i in range(0, bound+1)):
                    if(i == 0):
                        wall[start][i]=10
                    else:
                        wall[start][i]=1

            for i in range(len(wall[end])):
                if(i in range(bound, self.N)):
                    if(i == self.N-1):
                        wall[end][i]=-10
                    else:
                        wall[end][i]=1

            if(start<end):
                for i in range(start+1, end):
                    wall[i][bound]=1
            else:
                for i in range(end+1, start):
                    wall[i][bound]=1

        elif(self.type == 3):
            start = random.randrange(4, self.M-2)
            end = random.randrange(4, self.M-2)
            while (end == start or abs(start-end)<2):
                end = random.randrange(4, self.N-1)
            bound1 = random.randrange(7, self.N-1)
            bound2 = random.randrange(1, bound1)
            while(bound2 == bound1 or (bound1-bound2)<2):
                bound2 = random.randrange(1, bound1)
            print(f"type 3, (start:{start}, end:{end}, bound1:{bound1}, bound2:{bound2})")
            wall = self.wall_initial()
            for i in range(len(wall[start])):
                if(i in range(0, bound1+1)):
                    if(i == 0):
                        wall[start][i]=10
                    else:
                        wall[start][i]=1
            for i in range(len(wall[end])):
                if(i in range(bound2, self.M)):
                    if(i == self.N-1):
                        wall[end][i]=-10
                    else:
                        wall[end][i]=1

            if(start<end):
                for i in range(start+1, end):
                    wall[i][bound1]=1
                for i in range(start+1, end):
                    wall[i][bound2]=1
            else:
                for i in range(end+1, start):
                    wall[i][bound1]=1
                for i in range(end+1, start):
                    wall[i][bound2]=1
        print(wall)
        return wall
    
    # def maze_type_1(self):
    #     road = random.randrange(1,self.N-1)
    #     print(road)
    #     wall = self.wall_initial()
    #     for i in range(len(wall[road])):
    #         if(i == 0):
    #             wall[road][i]=10
    #         elif(i == len(wall[road])-1):
    #             wall[road][i]=-10
    #         else:
    #             wall[road][i]=1
    #     print(wall)
    #     return wall
    
    # def maze_type_2(self):
    #     start = random.randrange(1,self.N-1)
    #     end = random.randrange(1,self.N-1)
    #     while (end == start):
    #         end = random.randrange(1,self.N-1)

    #     bound = random.randrange(2,self.M-2)
    #     print(f"({start},{end},{bound})")
    #     wall = self.wall_initial()
    #     for i in range(len(wall[start])):
    #         if(i in range(0,bound+1)):
    #             if(i == 0):
    #                 wall[start][i]=10
    #             else:
    #                 wall[start][i]=1
    #     for i in range(len(wall[end])):
    #         if(i in range(bound,self.M)):
    #             if(i == self.M-1):
    #                 wall[end][i]=-10
    #             else:
    #                 wall[end][i]=1

    #     if(start<end):
    #         for i in range(start+1,end):
    #             wall[i][bound]=1
    #     else:
    #         for i in range(end+1,start):
    #             wall[i][bound]=1
    #     print(wall)
    #     return(wall)
    
    # def maze_type_3(self):
    #     start = random.randrange(1,self.N-1)
    #     end = random.randrange(1,self.N-1)
    #     while (end == start or abs(start-end)<2):
    #         end = random.randrange(1,self.N-1)

    #     bound1 = random.randrange(7,self.M-2)
    #     bound2 = random.randrange(2,bound1)
    #     while(bound2 == bound1 or (bound1-bound2)<2):
    #         bound2 = random.randrange(2,bound1)

    #     print(f"({start},{end},{bound1},{bound2})")
    #     wall = self.wall_initial()
    #     for i in range(len(wall[start])):
    #         if(i in range(0,bound1+1)):
    #             if(i == 0):
    #                 wall[start][i]=10
    #             else:
    #                 wall[start][i]=1
    #     for i in range(len(wall[end])):
    #         if(i in range(bound2,self.M)):
    #             if(i == self.M-1):
    #                 wall[end][i]=-10
    #             else:
    #                 wall[end][i]=1

    #     if(start<end):
    #         for i in range(start+1,end):
    #             wall[i][bound1]=1
    #         for i in range(start+1,end):
    #             wall[i][bound2]=1
    #     else:
    #         for i in range(end+1,start):
    #             wall[i][bound1]=1
    #         for i in range(end+1,start):
    #             wall[i][bound2]=1

    #     print(wall)
    #     return(wall)
    

if __name__ == '__main__':
    M = Maze_make(14,10,1)
    M.maze_type()