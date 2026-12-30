# Sistema de Registro de Ocorrências em Python
# Projeto Final da INF032, evolução do projeto da INF029.

# Etapa 1: menu principal e validação da opção digitada.
# Etapa 2: registrar ocorrência, com código e datas automáticos.
# Etapa 3: listar resumido e consultar completo pelo código.
# Etapa 4: alterar dados e status, com histórico da mudança.
# Etapa 5: cancelar como exclusão lógica e buscar com filtros.
# Etapa 6: persistência em JSON, carregar ao abrir e salvar a cada mudança.
# Etapa 7: relatório por status e exportação para CSV.

# datetime fornece a data e a hora atuais para os registros.
# json grava e lê a lista de ocorrências no arquivo de dados.
# csv grava o relatório exportado para abrir em planilha.
from datetime import datetime
import csv
import json

STATUS_VALIDOS = ["Aberta", "Em andamento", "Concluída", "Cancelada", "Arquivada"]

# Nome do arquivo onde as ocorrências ficam salvas, ao lado do programa.
ARQUIVO_DADOS = "ocorrencias.json"

# Nome do arquivo do relatório exportado, ao lado do programa.
ARQUIVO_RELATORIO = "relatorio_ocorrencias.csv"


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
    salvar_ocorrencias(ocorrencias)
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
        exibir_resumo(ocorrencia)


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


# Lê um campo na alteração, mostrando o valor atual.
# Enter em branco mantém o valor, igual ao desenho da INF029.
def ler_campo_alteracao(rotulo, valor_atual):
    texto = input(f"{rotulo} [{valor_atual or '-'}]: ").strip()
    return texto if texto else valor_atual


# Oferece os status que o alterar pode aplicar, sem Cancelada,
# porque cancelar tem função própria com confirmação na Etapa 5.
# Devolve o status escolhido, ou o atual se a pessoa mantiver.
def escolher_status(status_atual):
    opcoes = ["Aberta", "Em andamento", "Concluída", "Arquivada"]
    print(f"Status atual: {status_atual}")
    for numero, status in enumerate(opcoes, start=1):
        print(f"{numero} - {status}")
    print("0 - Manter o status atual")

    while True:
        try:
            escolha = int(input("Novo status: "))
        except ValueError:
            print("Opção inválida. Digite um número.")
            continue
        if escolha == 0:
            return status_atual
        if 1 <= escolha <= len(opcoes):
            return opcoes[escolha - 1]
        print(f"Opção inválida. Escolha um número de 0 a {len(opcoes)}.")


# Altera os dados e o status de uma ocorrência pelo código.
# Registro cancelado ou arquivado é estado final de auditoria
# e não se altera. A data de atualização só renova se algo
# mudou de fato, e a mudança de status entra no histórico.
def alterar_ocorrencia(ocorrencias):
    print("\n--- Alterar ocorrência ---")

    if not ocorrencias:
        print("Nenhuma ocorrência registrada.")
        return

    # Mesmo laço do consultar: letra ou código inexistente
    # avisa e pede de novo, 0 volta ao menu.
    while True:
        try:
            codigo = int(input("Código da ocorrência (0 para voltar): "))
        except ValueError:
            print("Código inválido. Digite um número.")
            continue
        if codigo == 0:
            return
        ocorrencia = buscar_por_codigo(ocorrencias, codigo)
        if ocorrencia is None:
            print("Ocorrência não encontrada. Tente outro código.")
            continue
        break

    # Mostra o registro antes de editar, para conferir.
    exibir_ocorrencia(ocorrencia)

    if ocorrencia["status"] in ("Cancelada", "Arquivada"):
        print("Registro encerrado não pode ser alterado.")
        return

    print("Enter em branco mantém o valor atual.")
    novos = {
        "titulo": ler_campo_alteracao("Título", ocorrencia["titulo"]),
        "descricao": ler_campo_alteracao("Descrição", ocorrencia["descricao"]),
        "local": ler_campo_alteracao("Local", ocorrencia["local"]),
        "usuario_responsavel": ler_campo_alteracao(
            "Usuário responsável", ocorrencia["usuario_responsavel"]
        ),
        "observacao": ler_campo_alteracao("Observação", ocorrencia["observacao"]),
    }
    novo_status = escolher_status(ocorrencia["status"])

    # Compara antes de gravar: repetir o mesmo valor não é mudança.
    mudou = any(novos[campo] != ocorrencia[campo] for campo in novos)
    mudou_status = novo_status != ocorrencia["status"]

    if not mudou and not mudou_status:
        print("Nada foi alterado.")
        return

    ocorrencia.update(novos)

    # O histórico grava só a mudança de status, com a observação
    # da mudança, como desenhado na Etapa 0.
    if mudou_status:
        observacao = input("Observação da mudança de status: ").strip()
        ocorrencia["status"] = novo_status
        ocorrencia["historico"].append(
            {
                "data": data_atual(),
                "status": novo_status,
                "observacao": observacao or "-",
            }
        )

    ocorrencia["data_atualizacao"] = data_atual()
    salvar_ocorrencias(ocorrencias)
    print("Ocorrência alterada com sucesso.")
    exibir_ocorrencia(ocorrencia)


