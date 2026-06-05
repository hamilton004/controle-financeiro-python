from utilitarios import *
from utils import *

def entrada(descricao,valor):
    dados = carregar_dados()
    dados.append({"id": novo_id(),"Descricao":descricao, "tipo": "entrada", "valor": valor, "data": hora_data()})
    salvar_dados(dados)
  

def despesa(descricao,valor):
    dados = carregar_dados()
    dados.append({"id": novo_id(),"Descricao":descricao, "tipo": "saida", "valor": valor, "data": hora_data()})
    salvar_dados(dados)
   
    
def listar_movimentacoes():
    return carregar_dados()
  
def saldo_atual():
    dados = carregar_dados()
    saldo = sum(movimentacao["valor"] for movimentacao in dados if movimentacao["tipo"] == "entrada") - sum(movimentacao_menos["valor"] for movimentacao_menos in dados if movimentacao_menos["tipo"] == "saida")
    print(f"Saldo atual: {saldo}")

def remover_movimentacao(mov):
    dados = carregar_dados()
    removido = None

    for id in dados:
        if id["id"] == mov:
            removido = id
            dados.remove(id)
            break
    
    if removido:
        salvar_dados(dados)
        lista_removidos = carregar_removidos()
        lista_removidos.append(removido)
        salvar_removidos(lista_removidos)
        print(f'{removido} removido as: {hora_data()}')
        
    else:
        print('id nao encontrado')

    
def ver_historico():
    dados = carregar_removidos()
    if not dados:
        print('nenhum item removido')
        return
    print(dados)