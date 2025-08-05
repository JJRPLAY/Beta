import sqlite3
from datetime import datetime

class Controlador_Base_Dados:
    def __init__(self, tarefa_db):
        self.tarefa_db = tarefa_db
        
    def query(self, sql, data):
        with sqlite3.connect(self.tarefa_db) as db:
            cursor = db.cursor()
            cursor.execute("PRAGMA Foreign_keys = ON")
            cursor.execute(sql, data)
            db.commit
            
    def selecionar_query(self, sql, data= None):
        with sqlite3.connect(self.tarefa_db) as db:
            cursor = db.cursor()
            if data:
                cursor.execute(sql, data)
            else:
                cursor.execute(sql)
            results = cursor.fetchall()
        return results
    
    def criar_tarefa(self, descricao, prazo, projeto_id):
        criado = datetime.now()
        sql_adicionar_tarefa =  "INSERT INTO Tarefas (Descricao, Prazo, Iniciado, Projeto_Id) VALUES (?,?,?,?)"
        self.query(sql_adicionar_tarefa, (descricao, prazo, criado, projeto_id))
        
    def criar_projeto(self, descricao, prazo):
        criado = datetime.now()
        sql_adicionar_projeto =  "INSERT INTO Projetos (Descricao, Prazo, Projeto_Id) VALUES (?,?,?,?)"
        
    def eliminar_tarefa(self, tarefa_id):
        self.query("DELETE FROM Tarefas WHERE Tarefa_Id = ?", (tarefa_id))
        
        
    def elimnar_projeto(self, projeto_id):
        self.query("DELETE FROM Tarefas WHERE Projeto_Id = ?", (projeto_id))
        self.query("DELETE FROM Projetos WHERE Projeto_Id = ?", (projeto_id))
        
    def eliminar_dois(self, projeto_id):
        self.query("DELETE FROM Tarefas WHERE Projeto_Id = ?", (projeto_id))
        self.query("DELETE FROM Projetos WHERE Projeto_Id = ?", (projeto_id))
        
    def mark_tarefa_concluida(self, tarefa_id):
        concluido = datetime.now()
        sql_mk_concl = "UPDATE Tarefas SET Concluido = ? WHERE Projeto_Id = ?"
        self.query(sql_mk_concl, (concluido, tarefa_id))
        
    def mark_projeto_concluido(self, projeto_id):
        concluido = datetime.now()
        sql_mk_concl = "UPDATE Projetos SET Concluido = ? WHERE Projeto_Id = ?"
        self.query(sql_mk_concl, (concluido, projeto_id))
        
    def mark_dois(self, projeto_id):
        concluido = datetime.now()
        sql_mk_concl = "UPDATE Tarefas SET Concluido = ? Where Projeto_Id = ?"
        self.query(sql_mk_concl, (concluido, projeto_id))
    
    def get_tarefa_projeto_id(self, tarefa_id):
        sql_get_projeto_id = "SELECT Tarefa_Id FROM Tarefas WHERE Projeto_Id = ? AND Concluido IS NULL"
        resultado = self.select_query(sql_get_projeto_id, (tarefa_id))
        return resultado[0][0]
    
    def ver_projeto_tarefa_concluida(self, projeto_id):
        sql_ver_projeto = "SELECT Tarefa_Id FROM WHERE Projeto_Id = ? AND Concluido IS NULL"
        resultado = self.select_query(sql_ver_projeto, (projeto_id))
        if not resultado:
            return True
        return False
    
    def editar_tarefa_descricao(self, tarefa_id, descricao):
        sql_editar_descr = "UPDATE Tarefas SET Descricao = ? WHERE Tarefa_Id = ?"
        self.query(sql_editar_descr, (descricao, tarefa_id))
        
    def definr_tarefa_prazo(self, tarefa_id, prazo):
        sql_definir_prazo = "UPDATE Tarefas SET Prazo = ? WHERE Tarefa_Id = ?"
        self.query(sql_definir_prazo, (prazo, tarefa_id))
    
    def assign_tarefa_to_projeto(self, tarefa_id, projeto_id):
        sql_assign_tarefa = "UPDATE Tarefas SET Projeto_Id = ? WHERE Tarefa_Id = ?"
        self.query(sql_assign_tarefa, (projeto_id, tarefa_id))
    
    def definir_projeto_prazo(self, projeto_id, prazo):
        sql_definir_przao = "UPDATE Projeto SET Prazo = ? WHERE Projeto_Id = ?"
        self.query(sql_definir_przao, (prazo, projeto_id))
        
    def editar_projeto_descricao(self, projeto_id, descricao):
        sql_editar_descr = "UPDATE Projetos SET Descricao = ? WHERE Projeto_Id = ?"
        self.query(sql_editar_descr, (descricao, projeto_id))
        
    def get_todas_tarefas(self):
        resultado = self.select_query("SELECT * FROM Tarefas")
        return resultado
    
    def get_pendentes_tarefas(self):
        resultado = self.select_query("SELECT * FROM Tarefas WHERE Concluido IS NULL")
        return resultado
    
    def get_concluido_tarefas(self):
        resultado = self.select_query("SELECT * FROM Tarefas WHERE Concluido IS NOT NULL")
        return resultado
    
    def get_single_tarefa(self, tarefa_id):
        resultado = self.select_query("SELECT * FROM Tarefas WHERE Tarefa_Id = ?", (tarefa_id))
        return resultado
    
    def get_todos_projetos(self):
        resultado = self.select_query("SELECT * FROM Projetos")
        return resultado
    
    def get_pendentes_projetos(self):
        resultado = self.select_query("SELECT * FROM Projetos WHERE  Concluido IS NULL")
        return resultado
    
    def get_concluido_projetos(self):
        resultado = self.select_query("SELECT * FROM Projetos WHERE Concluido IS NOT NULL")
        return resultado
    
    def get_single_projetos(self, projeto_id):
        resultado = self.select_query("SELECT *FROM Projetos WHERE Projeto_Id = ?", (projeto_id))
        return resultado
    
    def get_projeto_tarefas(self, projeto_id):
        resultado = self.select_query("SELECT * FROM Tarefas WHERE Projeto_Id = ?", (projeto_id))
        return resultado