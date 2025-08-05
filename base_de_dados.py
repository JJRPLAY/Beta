import sqlite3

def criar_base_de_dados(tarefa_db):
    
    with sqlite3.connect(tarefa_db) as db:
        cursor = db.cursor()
        
        cursor.execute("""CREATE TABLE Tarefas(
            Tarefa_Id integer,
            Descricao text,
            Prazo date,
            Iniciado timestamp,
            Concluido timestamp,
            Importante Boolean,
            Projeto_Id intnger,
            PRIMARY KEY(Tarefa_Id),
            FOREIGN KEY(Projeto_Id) REFERENCES Projetos(Projetos_Id));""")
        
        cursor.execute("""CREATE TABLE Projetos(
            Projeto_Id integer,
            Descricao text,
            Prazo timestamp,
            Iniciado timestamp,
            Concluido timestamp,
            Importante Boolean,
            PRIMARY KEY(Projeto_Id));""")
        
        db.commit()