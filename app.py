from collections import defaultdict

extrato_despesas = []

def adicionar_despesa():
    despesa = {}
    despesa["nome"] = input("Digite o nome da despesa:\n")
    despesa["valor"] = float(input("Digite o valor gasto:\n"))
    despesa["descricao"] = input("Digite a descrição da despesa:\n")
    extrato_despesas.append(despesa)
    print("Despesa adicionada com sucesso!")

def listar_extrato():
    print(f"{"ID".ljust(5)} | {"Gasto"}")
    for i, item in enumerate(extrato_despesas, start=1):
        print(f"{str(i).ljust(5)} | {item["nome"]} - R$ {item["valor"]:.2f} - {item["descricao"]}")

def exibir_relatório_extrato():
    soma_descricao = defaultdict(float)
    
    for item in extrato_despesas:
        soma_descricao[item["descricao"]] += item["valor"]

    relatorio_itens = dict(soma_descricao)
    print(relatorio_itens)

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
    0. Sair""")
    
    opcao = int(input("Digite a opção desejada:\n"))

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
        case 0:
            break

