# Sistema de Registro de Ocorrências em Python
# Projeto Final da INF032, evolução do projeto da INF029.

# Etapa 1: menu principal e validação da opção digitada.

STATUS_VALIDOS = ["Aberta", "Em andamento", "Concluída", "Cancelada", "Arquivada"]

# Nome do arquivo onde as ocorrências serão salvas, na Etapa 6.
ARQUIVO_DADOS = "ocorrencias.json"


# Mostra o menu, lê a opção e só devolve um número válido.
def exibir_menu():
    # O laço repete até a pessoa digitar uma opção válida.
    while True:
        print("\n=== Sistema de Registro de Ocorrências ===")
        print("1 - Registrar ocorrência")
        print("2 - Listar ocorrências")
        print("3 - Consultar ocorrência")
        print("4 - Alterar ocorrência")
        print("5 - Cancelar ocorrência")
        print("6 - Buscar e filtrar")
        print("7 - Relatório")
        print("0 - Sair")

        # input devolve texto, então int() converte para número.
        # Se a conversão falhar, o except avisa em vez de quebrar.
        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Opção inválida. Digite um número do menu.")
            continue

        # Número válido, mas fora do menu, também pede de novo.
        if opcao < 0 or opcao > 7:
            print("Opção inválida. Escolha um número de 0 a 7.")
            continue

        # Chegando aqui, a opção está garantida entre 0 e 7.
        return opcao


# Ponto de entrada do programa.
def main():
    # Lista que vai guardar as ocorrências durante a execução.
    ocorrencias = []

    # Laço principal: mostra o menu até a pessoa escolher sair.
    while True:
        opcao = exibir_menu()

        # Cada opção chama a sua função nas próximas etapas.
        if opcao == 0:
            print("Encerrando o sistema. Até logo.")
            break
        elif opcao == 1:
            print("Registrar: entra na Etapa 2.")
        elif opcao == 2:
            print("Listar: entra na Etapa 3.")
        elif opcao == 3:
            print("Consultar: entra na Etapa 3.")
        elif opcao == 4:
            print("Alterar: entra na Etapa 4.")
        elif opcao == 5:
            print("Cancelar: entra na Etapa 5.")
        elif opcao == 6:
            print("Buscar e filtrar: entra na Etapa 5.")
        elif opcao == 7:
            print("Relatório: entra na Etapa 7.")


# Só roda o programa quando o arquivo é executado diretamente,
# e não quando ele é importado por outro arquivo.
if __name__ == "__main__":
    main()
