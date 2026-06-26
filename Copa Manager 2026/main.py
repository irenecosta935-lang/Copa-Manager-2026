from persistencia import (
    carregar_selecoes, salvar_selecoes,
    carregar_jogadores, salvar_jogadores,
    carregar_partidas, salvar_partidas
)
from selecoes import (
    obter_nova_selecao, listar_selecoes, buscar_por_nome,
    filtrar_por_grupo, filtrar_por_confederacao, ordenar_por_atributo,
    buscar_selecao_por_id
)
from jogadores import (
    obter_novo_jogador, listar_jogadores,
    filtrar_jogadores_por_posicao, filtrar_jogadores_por_idade,
    filtrar_jogadores_por_selecao, jogadores_da_selecao,
    nomes_dos_jogadores, filtrar_atacantes_com_mais_de,
    total_de_gols, media_de_idade, artilheiro
)
from partidas import (
    obter_nova_partida, listar_partidas, filtrar_partidas_por_fase,
    total_de_gols_partidas, media_de_gols_por_partida, gerar_classificacao
)
from utils import ler_inteiro, mostrar_titulo

CAMINHO_SELECOES = "selecoes.txt"
CAMINHO_JOGADORES = "jogadores.txt"
CAMINHO_PARTIDAS = "partidas.txt"


def main():

    selecoes = carregar_selecoes(CAMINHO_SELECOES)
    jogadores = carregar_jogadores(CAMINHO_JOGADORES)
    partidas = carregar_partidas(CAMINHO_PARTIDAS)

    opcao = mostrar_menu(selecoes, jogadores, partidas)

    while opcao != 0:

        if opcao == 1:
            nova_selecao = obter_nova_selecao(selecoes)
            selecoes.append(nova_selecao)
            sucesso()

        elif opcao == 2:
            ordenadas = pedir_ordenacao_selecoes(selecoes)
            listar_selecoes(ordenadas)

        elif opcao == 3:
            texto = input("Nome ou parte: ")
            encontradas = buscar_por_nome(selecoes, texto)
            listar_selecoes(encontradas)

        elif opcao == 4:
            filtradas = pedir_filtro_selecoes(selecoes)
            listar_selecoes(filtradas)

        elif opcao == 5:
            novo_jogador = obter_novo_jogador(jogadores, selecoes)
            jogadores.append(novo_jogador)
            sucesso()

        elif opcao == 6:
            ordenados = pedir_ordenacao_jogadores(jogadores)
            listar_jogadores(ordenados, selecoes)

        elif opcao == 7:
            filtrados = pedir_filtro_jogadores(jogadores, selecoes)
            listar_jogadores(filtrados, selecoes)

        elif opcao == 8:
            mostrar_estatisticas(jogadores, selecoes)

        elif opcao == 9:
            nova_partida = obter_nova_partida(partidas, selecoes)
            partidas.append(nova_partida)
            sucesso()

        elif opcao == 10:
            mostrar_partidas(partidas, selecoes)

        elif opcao == 11:
            mostrar_classificacao(selecoes, partidas)

        elif opcao == 12:
            salvar_selecoes(CAMINHO_SELECOES, selecoes)
            salvar_jogadores(CAMINHO_JOGADORES, jogadores)
            salvar_partidas(CAMINHO_PARTIDAS, partidas)

        input("\nPressione ENTER para continuar...")

        opcao = mostrar_menu(selecoes, jogadores, partidas)

    salvar_selecoes(CAMINHO_SELECOES, selecoes)
    salvar_jogadores(CAMINHO_JOGADORES, jogadores)
    salvar_partidas(CAMINHO_PARTIDAS, partidas)
    print("\nAté a próxima!")


