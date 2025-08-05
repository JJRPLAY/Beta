from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5 import uic

from controlador_base_dados import *
from radio_button_widget import *
from tabela_widget import *
from criar_nova_dialog import *
from mark_concluido_dialog import *
from editar_dialog import *
from excluir_dialog import *
from projetos_tarefas_dialog import *



class TarefasProjetosTab(QWidget):
    
    def __init__(self):
        super().__init__()
        self.controller = Controlador_Base_Dados("tarefa.db")
        
        self.tabs = QTabWidget()
        self.tarefas_tab = QWidget()
        self.projetos_tab = QWidget()
        
        self.tabs.addTab(self.tarefas_tab, "Tarefas")
        self.tabs.addTab(self.projetos_tab, "Projetos")        
        
        self.tarefas_radio_buttons = QRadioButton(['Tarefas Pendentes', 'Tarefas Concluidas', 'Todas Tarefas'])
        self.projetos_radio_buttons = QRadioButton(['Projetos Pendentes', 'Projetos Concluidos', 'Todos Projetos'])
        
        self.tarefas_filtro_label = QLabel("Filtrar Por:")
        self.tarefas_filtro_label.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.tarefas_filtro_combobox = QComboBox()
        self.tarefas_filtro_combobox.addItems(["Tarefa_Id", "Descricao", "Prazo", "Iniciado", "Concluido", "Importante","Projeto_Id"])

        self.projetos_filtro_label = QLabel("Sort by:")
        self.projetos_filtro_label.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.projetos_filtro_combobox = QComboBox()
        self.projetos_filtro_combobox.addItems(["Projeto_Id", "Descricao", "Prazo", "Iniciado", "Importante", "Concluido"])
      
        self.tarefas_top_layout = QHBoxLayout()
        self.tarefas_top_layout.addWidget(self.tarefas_radio_buttons)
        self.tarefas_top_layout.addWidget(self.tarefas_filtro_label)
        self.tarefas_top_layout.addWidget(self.tarefas_filtro_combobox)

        self.projetos_top_layout = QHBoxLayout()
        self.projetos_top_layout.addWidget(self.projetos_radio_buttons)
        self.projetos_top_layout.addWidget(self.projetos_filtro_label)
        self.projetos_top_layout.addWidget(self.projetos_filtro_combobox)

        self.tarefas_tabela =TarefasTabela()
        self.populate_tarefas_tabela()
        self.projetos_tabela = ProjetosTabela()
        self.populate_projetos_tabela()

        self.criar_tarefa_button = QPushButton("Adicionar nova")
        self.tarefa_concluida_button = QPushButton("Concluido")
        self.tarefa_concluida_button.setEnabled(False)
        self.tarefa_editar_button = QPushButton("Editar")
        self.tarefa_editar_button.setEnabled(False)
        self.tarefa_eliminar_button = QPushButton("Excluir")
        self.tarefa_eliminar_button.setEnabled(False)
        self.tarefa_sair_button = QPushButton("Sair")

        self.criar_projeto_button = QPushButton("Adicionaar novo")
        self.projeto_tarefa_button = QPushButton("Ver Projetos")
        self.projeto_tarefa_button.setEnabled(False)
        self.projetos_concluido_button = QPushButton("Concluido")
        self.projetos_concluido_button.setEnabled(False)
        self.projetos_editar_button = QPushButton("Editar")
        self.projetos_editar_button.setEnabled(False)
        self.projetos_eliminar_button = QPushButton("Excluir")
        self.projetos_eliminar_button.setEnabled(False)
        self.projetos_sair_button = QPushButton("Sair")
        
        self.tarefas_tab_button_layout = QHBoxLayout()
        self.tarefas_tab_button_layout.addWidget(self.criar_tarefa_button)
        self.tarefas_tab_button_layout.addWidget(self.tarefa_concluida_button)
        self.tarefas_tab_button_layout.addWidget(self.tarefa_editar_button)
        self.tarefas_tab_button_layout.addWidget(self.tarefa_eliminar_button)
        self.tarefas_tab_button_layout.addWidget(self.tarefa_sair_button)

        self.projeto_tab_button_layout = QHBoxLayout()
        self.projeto_tab_button_layout.addWidget(self.criar_projeto_button)
        self.projeto_tab_button_layout.addWidget(self.projetos_concluido_button)
        self.projeto_tab_button_layout.addWidget(self.projeto_tarefa_button)
        self.projeto_tab_button_layout.addWidget(self.projetos_editar_button)
        self.projeto_tab_button_layout.addWidget(self.projetos_eliminar_button)
        self.projeto_tab_button_layout.addWidget(self.projetos_sair_button)

        self.tarefas_tab_layout = QVBoxLayout()
        self.tarefas_tab_layout.addLayout(self.tarefas_top_layout)
        self.tarefas_tab_layout.addWidget(self.tarefas_tabela)
        self.tarefas_tab_layout.addLayout(self.tarefas_tab_button_layout)
        self.tarefas_tab.setLayout(self.tarefas_tab_layout)
        
        self.tab_widget_layout = QVBoxLayout()
        self.tab_widget_layout.addWidget(self.tabs)
        self.setLayout(self.tab_widget_layout)
        
        self.tabs.currentChanged.connect(self.refresh_tab)
        
        self.tarefas_radio_buttons.radio_button_group.buttonClicked.connect(self.populate_tarefas_tabela)
        self.projetos_radio_buttons.radio_button_group.buttonClicked.connect(self.populate_projetos_tabela)

        self.tarefas_filtro_combobox.currentIndexChanged.connect(self.filtro_tarefas_tabelas)
        self.projetos_filtro_combobox.currentIndexChanged.connect(self.filtro_projetos_tabelas)

        self.tarefas_tabela.clicked.connect(self.enable_tarefas_buttons)
        self.projetos_tabela.clicked.connect(self.enable_projetos_buttons)

        self.criar_tarefa_button.clicked.connect(self.open_criar_nova_tarefa_dialog)
        self.criar_projeto_button.clicked.connect(self.open_criar_novo_projeto_dialog)
        
        self.projeto_tarefa_button.clicked.connect(self.open_projetos_tarefas_dialog)

        self.tarefa_concluida_button.clicked.connect(self.mark_task_completed)
        self.projetos_concluido_button.clicked.connect(self.mark_project_completed)

        self.tarefa_editar_button.clicked.connect(self.open_edit_task_dialog)
        self.projetos_editar_button.clicked.connect(self.open_edit_project_dialog)

        self.tarefa_eliminar_button.clicked.connect(self.open_delete_task_dialog)
        self.projetos_eliminar_button.clicked.connect(self.open_delete_project_dialog)
