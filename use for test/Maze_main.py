# print map by pygame
# 備份用,部分參數需修改

from pygame.locals import *
import pygame
from Maze_make import Maze_make
#http://www.tastones.com/zh-tw/tutorial/pygame/maze-in-pygame/
class Player:
    def __init__(self,x=44,y=44):
        self.x = x
        self.y = y
        self.speed = 44#步幅
        self.move_list = [0,self.moveUp,self.moveLeft,self.moveRight,self.moveDown]
        
    def moveRight(self):
        self.x = self.x + self.speed
 
    def moveLeft(self):
        self.x = self.x - self.speed
 
    def moveUp(self):
        self.y = self.y - self.speed
 
    def moveDown(self):
        self.y = self.y + self.speed


 
class Maze:
    def __init__(self,type):
        self.M = 16#寬度(偶數)
        self.N = 16#高度(偶數)
        if(type == 1):
            self.maze = Maze_make(self.M,self.N).maze_type_1()
        elif(type == 2):
            self.maze = Maze_make(self.M,self.N).maze_type_2()
        else:
            self.maze = Maze_make(self.M,self.N).maze_type_3()
 
       
 
    def draw(self,display_surf,image_surf_wall,image_surf_rand1,image_surf_rand2,image_surf_rand3):
        bx = 0
        by = 0
        for i in range(0,self.N):
            for j in range(0,self.M):
                if self.maze[i][j] == 100:
                    display_surf.blit(image_surf_wall,( j * 44 , i * 44))
                elif self.maze[i][j] == 99 or self.maze[i][j] == 96:
                    display_surf.blit(image_surf_rand1,( j * 44 , i * 44))
                elif self.maze[i][j] == 98:
                    display_surf.blit(image_surf_rand2,( j * 44 , i * 44))
                elif self.maze[i][j] == 97 or self.maze[i][j] == 95:
                    display_surf.blit(image_surf_rand3,( j * 44 , i * 44))
                bx = bx + 1
            by = by + 1

    def start_point(self):
        maze_data = self.maze
        point_data=[]

        for i in range(0,self.N):
            for j in range(0,self.M):
                if(maze_data[i][j]==10):
                    point_data.append(i)
                    point_data.append(j)
        print("start point :",point_data)
        return(point_data)
    

    
 
 
class App:
 
    windowWidth = 900
    windowHeight = 800
    player = 0
 
    def __init__(self,type):
        self._running = True
        self._display_surf = None
        self._image_surf = None
        self._block_surf = None
        self.maze = Maze(type)
        self.point = self.maze.start_point()
        print("self.point:",self.point)
        self.player = Player((self.point[1]*44),(self.point[0]*44))#初始位置要改(self.point[0]*44,self.point[1]*44))
        
    def isCollision(self,x,y):
        maze_data = self.maze.maze
        if maze_data[int(y//44)][int(x//44)] != 1 and maze_data[int(y//44)][int(x//44)] != -10:
            print("Collision in x{} y{}".format(x//44,y//44))
            return True
        elif maze_data[int(y//44)][int(x//44)] == -10:
            print("win!")
        return False
 
    def on_init(self):
        pygame.init()
        self._display_surf = pygame.display.set_mode((self.windowWidth,self.windowHeight), pygame.HWSURFACE)
 
        pygame.display.set_caption('final (example)')
        self._running = True
        self._image_surf = pygame.image.load("./pic/player.png").convert()
        self._block_surf = pygame.image.load("./pic/wall.png").convert()
        self._block_surf_rand1 = pygame.image.load("./pic/愛心抹茶.png").convert()
        self._block_surf_rand2 = pygame.image.load("./pic/愛心藍色.png").convert()
        self._block_surf_rand3 = pygame.image.load("./pic/愛心綠色.png").convert()
 
    def on_event(self, event):
        if event.type == QUIT:
            self._running = False
 
    def on_loop(self, move):
        if self.isCollision(self.player.x,self.player.y):
            self.player.move_list[move]()
 
    def on_render(self):
        self._display_surf.fill((0,0,0))
        self.maze.draw(self._display_surf, self._block_surf,self._block_surf_rand1,self._block_surf_rand2,self._block_surf_rand3)
        self._display_surf.blit(self._image_surf,(self.player.x,self.player.y))
        
        pygame.display.flip()
 
    def on_cleanup(self):
        pygame.quit()
 
    def on_execute(self):
        if self.on_init() == False:
            self._running = False
            
        move = 0
        while( self._running ):
            pygame.event.pump()
            keys = pygame.key.get_pressed()

            if (keys[K_ESCAPE]):
                self._running = False
            
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if (keys[K_RIGHT]):
                        move = 3

                    if (keys[K_LEFT]):
                        move = 2

                    if (keys[K_UP]):
                        move = 1

                    if (keys[K_DOWN]):
                        move = 4
            try:
                self.player.move_list[move]()
                self.on_loop(5-move)
                move = 0
            except:
                pass

            self.on_render()
        self.on_cleanup()
 
if __name__ == "__main__" :
    num = 2
    theApp = App(num)
    theApp.on_execute()