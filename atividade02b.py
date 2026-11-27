#Importando Bibliotecas
import random #sorteio de números aleatórios
import subprocess #processo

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

#Início
# x = float(input(f'Informe o primeiro número: '))
# y = float(input(f'Informe o segundo número: '))

subprocess.run('cls', shell=True) #limpa a tela do terminal
x = random.randint(10, 100) #sortear numeros entre 10 e 100
y = random.randint(1, 10) #sortear numeros entre 1 e 10
print(f'\nNúmero 1: {x} e número 2: {y}')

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