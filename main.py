from PyQt6.QtWidgets import * 
from PyQt6.QtCore import Qt, QPointF, QSize
from PyQt6 import uic, QtWidgets

import sys, math, os

import time
from factory import Objects
from player import Agent

from ui import Edit

class Main(QDockWidget):

    def __init__(self):
        super().__init__()
        self.projects = []
        self.default_path = f"C:\\Users\\{os.getlogin()}\\Documents\Project_files"
        self.ran = False
        uic.loadUi("dockwidget.ui", self)
        if(os.path.exists(self.default_path) == False):
            os.mkdir(self.default_path)
        
        paths = os.listdir(self.default_path)
        for k in paths:
            self.projects.append(k)
            self.listWidget.addItem(k +" \n\n" + self.default_path + f"\\{k}")    
        print(self.projects)
            
        self.pushButton_2.clicked.connect(self.createProject)
        self.listWidget.itemClicked.connect(self.r)
        self.pushButton.clicked.connect(self.run_app)
        self.pushButton_3.clicked.connect(self.edit_app)
        self.pushButton_4.clicked.connect(self.duplicate)
        print("how many times ran?")
        
        self.show()


    def createProject(self):
        self.dialog = QtWidgets.QDialog(self)
       
        uic.loadUi("dialog.ui", self.dialog)
        print(self.dialog)
        self.j = self.default_path + "\\New_Project"
        self.dialog.textEdit.textChanged.connect(self.update_path)
        self.dialog.textEdit_2.setText(self.j)
        self.dialog.Browse.clicked.connect(self.file)
        self.dialog.buttonBox.accepted.disconnect()
        self.dialog.buttonBox.accepted.connect(self.check_input)
        self.dialog.show()

    def update_path(self):
        name = self.dialog.textEdit.toPlainText().strip()
        if (name and self.ran == False):
            self.j = os.path.join(self.default_path, name)
            self.dialog.textEdit_2.setText(self.j)
        elif(name and self.ran == True):
            self.dialog.textEdit_2.setText(self.j)
        else:
            self.dialog.textEdit_2.setText(self.default_path)

    def check_input(self):
        print("ran f")
        self.text1 = self.dialog.textEdit.toPlainText().strip()
        self.text2 = self.dialog.textEdit_2.toPlainText().strip()
        
        
        
        if(self.text1 == "" or self.text2 == ""):
            self.dialog.label_3.setText("The project name or project path is not selected.")
            print("j")
        elif(self.text1 != "" and os.path.exists(self.j) == False):
            os.mkdir(self.j)
            self.projects.append((self.text1, self.j))
            self.render_projects()
            self.dialog.close()
        elif(self.text1 in os.listdir(self.default_path) and os.path.exists(self.j)):
            self.dialog.label_3.setText("Project already exists at this directory")
        else:
            self.projects.append((self.text1, self.j))
            self.render_projects()
            self.dialog.close()
    def render_projects(self):
        str = self.text1 + "\n " + self.j
        self.listWidget.addItem(str)
    
    def r(self, item):
        self.r = item.text()
        
        
        self.verticalLayoutWidget.setEnabled(True)
        self.pushButton.setStyleSheet("background-color: #2ED03C; color: white;")
        self.pushButton_3.setStyleSheet("background-color: #2ED03C; color: white;")
        self.pushButton_4.setStyleSheet("background-color: #2ED03C; color:white;")
        print(self.r, "this is r here")
        print("running?")
        
        print("ran dds")
    
    def file(self):
        options = QFileDialog.Option.ReadOnly  
        
        file_dialog = QFileDialog()
        file_dialog.setOptions(options)
        file_path = file_dialog.getExistingDirectory()
        if file_path:
            self.ran = True
            self.j = file_path
            self.dialog.textEdit_2.setText(file_path)
            print(file_path)
            
    def edit_app(self):
        pass
    
    def duplicate(self):
        self.listWidget.addItem()
    def run_app(self):
        self.close()
        self.edit = Edit(self.r, create)
        self.edit.show()
        

   
        

app = QApplication(sys.argv)


create = Agent(100, 100, 32)
create.Grid_World()
bfs = create.traverse_BFS(create.player1, 20, 20)

window = Main()
window.show()
app.exec()
       
        