# Mostra uma ocorrência em resumo, no mesmo formato da listagem.
# A busca com filtros reaproveita este resumo no resultado.
def exibir_resumo(ocorrencia):
    print(
        f"{ocorrencia['codigo']} - {ocorrencia['titulo']} "
        f"[{ocorrencia['status']}] "
        f"responsável: {ocorrencia['usuario_responsavel']} "
        f"criada em {ocorrencia['data_criacao']}"
    )


# Cancela uma ocorrência pelo código, como exclusão lógica:
# só o status muda para Cancelada e o registro continua na
# lista, visível na listagem, para auditoria. Pede confirmação
# e observação, que entra no histórico do cancelamento.
def cancelar_ocorrencia(ocorrencias):
    print("\n--- Cancelar ocorrência ---")

    if not ocorrencias:
        print("Nenhuma ocorrência registrada.")
        return

    # Mesmo laço das outras etapas: letra ou código inexistente
    # avisa e pede de novo, 0 volta ao menu.
    while True:
        try:
            codigo = int(input("Código da ocorrência (0 para voltar): "))
        except ValueError:
            print("Código inválido. Digite um número.")
            continue
        if codigo == 0:
            return
        ocorrencia = buscar_por_codigo(ocorrencias, codigo)
        if ocorrencia is None:
            print("Ocorrência não encontrada. Tente outro código.")
            continue
        break

    exibir_ocorrencia(ocorrencia)

    # Cancelada e Arquivada são estados finais, sem restauração.
    if ocorrencia["status"] in ("Cancelada", "Arquivada"):
        print("Registro encerrado não pode ser cancelado.")
        return

    # Confirmação com freio: resposta inválida pede de novo.
    while True:
        resposta = input("Confirma o cancelamento? (s/n): ").strip().lower()
        if resposta in ("s", "n"):
            break
        print("Resposta inválida. Digite s ou n.")

    if resposta == "n":
        print("Cancelamento não realizado.")
        return

    observacao = input("Observação do cancelamento: ").strip()
    ocorrencia["status"] = "Cancelada"
    ocorrencia["historico"].append(
        {
            "data": data_atual(),
            "status": "Cancelada",
            "observacao": observacao or "-",
        }
    )
    ocorrencia["data_atualizacao"] = data_atual()
    salvar_ocorrencias(ocorrencias)
    print("Ocorrência cancelada com sucesso.")


# Mostra o resultado de um filtro no resumo da listagem,
# avisando quando nenhuma ocorrência combina.
def exibir_resultado(resultado):
    if not resultado:
        print("Nenhuma ocorrência combina com o filtro.")
        return
    for ocorrencia in resultado:
        exibir_resumo(ocorrencia)


# Busca ocorrências com filtro por status, por responsável
# ou por texto no título e na descrição. Responsável e texto
# comparam sem diferenciar maiúsculas de minúsculas.
def buscar_e_filtrar(ocorrencias):
    print("\n--- Buscar e filtrar ---")

    if not ocorrencias:
        print("Nenhuma ocorrência registrada.")
        return

    print("1 - Filtrar por status")
    print("2 - Filtrar por usuário responsável")
    print("3 - Buscar texto no título ou na descrição")
    print("0 - Voltar")

    while True:
        try:
            opcao = int(input("Escolha o filtro: "))
        except ValueError:
            print("Opção inválida. Digite um número.")
            continue
        if 0 <= opcao <= 3:
            break
        print("Opção inválida. Escolha um número de 0 a 3.")

    if opcao == 0:
        return

    if opcao == 1:
        # Aqui entram os cinco status, incluindo Cancelada,
        # porque filtrar é onde o registro cancelado se acha.
        for numero, status in enumerate(STATUS_VALIDOS, start=1):
            print(f"{numero} - {status}")
        while True:
            try:
                escolha = int(input("Status: "))
            except ValueError:
                print("Opção inválida. Digite um número.")
                continue
            if 1 <= escolha <= len(STATUS_VALIDOS):
                break
            print(f"Opção inválida. Escolha um número de 1 a {len(STATUS_VALIDOS)}.")
        status = STATUS_VALIDOS[escolha - 1]
        resultado = [o for o in ocorrencias if o["status"] == status]
    elif opcao == 2:
        responsavel = ler_texto_obrigatorio("Usuário responsável: ").lower()
        resultado = [
            o for o in ocorrencias
            if o["usuario_responsavel"].lower() == responsavel
        ]
    else:
        texto = ler_texto_obrigatorio("Texto para buscar: ").lower()
        resultado = [
            o for o in ocorrencias
            if texto in o["titulo"].lower() or texto in o["descricao"].lower()
        ]

    exibir_resultado(resultado)


