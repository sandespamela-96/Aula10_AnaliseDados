import random #sorteio de números aleatórios
import subprocess #processo
from auxiliar.funcoes import dobro, triplo, quadrado

# def dobro(x):
#     res = x * 2
#     return res

# def triplo(x):
#     res = x * 3
#     return res

# def quadrado(x):
#     res = x ** 2
#     return res

#valor = int(input('informe o numero: '))
subprocess.run('cls', shell=True)
x = random.randint(10, 100)

print(f'Número {x}')

print("""
[2] - Dobro
[3]- Triplo
[4] - Quadrado
""")

opcao = int(input('informe a Opção: '))

match opcao:

    case 2:
        resultado = dobro(x)

    case 3:
        resultado = triplo(x)

    case 4:
        resultado = quadrado(x)

    case _:
        resultado = 'Opção invalida'


print(f'O resultado é {resultado}')