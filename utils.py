import utilitarios
from datetime import datetime
def novo_id():
    dados = utilitarios.carregar_dados()
    id_usado = [i["id"] for i in dados]
    id_novo = 1
    while id_novo in id_usado:
        id_novo += 1
    return id_novo
def hora_data():
    agora = datetime.now()
    return agora.strftime("%d-%m-%Y %H:%M:%S")

