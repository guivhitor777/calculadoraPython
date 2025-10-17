import emoji
from operacoes import *
# ou import operacoes

while True:
    print("Bem-vindo(a) a calculadora cavernosa")
    print("Aqui estão suas opções!")
    print("0 - PARAR")
    print("1 - ADIÇÃO")
    print("2 - SUBTRAÇÃO")
    print("3 - MULTIPLICAÇÃO")
    print("4 - DIVISÃO")
    opcao = int(input("Digite sua opção: "))
    if opcao == 0:
        print(emoji.emojize(f'Operações finalizadas. Obrigado por usar :thumbs_up:'))
        break
    if opcao == 1:
        n1 = int(input("Digite o primeiro número: "))
        n2 = int(input("Digite o segundo número: "))
        print(f"O resultado é: {soma(n1, n2)}")
    if opcao == 2:
        n1 = int(input("Digite o primeiro número: "))
        n2 = int(input("Digite o segundo número: "))
        print(f"O resultado é: {sub(n1, n2)}")
    if opcao == 3:
        n1 = int(input("Digite o primeiro número: "))
        n2 = int(input("Digite o segundo número: "))
        print(f"O resultado é: {mult(n1, n2)}")
    if opcao == 4:
        n1 = int(input("Digite o primeiro número: "))
        n2 = int(input("Digite o segundo número: "))
        print(f"O resultado é: {div(n1, n2)}")

    