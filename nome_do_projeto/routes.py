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
    usuario = "Ton" #passando dados do servidor para o navegador, simulação banco de dados
    idade = "35"
    #criar informações dentro de um dicionário e passar o nome do docionário como parâmetro dentro da função
    #como boa prática o dicionário neste caso recebe o nome de context, mas pode ser qualquer nome
    inf_dic = {
        "usuario": usuario,
        "idade": idade
    }
    return render_template("index.html", inf_dic=inf_dic)#passagem de parâmetro explícito com parâmetro da função
                                                         #com o mesmo nome da variável criada "usuário", fazer para cada variável

#nova rota criada
@app.route("/contato/")
def nova_renderizar(): #não pode haver 2 rotas com a mesma função
    return "outra view"