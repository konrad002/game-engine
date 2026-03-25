import random
from collections import deque
from factory import Objects

class Agent():
    
    def __init__(self, x, y, cell):
        self. x = x
        self.y = y
        self.cell = cell
        self.arr = []
        self.player = []
        self.objects = []
   


    def update(self, object):
        
        if(object.type == "Leaf"):
            self.arr[object.posY][object.posX] = "L"
        elif(object.type == "Player"):
            self.arr[object.posY][object.posX] = "x"
            
    
    
    def Grid_World(self):
        
        
        for k in range(self.y):
                r = []
                for j in range(self.x):
                    
                    r.append(0)
                
                self.arr.append(r)
        
        self.player1 = Objects("Player", int((self.y )/2), int((self.x)/2))
        self.player.append(1)
        self.player2 = Objects("Player", 4, 4)
        self.player.append(2)
        self.leaf = Objects("Leaf", 0, 0)
        self.objects.append(1)
        
        self.update(self.player1)
        self.update(self.player2)
        self.update(self.leaf)
        
        return self.arr;
    
    def BFS(self, posY, posX):
        arr = []
        for i in range(self.y):
            r = []
            for j in range(self.x):
                r.append(0)

            arr.append(r)
        
        posY = posY - 1
        posX = posX - 1
        print(arr, "this isarr")
        print(posY, posX)
        arr[posY][posX] = ("Goal", True)

        print(self.player1.posY, self.player1.posX, "agents positions")
        
        queue = deque()
        
        queue.append((posY, posX))
        
        currentX = posX
        currentY = posY
       
        
        visited = set()
        visited.add((posY, posX))
        
        while (len(queue) != 0):
            currentY, currentX = queue.popleft()
            
            print(self.leaf.posX, self.leaf.posY, "84")

            if((currentX + 1 < self.x) and (currentX + 1 != self.leaf.posX) and (currentY, currentX + 1) not in visited):

                arr[currentY][currentX+1] = ("West", False)
                queue.append((currentY, currentX+1))
                visited.add((currentY, currentX+1))        
                     
                
            if((currentY +1 < self.y ) and (currentY + 1 != self.leaf.posY) and (currentY + 1, currentX) not in visited):

                arr[currentY+1][currentX] = ("North", False)
                queue.append((currentY+1, currentX))
                visited.add((currentY+1, currentX))        
                      
                
            if((currentY - 1 >= 0) and (currentY - 1 != self.leaf.posY) and (currentY - 1, currentX) not in visited):

                arr[currentY-1][currentX] = ("South", False)
                print(posY)
                queue.append((currentY-1, currentX))
                visited.add((currentY-1, currentX))        
                         
                
            if((currentX - 1 >= 0) and (currentX - 1 != self.leaf.posX) and (currentY, currentX -1 ) not in visited):

                arr[currentY][currentX-1] = ("East", False)
                queue.append((currentY, currentX-1))
                visited.add((currentY, currentX-1))        
                

            
            
       
        return arr
    
    def random_movement(self):
        self.arr[4][4] = "Goal"
        cord = ["North", "East", "South", "West"]
        someHash = {
            "North": (-1, 0),
            "South": (1, 0),
            "East": (0, 1),
            "West": (0,-1)
        }
        
        r = 0
        print(self.arr, self.player1.posY, self.player1.posX)
        while(self.arr[self.player1.posY][self.player1.posX] != ("Goal")):
            move = random.choice(cord)
            print(move, "im move")
            hash = someHash[move]
            if(hash == (-1, 0) and self.player1.posY -1 >= 0):
                self.player1.posY = self.player1.posY - 1

                
            elif(hash == (1, 0) and self.player1.posY +1 < self.y):
                self.player1.posY = self.player1.posY + 1
                
            elif(hash == (0, 1) and self.player1.posX +1 < self.x):
                self.player1.posX = self.player1.posX + 1
                
            elif(hash == (0, -1) and self.player1.posX -1 >= 0):
                self.player1.posX = self.player1.posX - 1
                
            r = r + 1
        print(r)
        return self.player1.posY, self.player1.posX, r

        
    def traverse_BFS(self, object,posY, posX):
        oldY = object.posY
        oldX = object.posX
        j = self.BFS(posY, posX)
        movement = []
        someHash = {
            ("North", False): (-1, 0),
            ("South", False): (1, 0),
            ("East", False): (0, 1),
            ("West", False): (0,-1)
        }
        while (j[object.posY][object.posX] != ("Goal", True)):
            move = j[object.posY][object.posX]
            hash = someHash[move]

            if(hash == (-1, 0)):
                self.arr[object.posY][object.posX] = 0;
                movement.append(("North"))
                self.moveAgent(object, -1, 0)
                self.update(object)
            elif(hash == (1, 0)):
                self.arr[object.posY][object.posX] = 0;
                movement.append(("South"))
                self.moveAgent(object, 1, 0)
                self.update(object)
            elif(hash == (0, 1)):
                self.arr[object.posY][object.posX] = 0;
                movement.append(("East"))
                self.moveAgent(object, 0, 1)
                self.update(object)
            elif(hash == (0, -1)):
                self.arr[object.posY][object.posX] = 0;
                movement.append(("West"))
                self.moveAgent(object, 0, -1)
                self.update(object)
        
        return (oldY, oldX), (object.posY, object.posX), movement
    
    def moveAgent(self, object, posY, posX):
        
        self.arr[object.posY][object.posX] = 0
        j = object.posX + posX
        k = object.posY + posY
        
        
            
        if((j >= self.x or j < 0) or (k < 0 or k >= self.y) or (k,j) == (self.player2.posY, self.player2.posX)):
            self.update(object)
            return self.arr
        

        if(j == self.leaf.posX and k == self.leaf.posY):
            
            leafX = self.leaf.posX + posX
            leafY = self.leaf.posY + posY
            
            self.arr[self.leaf.posY][self.leaf.posX] = 0
            print(2)
            if((leafX < 0 or leafX >= self.x) or (leafY < 0 or leafY >= self.y)):
                print(3)
                self.leaf.posX = None
                self.leaf.posY = None
            else:
                print(4)
                
                print(self.leaf.posX-1, self.leaf.posY-1, "position of leaf")
                self.arr[self.leaf.posY-1][self.leaf.posX-1] = "L"
        
        
        print(5)
        object.posX = j
        object.posY = k
        
             
        self.update(object)
        
        return self.arr

    

         
#f = Agent(100, 100)
#print(f.Grid_World(), "original world")

#bfs = f.traverse_BFS(f.player1, 25, 25)
#n = f.random_movement()
#print(n)

#print(bfs, "original position, goal position, and how it got there")





