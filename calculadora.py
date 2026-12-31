def adicionar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b

while True:
    try:
        Escolha = int(input("\nDigite 0(para sair), 1(soma), 2(subtração), 3(multiplicação), 4(divisão): "))

        if Escolha == 0:
            print("Calculadora encerrada!")
            break

        if Escolha not in (1, 2, 3, 4):
            print("Escolha apenas números de 1 a 4!")
            continue

        a = float(input("Digite o primeiro número: "))
        b = float(input("Digite o segundo número: "))

        if Escolha == 1:
            resultado = adicionar(a, b)
        elif Escolha == 2:
            resultado = subtrair(a, b)
        elif Escolha == 3:
            resultado = multiplicar(a, b)
        elif Escolha == 4:
            resultado = dividir(a, b)

        print(f"O valor da expressão é: {resultado}")

    except ValueError:
        print("Use somente números válidos!")
    except ZeroDivisionError:
        print("Não é possível dividir por zero!")