def mostrar_menu(selecoes, jogadores, partidas):

    mostrar_titulo(" COPA MANAGER 2026 ")

    print(
        f"\nStatus: {len(selecoes)} seleções | "
        f"{len(jogadores)} jogadores | "
        f"{len(partidas)} partidas cadastradas\n"
    )

    print("--- SELEÇÕES ---")
    print("1 - Cadastrar seleção")
    print("2 - Listar / ordenar seleções")
    print("3 - Buscar seleção por nome")
    print("4 - Filtrar por grupo ou confederação")

    print("\n--- JOGADORES ---")
    print("5 - Cadastrar jogador")
    print("6 - Listar / ordenar jogadores")
    print("7 - Filtrar jogadores")
    print("8 - Artilheiros e estatísticas")

    print("\n--- PARTIDAS ---")
    print("9 - Cadastrar partida")
    print("10 - Listar partidas")
    print("11 - Tabela de classificação por grupo")

    print("\n--- SISTEMA ---")
    print("12 - Salvar dados em arquivo")
    print("0 - Sair (salva automaticamente)")

    return ler_inteiro("\nEscolha uma opção: ")


def pedir_ordenacao_selecoes(selecoes):

    print("\nOrdenar seleções por qual atributo?")
    print("1 - Nome")
    print("2 - Ranking FIFA")
    print("3 - Títulos")

    escolha = ler_inteiro("Atributo: ")
    decrescente = ler_inteiro("Ordem (1-Crescente / 2-Decrescente): ") == 2

    atributo = atributo_da_selecao(escolha)

    return ordenar_por_atributo(selecoes, atributo, decrescente)


def atributo_da_selecao(escolha):

    if escolha == 1:
        return "nome"
    elif escolha == 2:
        return "ranking_fifa"
    elif escolha == 3:
        return "titulos"

    return "id"


def pedir_filtro_selecoes(selecoes):

    print("\n1 - Filtrar por grupo")
    print("2 - Filtrar por confederação")

    escolha = ler_inteiro("Opção: ")

    if escolha == 1:
        grupo = input("Grupo: ")
        return filtrar_por_grupo(selecoes, grupo)

    elif escolha == 2:
        confederacao = input("Confederação: ")
        return filtrar_por_confederacao(selecoes, confederacao)

    return selecoes


def pedir_ordenacao_jogadores(jogadores):

    print("\nOrdenar jogadores por qual atributo?")
    print("1 - Nome")
    print("2 - Idade")
    print("3 - Gols")

    escolha = ler_inteiro("Atributo: ")
    decrescente = ler_inteiro("Ordem (1-Crescente / 2-Decrescente): ") == 2

    atributo = atributo_do_jogador(escolha)

    return ordenar_por_atributo(jogadores, atributo, decrescente)


def atributo_do_jogador(escolha):

    if escolha == 1:
        return "nome"
    elif escolha == 2:
        return "idade"
    elif escolha == 3:
        return "gols"

    return "id"


def pedir_filtro_jogadores(jogadores, selecoes):

    print("\n1 - Filtrar por posição")
    print("2 - Filtrar por faixa de idade")
    print("3 - Filtrar por nome da seleção")

    escolha = ler_inteiro("Opção: ")

    if escolha == 1:
        posicao = input("Posição: ")
        return filtrar_jogadores_por_posicao(jogadores, posicao)

    elif escolha == 2:
        idade_min = ler_inteiro("Idade mínima: ")
        idade_max = ler_inteiro("Idade máxima: ")
        return filtrar_jogadores_por_idade(jogadores, idade_min, idade_max)

    elif escolha == 3:
        texto = input("Nome ou parte da seleção: ")
        return filtrar_jogadores_por_selecao(jogadores, selecoes, texto)

    return jogadores


def mostrar_estatisticas(jogadores, selecoes):

    print("\n--- ESTATÍSTICAS E CONSULTAS ---")
    print("1 - Artilheiro da Copa")
    print("2 - Nomes de todos os jogadores (map)")
    print("3 - Atacantes com mais de N gols (filter)")
    print("4 - Total de gols e média de idade de uma seleção (reduce)")

    escolha = ler_inteiro("Opção: ")

    if escolha == 1:
        mostrar_artilheiro(jogadores, selecoes)

    elif escolha == 2:
        mostrar_nomes_dos_jogadores(jogadores)

    elif escolha == 3:
        mostrar_atacantes_com_mais_gols(jogadores)

    elif escolha == 4:
        mostrar_estatisticas_da_selecao(jogadores, selecoes)


