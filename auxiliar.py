import json

def salva_dados(dicionario):

        nome_arquivo = 'cotacoes.json'

        with open(nome_arquivo,'w') as arquivo:

            json.dump(dicionario,arquivo,indent=4)


base_dados = {'bitcoin':{'data':[],'valor':[]},
            'dogecoin':{'data':[],'valor':[]},
            'etherium':{'data':[],'valor':[]},
            'ouro':{'data':[],'valor':[]}}
      
salva_dados(base_dados)
