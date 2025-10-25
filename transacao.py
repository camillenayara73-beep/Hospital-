database = "transacoes.txt"

def ler_transacoes():
    transacoes = []
    with open(database, 'r') as f:
        for line in f:
            if line.startswith('#'):
                continue
            dados = line.strip().split(", ")
            transacoes.append(dados)
    return transacoes

def salvar_transacoes(transacoes):
    with open(database, 'r') as f:
        linhas = f.readlines()

    with open(database, 'w') as f:
        for linha in linhas:
            if linha.startswith("Transações"):
                f.write(linha)
                break
            f.write(linha)
        for transacao in transacoes:
            f.write(", ".join(transacao) + "\n")

def adicionar_transacao():
    id = input("Digite o ID da transação: ")
    produto = input("Digite o nome do produto: ")
    quantidade = input("Digite a quantidade: ")
    data = input("Digite a data da transação: ")
    return [id, produto, quantidade, data]

def gerenciar_transacoes():
    transacoes = ler_transacoes()
    print("Aba Transação: ")
    opcao = input("1 - Adicionar Transação / 2 - Exibir transações / 3 - Voltar: ")

    match opcao:

        case '1':
            transacao = adicionar_transacao()
            transacoes.append(transacao)
            salvar_transacoes(transacoes)
        case '2':
            for t in transacoes:
                print(f"ID: {t[0]}, Produto: {t[1]}, Quantidade: {t[2]}, Data: {t[3]}")
        case '3':
            return
        case _ :
            print("Opção inválida.")