def dobro(x):
    res = x * 2
    return res

def triplo(y):
    res = y * 3
    return res

def quadrado(z):
    res = z ** 2
    return res

n = float(input(f'Infome um número: '))

print("""
[2] - Dobro
[3] - Triplo
[4] - Quadrado
""")

opcao = int(input('Informe a opção: '))

match opcao:
    case 2:
        resultado = dobro(n)
        # print(f'\nO dobro é {resultado1}')

    case 3:
        resultado = triplo(n)
        # print(f'O triplo é {resultado2}')

    case 4:
        resultado = quadrado(n)
        # print(f'O quadrado é {resultado3}')

    case _:
        resultado = 'Opção Inválida.'

print(f'Resultado: {resultado}')