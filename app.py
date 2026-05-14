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

def atualizar_despesa():
    listar_extrato()
    escolha = int(input("Digite o ID da despesa que você quer atualizar:\n"))
    extrato_despesas[escolha-1]["nome"] = input("Digite o nome da despesa:\n")
    print("Despesa atualizada com sucesso!")

while True:
    print("""\nControlador de Gastos
        
        1. Adicionar despesa
        2. Listar extrato
        3. Atualizar despesa
        4. Excluir despesa""")
    
    opcao = int(input("Digite a opção desejada:\n"))

    match opcao:
        case 1:
            adicionar_despesa()
        case 2:
            listar_extrato()
        case 3:
            atualizar_despesa()
        case 4:
            pass
        case 0:
            break