def mostrar_artilheiro(jogadores, selecoes):

    melhor = artilheiro(jogadores)

    if melhor is None:
        print("\nNenhum jogador cadastrado ainda.")
        return

    selecao_artilheiro = buscar_selecao_por_id(selecoes, melhor["selecao_id"])
    nome_selecao = selecao_artilheiro["nome"] if selecao_artilheiro else "???"

    print(f"\nArtilheiro da Copa: {melhor['nome']} ({nome_selecao}) - {melhor['gols']} gols")


def mostrar_nomes_dos_jogadores(jogadores):

    nomes = nomes_dos_jogadores(jogadores)

    if len(nomes) == 0:
        print("\nNenhum jogador cadastrado ainda.")
    else:
        print("\nJogadores cadastrados:", ", ".join(nomes))


def mostrar_atacantes_com_mais_gols(jogadores):

    minimo = ler_inteiro("\nMostrar atacantes com mais de quantos gols? ")

    atacantes = filtrar_atacantes_com_mais_de(jogadores, minimo)
    nomes = nomes_dos_jogadores(atacantes)

    if len(nomes) == 0:
        print(f"Nenhum atacante com mais de {minimo} gols.")
    else:
        print(f"Atacantes com mais de {minimo} gols:", ", ".join(nomes))


def mostrar_estatisticas_da_selecao(jogadores, selecoes):

    print("\nSeleções disponíveis:")

    for s in selecoes:
        print(s["id"], "-", s["nome"])

    selecao_id = ler_inteiro("\nID da seleção: ")

    elenco = jogadores_da_selecao(jogadores, selecao_id)

    if len(elenco) == 0:
        print("Essa seleção ainda não tem jogadores cadastrados.")
        return

    print(f"\nTotal de jogadores: {len(elenco)}")
    print(f"Total de gols do elenco: {total_de_gols(elenco)}")
    print(f"Média de idade: {media_de_idade(elenco):.1f} anos")


def mostrar_partidas(partidas, selecoes):

    print("\n1 - Listar todas as partidas")
    print("2 - Filtrar por fase")
    print("3 - Estatísticas gerais da Copa (total de gols e média por partida)")

    escolha = ler_inteiro("Opção: ")

    if escolha == 2:
        fase = input("Fase: ")
        listar_partidas(filtrar_partidas_por_fase(partidas, fase), selecoes)

    elif escolha == 3:
        print(f"\nTotal de gols na Copa: {total_de_gols_partidas(partidas)}")
        print(f"Média de gols por partida: {media_de_gols_por_partida(partidas):.1f}")

    else:
        listar_partidas(partidas, selecoes)


def mostrar_classificacao(selecoes, partidas):

    grupo = input("\nGrupo: ")

    selecoes_do_grupo = filtrar_por_grupo(selecoes, grupo)

    if len(selecoes_do_grupo) == 0:
        print("Nenhuma seleção encontrada nesse grupo.")
        return

    classificacao = gerar_classificacao(selecoes_do_grupo, partidas)

    print(f"\n--- CLASSIFICAÇÃO - GRUPO {grupo.upper()} ---")

    posicao = 1

    for item in classificacao:

        s = item["selecao"]

        print(
            f"{posicao}o", "-",
            s["nome"], "-",
            "Pontos:", item["pontos"], "-",
            "V:", item["vitorias"], "E:", item["empates"], "D:", item["derrotas"], "-",
            "Gols pró:", item["gols_pro"], "Gols contra:", item["gols_contra"], "-",
            "Saldo:", item["saldo"]
        )

        posicao += 1


def sucesso():
    print("\nOperação realizada com sucesso!")


main()