from rich import print
from rich.table import Table
def mostrar_tabela(dados,titulo): 
    tabela = Table(
        title = titulo,
        show_lines=True,
        style  = "white on black",
        border_style="white on black",
        header_style="bold white on black",
        row_styles=["white on black"]
    )
    
    tabela.add_column("ID")
    tabela.add_column("DESCRIÇÃO")
    tabela.add_column("TIPO")
    tabela.add_column("VALOR")
    tabela.add_column("DATA")
    for item in dados:
        tabela.add_row(
            str(item.get("id", "")),
            (item.get("Descricao", "")),
            (item.get("tipo", "")),
            f"R${item.get('valor', 0)}",
            str(item.get("data", ""))
        )
    print(tabela)