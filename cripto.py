import requests 
import json
import pandas as pd
import asyncio
from datetime import datetime,timedelta
import time
import numpy as np
import matplotlib.pyplot as plt


class CryptoTraker:

    @staticmethod
    async def verifica_se_meianoite():

        data_atual = str(datetime.now())
        #print(data_atual)
        hora_atual = data_atual[11:-13]

        if hora_atual == '10':

            return True
        
        else:
            return False

    @staticmethod
    def salva_dados(dicionario):

        nome_arquivo = 'cotacoes.json'

        with open(nome_arquivo,'w') as arquivo:

            json.dump(dicionario,arquivo,indent=4,default=str)
    
    @staticmethod
    def recebe_dados():

        nome_arquivo = 'cotacoes.json'
        
        with open(nome_arquivo,'r') as arquivo:

            return json.load(arquivo)

    def __init__(self):

        self._lista_criptos = {'bitcoin':'BTC','dogecoin':'DOGE','etherium':'ETH','ouro':'XAU'}

        try:

            self._base_dados = CryptoTraker.recebe_dados()

        except FileNotFoundError:

            print("O arquivo json não foi encontrado, rode o código auxiliar 1!")

    async def coleta_dados(self):


            print("Coletando dados...")

            dados_cotacoes = requests.get('https://economia.awesomeapi.com.br/json/last/BTC-BRL,DOGE-BRL,ETH-BRL,XAU-BRL')
            cotacoes = dados_cotacoes.json()
            dados_btc = cotacoes['BTCBRL']
            dados_dog = cotacoes['DOGEBRL']
            dados_eth = cotacoes['ETHBRL']
            dados_gold = cotacoes['XAUBRL']

            self._base_dados['bitcoin']['data'].append(str(datetime.now()))
            self._base_dados['bitcoin']['valor'].append(dados_btc['bid'])

            self._base_dados['dogecoin']['data'].append(str(datetime.now()))
            self._base_dados['dogecoin']['valor'].append(dados_dog['bid'])

            self._base_dados['etherium']['data'].append(str(datetime.now()))
            self._base_dados['etherium']['valor'].append(dados_eth['bid'])

            self._base_dados['ouro']['data'].append(str(datetime.now()))
            self._base_dados['ouro']['valor'].append(dados_gold['bid'])

            CryptoTraker.salva_dados(self._base_dados)
            print("Dados coletados!")


    async def calcula_resumo_diario(self):

        if await CryptoTraker.verifica_se_meianoite() == True:

            valores_dia_bitcoin = list()
            valores_dia_dogecoin = list()
            valores_dia_etherium = list()
            valores_dia_ouro = list()

            resumo_diario = {'resumo bitcoin':{'valor medio':[],'valor minimo':[],'valor maximo':[]},
                             'resumo etherium':{'valor medio':[],'valor minimo':[],'valor maximo':[]},
                             'resumo dogecoin':{'valor medio':[],'valor minimo':[],'valor maximo':[]},
                             'resumo ouro':{'valor medio':[],'valor minimo':[],'valor maximo':[]}}

            data_atual = str(datetime.now())
            dia_atual = data_atual[8:-16]

            for i in range(len(self._base_dados['bitcoin']['data'])):

                if str(self._base_dados['bitcoin']['data'][i][8:-16]) == dia_atual:

                    valores_dia_bitcoin.append(float(self._base_dados['bitcoin']['valor'][i]))
                    
            for i in range(len(self._base_dados['etherium']['data'])):

                if str(self._base_dados['etherium']['data'][i][8:-16]) == dia_atual:

                    valores_dia_etherium.append(float(self._base_dados['etherium']['valor'][i]))

            for i in range(len(self._base_dados['dogecoin']['data'])):

                if str(self._base_dados['dogecoin']['data'][i][8:-16]) == dia_atual:

                    valores_dia_dogecoin.append(float(self._base_dados['dogecoin']['valor'][i]))

            for i in range(len(self._base_dados['ouro']['data'])):

                if str(self._base_dados['ouro']['data'][i][8:-16]) == dia_atual:

                    valores_dia_ouro.append(float(self._base_dados['ouro']['valor'][i]))

            resumo_diario['resumo bitcoin']['valor medio'].append(np.mean(np.array(valores_dia_bitcoin)))
            resumo_diario['resumo bitcoin']['valor minimo'].append(np.min(np.array(valores_dia_bitcoin)))
            resumo_diario['resumo bitcoin']['valor maximo'].append(np.max(np.array(valores_dia_bitcoin)))

            resumo_diario['resumo etherium']['valor medio'].append(np.mean(np.array(valores_dia_etherium)))
            resumo_diario['resumo etherium']['valor minimo'].append(np.min(np.array(valores_dia_etherium)))
            resumo_diario['resumo etherium']['valor maximo'].append(np.max(np.array(valores_dia_etherium)))

            resumo_diario['resumo dogecoin']['valor medio'].append(np.mean(np.array(valores_dia_dogecoin)))
            resumo_diario['resumo dogecoin']['valor minimo'].append(np.min(np.array(valores_dia_dogecoin)))
            resumo_diario['resumo dogecoin']['valor maximo'].append(np.max(np.array(valores_dia_dogecoin)))

            resumo_diario['resumo ouro']['valor medio'].append(np.mean(np.array(valores_dia_ouro)))
            resumo_diario['resumo ouro']['valor minimo'].append(np.min(np.array(valores_dia_ouro)))
            resumo_diario['resumo ouro']['valor maximo'].append(np.max(np.array(valores_dia_ouro)))

            nome_arquivp = f'resumo_dia_{dia_atual}.json'

            with open(nome_arquivp,'w') as arquivo:

                json.dump(resumo_diario,arquivo,indent=4,default=str)

            print(f'O resumo diário dos balanços das moedas bitcoin, dogecoin, etherium e ouro foram calculados, verifique o arquivo json no seu computador... \n segue abaixo os resumos: \n {resumo_diario}')

            

        else:

            print("Ainda não é meia noite!")
            return
    
    async def plota_grafico(self):
        
        # Cria uma figura e 4 subplots (2 linhas, 2 colunas)
        fig, axs = plt.subplots(2, 2, figsize=(12, 10))
        
        # Achatando o array de subplots para facilitar a iteração
        axs = axs.flatten()
        
        # Mapeamento para iterar de forma mais limpa
        criptos = ['bitcoin', 'etherium', 'dogecoin', 'ouro']
        
        for i, cripto in enumerate(criptos):
            x_axis = np.array(self._base_dados[cripto]['data'])
            y_axis = np.array(self._base_dados[cripto]['valor'])
            
            # Plota no subplot correto
            axs[i].plot(x_axis, y_axis, label=cripto.capitalize())
            axs[i].set_title(f'Gráfico do {cripto.capitalize()}')
            axs[i].set_xlabel('Datas')
            axs[i].set_ylabel('Valores')
            axs[i].grid(True, linestyle='--', alpha=0.6)
            axs[i].legend()

        # Ajusta o layout para evitar sobreposição de títulos e labels
        plt.tight_layout()
        
        print('Gráficos gerados com sucesso!')
        plt.show()

        

    async def alerta(self):

        data_atual = str(datetime.now())
        dia_atual = data_atual[8:-16]
        
        for i in range(len(self._base_dados['bitcoin']['valor'])):

            if self._base_dados['bitcoin']['data'][i][8:-16] == dia_atual:

                #nessa condição abaixo eu estou testando se o valor atual de cada item da lista de valores no bitcoin subiu ou diminuiu 10%
                if float(self._base_dados['bitcoin']['valor'][i]) >= (float(self._base_dados['bitcoin']['valor'][i - 1]) + float(self._base_dados['bitcoin']['valor'][i -1]) / 10) or float(self._base_dados['bitcoin']['valor'][i]) <= (float(self._base_dados['bitcoin']['valor'][i - 1]) + float(self._base_dados['bitcoin']['valor'][i -1]) / 10): 
                    
                    print(f'O Bitcoin subiu ou diminuiu 10% do seu valor!')
                    await self.plota_grafico()
        
        for i in range(len(self._base_dados['etherium']['valor'])):

            if self._base_dados['etherium']['data'][i][8:-16] == dia_atual:

                #nessa condição abaixo eu estou testando se o valor atual de cada item da lista de valores no etherium subiu ou diminuiu 10%
                if float(self._base_dados['etherium']['valor'][i]) >= (float(self._base_dados['etherium']['valor'][i - 1]) + float(self._base_dados['etherium']['valor'][i -1]) / 10) or float(self._base_dados['etherium']['valor'][i]) <= (float(self._base_dados['etherium']['valor'][i - 1]) + float(self._base_dados['etherium']['valor'][i -1] / 10)): 
                    
                    print(f'O etherium subiu ou diminuiu 10% do seu valor!')
                    await self.plota_grafico()

        for i in range(len(self._base_dados['dogecoin']['valor'])):

            if self._base_dados['dogecoin']['data'][i][8:-16] == dia_atual:

                #nessa condição abaixo eu estou testando se o valor atual de cada item da lista de valores no dogecoin subiu ou diminuiu 10%
                if float(self._base_dados['dogecoin']['valor'][i]) >= ((float(self._base_dados['dogecoin']['valor'][i - 1]) + float(self._base_dados['dogecoin']['valores'][i -1])) / 10) or float(self._base_dados['dogecoin']['valor'][i]) <= ((float(self._base_dados['dogecoin']['valor'][i - 1]) + float(self._base_dados['dogecoin']['valor'][i -1])) / 10): 
                    
                    print(f'O dogecoin subiu ou diminuiu 10% do seu valor!')
                    await self.plota_grafico()
        
        for i in range(len(self._base_dados['ouro']['valor'])):

            if self._base_dados['ouro']['data'][i][8:-16] == dia_atual:

                #nessa condição abaixo eu estou testando se o valor atual de cada item da lista de valores no ouro subiu ou diminuiu 10%
                if float(self._base_dados['ouro']['valor'][i]) >= ((float(self._base_dados['ouro']['valor'][i - 1]) + float(self._base_dados['ouro']['valor'][i -1])) / 10) or float(self._base_dados['ouro']['valor'][i]) <= ((float(self._base_dados['ouro']['valor'][i - 1]) + float(self._base_dados['ouro']['valor'][i -1])) / 10): 
                    
                    print(f'O Bitcoin subiu ou diminuiu 10% do seu valor')
                    await self.plota_grafico()
        
        
        #CRIAR TAMBÉM O MÉTODO 'SYSTEM_LOOP' QUE VAI SER O MÉTODO QUE VAI FICAR RODANDO O BOT DE FORMA ASSÍNCRONA COLETANDO DADOS E VERIFICANDO O HORÁRIO E CALCULANDO RESUMO DIÁRIO (utilizar asyncio.sleep())

    async def analise_diaria_loop(self):
        """Um loop independente para rodar a meia-noite."""
        while True:
            agora = datetime.now()
            proxima_meia_noite = agora.replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=1)
            tempo_para_esperar = (proxima_meia_noite - agora).total_seconds()
            
            print(f"[{agora.strftime('%H:%M:%S')}] Esperando {tempo_para_esperar:.0f} segundos para a meia-noite...")
            await asyncio.sleep(tempo_para_esperar)

            print(f"[{datetime.now().strftime('%H:%M:%S')}] Rodando análise diária!")
            # Execute as tarefas que precisam rodar em paralelo
            await asyncio.gather(
                self.calcula_resumo_diario(),
                self.plota_grafico(),
                self.alerta()
            )

    async def system_loop(self):
       
       print("Rodando o bot...")

       while True:

        print(f'coletando dados... {datetime.now()}')
        await self.coleta_dados()
        await asyncio.sleep(10) # aqui eu defino quanto tempo ele vai esperar para fazer uma nova iteração
        print("Dados coletados!")

        await self.calcula_resumo_diario()

        await self.alerta()

        await self.plota_grafico()


        
if __name__ == '__main__':

    print('rodou')

    CotacoesAnalista = CryptoTraker()

    asyncio.run(CotacoesAnalista.system_loop())
    




'''A ideia que eu tive pra resolver isso é o seguinte, como o método que faz conexão com a api tá funcionando eu poderia 
separar o problema em classes diferentes, usando essa classe pra fornecer os dados pra uma outra classe que vai fazer as análises'''

    

