numero = None
while numero is None:
    try:
        numero = int(input("Digite um número inteiro: "))
    except ValueError:
        print("ERRO! Digite apenas numeros.")
print(f"Número: {numero}")