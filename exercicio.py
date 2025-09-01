# CONTROLE DE LISTA DE COMPRAS

def exibir_menu():
    print("=== LISTA DE COMPRAS ===")
    print("1- Adicionar item")
    print("2- Remover item")
    print("3- Mostrar lista ")
    print("4- Sair")

lista_compras = []  # Criando lista

while True:
    exibir_menu()
    opcao = input("Digite sua opção: ")


    match opcao:
        case "1":
            item = input("Digite o item que deseja adicionar: ")
            lista_compras.append(item)
            print(f" '{item}' adicionado à lista")
        case "2":
            item = input("Digite o item que deseja remover")
            if item in lista_compras:
                lista_compras.remove(item)
                print(f" '{item}' removido da lista")
            else:
                print(f" '{item}' não está na lista")
        case "3":
            if lista_compras:
                print("\nItens na lista")
                for i, item in enumerate(lista_compras, start=1):
                    print(f"{i}. {item}")
            else:
                print("A lista está vazia")
        case "4":
            print("Programa encerrado")
            break
        case _:
            print("Opção não encontrada! Tente novamente.")