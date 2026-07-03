from collections import defaultdict
from datetime import date, datetime
import calendar

formato_data = "%d/%m/%Y"
data_hoje = date.today()
mes_hoje = data_hoje.month

data_setembro = date(2026, 9, 14)
extrato_despesas = [{"nome": "Aluguel", "valor": 700, "descricao": "Contas", "data": date(2026, 2, 5).strftime(formato_data), "mes": 2}]


print(data_setembro.strftime("%B"))




def adicionar_despesa():
    despesa = {}
    despesa["nome"] = input("\nDigite o nome da despesa:\n")
    despesa["valor"] = float(input("\nDigite o valor gasto:\n"))
    despesa["descricao"] = input("\nDigite a descrição da despesa:\n")
    despesa["data"] = data_hoje.strftime(formato_data)
    extrato_despesas.append(despesa)
    data_obj = datetime.strptime(despesa["data"], formato_data)
    despesa["mes"] = data_obj.month
    print("Despesa adicionada com sucesso!")
    

def listar_extrato():
    print(f"{"ID".ljust(3)} | {"Gasto"}")
    for i, item in enumerate(extrato_despesas, start=1):
        print(f"{str(i).ljust(3)} | {item["nome"].ljust(20)} - R$ {item["valor"]:.2f} | {item["descricao"].ljust(25)} | {item["data"]}")

def exibir_relatório_extrato():
    soma_descricao = defaultdict(float)
    
    for item in extrato_despesas:
        soma_descricao[item["descricao"]] += item["valor"]

    relatorio_itens = dict(soma_descricao)
    print("RELATÓRIO DE GASTOS")
    for item in relatorio_itens:
        print(f"{item} | R$ {relatorio_itens[item]:.2f}")

def exibir_relatorio_mes():
    soma_descricao = defaultdict(float)

    meses = [calendar.month_name[i] for i in range(1, 13)]
    for i, mes in enumerate(meses, start=1):
        print(f"{str(i).ljust(3)} | {mes}")
    
    mes_escolhido = int(input("Digite o mês escolhido para ver o relatório:\n"))


    for item in extrato_despesas:
        if item["mes"] == mes_escolhido:
            soma_descricao[item['descricao']] += item['valor']
        else:
            print("Você não possui despesas para esse mês.")
        
    relatorio_itens = dict(soma_descricao)
    print("RELATÓRIO DE GASTOS")
    for item in relatorio_itens:
        print(f"{item} | R$ {relatorio_itens[item]:.2f}")

    

def atualizar_despesa():
    listar_extrato()
    escolha = int(input("Digite o ID da despesa que você quer atualizar:\n"))
    extrato_despesas[escolha-1]["nome"] = input("Digite o novo nome da despesa:\n")
    extrato_despesas[escolha-1]["valor"] = float(input("Digite o novo valor da despesa:\n"))
    extrato_despesas[escolha-1]["descricao"] = (input("Digite a nova descrição da despesa:\n"))
    print("Despesa atualizada com sucesso!")

def excluir_despesa():
    listar_extrato()
    escolha = int(input("Digite o ID da despesa que você quer excluir:\n"))
    extrato_despesas.pop(escolha-1)
    print("Despesa excluída com sucesso!")

while True:
    print("""\nControlador de Gastos
        
    1. Adicionar despesa
    2. Listar extrato
    3. Exibir relatório de despesas
    4. Atualizar despesa
    5. Excluir despesa
    6. Exibir relatório mensal
    0. Sair""")
    
    opcao = int(input("\nDigite a opção desejada:\n"))

    match opcao:
        case 1:
            adicionar_despesa()
        case 2:
            listar_extrato()
        case 3:
            exibir_relatório_extrato()
        case 4:
            atualizar_despesa()
        case 5:
            excluir_despesa()
        case 6:
            exibir_relatorio_mes()
        case 0:
            break

