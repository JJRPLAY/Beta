from PyQt5.QtWidgets import *
from PyQt5.QtGui import *

from datetime import datetime

from controlador_base_dados import *

class TabelaWidget(QTableWidget):
    
    def __init__(self):
        self.controller = Controlador_Base_Dados("tarefa.db")
        
        self.setSizeAdjustPolicy(QAbstractScrollArea.AdjustToContents)
        self.setSelectionBehavior(QTableView.SelectRows)
        self.setShowGrid(False)
        
    def show_items(self, item_list):
        if len(item_list) == 0:
            self.setRowCount(0)
        else:
            row = 0
            for entry in item_list:
                if entry[4] == None:
                    active = True
                else:
                    active = False
                self.setRowCount(row+1)
                column = 0
                for item in entry:
                    if item == None:
                        item = ""
                    elif column == 3 or column == 4:
                        item =str(item[:-7])
                    table_item = QTableWidgetItem(str(item))
                    if column == 2 and item != "" and active:
                        if self.check_overdue(item):
                            table_item.setForeground(QColor(255,0,0))
                    self.setItem(row, column, table_item)
                    column += 1
                row += 1
                
class TarefasTabela(TabelaWidget):

    def __init__(self):
        super().__init__()

        self.setColumnCount(6)
        self.setHorizontalHeaderLabels(["Tarefa_Id", "Descricao", "Prazo", "Iniciado", "Concluido", "Importante","Projeto_Id"])

    def get_tasks(self, task_type):
        if task_type == 0:
            tasks = self.controller.get_active_tasks()
        elif task_type == 1:
            tasks = self.controller.get_completed_tasks()
        else:
            tasks = self.controller.get_all_tasks()
        return tasks

    def get_task_project_id(self):
        project_id = self.item(self.currentRow(), 5).text()
        if project_id != "":
            return int(self.item(self.currentRow(), 5).text())
        return False

class ProjetosTarefasTabela(TarefasTabela):

    def __init__(self, project_id):
        super().__init__()
        self.project_id = project_id

    def get_project_tasks(self):
        return self.controller.get_project_tasks(self.project_id)


class ProjetosTabela(TabelaWidget):

    def __init__(self):
        super().__init__()
        
        self.setColumnCount(5)
        self.setHorizontalHeaderLabels(["Projeto_Id", "Descricao", "Prazo", "Iniciado", "Importante", "Concluido"])

    def get_projects(self, project_type):
        if project_type == 0:
            projects = self.controller.get_active_projects()
        elif project_type == 1:
            projects = self.controller.get_completed_projects()
        else:
            projects = self.controller.get_all_projects()
        return projects