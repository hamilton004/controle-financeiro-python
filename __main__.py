from receita import *   
import tabela
from rich import print,panel
import os
def limpar():
    os.system("cls" if os.name=="nt" else "clear")
def menu():

 print(panel.Panel("1 - Adicionar receita\n2 - Adicionar despesa\n3 - Listar movimentações\n4 - Ver saldo atual\n5 - Remover movimentação\n6 - Historico de removidos\n7- Sair""",title="CONTROLE FINACEIRO",width=40,style="white on black"))
while True:
    
    try:
        limpar()
        menu()
        opcao = int(input("Digite a opção desejada: "))
        match opcao:
            case 1:
                valor = float(input("Digite o valor do dinheiro adicionado a sua conta: "))
                descricao = input("Digite o tipo da movimentação:EX: Salário, venda, etc: ")
                entrada(descricao = descricao, valor = valor)

            case 2:
                valor = float(input("Digite o valor da despesa da sua conta: "))
                descricao = input("Digite o tipo da movimentação:EX: Aluguel, compra, etc: ")
                despesa(descricao = descricao, valor =  valor)
            case 3:
                dados = listar_movimentacoes()
                tabela.mostrar_tabela(dados,"MOVIMENTAÇÕES")
            case 4:
                saldo_atual()
            case 5:
                remover_mov = int(input("Digite o ID da movimentação que deseja remover: "))
                remover_movimentacao(remover_mov)
        
            case 6:
                dados = carregar_removidos()
                tabela.mostrar_tabela(dados,"HISTÓRICO")
            case _ :
                print('[red]opção inválida. Tente novamente![/]')
    except: 
        print('entrada inválida!')        

    finally:
        input('pressione enter para continuar...')