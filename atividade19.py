# Faça um dicionário com 3 frutas e seus respectivos preços. Depois, peça ao usuário para digitar o nome de uma fruta e exiba o preço correspondente.

frutas = {
    "maçã": 3.00,
    "banana": 1.50,
    "laranja": 2.00
}

fruta = input("Digite o nome de uma fruta: ")

if fruta in frutas:
    print(f"O preço da {fruta} é R$ {frutas[fruta]:.2f}")
else:
    print("Fruta não encontrada.")