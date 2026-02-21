#em toda importação a ide vai no local indicado tentar importar o que foi pedido, então o que foi pedido 
#tem que existir préviamente para ser importado

#arquivo que inicia a aplicação

#importar a biblioteca flask
from flask import Flask

#iniciar aplicativo
app = Flask(__name__) #o app em flask vai receber o mesmo nome do arquivo








#importar a rota que está no arquivo (routes.py) sempre no final da página,
#para que todo o caminho do arquivo já exista antes da importação 
from nome_do_projeto.routes import renderizar #função criada no arquivo routes