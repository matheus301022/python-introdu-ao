numeros = []

for i in range(5):
    num = int(input(f"Digite o {i+1}º número inteiro: "))
    numeros.append(num)

soma = sum(numeros)
media = soma / len(numeros)

print(f"\nA soma dos números é: {soma}")
print(f"A média dos números é: {media:.2f}")