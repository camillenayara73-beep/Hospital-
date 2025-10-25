database = "estoque.txt"

def ler_estoque():
    estoque = []
    with open(database, 'r') as f:
        for line in f:
            if line.startswith("#"):
                continue
            dados = line.strip().split(", ")
            estoque.append(dados)
    return estoque

def salvar_estoque(estoque):
    with open(database, 'r') as f:
        linhas = f.readlines()

    with open(database, 'w') as f:
        for linha in linhas:
            if linha.startswith("# Estoque"):
                f.write(linha)
                break
            f.write(linha)
        for item in estoque:
            f.write(", ".join(item) + "\n")

def adicionar_item():
    id = input("Digite o ID do produto: ")
    nome = input("Digite o nome do produto: ")
    quantidade = input("Digite a quantidade do produto: ")
    return [id, nome, quantidade]

def gerenciar_estoque():
    estoque = ler_estoque()
    print("Aba Estoque: ")
    opcao = input(" \n 1 - Adicionar Produto / 2 - Atualizar Produto / 3 - Deletar Produto / 4 - Exibir Estoque / 5 - Voltar:  ")
    match opcao: 
        case '1':
            item = adicionar_item()
            estoque.append(item)
            salvar_estoque(estoque)

        case '2':
            id = input("Digite o ID do produto a ser atualizado: ")
            for e in estoque:
                if e[0] == id:
                    e[1] = input("Novo nome: ")
                    e[2] = input("Nova quantidade: ")
                    break
            salvar_estoque(estoque)

        case '3':
            id = input("Digite o ID do produto a ser deletado: ")
            estoque = [e for e in estoque if e[0] != id]
            salvar_estoque(estoque)

        case '4':
            for e in estoque:
                print(f"ID: {e[0]}, Produto: {e[1]}, Quantidade: {e[2]}")

        case '5':
            return
        
        case _:
            print("Opção inválida!")