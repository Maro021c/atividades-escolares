valor = float(input("digite o valor pago:"))

if valor <= 49:
    print(f"valor pago: {valor}, não ganhara desconto!")
elif valor >= 50 and valor <=100:
    desconto = 10/100 * valor
    resultado = valor - desconto
    print(f"valor pago: {valor} reais, ganhara 10% de desconto! valor descontado: {desconto} reais, o valor final ficara {resultado} reais")
elif valor >= 101:
    desconto = 20/100 * valor
    resultado = valor - desconto
    print(f"valor pago: {valor}reais , ganhara 20% de desconto! valor descontado: {desconto} reais, o valor final ficara: {resultado} reais")