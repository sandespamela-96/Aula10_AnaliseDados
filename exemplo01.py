def calcula_bonus(v, s): # def = definição da função
    b = v * 0.10
    s = s + b
    return b, s


# Inicio do código
META = 12000

venda = float(input('Informe o valor da venda: R$'))
salario = float(input('Informe o salário: '))

if venda >= META:
    #Chama a função para bonus de 10%
    bonus, novo_salario = calcula_bonus(venda, salario)
    print(f'\nValor do bônus R$ {bonus}')
    print(f'\nSalário com bônus R$ {novo_salario}')

else:
    print('\nSem bônus.')
    print(f'Salário R$ {salario}')