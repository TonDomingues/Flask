#em toda importação a ide vai no local indicado tentar importar o que foi pedido, então o que foi pedido 
#tem que existir préviamente para ser importado

#importar do arquivo do projeto, o módulo (app) que inicia a aplicação
from nome_do_projeto import app

#importar do flask a função de renderizar templates
#url_for para alterar dinâmicamente o link da rota dentro da aplicação html
from flask import render_template, url_for

#definir um decorador (@) e uma rota para o app("/") é o caminho da raiz do arquivo
@app.route("/")
def renderizar(): #função para renderizar a página
    return render_template("index.html")

#nova rota criada
@app.route("/contato/")
def nova_renderizar(): #não pode haver 2 rotas com a mesma função
    return "outra view"