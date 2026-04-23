numero = -1

while numero < 0:
    numero = int(input("Digite um número inteiro positivo: "))
    if numero < 0:
        print("ERRO! O numero nao pode ser negativo! ")
print(f"Número positivo: {numero}")