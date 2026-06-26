SEPARADOR = ";"


def montar_linha_selecao(s):

    valores = [
        str(s["id"]),
        s["nome"],
        s["confederacao"],
        s["grupo"],
        str(s["ranking_fifa"]),
        str(s["titulos"]),
    ]

    return SEPARADOR.join(valores)


def montar_selecao_da_linha(linha):

    partes = linha.split(SEPARADOR)

    return {
        "id": int(partes[0]),
        "nome": partes[1],
        "confederacao": partes[2],
        "grupo": partes[3],
        "ranking_fifa": int(partes[4]),
        "titulos": int(partes[5]),
    }


def linha_valida(linha, qtd_campos):

    partes = linha.split(SEPARADOR)

    return len(partes) == qtd_campos


def carregar_selecoes(caminho):

    selecoes = []

    try:
        arquivo = open(caminho, "r", encoding="utf-8")

        for linha in arquivo:
            linha = linha.strip()

            if linha == "":
                continue

            if not linha_valida(linha, 6):
                continue

            selecoes.append(montar_selecao_da_linha(linha))

        arquivo.close()

    except FileNotFoundError:
        print("Arquivo de seleções ainda não existe. Começando com lista vazia.")

    return selecoes


def salvar_selecoes(caminho, selecoes):

    arquivo = open(caminho, "w", encoding="utf-8")

    for s in selecoes:
        linha = montar_linha_selecao(s)
        arquivo.write(linha + "\n")

    arquivo.close()

    print("Seleções salvas com sucesso!")


def montar_linha_jogador(j):

    valores = [
        str(j["id"]),
        j["nome"],
        str(j["selecao_id"]),
        j["posicao"],
        str(j["idade"]),
        str(j["gols"]),
    ]

    return SEPARADOR.join(valores)


def montar_jogador_da_linha(linha):

    partes = linha.split(SEPARADOR)

    return {
        "id": int(partes[0]),
        "nome": partes[1],
        "selecao_id": int(partes[2]),
        "posicao": partes[3],
        "idade": int(partes[4]),
        "gols": int(partes[5]),
    }


def carregar_jogadores(caminho):

    jogadores = []

    try:
        arquivo = open(caminho, "r", encoding="utf-8")

        for linha in arquivo:
            linha = linha.strip()

            if linha == "":
                continue

            if not linha_valida(linha, 6):
                continue

            jogadores.append(montar_jogador_da_linha(linha))

        arquivo.close()

    except FileNotFoundError:
        print("Arquivo de jogadores ainda não existe. Começando com lista vazia.")

    return jogadores


def salvar_jogadores(caminho, jogadores):

    arquivo = open(caminho, "w", encoding="utf-8")

    for j in jogadores:
        linha = montar_linha_jogador(j)
        arquivo.write(linha + "\n")

    arquivo.close()

    print("Jogadores salvos com sucesso!")


def montar_linha_partida(p):

    valores = [
        str(p["id"]),
        str(p["selecao_casa_id"]),
        str(p["selecao_fora_id"]),
        str(p["gols_casa"]),
        str(p["gols_fora"]),
        p["fase"],
    ]

    return SEPARADOR.join(valores)


def montar_partida_da_linha(linha):

    partes = linha.split(SEPARADOR)

    return {
        "id": int(partes[0]),
        "selecao_casa_id": int(partes[1]),
        "selecao_fora_id": int(partes[2]),
        "gols_casa": int(partes[3]),
        "gols_fora": int(partes[4]),
        "fase": partes[5],
    }


def carregar_partidas(caminho):

    partidas = []

    try:
        arquivo = open(caminho, "r", encoding="utf-8")

        for linha in arquivo:
            linha = linha.strip()

            if linha == "":
                continue

            if not linha_valida(linha, 6):
                continue

            partidas.append(montar_partida_da_linha(linha))

        arquivo.close()

    except FileNotFoundError:
        print("Arquivo de partidas ainda não existe. Começando com lista vazia.")

    return partidas


def salvar_partidas(caminho, partidas):

    arquivo = open(caminho, "w", encoding="utf-8")

    for p in partidas:
        linha = montar_linha_partida(p)
        arquivo.write(linha + "\n")

    arquivo.close()

    print("Partidas salvas com sucesso!")