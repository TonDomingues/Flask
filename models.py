#importar variável db do banco dados que está no arquivo __init__.py
from nome_do_projeto import db

#criar classe de banco de dados e definir os seus atributos, neste caso coisas relacionadas a contatos
class Contato(db.Model):
#toda tabela deve ter um identificador único
#o id será um número inteiro(integer) e será a chave primária de cada item da tabela
    id = db.column(db.integer, primary_key=True)
    nome = db.column() 
    email = db.column() 
    assunto = db.column()#função do flask-SQLAlchemy para criar colunas dentro de uma tabela de banco de dados
    mensagem = db.column()