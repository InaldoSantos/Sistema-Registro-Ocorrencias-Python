# Sistema de Registro de Ocorrências em Python
# Projeto Final da INF032, evolução do projeto da INF029.

# Etapa 1: menu principal e validação da opção digitada.
# Etapa 2: registrar ocorrência, com código e datas automáticos.
# Etapa 3: listar resumido e consultar completo pelo código.

# datetime fornece a data e a hora atuais para os registros.
from datetime import datetime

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


# Devolve a data e a hora atuais em texto, no formato ano-mês-dia hora:minuto.
# Esse formato ordena bem como texto e lê fácil no arquivo JSON.
def data_atual():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


# Lê um campo obrigatório: enquanto vier vazio ou só com espaços,
# avisa e pede de novo. O strip remove os espaços das pontas.
def ler_texto_obrigatorio(rotulo):
    while True:
        texto = input(rotulo).strip()
        if texto:
            return texto
        print("Este campo é obrigatório. Digite um valor.")


# Calcula o próximo código: o maior código existente mais um.
# Assim o código nunca se repete, mesmo depois de cancelar registros.
def proximo_codigo(ocorrencias):
    if not ocorrencias:
        return 1
    return max(ocorrencia["codigo"] for ocorrencia in ocorrencias) + 1


# Registra uma nova ocorrência na lista.
# Título, descrição, local e responsável são obrigatórios.
# Observação é opcional, status nasce Aberta e as datas são automáticas.
def registrar_ocorrencia(ocorrencias):
    print("\n--- Registrar ocorrência ---")

    # Coleta os dados da pessoa, validando os campos obrigatórios.
    titulo = ler_texto_obrigatorio("Título: ")
    descricao = ler_texto_obrigatorio("Descrição: ")
    local = ler_texto_obrigatorio("Local: ")
    responsavel = ler_texto_obrigatorio("Usuário responsável: ")
    observacao = input("Observação (opcional): ").strip()

    # Monta o dicionário da ocorrência, no formato da Etapa 0.
    agora = data_atual()
    ocorrencia = {
        "codigo": proximo_codigo(ocorrencias),
        "titulo": titulo,
        "descricao": descricao,
        "local": local,
        "usuario_responsavel": responsavel,
        "status": "Aberta",
        "observacao": observacao,
        "data_criacao": agora,
        "data_atualizacao": agora,
        "historico": [],
    }

    # Guarda na lista e confirma mostrando o código gerado.
    ocorrencias.append(ocorrencia)
    print(f"Ocorrência {ocorrencia['codigo']} registrada com sucesso.")


# Procura uma ocorrência pelo código e devolve o dicionário dela,
# ou None quando não existe registro com esse código.
# O dicionário devolvido é o mesmo que está na lista, então quem
# altera ou cancela nas próximas etapas mexe direto nele.
def buscar_por_codigo(ocorrencias, codigo):
    for ocorrencia in ocorrencias:
        if ocorrencia["codigo"] == codigo:
            return ocorrencia
    return None


# Mostra uma ocorrência completa, campo a campo.
# Observação vazia aparece como traço, em vez de linha em branco.
def exibir_ocorrencia(ocorrencia):
    print(f"Código: {ocorrencia['codigo']}")
    print(f"Título: {ocorrencia['titulo']}")
    print(f"Descrição: {ocorrencia['descricao']}")
    print(f"Local: {ocorrencia['local']}")
    print(f"Usuário responsável: {ocorrencia['usuario_responsavel']}")
    print(f"Status: {ocorrencia['status']}")
    print(f"Observação: {ocorrencia['observacao'] or '-'}")
    print(f"Data de criação: {ocorrencia['data_criacao']}")
    print(f"Data de atualização: {ocorrencia['data_atualizacao']}")

    # O histórico só aparece quando já tem alteração registrada.
    if ocorrencia["historico"]:
        print("Histórico de status:")
        for item in ocorrencia["historico"]:
            print(f"  {item['data']}: {item['status']} - {item['observacao']}")


# Lista as ocorrências em resumo: código, título, status,
# responsável e data de criação. O detalhe completo fica no
# consultar. Registro cancelado continua aparecendo, com o
# status visível, porque a exclusão é lógica e vale para auditoria.
def listar_ocorrencias(ocorrencias):
    print("\n--- Ocorrências registradas ---")

    # Lista vazia avisa, em vez de não mostrar nada.
    if not ocorrencias:
        print("Nenhuma ocorrência registrada.")
        return

    for ocorrencia in ocorrencias:
        print(
            f"{ocorrencia['codigo']} - {ocorrencia['titulo']} "
            f"[{ocorrencia['status']}] "
            f"responsável: {ocorrencia['usuario_responsavel']} "
            f"criada em {ocorrencia['data_criacao']}"
        )


# Consulta uma ocorrência pelo código e mostra o registro completo.
# Letra ou código inexistente avisa e pede de novo; 0 volta ao menu.
def consultar_ocorrencia(ocorrencias):
    print("\n--- Consultar ocorrência ---")

    # Sem nenhum registro, avisa e volta, sem prender no laço.
    if not ocorrencias:
        print("Nenhuma ocorrência registrada.")
        return

    while True:
        # Mesmo cuidado do menu: letra não pode quebrar o programa.
        try:
            codigo = int(input("Código da ocorrência (0 para voltar): "))
        except ValueError:
            print("Código inválido. Digite um número.")
            continue

        # Zero é a saída do laço, de volta ao menu.
        if codigo == 0:
            return

        ocorrencia = buscar_por_codigo(ocorrencias, codigo)
        if ocorrencia is None:
            print("Ocorrência não encontrada. Tente outro código.")
            continue

        exibir_ocorrencia(ocorrencia)
        return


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
            registrar_ocorrencia(ocorrencias)
        elif opcao == 2:
            listar_ocorrencias(ocorrencias)
        elif opcao == 3:
            consultar_ocorrencia(ocorrencias)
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
