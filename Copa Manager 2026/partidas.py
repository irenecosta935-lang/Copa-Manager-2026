from selecoes import buscar_selecao_por_id


def obter_nova_partida(partidas, selecoes):

    print("\n--- CADASTRAR PARTIDA ---")
    print("Seleções disponíveis:")

    for s in selecoes:
        print(s["id"], "-", s["nome"])

    casa_id = int(input("\nID da seleção da casa: "))
    fora_id = int(input("ID da seleção visitante: "))
    gols_casa = int(input("Gols da casa: "))
    gols_fora = int(input("Gols do visitante: "))
    fase = input("Fase (ex.: Grupos, Oitavas, Final): ")

    return {
        "id": gerar_id_partida(partidas),
        "selecao_casa_id": casa_id,
        "selecao_fora_id": fora_id,
        "gols_casa": gols_casa,
        "gols_fora": gols_fora,
        "fase": fase
    }


def gerar_id_partida(partidas):

    if len(partidas) == 0:
        return 1

    maior = partidas[0]["id"]

    for p in partidas:
        if p["id"] > maior:
            maior = p["id"]

    return maior + 1


def listar_partidas(partidas, selecoes):

    print(f"\n{len(partidas)} partidas cadastradas\n")

    for p in partidas:

        casa = buscar_selecao_por_id(selecoes, p["selecao_casa_id"])
        fora = buscar_selecao_por_id(selecoes, p["selecao_fora_id"])

        nome_casa = casa["nome"] if casa else "???"
        nome_fora = fora["nome"] if fora else "???"

        print(
            nome_casa, p["gols_casa"], "x", p["gols_fora"], nome_fora,
            f"({p['fase']})"
        )


def filtrar_partidas_por_fase(partidas, fase):

    resultado = []

    for p in partidas:
        if p["fase"].upper() == fase.upper():
            resultado.append(p)

    return resultado


def total_de_gols_partidas(partidas):

    total = 0

    for p in partidas:
        total += p["gols_casa"] + p["gols_fora"]

    return total


def media_de_gols_por_partida(partidas):

    if len(partidas) == 0:
        return 0

    return total_de_gols_partidas(partidas) / len(partidas)


def calcular_estatisticas(selecao, partidas):

    pontos = 0
    vitorias = 0
    empates = 0
    derrotas = 0
    gols_pro = 0
    gols_contra = 0

    for p in partidas:

        if p["selecao_casa_id"] == selecao["id"]:
            gols_feitos = p["gols_casa"]
            gols_sofridos = p["gols_fora"]

        elif p["selecao_fora_id"] == selecao["id"]:
            gols_feitos = p["gols_fora"]
            gols_sofridos = p["gols_casa"]

        else:
            continue

        gols_pro += gols_feitos
        gols_contra += gols_sofridos

        if gols_feitos > gols_sofridos:
            vitorias += 1
            pontos += 3

        elif gols_feitos == gols_sofridos:
            empates += 1
            pontos += 1

        else:
            derrotas += 1

    return {
        "pontos": pontos,
        "vitorias": vitorias,
        "empates": empates,
        "derrotas": derrotas,
        "gols_pro": gols_pro,
        "gols_contra": gols_contra,
        "saldo": gols_pro - gols_contra
    }


def gerar_classificacao(selecoes_do_grupo, partidas):

    classificacao = []

    for s in selecoes_do_grupo:

        estatisticas = calcular_estatisticas(s, partidas)
        estatisticas["selecao"] = s

        classificacao.append(estatisticas)

    def chave_ordenacao(item):
        return (item["pontos"], item["saldo"])

    return sorted(classificacao, key=chave_ordenacao, reverse=True)