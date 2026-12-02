"""Calculadora simples em Python.

Executa as quatro operações básicas, além de potência e resto da divisão.
Digite 'sair' a qualquer momento para encerrar.
"""


def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        raise ZeroDivisionError("Não é possível dividir por zero.")
    return a / b


def potencia(a, b):
    return a ** b


def resto(a, b):
    if b == 0:
        raise ZeroDivisionError("Não é possível calcular o resto com divisor zero.")
    return a % b


OPERACOES = {
    "+": ("Soma", somar),
    "-": ("Subtração", subtrair),
    "*": ("Multiplicação", multiplicar),
    "/": ("Divisão", dividir),
    "**": ("Potência", potencia),
    "%": ("Resto da divisão", resto),
}


class Sair(Exception):
    """Sinaliza que o usuário pediu para encerrar."""


def ler_entrada(mensagem):
    texto = input(mensagem).strip()
    if texto.lower() in ("sair", "q", "exit"):
        raise Sair
    return texto


def ler_numero(mensagem):
    while True:
        texto = ler_entrada(mensagem).replace(",", ".")  # aceita vírgula decimal
        try:
            return float(texto)
        except ValueError:
            print("  Valor inválido. Digite um número (ex.: 10 ou 3,5).")


def ler_operacao():
    while True:
        op = ler_entrada("Operação (+, -, *, /, **, %): ")
        if op in OPERACOES:
            return op
        print("  Operação inválida. Escolha uma das opções listadas.")


def formatar(numero):
    """Mostra 5 em vez de 5.0, mas mantém casas decimais quando existem."""
    if numero == int(numero):
        return str(int(numero))
    return f"{numero:.10g}".replace(".", ",")


def main():
    print("=" * 40)
    print("        CALCULADORA SIMPLES")
    print("=" * 40)
    for simbolo, (nome, _) in OPERACOES.items():
        print(f"  {simbolo:>2}  {nome}")
    print("Digite 'sair' para encerrar.\n")

    try:
        while True:
            a = ler_numero("Primeiro número: ")
            op = ler_operacao()
            b = ler_numero("Segundo número: ")

            nome, funcao = OPERACOES[op]
            try:
                resultado = funcao(a, b)
                print(f"  Resultado: {formatar(a)} {op} {formatar(b)} = {formatar(resultado)}\n")
            except ZeroDivisionError as erro:
                print(f"  Erro: {erro}\n")
            except OverflowError:
                print("  Erro: resultado grande demais para ser calculado.\n")
    except (Sair, KeyboardInterrupt, EOFError):
        print("\nAté logo!")


if __name__ == "__main__":
    main()
