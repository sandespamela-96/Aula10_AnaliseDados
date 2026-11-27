def soma (x, y):
    res = x + y
    return res

def subtração(x, y):
    res = x - y
    return res

def multiplicação(x, y):
    res = x * y
    return res

def divisao(x, y):
    res = x / y
    return res

x = float(input(f'Informe o primeiro número: '))
y = float(input(f'Informe o segundo número: '))

print("""
[1] - Soma
[2] - Subtração
[3] - Multiplicação
[4] - Divisão
""")

opcao = int(input('Informe a opção referente a operação que deseja realizar: '))

match opcao:
    case 1:
        resultado = soma(x, y)

    case 2:
        resultado = subtração(x, y)

    case 3:
        resultado = multiplicação(x, y)

    case 4:
        resultado = divisao(x, y)

    case _:
        resultado = 'Opção Inválida.'

print(f'Resultado: {resultado}')