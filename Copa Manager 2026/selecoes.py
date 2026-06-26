def obter_nova_selecao(selecoes):

    print("\n--- CADASTRAR SELEÇÃO ---")

    nome = input("Nome: ")
    confederacao = input("Confederação: ")
    grupo = input("Grupo: ")
    ranking_fifa = int(input("Ranking FIFA: "))
    titulos = int(input("Títulos: "))

    return {
        "id": gerar_id(selecoes),
        "nome": nome,
        "confederacao": confederacao,
        "grupo": grupo,
        "ranking_fifa": ranking_fifa,
        "titulos": titulos
    }


def gerar_id(selecoes):

    if len(selecoes) == 0:
        return 1

    maior = selecoes[0]["id"]

    for s in selecoes:
        if s["id"] > maior:
            maior = s["id"]

    return maior + 1


def listar_selecoes(selecoes):

    print(f"\n{len(selecoes)} seleções cadastradas\n")

    for s in selecoes:
        print(
            s["id"], "-",
            s["nome"], "-",
            "Grupo", s["grupo"], "-",
            s["confederacao"], "-",
            "Ranking:", s["ranking_fifa"], "-",
            "Títulos:", s["titulos"]
        )


def buscar_por_nome(selecoes, texto):

    resultado = []

    for s in selecoes:
        if texto.upper() in s["nome"].upper():
            resultado.append(s)

    return resultado


def filtrar_por_grupo(selecoes, grupo):

    resultado = []

    for s in selecoes:
        if s["grupo"].upper() == grupo.upper():
            resultado.append(s)

    return resultado


def filtrar_por_confederacao(selecoes, confederacao):

    resultado = []

    for s in selecoes:
        if s["confederacao"].upper() == confederacao.upper():
            resultado.append(s)

    return resultado


def ordenar_por_atributo(lista, atributo, decrescente=False):

    def pegar(item):
        return item[atributo]

    return sorted(lista, key=pegar, reverse=decrescente)


def buscar_selecao_por_id(selecoes, id_busca):

    for s in selecoes:
        if s["id"] == id_busca:
            return s

    return None