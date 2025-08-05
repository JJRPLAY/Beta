import sys
import os

from PyQt5.QtCore import *
from PyQt5.QtWidgets import *

from base_de_dados import *
from tab_widget import *

class MyGUI(QMainWindow):
    
    def __init__(self):
        super().__init__()


        self.setWindowTitle("Gerenciador de Tarefas")
        self.setMinimumHeight(500)

        self.central_widget = TarefasProjetosTab()
        self.setCentralWidget(self.central_widget)

        self.central_widget.task_exit_button.clicked.connect(self.close)
        self.central_widget.project_exit_button.clicked.connect(self.close)

       
if __name__ == '__main__':
    app = QApplication(sys.argv)
    main_window = MyGUI()
    main_window.show()
    main_window.raise_()
    
    if not os.path.exists("tarefa.db"):
        criar_base_de_dados("tarefa.db")
        nova_db = QMessageBox()
        nova_db.setWindowTitle("Nova Base de Dados")
        nova_db.setText("Nova Base de Dados Criada!")
        nova_db.exec_()
    app.exec_()
    
    

