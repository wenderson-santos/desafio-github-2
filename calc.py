#criar uma calculadora com as 4 operações


while True:
    operacao = input("Digite a operação (+, -, *, /) ou X para sair: ")

    if operacao.upper() == "X":
        print("Programa encerrado!")
        break

    numero1 = int(input("Digite o primeiro número: "))
    numero2 = int(input("Digite o segundo número: "))

    if operacao == "+":
        resultado = numero1 + numero2
    elif operacao == "-":
        resultado = abs(numero1 - numero2)
    elif operacao == "*":
        resultado = numero1 * numero2
    elif operacao == "/":
        if numero2 != 0:
            resultado = numero1 / numero2
        else:
            resultado = "Erro: divisão por zero."
    else:
        resultado = "Operação inválida."

    print("Resultado:", resultado)
    print("----------------------")