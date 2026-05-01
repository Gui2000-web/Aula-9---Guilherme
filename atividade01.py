# Desenvolver um programa que solicite ao usuário dois números.
# O programa deve apresentar um menu com as opções de operações matemáticas: soma, subtração, multiplicação e divisão.
# O usuário deve escolher uma das opções, e o programa deve executar a operação selecionada utilizando funções específicas para cada cálculo.
# Ao final, o resultado da operação deverá aparecer na tela.

def soma(x,y):
    return x + y


def subtracao(x,y):
    return x - y


def multiplicacao(x,y):
    return x * y 


def divisao(x,y):
    return x / y


n1 = int(input('Informe o número 1: '))
n2 = int(input('Informe o número 2: '))

print(' MENU DE OPÇÕES \n1 - soma\n2 - subtração\n3 - multiplicação\n4 - divisão ')

opcao = int(input('Escolha uma opção: '))

match opcao:
    case 1:
        resposta = soma(n1,n2)
    case 2:
        resposta = subtracao(n1, n2)
    case 3:
        resposta = multiplicacao(n1, n2)
    case 4:
        resposta = divisao(n1,n2)
    case _:
        resposta = 'Opção Inválida'


print(f'Resultado: {resposta}')
