def corrida(velocidade_pecorrida):
    if velocidade_pecorrida > 80:
        return "Multado! Excesso de velocidade."

    else:
        return "Dentro do limite permitido"


velocidade_percorrida = float(input("Digite a velocidade percorrida: "))
situacao = corrida(velocidade_percorrida)

print(f"Velocidade: {velocidade_percorrida:.2f} km/h - {situacao}")

