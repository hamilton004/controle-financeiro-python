import json
import os


arquivo = "controle_financeiro.json"
def carregar_dados():
    if not os.path.exists(arquivo):
        with open(arquivo, "w", encoding="utf-8") as arq:
            json.dump([], arq)
        return []
    try:
        with open(arquivo, "r", encoding="utf-8") as arq :
            return json.load(arq)
    except json.JSONDecodeError:
        with open(arquivo, "w", encoding="utf-8") as arq:
            json.dump([], arq)
        return []
           
def salvar_dados(dados):
    with open(arquivo, "w", encoding="utf-8") as arq:
        json.dump(dados, arq, indent=4, ensure_ascii=False)




arquivo_removido= "dados_removidos.json"
def carregar_removidos():
    if not os.path.exists(arquivo_removido):
        with open(arquivo_removido,"w", encoding="utf-8") as arq:
            json.dump([],arq)
        return[]
    
    try: 
        with open(arquivo_removido,"r", encoding="utf-8") as arq:
            return json.load(arq)
        
    
    except json.JSONDecodeError:
        with open(arquivo_removido,"w",encoding="utf-8") as arq:
            json.dump([],arq)
        return[]    

def salvar_removidos(dados):
    with open(arquivo_removido,"w", encoding="utf-8") as arq:
        json.dump(dados,arq,indent=4,ensure_ascii=False)
