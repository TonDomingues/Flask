#em toda importação a ide vai no local indicado tentar importar o que foi pedido, então o que foi pedido 
#tem que existir préviamente para ser importado

#arquivo que inicia a aplicação

#importar a biblioteca flask
from flask import Flask

#importar bibiotecas de banco de dados que já foram instaladas no pip
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import migrate

#iniciar aplicativo
app = Flask(__name__) #o app em flask vai receber o mesmo nome do arquivo

#configurar o local e o caminho do banco de dados
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

#evitar chacagem durantes as modificações executadas no banco de dados
app.config['SQLALCHEMY_TRACK_MODIFICATION'] = False

#criar variável que irá receber as configurações e informações do banco de dados criado
db = SQLAlchemy(app)

#criar aplicativo de migrate para gerenciar alterações no banco de dados
migrate = migrate(app, db)





#importar a rota que está no arquivo (routes.py) sempre no final da página,
#para que todo o caminho do arquivo já exista antes da importação 
from nome_do_projeto.routes import renderizar #função criada no arquivo routes