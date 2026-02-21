#em toda importação a ide vai no local indicado tentar importar o que foi pedido, então o que foi pedido 
#tem que existir préviamente para ser importado

#importar do arquivo do projeto, o módulo (app) que inicia a aplicação
from nome_do_projeto import app

#rodar o app somente dentro do arquivo do mesmo nome do arquivo
if __name__ == "__main__" :
    app.run(debug=True) #atualizar automáticamente após cada alteração