from datetime import datetime

data_atual = str(datetime.now())
print(data_atual)
hora_atual = data_atual[11:-13]

print(f'horário atual: {hora_atual}')

dia_atual = data_atual[5:-19]

print(f'dia atual: {dia_atual}')