# Carrega as ocorrências do arquivo JSON ao abrir o programa.
# Arquivo que ainda não existe é a primeira abertura: começa
# vazio, sem erro. Arquivo corrompido avisa e começa vazio,
# para o programa não travar na abertura.
def carregar_ocorrencias():
    try:
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, OSError):
        print("Não foi possível ler o arquivo de dados. Começando vazio.")
        return []


# Salva a lista inteira no arquivo JSON, formatado e com os
# acentos legíveis. É chamado depois de cada mudança, então
# fechar o programa de repente não perde registro nenhum.
def salvar_ocorrencias(ocorrencias):
    try:
        with open(ARQUIVO_DADOS, "w", encoding="utf-8") as arquivo:
            json.dump(ocorrencias, arquivo, ensure_ascii=False, indent=2)
    except OSError:
        print("Não foi possível salvar o arquivo de dados.")


# Exporta as ocorrências para um arquivo CSV, com cabeçalho e
# uma linha por registro. O separador é ponto e vírgula, que é
# o que o Excel em português abre já separado em colunas, e a
# codificação leva a marca do utf-8 para os acentos abrirem
# certos. O histórico fica de fora, porque é uma lista dentro
# do registro e planilha não guarda isso bem.
def exportar_csv(ocorrencias):
    try:
        with open(ARQUIVO_RELATORIO, "w", encoding="utf-8-sig", newline="") as arquivo:
            escritor = csv.writer(arquivo, delimiter=";")
            escritor.writerow(["Código", "Título", "Descrição", "Local",
                               "Usuário responsável", "Status", "Observação",
                               "Data de criação", "Data de atualização"])
            for ocorrencia in ocorrencias:
                escritor.writerow([ocorrencia["codigo"], ocorrencia["titulo"],
                                   ocorrencia["descricao"], ocorrencia["local"],
                                   ocorrencia["usuario_responsavel"],
                                   ocorrencia["status"], ocorrencia["observacao"],
                                   ocorrencia["data_criacao"],
                                   ocorrencia["data_atualizacao"]])
        print(f"Relatório exportado para {ARQUIVO_RELATORIO}.")
    except OSError:
        print("Não foi possível exportar o relatório.")


# Mostra o relatório resumido: total de registros e a
# quantidade em cada status, incluindo os zerados, para a
# leitura ficar completa. No fim pergunta se quer exportar.
def exibir_relatorio(ocorrencias):
    if not ocorrencias:
        print("Nenhuma ocorrência registrada.")
        return

    print("\n--- Relatório de ocorrências ---")
    print(f"Total de registros: {len(ocorrencias)}")
    for status in STATUS_VALIDOS:
        quantidade = 0
        for ocorrencia in ocorrencias:
            if ocorrencia["status"] == status:
                quantidade += 1
        print(f"{status}: {quantidade}")

    while True:
        resposta = input("Exportar para CSV? (s/n): ").strip().lower()
        if resposta == "s":
            exportar_csv(ocorrencias)
            break
        elif resposta == "n":
            break
        else:
            print("Responda s ou n.")


# Ponto de entrada do programa.
def main():
    # Carrega as ocorrências salvas, para fechar e reabrir
    # o programa sem perder os registros.
    ocorrencias = carregar_ocorrencias()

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
            alterar_ocorrencia(ocorrencias)
        elif opcao == 5:
            cancelar_ocorrencia(ocorrencias)
        elif opcao == 6:
            buscar_e_filtrar(ocorrencias)
        elif opcao == 7:
            exibir_relatorio(ocorrencias)


# Só roda o programa quando o arquivo é executado diretamente,
# e não quando ele é importado por outro arquivo.
if __name__ == "__main__":
    main()
