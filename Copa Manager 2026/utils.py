def ler_inteiro(mensagem):

    while True:
        valor = input(mensagem)

        try:
            return int(valor)
        except ValueError:
            print("Digite um número válido.")


def mostrar_titulo(texto):

    print("=" * 60)
    print(texto)
    print("=" * 60)