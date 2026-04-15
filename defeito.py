preco = int(input("Digite o preço do produto: "))
def desconto():
    desconto = preco * 0.10
    if preco >= 100: #primeiro erro é o sinal de maior ou igual, o correto é maior
        novo_preco = preco + desconto # segundo erro, o correto é diminuir o desconto do preço original, ou seja, preco - desconto
        print("Preço com desconto: R$", novo_preco)

    else:
        print("Preço sem desconto: R$", preco)

    
desconto()