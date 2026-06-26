from selecoes import buscar_selecao_por_id


def obter_novo_jogador(jogadores, selecoes):

    print("\n--- CADASTRAR JOGADOR ---")
    print("Seleções disponíveis:")

    for s in selecoes:
        print(s["id"], "-", s["nome"])

    selecao_id = int(input("\nID da seleção: "))
    nome = input("Nome do jogador: ")
    posicao = input("Posição (Goleiro/Zagueiro/Meio/Atacante): ")
    idade = int(input("Idade: "))
    gols = int(input("Gols até agora: "))

    return {
        "id": gerar_id_jogador(jogadores),
        "nome": nome,
        "selecao_id": selecao_id,
        "posicao": posicao,
        "idade": idade,
        "gols": gols
    }


def gerar_id_jogador(jogadores):

    if len(jogadores) == 0:
        return 1

    maior = jogadores[0]["id"]

    for j in jogadores:
        if j["id"] > maior:
            maior = j["id"]

    return maior + 1


def listar_jogadores(jogadores, selecoes):

    print(f"\n{len(jogadores)} jogadores cadastrados\n")

    for j in jogadores:

        selecao = buscar_selecao_por_id(selecoes, j["selecao_id"])
        nome_selecao = selecao["nome"] if selecao else "???"

        print(
            j["id"], "-",
            j["nome"], "-",
            j["posicao"], "-",
            nome_selecao, "-",
            j["gols"], "gols"
        )


def filtrar_jogadores_por_posicao(jogadores, posicao):

    resultado = []

    for j in jogadores:
        if j["posicao"].upper() == posicao.upper():
            resultado.append(j)

    return resultado


def filtrar_jogadores_por_idade(jogadores, idade_min, idade_max):

    resultado = []

    for j in jogadores:
        if idade_min <= j["idade"] <= idade_max:
            resultado.append(j)

    return resultado


def filtrar_jogadores_por_selecao(jogadores, selecoes, texto):

    ids_encontrados = []

    for s in selecoes:
        if texto.upper() in s["nome"].upper():
            ids_encontrados.append(s["id"])

    resultado = []

    for j in jogadores:
        if j["selecao_id"] in ids_encontrados:
            resultado.append(j)

    return resultado


def jogadores_da_selecao(jogadores, selecao_id):

    resultado = []

    for j in jogadores:
        if j["selecao_id"] == selecao_id:
            resultado.append(j)

    return resultado


# --- Map / Filter / Reduce tradicionais ---

def nomes_dos_jogadores(jogadores):

    nomes = []

    for j in jogadores:
        nomes.append(j["nome"])

    return nomes


def filtrar_atacantes_com_mais_de(jogadores, minimo_gols):

    resultado = []

    for j in jogadores:
        if j["posicao"].upper() == "ATACANTE" and j["gols"] > minimo_gols:
            resultado.append(j)

    return resultado


def total_de_gols(jogadores):

    total = 0

    for j in jogadores:
        total += j["gols"]

    return total


def media_de_idade(jogadores):

    if len(jogadores) == 0:
        return 0

    soma = 0

    for j in jogadores:
        soma += j["idade"]

    return soma / len(jogadores)


def artilheiro(jogadores):

    if len(jogadores) == 0:
        return None

    melhor = jogadores[0]

    for j in jogadores:
        if j["gols"] > melhor["gols"]:
            melhor = j

    return melhor