#inicia uma forma de registro "persistente" com o arquivo .txt
database = "funcionarios.txt"


def ler_funcionarios():
    #cria uma lista vazia que será populada pelas informações contidas em database
    funcionarios = []
    with open(database, 'r') as f:
        for line in f:
            #para cada linha dentro de database, pule a linha que começa om "#"
            if line.startswith("#"):
                continue
            #uma vez feito isso, tira espaço do começo e do fim de cada uma das palavras divididas em uma lista com o separador ","
            dados = line.strip().split(", ")
            if len(dados) == 3:
                #se tiver 3 palavras dentro de dados, define um dicionário em funcionario com as chaves id,nome,cargo e append ele em funcionarios[]
                funcionario = {
                    'id': dados[0],
                    'nome': dados[1],
                    'cargo': dados[2]
                }
                funcionarios.append(funcionario)
    #depois lê funcionarios
    return funcionarios

def salvar_funcionarios(funcionarios):
    #Lê todas as linhas em funcionario e adiciona em database 
    with open(database, 'w') as f:
        for func in funcionarios:
            f.write(f"{func['id']}, {func['nome']}, {func['cargo']}\n")


def adicionar_funcionario():
    # coloca todas as linhas de funcionarios em funcionarios
    funcionarios = ler_funcionarios()

    #faz um loop para verificar se ID informado já existe em funcionarios
    while True:
        id = input("Digite o ID do funcionário: ")
        for k in funcionarios:
            if k['id'] == id:
                print("Id já existe, tente novamente.")
                break
        # Executado só se o 'for' não teve 'break'
        else:  
            break
    nome = input("Digite o nome do funcionário: ")
    cargo = input("Digite o cargo do funcionário: ")
    return {'id': id, 'nome': nome, 'cargo': cargo}

def gerenciar_funcionarios():
    funcionarios = ler_funcionarios()
    print("Aba funcionários:")
    
    while True:
        try:
            opcao = input("1 - Adicionar / 2 - Atualizar / 3 - Deletar / 4 - Exibir / 5 - Voltar: ")
            match opcao:
                case '1':
		        #armazena resultado de adicionar_funcionario() em funcionario, append esse valor na var funcionarios e transmite esse valor pra salvar_funcionarios()
                    funcionario = adicionar_funcionario()
                    funcionarios.append(funcionario)
                    salvar_funcionarios(funcionarios)
                case '2':
		        #pergunta id pra atualizar, se existe atualiza, se não imprime mensagem de erro e salva funcionario
                    id_atualizar = input("Digite o ID do funcionário a ser atualizado: ")
                    for f in funcionarios:
                        if f['id'] == id_atualizar:
                            f['nome'] = input("Novo nome: ")
                            f['cargo'] = input("Novo cargo: ")
                            break
                    else:
                        print("Funcionário não encontrado.")
                    salvar_funcionarios(funcionarios)
                case '3':
                    #pergunta um id, se ele existir dentro do array, não salve na variável funcionarios, depois passa isso pra função salvar_funcionarios()
                    id_deletar = input("Digite o ID do funcionário a ser deletado: ")
                    funcionarios = [f for f in funcionarios if f['id'] != id_deletar]
                    salvar_funcionarios(funcionarios)
                case '4':
                    #imprime todos os funcionarios
                    for f in funcionarios:
                        print(f"ID: {f['id']}, Nome: {f['nome']}, Cargo: {f['cargo']}")
                case '5':
                    #volta pro anterior
                    break
                case _:
                    print("Opção inválida!")
        except Exception as e:
            print(f"Ocorreu um erro: {e}")