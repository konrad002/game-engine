from PyQt6.QtWidgets import * 
from PyQt6.QtCore import Qt, QPoint, QPointF, QSize
from PyQt6 import uic, QtWidgets
from PyQt6.QtGui import QImage, QPixmap, QLinearGradient, QColor, QPainter, QPolygonF, QAction, QFileSystemModel
import os
from game import Game


class Edit(QMainWindow):
    def __init__(self, file_structure, create):
        super().__init__()
        self.GameObjectArr = ["Sprite", "Gameobject"]
        
        self.tiles = []
        self.images = []
        self.create = create
        self.file_structure = file_structure.split("\n\n")
        

        uic.loadUi("mainwindow.ui", self)
        self.path = self.file_structure[1]
        
        self.tree = {}
        self.ui()
        self.render()
        self.icon = QFileIconProvider()

        #self.actionPlay.triggered.connect(self.run_program)
        #self.action2.actionSettings.triggered.connect()
        #self.action.triggered.connect()
        self.treeWidget.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.file_tree.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.j = False
        self.lineEdit.setText(self.path)
        self.lineEdit.textChanged.connect(lambda text: setattr(self, "j", True))
        self.lineEdit.returnPressed.connect(self.update)
        
        n = self.fileD(self.path)
        print("output of folder structure", n)
        self.file_tree.itemClicked.connect(self.onClickFile)
        self.file_tree.customContextMenuRequested.connect(self.bef2)
        self.treeWidget.customContextMenuRequested.connect(self.bef)


    
    def update(self):
        print("does thios get ran?")
        if(self.j == True):
            print("jhere?")
            if(os.path.exists(self.lineEdit.text())):
                self.file_tree.clear()
                j = self.fileD(self.lineEdit.text())
                print(j)
            print(self.lineEdit.text())
            self.j = False

            
    def createDialog(self):
        self.node = QtWidgets.QDialog(self)
        uic.loadUi("node.ui", self.node)
        self.node.show()

    def bef(self, j):
        

        menu = QMenu()
        f = menu.addAction("Add child node")
        menu.addAction("Attach script")
        menu.addAction("Properties")
        
        
        global_pos = self.treeWidget.viewport().mapToGlobal(j)
        f.triggered.connect(self.createDialog)
        menu.exec(global_pos)
    
    def bef2(self, j):
        n = QMenu()
        f = n.addAction("New Folder")
        n.addAction("New Scene")
        n.addAction("New Script")
        n.addAction("New TextFile")
        print("ran?c")
        
        global_pos = self.file_tree.viewport().mapToGlobal(j)
        #f.triggered.connect(self.create_node)
        n.exec(global_pos)
        
    def run_program(self):
        self.close()
        self.newWindow = Game(self.create)
        self.newWindow.show()
    
    def settings(self):
        print("ran settings")
        pass

    def render(self):
        
        

        for k in range(self.create.y):
            r = []
            for j in range(self.create.x):
                
                tile = QGraphicsRectItem(j * self.create.cell, k * self.create.cell, self.create.cell, self.create.cell)
                
                if(self.create.arr[k][j] == "0"):
                    tile.setBrush(QColor("#2b2d31"))
                elif(self.create.arr[k][j] == "x"):
                    tile.setBrush(QColor("#2b2d31"))
                elif(self.create.arr[k][j] == "L"):
                    tile.setBrush(QColor("green"))
                tile.setAcceptHoverEvents(True)
                tile.setPen(QColor("#3a3d41"))
                self.scene.addItem(tile)
                
                r.append(tile)
                
            self.tiles.append(r)
        
    
            

    def image_grid(self):
        print(self.images)
        grid = QWidget()
        layout = QGridLayout()
        r = len(self.images)
        
        print(r, "this is r")
        for k, j in enumerate(self.images):
                y = k // 5
                x = k % 5
                image = QImage(r"C:\Users\Kdyak\OneDrive\Pictures\f.png")
                label = QLabel()
                label.setPixmap(QPixmap.fromImage(image))
                layout.addWidget(label,y, x)
                print(label)

        print(self.images)
        grid.setLayout(layout)   
        return grid 


    def ui(self):
        self.scene = QGraphicsScene()
        self.scene.setSceneRect(0, 0, self.create.x * self.create.cell, self.create.y * self.create.cell)
        print(self.scene)
        self.view = QGraphicsView(self.scene)
        self.view.setRenderHint(QPainter.RenderHint.Antialiasing)
        self.view.setDragMode(QGraphicsView.DragMode.RubberBandDrag)
        self.view.setBackgroundBrush(QColor("#1e1f22"))

        
        self.setCentralWidget(self.view)

   

    def fileD(self, path, parent=None):
        
        folder = os.path.basename(path)
       
        
        widgetitem = QTreeWidgetItem(parent or self.file_tree)
        widgetitem.setText(0, folder)
        widgetitem.setIcon(0, self.icon.icon(QFileIconProvider.IconType.Folder))
        widgetitem.setData(0, Qt.ItemDataRole.UserRole, path)
        self.tree[path] = {}
        print(widgetitem)
        for entry in os.listdir(path):
            full = os.path.join(path, entry)
            print(full)
            if(os.path.isdir(full)):
                self.tree[path][entry] = {}
                self.fileD(full, widgetitem)
            else:
                
                n = QTreeWidgetItem(widgetitem)
                n.setText(0, entry)
                n.setIcon(0, self.icon.icon(QFileIconProvider.IconType.File))
                n.setData(0, Qt.ItemDataRole.UserRole, full)
                self.tree[path][entry] = entry

        return self.tree
        

    def onClickFile(self, obj):
        path = obj.data(0, Qt.ItemDataRole.UserRole)
        if(path):
            self.lineEdit.setText(path)

    def sceneD(self):
        #f = QTreeWidgetItem(self.treeWidget)
        #f.treeWidget.setText(0, "2DNode")
        pass
    def inspectorD(self):
        pass

        
    def render_object(self, type):
        f = None
        if(type == "Square"):
            f = QGraphicsRectItem(0, 0, self.create.cell, self.create.cell)
        elif(type == "Circle"):
            f = QGraphicsEllipseItem(0, 0, self.create.cell, self.create.cell)
        elif(type == "Triangle"):
            polygon = QPolygonF([
                QPointF(0, 0),
                QPointF(self.create.cell, self.create.cell),
                QPointF(0, self.create.cell)
            ])
            f = QGraphicsPolygonItem(polygon)
        f.setBrush(QColor("#3a86ff"))
        f.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsMovable)
        f.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsSelectable)
        
        self.scene.addItem(f)

        item = QTreeWidgetItem(self.Scene)
        
        item.setText(0, type)
        self.hierarchy.addTopLevelItem(item) 
    
