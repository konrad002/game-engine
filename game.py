from PyQt6.QtWidgets import * 
from PyQt6.QtCore import Qt, QPointF, QSize

class Game(QMainWindow):
    def __init__(self, create):
        super().__init__()
        self.time = 0
        self.FPS = 60
        self.create = create
        self.widget = QWidget()
        self.widget.setStyleSheet("background-color: #232629;")
        self.main_layout = QHBoxLayout(self.widget)
        
        self.main = self.grid()
        self.main_layout.addWidget(self.main)
        
        print(create, "this is create")
        

        self.setCentralWidget(self.widget)
        

        

    def keyPressEvent(self, event):
        object = self.create.player1
        
        key = event.key()
        moved = False
        if(key == Qt.Key_W):
            self.create.arr[object.posY][object.posX] = 0;
            self.create.moveAgent(object, -1, 0)
            moved = True
                
        elif(key == Qt.Key_S):
            self.create.arr[object.posY][object.posX] = 0;
            self.create.moveAgent(object, 1, 0)
            moved = True
        elif(key == Qt.Key_A):
            self.create.arr[object.posY][object.posX] = 0;
            self.create.moveAgent(object, 0, -1)
            moved = True
        elif(key == Qt.Key_D):
            self.create.arr[object.posY][object.posX] = 0;
            self.create.moveAgent(object, 0, 1)
            moved = True
        
        if moved:
            self.create.update(object)
            self.refresh_grid()

        
        
    def refresh_grid(self):
        for y in range(self.create.y):
            for x in range(self.create.x):
                if(self.create.arr[y][x] == 0):
                    self.labels[y][x].setText("")
                else:
                    self.labels[y][x].setText(str(self.create.arr[y][x]))

    def grid(self):
        grid = QWidget()
        self.layout = QGridLayout()
        self.labels = []

        for k in range(self.create.y):
            r = []
            for j in range(self.reate.x):
                if(self.create.arr[k][j] == 0):
                    label = QLabel("")
                else:
                    label = QLabel(str(self.create.arr[k][j]))
                label.setAlignment(Qt.AlignCenter)
                label.setStyleSheet("""
                QLabel {
                    border: none;
                    
                    color: #ffffff;
                    font-weight: bold;
                }
                QLabel:hover {
                    background-color: #3a3d41;
                }
                """)
                self.layout.addWidget(label, k, j)
                r.append(label)
            self.labels.append(r)
        grid.setLayout(self.layout)  
        
        return grid 