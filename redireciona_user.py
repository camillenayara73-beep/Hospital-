#Importa as bibliotecas criadas por mim para melhor leitura do código
import funcionario, estoque, transacao

#criei uma função que direciona o usuário pra função devida de cada biblioteca
def direciona_user():
    # dá print no identificador da tela, e delimita as opções para o usuário escolher
    #implementação futura com o GUI envolverá Páginas diferentes e um dropdown pra selecionar
    print("Menu Principal: ")
    print("1 - Gerenciar funcionários / 2 - Estoque / 3 - Transações  / 4 - sair:")
    while True:
        #irá tentar opcao até chegar no case 4 (que pode ser atingido nessa janela apenas)

        try:
            opcao = input("Digite o número da opção: ")

            match opcao:
                case '1':
                    funcionario.gerenciar_funcionarios()
                case '2':
                    estoque.gerenciar_estoque()
                case '3':
                    transacao.gerenciar_transacoes()
                case '4':
                    break
                case _:
                    print("Opção inválida!")
        except Exception as e:
            print(f"Ocorreu um erro: {e}")

direciona_user()